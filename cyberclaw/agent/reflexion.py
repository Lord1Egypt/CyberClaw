from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field

from cyberclaw.agent.anti_loop import FAILED_ACCESS_PATTERNS
from cyberclaw.i18n import _


class FailureCategory(str, Enum):
    ENV_CONSTRAINT = "env_constraint"
    PATH_ERROR = "path_error"
    PARAM_ERROR = "param_error"
    INFO_NEEDED = "info_needed"
    UNKNOWN = "unknown"


class Attempt(BaseModel):
    path: str
    success: bool
    category: FailureCategory | None = None
    details: str = ""
    vuln_type: str = ""
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class ReflexionState(BaseModel):
    attempts: list[Attempt] = Field(default_factory=list)
    constraints: list[str] = Field(default_factory=list)
    failed_paths: list[str] = Field(default_factory=list)
    reflections: list[dict[str, Any]] = Field(default_factory=list)
    consecutive_failures: int = 0
    last_vuln_type: str = ""
    vuln_type_fail_count: int = 0


class ReflexionEngine(BaseModel):
    max_same_vuln_fails: int = 2
    max_total_no_progress: int = 5
    max_reflections_before_escalate: int = 3
    escalation_max_level: int = 4
    state: ReflexionState = Field(default_factory=ReflexionState)

    def record_attempt(
        self,
        path: str,
        success: bool,
        category: FailureCategory | None = None,
        details: str = "",
        vuln_type: str = "",
    ) -> None:
        attempt = Attempt(
            path=path,
            success=success,
            category=category,
            details=details,
            vuln_type=vuln_type,
        )
        self.state.attempts.append(attempt)

        if success:
            self.state.consecutive_failures = 0
            self.state.vuln_type_fail_count = 0
            if vuln_type:
                self.state.last_vuln_type = vuln_type
            return

        self.state.consecutive_failures += 1
        # Do not insert the placeholder "unknown"/empty path into the failed path list to avoid contaminating the failure history and attribution
        if path and path != "unknown":
            self.state.failed_paths.append(path)

        if vuln_type:
            if vuln_type == self.state.last_vuln_type:
                self.state.vuln_type_fail_count += 1
            else:
                self.state.last_vuln_type = vuln_type
                self.state.vuln_type_fail_count = 1

        if category and category != FailureCategory.UNKNOWN and details:
            self.state.constraints.append(details)

    def should_reflect(self) -> bool:
        same_vuln_stale = self.state.vuln_type_fail_count >= self.max_same_vuln_fails
        no_progress_stale = self.state.consecutive_failures >= self.max_total_no_progress
        return same_vuln_stale or no_progress_stale

    def should_escalate(self) -> bool:
        return len(self.state.reflections) >= self.max_reflections_before_escalate

    def get_escalation_level(self) -> int:
        level = (self.state.consecutive_failures // 2) + len(self.state.reflections)
        return min(self.escalation_max_level, max(0, level))

    def get_escalation_hints(self) -> list[str]:
        hints_by_level = {
            0: [_("agent.reflexion.hint.raw_payload")],
            1: [
                _("agent.reflexion.hint.url_encode"),
                _("agent.reflexion.hint.keyword_case"),
                _("agent.reflexion.hint.whitespace"),
            ],
            2: [
                _("agent.reflexion.hint.double_url_encode"),
                _("agent.reflexion.hint.inline_comment"),
                _("agent.reflexion.hint.html_entity"),
            ],
            3: [
                _("agent.reflexion.hint.unicode_escape"),
                _("agent.reflexion.hint.hex_encode"),
                _("agent.reflexion.hint.keyword_concat"),
                _("agent.reflexion.hint.alternative_function"),
            ],
            4: [
                _("agent.reflexion.hint.multilayer_encoding"),
                _("agent.reflexion.hint.alternative_syntax"),
                _("agent.reflexion.hint.blind_or_oob"),
                _("agent.reflexion.hint.switch_attack_surface"),
            ],
        }
        return hints_by_level[self.get_escalation_level()]

    def record_reflection(self, old_path: str, new_path: str, reasoning: str) -> None:
        self.state.reflections.append(
            {
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "old_path": old_path,
                "new_path": new_path,
                "reasoning": reasoning,
            }
        )
        self.state.consecutive_failures = 0
        self.state.vuln_type_fail_count = 0

    def analyze_failure_patterns(self) -> list[dict[str, Any]]:
        patterns: dict[str, dict[str, Any]] = {}
        for attempt in self.state.attempts:
            if attempt.success:
                continue
            category = attempt.category.value if attempt.category else FailureCategory.UNKNOWN.value
            if category not in patterns:
                patterns[category] = {"count": 0, "paths": set(), "examples": []}
            patterns[category]["count"] += 1
            patterns[category]["paths"].add(attempt.path)
            if attempt.details and len(patterns[category]["examples"]) < 3:
                patterns[category]["examples"].append(attempt.details[:200])

        result = []
        for category, info in sorted(patterns.items(), key=lambda item: item[1]["count"], reverse=True):
            result.append(
                {
                    "category": category,
                    "occurrences": info["count"],
                    "affected_paths": sorted(info["paths"]),
                    "example_details": info["examples"],
                    "suggested_action": self._suggest_for_category(category),
                }
            )
        return result

    def get_failed_paths(self) -> list[str]:
        return list(dict.fromkeys(self.state.failed_paths))

    def to_prompt_block(self) -> str:
        """Lightweight state blocks (injected every round). Detailed failure modes/upgrade prompts only in to_reflection_prompt
        Output when reflection is triggered to avoid repeated injection with this block and waste of tokens. """
        if not self.state.attempts and not self.state.reflections:
            return ""

        lines = [
            _("agent.reflexion.state_title"),
            _("agent.reflexion.consecutive_failures", count=self.state.consecutive_failures),
            _("agent.reflexion.vuln_type_failures", count=self.state.vuln_type_fail_count),
            _("agent.reflexion.escalation_level", level=self.get_escalation_level()),
        ]

        failed_paths = self.get_failed_paths()
        if failed_paths:
            lines.append(
                _("agent.reflexion.failed_paths", paths=", ".join(failed_paths[:8]))
            )

        return "\n".join(lines)

    def to_reflection_prompt(self) -> str:
        """Reflection takeover instruction, output only when should_reflect() is triggered; carries detailed failure attribution + upgrade prompts."""
        if not self.should_reflect():
            return ""

        lines = [
            _("agent.reflexion.takeover_title"),
            _("agent.reflexion.stop_payload_retries"),
            _("agent.reflexion.review_assumptions"),
            _("agent.reflexion.choose_different_path"),
            _("agent.reflexion.escalation_level", level=self.get_escalation_level()),
        ]

        if self.should_escalate():
            lines.append(_("agent.reflexion.forced_escalation"))

        patterns = self.analyze_failure_patterns()
        if patterns:
            lines.append(_("agent.reflexion.failure_analysis"))
            for pattern in patterns[:3]:
                lines.append(
                    f"  - {pattern['category']} ×{pattern['occurrences']}: "
                    f"{pattern['suggested_action']}"
                )

        hints = self.get_escalation_hints()
        if hints:
            lines.append(
                _("agent.reflexion.bypass_hints", level=self.get_escalation_level())
            )
            for hint in hints:
                lines.append(f"  - {hint}")

        return "\n".join(lines)

    def extract_experience(self) -> dict[str, Any] | None:
        if not self.state.attempts:
            return None

        successful_paths = [attempt.path for attempt in self.state.attempts if attempt.success]
        return {
            "total_attempts": len(self.state.attempts),
            "successful_paths": successful_paths,
            "failed_paths": self.get_failed_paths(),
            "constraints": list(dict.fromkeys(self.state.constraints)),
            "reflections": self.state.reflections,
            "failure_patterns": self.analyze_failure_patterns(),
            "last_vuln_type": self.state.last_vuln_type,
            "escalation_level": self.get_escalation_level(),
        }

    @staticmethod
    def _suggest_for_category(category: str) -> str:
        suggestions = {
            FailureCategory.ENV_CONSTRAINT.value: _("agent.reflexion.suggest.env_constraint"),
            FailureCategory.PATH_ERROR.value: _("agent.reflexion.suggest.path_error"),
            FailureCategory.PARAM_ERROR.value: _("agent.reflexion.suggest.param_error"),
            FailureCategory.INFO_NEEDED.value: _("agent.reflexion.suggest.info_needed"),
        }
        return suggestions.get(category, _("agent.reflexion.suggest.unknown"))


def classify_failure(response_text: str) -> FailureCategory | None:
    text = response_text.lower()
    if not text.strip():
        return None

    if any(pattern.lower() in text for pattern in FAILED_ACCESS_PATTERNS):
        return FailureCategory.ENV_CONSTRAINT

    category_patterns = {
        FailureCategory.ENV_CONSTRAINT: [
            # English
            "waf",
            "403",
            "forbidden",
            "blocked",
            "filtered",
            "permission denied",
            "unauthorized",
            "rate limit",
            "timeout",
            "connection refused",
            "bad gateway",
            "service unavailable",
            # Chinese
            "intercepted",
            "filtered",
            "by waf",
            "intercept",
            "filter out",
            "escape",
            "Forbidden access",
            "No permission",
            "Insufficient permissions",
            "frequency limit",
            "Current limiting",
        ],
        FailureCategory.PATH_ERROR: [
            # English
            "vulnerability does not exist",
            "not vulnerable",
            "no injection",
            "not injectable",
            "false positive",
            "dead end",
            "wrong attack surface",
            # Chinese
            "This vulnerability does not exist",
            "no loopholes",
            "No loopholes",
            "Not an injection point",
            "No injection",
            "None here",
            "False positive",
            "dead end",
            "No way",
            "Change attack surface",
            "change direction",
        ],
        FailureCategory.PARAM_ERROR: [
            # English
            "invalid payload",
            "syntax error",
            "bad parameter",
            "wrong parameter",
            "encoding error",
            "malformed",
            "parse error",
            "delimiter",
            # Chinese
            "Parameter error",
            "Wrong parameters",
            "payload is invalid",
            "payload is invalid",
            "syntax error",
            "Coding error",
            "Format error",
            "delimiter",
        ],
        FailureCategory.INFO_NEEDED: [
            # English
            "need more information",
            "need more recon",
            "unknown parameter",
            "insufficient information",
            "collect more",
            "fingerprint first",
            "enumerate first",
            # Chinese
            "need more information",
            "Insufficient information",
            "unknown parameters",
            "Collect first",
            "Scout first",
            "Enumerate first",
            "Fingerprint first",
            "Collect again",
        ],
    }

    for category, patterns in category_patterns.items():
        if any(pattern in text for pattern in patterns):
            return category

    return FailureCategory.UNKNOWN
