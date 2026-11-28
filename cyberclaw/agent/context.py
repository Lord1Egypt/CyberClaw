"""CyberClaw session context management — track pentest state across turns."""

from __future__ import annotations

import copy
import hashlib
import json
import logging
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Optional

from pydantic import AliasChoices, BaseModel, Field, PrivateAttr

from cyberclaw.agent.agent_state import AgentState
from cyberclaw.agent.reasoning_state import ReasoningState

# ──────────────────────────────────────────────────────────────
# Leaf types have been extracted to config/domain_models.py and re-exported here to maintain compatibility.
# Reason for change: Eliminate V2/V3/V4 violations - the infrastructure layer should not be backward dependent on the domain layer.
# ──────────────────────────────────────────────────────────────
from cyberclaw.config.domain_models import (  # noqa: F401 — re-export
    PHASE_TO_ACTION,
    ConstraintViolationEvent,
    EvidenceKind,
    EvidenceRef,
    PentestPhase,
    StepRecord,
    StepStatus,
    TaskConstraints,
    VulnerabilityFinding,
    normalize_action_name,
    phase_canonical_id,
    phase_display_name,
    phase_from_canonical_id,
    validate_action_constraints,
)
from cyberclaw.i18n import _

logger = logging.getLogger(__name__)

# ==============================================================================
# [P17 Refactoring] Substate class definition
# Split into 6 sub-state classes, each class is responsible for a clear domain of responsibility
# Auxiliary notes: These substate classes are held by SessionState through composition mode,
# External code accesses through @property proxy, maintaining backward compatibility
# ==============================================================================

class SessionConfig(BaseModel):
    """Session basic configuration—Manage session lifecycle and goal information.

    Areas of Responsibility:
    - Session target (target)
    - current phase (phase)
    - timestamp (started_at)
    - Resume information (resume_summary, resume_meta)
    - task constraints (task_constraints)
    """

    target: Optional[str] = None
    phase: PentestPhase = PentestPhase.IDLE
    started_at: str = Field(default_factory=lambda: datetime.now().isoformat())
    resume_summary: str = Field(default="", description="Summary of historical results injected on restore")
    resume_meta: dict[str, Any] = Field(default_factory=dict, description="Restore meta information")
    task_constraints: TaskConstraints = Field(default_factory=TaskConstraints)


class VulnerabilityStore(BaseModel):
    """Vulnerability Query View — Filter findings by validation/lifecycle status.

    Areas of Responsibility:
    - Vulnerability list (findings): written and synchronized by SessionState
    - ID cache for precise deduplication (_finding_ids_cache)

    illustrate:
    The only implementation of addition and deduplication is located in ``SessionState.add_finding``. This class only provides read-only
    Classification query (get_verified/pending/...), called by the ``SessionState`` delegate.
    """

    target: Optional[str] = None
    findings: list[VulnerabilityFinding] = Field(default_factory=list)
    semantic_dedup_threshold: float = Field(
        default=0.75, description="Similarity threshold for semantic deduplication (0-1)"
    )
    # PrivateAttr is not restricted by Pydantic field naming and is used for internal deduplication tracking.
    _finding_ids_cache: set[str] = PrivateAttr(default_factory=set)

    def get_verified_findings(self) -> list[VulnerabilityFinding]:
        """Get a list of verified vulnerabilities."""
        return [f for f in self.findings if f.verified]

    def get_rejected_findings(self) -> list[VulnerabilityFinding]:
        """Get a list of rejected vulnerabilities (false positives)."""
        return [f for f in self.findings if f.verification_status == "rejected"]

    def get_pending_findings(self) -> list[VulnerabilityFinding]:
        """Get a list of vulnerabilities to be verified."""
        return [f for f in self.findings if f.verification_status == "pending"]

    def get_candidate_findings(self) -> list[VulnerabilityFinding]:
        """Obtain low-confidence candidate vulnerabilities."""
        return [f for f in self.findings if f.lifecycle_status == "candidate"]

    def get_pending_verification_findings(self) -> list[VulnerabilityFinding]:
        """Obtain vulnerabilities that require verification evidence."""
        return [f for f in self.findings if f.lifecycle_status == "pending_verification"]

    def get_manual_review_findings(self) -> list[VulnerabilityFinding]:
        """Get vulnerabilities that require manual review."""
        return [
            f
            for f in self.findings
            if (
                f.lifecycle_status == "needs_manual_review"
                or (
                    not f.verified
                    and f.verification_status != "rejected"
                    and f.severity in {"Critical", "High"}
                    and f.lifecycle_status in {"candidate", "pending_verification"}
                )
            )
        ]


class ReconState(BaseModel):
    """Reconnaissance Status Management—Track information collection progress.

    Areas of Responsibility:
    - Recon data (recon_data)
    - 4D model completion (recon_dimensions_completed)
    - Dimension 4 activation status (recon_dimension4_active)

    4D model:
    - Dimension 1: Server information (port/real IP/OS/middleware/database)
    - Dimension 2: Website information (architecture/fingerprint/WAF/sensitive directory/source code leakage/side site/C segment)
    - Dimension 3: Domain name information (WHOIS/ICP registration/subdomain name/DNS/certificate transparency)
    - Dimension 4: Personnel information (conditional trigger - only activated when social work needs are clear)
    """

    recon_data: dict[str, Any] = Field(default_factory=dict)
    recon_dimensions_completed: dict[str, bool] = Field(
        default_factory=lambda: {
            "server": False,
            "website": False,
            "domain": False,
            "personnel": False,
        },
        description="Information collection, four-dimensional model completion tracking",
    )
    recon_dimension4_active: bool = Field(
        default=False, description="Whether dimension four (personnel information) is activated"
    )

    def add_recon_subdomain(self, subdomain: str) -> None:
        """Record the discovered subdomains into recon_data['subdomains']."""
        if "subdomains" not in self.recon_data:
            self.recon_data["subdomains"] = []
        if subdomain and subdomain not in self.recon_data["subdomains"]:
            self.recon_data["subdomains"].append(subdomain)

    def mark_recon_dimension(self, dimension: str) -> None:
        """Mark the recon dimension as completed.

        Args:
            dimension: one of 'server', 'website', 'domain', 'personnel'
        """
        if dimension in self.recon_dimensions_completed:
            self.recon_dimensions_completed[dimension] = True

    def is_recon_complete(self) -> bool:
        """Checks that all active recon dimensions have been completed at least once.

        Dimension four (personnel information) is only checked when activated.
        """
        for dim, completed in self.recon_dimensions_completed.items():
            if dim == "personnel" and not self.recon_dimension4_active:
                continue
            if not completed:
                return False
        return True

    def get_recon_status_text(self) -> str:
        """Gets the human-readable completion status of the recon dimension."""

        parts = []
        for dim, completed in self.recon_dimensions_completed.items():
            if dim == "personnel" and not self.recon_dimension4_active:
                continue
            # Use i18n catalog for dimension names so they localize properly
            name = _(f"agent.recon.dimension.{dim}")
            parts.append(f"{'✅' if completed else '❌'} {name}")
        incomplete = [
            dim
            for dim, done in self.recon_dimensions_completed.items()
            if (dim != "personnel" or self.recon_dimension4_active) and not done
        ]
        status = " | ".join(parts)
        if incomplete:
            # Localize the incomplete status instruction
            status += "\n" + _("agent.recon.status_incomplete_instruction", count=len(incomplete))
        return status


class ReasoningSnapshot(BaseModel):
    """Inference state snapshot — stores the core data of the inference engine.

    Areas of Responsibility:
    - Reasoning state (reasoning)
    - research status (research)
    - reflection snapshot (reflexion_snapshot)
    - Confirmed facts (confirmed_facts)
    - unverified_assumptions
    """

    reasoning: ReasoningState = Field(default_factory=ReasoningState)
    agent_state: AgentState = Field(
        default_factory=AgentState,
        validation_alias=AliasChoices("agent_state", "research", "board"),
    )
    reflexion_snapshot: dict[str, Any] = Field(default_factory=dict)
    confirmed_facts: list[str] = Field(
        default_factory=list, description="Facts confirmed by tool verification"
    )
    unverified_assumptions: list[str] = Field(
        default_factory=list, description="Assumptions based on but not tested in reasoning"
    )

    def add_confirmed_fact(self, fact: str) -> None:
        """Add confirmed facts (validated via tool output)."""
        if fact and fact not in self.confirmed_facts:
            self.confirmed_facts.append(fact)
        if fact:
            self.reasoning.add_fact(
                key=self._fact_key_from_text(fact),
                value=fact,
                source="confirmed_fact",
                confidence=0.9,
            )

    def _fact_key_from_text(self, fact: str) -> str:
        """Infer fact type keys from fact text."""
        text = fact.lower()
        if "cve-" in text:
            return "cve"
        if "http://" in text or "https://" in text:
            return "url"
        if "port" in text or "port" in fact:
            return "port"
        if "server" in text or "x-powered-by" in text:
            return "service"
        if "waf" in text:
            return "waf"
        return "confirmed_fact"

    def add_assumption(self, assumption: str) -> None:
        """Add untested hypothesis."""
        if assumption and assumption not in self.unverified_assumptions:
            self.unverified_assumptions.append(assumption)

    @property
    def research(self) -> AgentState:
        """Backward-compatible alias for old serialized snapshot names."""

        return self.agent_state

    @research.setter
    def research(self, value: AgentState | dict[str, Any]) -> None:
        self.agent_state = value if isinstance(value, AgentState) else AgentState.model_validate(value)


class ConstraintManager(BaseModel):
    """Constraint Management — Track constraint violations.

    Areas of Responsibility:
    - Constraint violation message list (constraint_violations)
    - Structured constraint violation events (constraint_violation_events)
    """

    constraint_violations: list[str] = Field(default_factory=list)
    constraint_violation_events: list[ConstraintViolationEvent] = Field(
        default_factory=list
    )

    def add_constraint_violation(self, message: str) -> None:
        """Log constraint violation audit events."""
        if not message:
            return
        if message not in self.constraint_violations:
            self.constraint_violations.append(message)
        elif self.constraint_violations and self.constraint_violations[-1] != message:
            self.constraint_violations.append(message)
        # Keep the last 20 items
        self.constraint_violations = self.constraint_violations[-20:]

    def add_constraint_violation_event(
        self,
        *,
        source: str,
        action: str = "",
        tool_name: str = "",
        code: str = "",
        severity: str = "medium",
        summary: str,
        detail: str = "",
        phase: str = "",
    ) -> None:
        """Log structured constraint violation audit events."""
        event = ConstraintViolationEvent(
            source=source,
            action=action,
            tool_name=tool_name,
            code=code,
            severity=severity,
            phase=phase,
            summary=summary,
            detail=detail or summary,
        )
        self.constraint_violation_events.append(event)
        self.constraint_violation_events = self.constraint_violation_events[-20:]
        self.add_constraint_violation(summary)


class ExecutionHistory(BaseModel):
    """Execution History — Record the execution steps and notes of the penetration test.

    [P18 Refactoring] Use step_records as the main record format:
    - step_records: structured step records (primary data source)
    - executed_steps: @property compatibility layer, derived from step_records
    - notes: session notes
    """

    # [P18 Modification] Remove executed_steps field and change it to @property
    step_records: list[StepRecord] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)

    @property
    def executed_steps(self) -> list[str]:
        """[P18 Compatibility Layer] Generate raw string list from step_records.

        Backwards compatible with all consumers (prompt building, report generation, persistence, etc.).
        Dynamically generated during each access to ensure data consistency.
        """
        return [r.to_legacy_string() for r in self.step_records]

    def add_step(
        self,
        step: str,
        action: str = "",
        target: str = "",
        result: str = "",
        status: StepStatus = StepStatus.INFO,
        detail: str = "",
        phase: PentestPhase = PentestPhase.IDLE,
    ) -> None:
        """Record the execution steps.

        [P18 Modification] Only write step_records, no longer write executed_steps.
        executed_steps are dynamically generated from step_records via @property.

        Args:
            step: original step string (backwards compatible)
            action: short action description
            target: action target
            result: result summary
            status: execution status
            detail: detailed information
            phase: current phase
        """
        # Keep the original steps (backwards compatible) and continuously remove duplicates to avoid title swiping
        if not self.executed_steps or self.executed_steps[-1] != step:
            self.executed_steps.append(step)

        # Create structured records
        if action:
            record = StepRecord(
                phase=phase,
                round=len(self.executed_steps),
                action=action,
                target=target,
                result=result or step[:60],
                status=status,
                detail=detail,
            )
            self.step_records.append(record)
        self._notify_checkpoint("step_complete")

    def add_note(self, note: str) -> None:
        """Add session notes and filter out code/symbol noise."""
        # Reject notes that are primarily codes/symbols — these can contaminate evidence extraction
        chinese = re.findall(r"[\u4e00-\u9fff]", note)
        code_symbols = re.findall(
            r"[{}()=+*/<>\-\\[\\]|;|import |def |return |print\(|requests\.|socket\.|re\.|sys\.]",
            note,
        )
        if len(note) > 20 and len(code_symbols) > len(chinese) * 0.5:
            return
        # Reject very short notes
        if len(note) < 5 or note in ("---", "**", ">>>", "..."):
            return
        self.notes.append(note)

    def get_step_summary(self) -> dict[str, Any]:
        """Generate attack path summary.

        [P18 Modification] Remove the fallback logic and only use step_records.
        executed_steps is now a @property, derived from step_records.
        """
        if self.step_records:
            return self._build_step_summary_from_records()
        return {"total_steps": 0, "phases": {}, "key_findings": []}

    def _build_step_summary_from_records(self) -> dict[str, Any]:
        """Build summaries from structured step_records."""
        phases: dict[str, list[StepRecord]] = {}
        for record in self.step_records:
            phase_id = record.phase.value
            if phase_id not in phases:
                phases[phase_id] = []
            phases[phase_id].append(record)

        phase_summaries = {}
        for phase_id, records in phases.items():
            phase_summaries[phase_id] = {
                "display": phase_display_name(phase_id),
                "count": len(records),
                "actions": list(set(r.action for r in records)),
                "success_count": len([r for r in records if r.status == StepStatus.SUCCESS]),
                "failure_count": len([r for r in records if r.status == StepStatus.FAILURE]),
                "key_results": [r.to_brief() for r in records if r.status == StepStatus.SUCCESS][
                    :5
                ],
            }

        key_findings = [
            r.to_brief() for r in self.step_records if r.status == StepStatus.SUCCESS and r.result
        ][:10]

        return {
            "total_steps": len(self.step_records),
            "phases": phase_summaries,
            "key_findings": key_findings,
        }




# ==============================================================================
# [P17 Refactoring completed] Substate class definition
# ==============================================================================


# ==============================================================================
# [P17 Refactoring] SessionState is refactored using the combination mode
# Adopt the composition pattern and delegate responsibilities to 6 sub-state classes
# Auxiliary annotations: Maintain @property proxies for all original fields to ensure backward compatibility
# Substate instance as PrivateAttr, does not affect serialization
# save()/load() methods remain unchanged, JSON format compatible
# ==============================================================================

class SessionState(BaseModel):
    """Full session state for a pentest engagement.

    [P17 Refactoring] Adopt combination mode and use 6 sub-state classes internally:
    - SessionConfig: session configuration
    - VulnerabilityStore: vulnerability management
    - ReconState: Reconnaissance state
    - ReasoningSnapshot: reasoning state
    - ConstraintManager: Constraint management
    - ExecutionHistory: execution history

    All legacy fields remain backwards compatible via @property proxies.
    """

    # ★ Substate instance (PrivateAttr, does not affect serialization)
    _config: SessionConfig = PrivateAttr(default_factory=SessionConfig)
    _vulnerabilities: VulnerabilityStore = PrivateAttr(default_factory=VulnerabilityStore)
    _recon: ReconState = PrivateAttr(default_factory=ReconState)
    _reasoning_snapshot: ReasoningSnapshot = PrivateAttr(default_factory=ReasoningSnapshot)
    _constraints: ConstraintManager = PrivateAttr(default_factory=ConstraintManager)
    _history: ExecutionHistory = PrivateAttr(default_factory=ExecutionHistory)

    # ★ Original fields are retained for serialization compatibility, and actual values are stored in substates
    # Note: These fields will be serialized during model_dump(), but the actual reading and writing are through the @property proxy

    def model_post_init(self, __context: Any) -> None:
        """Synchronize field values to substate after initialization."""
        # Restoring substate from serialized data
        self._config = SessionConfig(
            target=self.target,
            phase=self.phase,
            started_at=self.started_at,
            resume_summary=self.resume_summary,
            resume_meta=self.resume_meta,
            task_constraints=self.task_constraints,
        )
        self._vulnerabilities = VulnerabilityStore(
            target=self.target,
            findings=self.findings,
            semantic_dedup_threshold=self.semantic_dedup_threshold,
        )
        self._recon = ReconState(
            recon_data=self.recon_data,
            recon_dimensions_completed=self.recon_dimensions_completed,
            recon_dimension4_active=self.recon_dimension4_active,
        )
        self._reasoning_snapshot = ReasoningSnapshot(
            reasoning=self.reasoning,
            agent_state=self.agent_state,
            reflexion_snapshot=self.reflexion_snapshot,
            confirmed_facts=self.confirmed_facts,
            unverified_assumptions=self.unverified_assumptions,
        )
        self._constraints = ConstraintManager(
            constraint_violations=self.constraint_violations,
            constraint_violation_events=self.constraint_violation_events,
        )
        self._history = ExecutionHistory(
            step_records=self.step_records,
            notes=self.notes,
        )

    # ==========================================================================
    # Field definitions (for serialization compatibility)
    # ==========================================================================

    target: Optional[str] = None
    phase: PentestPhase = PentestPhase.IDLE
    started_at: str = Field(default_factory=lambda: datetime.now().isoformat())
    resume_summary: str = Field(default="", description="Summary of historical results injected on restore")
    resume_meta: dict[str, Any] = Field(default_factory=dict, description="Restore meta information")
    task_constraints: TaskConstraints = Field(default_factory=TaskConstraints)
    constraint_violations: list[str] = Field(default_factory=list)
    constraint_violation_events: list[ConstraintViolationEvent] = Field(default_factory=list)
    reasoning: ReasoningState = Field(default_factory=ReasoningState)
    agent_state: AgentState = Field(
        default_factory=AgentState,
        validation_alias=AliasChoices("agent_state", "research", "board"),
    )
    reflexion_snapshot: dict[str, Any] = Field(default_factory=dict)
    findings: list[VulnerabilityFinding] = Field(default_factory=list)
    recon_data: dict[str, Any] = Field(default_factory=dict)
    # [P18 Modification] executed_steps changed to @property, derived from step_records
    # No longer defined as a field, but dynamically generated through @property
    step_records: list[StepRecord] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)
    confirmed_facts: list[str] = Field(default_factory=list, description="Facts confirmed by tool verification")
    unverified_assumptions: list[str] = Field(
        default_factory=list, description="Assumptions based on but not tested in reasoning"
    )
    recon_dimensions_completed: dict[str, bool] = Field(
        default_factory=lambda: {
            "server": False,
            "website": False,
            "domain": False,
            "personnel": False,
        },
        description="Information collection, four-dimensional model completion tracking",
    )
    recon_dimension4_active: bool = Field(default=False, description="Whether dimension four (personnel information) is activated")
    # ★ Active skill selection for this turn/child task — structured provenance
    # source. Stored as a plain dict to avoid importing the resolver here.
    active_skill_selection: Optional[dict[str, Any]] = Field(
        default=None, description="Active SkillSelection.to_provenance() for the current turn"
    )
    # ★ Run events emitted whenever the active skill selection changes.
    skill_selection_events: list[dict[str, Any]] = Field(
        default_factory=list, description="Audit log of skill-selection changes"
    )
    subagent_events: list[dict[str, Any]] = Field(
        default_factory=list,
        description="Bounded durable projection of sub-agent runtime events",
    )
    subagent_evidence_provenance: dict[str, dict[str, Any]] = Field(
        default_factory=dict,
        description="Parent evidence id to originating sub-agent task identity",
    )
    semantic_dedup_threshold: float = Field(
        default=0.75, description="Similarity threshold for semantic deduplication (0-1)"
    )
    session_kind: str = Field(
        default="parent", description="Session owner kind: parent, group_leader, or leaf"
    )
    run_id: str = Field(default="", description="Owning solve/runtime identifier")
    parent_session_id: str = Field(
        default="", description="Parent session identifier for sub-agent checkpoints"
    )
    task_id: str = Field(default="", description="Sub-agent task identifier")
    lifecycle_status: str = Field(
        default="", description="Last persisted sub-agent lifecycle status"
    )

    # ★ Vulnerability deduplication tracking (PrivateAttr)
    _finding_ids_cache: set[str] = PrivateAttr(default_factory=set)
    _content_hash: str = PrivateAttr(default="")
    _save_path: Optional[Path] = PrivateAttr(default=None)
    _checkpoint_transform: Callable[
        ["SessionState", dict[str, Any]], dict[str, Any]
    ] | None = PrivateAttr(default=None)
    _checkpoint_callback: Callable[["SessionState", str], None] | None = PrivateAttr(
        default=None
    )

    def set_checkpoint_callback(
        self, callback: Callable[["SessionState", str], None] | None
    ) -> None:
        """Install a persistence callback fired at durable state boundaries."""
        self._checkpoint_callback = callback

    def _notify_checkpoint(self, reason: str) -> None:
        if self._checkpoint_callback is None:
            return
        self._checkpoint_callback(self, reason)

    @property
    def research(self) -> AgentState:
        """Compatibility alias for pre-AgentState integrations."""

        return self.agent_state

    @research.setter
    def research(self, value: AgentState | dict[str, Any]) -> None:
        self.agent_state = value if isinstance(value, AgentState) else AgentState.model_validate(value)
        self._reasoning_snapshot.agent_state = self.agent_state

    # ==========================================================================
    # @property proxy (to maintain backward compatibility)
    # ==========================================================================

    @property
    def executed_steps(self) -> list[str]:
        """[P18 Compatibility Layer] Generate raw string list from step_records.

        Backwards compatible with all consumers (prompt building, report generation, persistence, etc.).
        Dynamically generated during each access to ensure data consistency.
        """
        return [r.to_legacy_string() for r in self.step_records]

    @executed_steps.setter
    def executed_steps(self, value: list[str]) -> None:
        """[P18 Compatibility Layer] Allow setting executed_steps (backward compatibility).

        Convert a list of old format strings to step_records.
        """
        self.step_records = [
            StepRecord.from_legacy_string(s, self.phase) for s in value
        ]
        # Sync to substate
        self._history.step_records = self.step_records

    # NOTE: Other fields are already directly accessible
    # The methods of the substate class will be called through the delegate method

    # ==========================================================================
    # Delegate methods (delegate to substate classes)
    # ==========================================================================

    def add_finding(self, finding: VulnerabilityFinding) -> bool:
        """Add vulnerability discovery and automatic deduplication (the only implementation of new/deduplication).

        Deduplication strategy:
        1. finding_id exact hash matching (fast)
        2. Semantic similarity matching (capturing different expressions of the same vulnerability), retaining the stronger evidence after the hit

        Write to self.findings / self._finding_ids_cache and synchronize the same reference to
        VulnerabilityStore (read-only query view). Checkpoint is triggered when new addition or replacement is successful.
        Make "discovery of vulnerabilities" a durable progress boundary.
        """
        # Generate finding_id if not already available
        if hasattr(finding, "_sync_status_fields"):
            finding._sync_status_fields()
        if not finding.finding_id:
            finding.finding_id = finding._generate_finding_id()

        # Tie the finding to the owning target when the caller didn't set one.
        if not finding.target and self.target:
            finding.target = self.target

        # The first layer: finding_id accurate deduplication
        if finding.finding_id in self._finding_ids_cache:
            logger.debug("Skip duplicate vulnerability: %s (ID: %s)", finding.title, finding.finding_id)
            return False

        # Second layer: Semantic similarity deduplication
        from cyberclaw.agent.finding_similarity import (
            _evidence_strength,
            finding_similarity,
        )

        for idx, existing in enumerate(self.findings):
            if finding_similarity(finding, existing) >= self.semantic_dedup_threshold:
                # Hit semantic duplication: retain the one with stronger evidence
                if _evidence_strength(finding) > _evidence_strength(existing):
                    logger.debug(
                        "Semantic duplication, replaced with stronger evidence of vulnerability: %s replaces %s",
                        finding.title,
                        existing.title,
                    )
                    self._finding_ids_cache.discard(existing.finding_id)
                    self._finding_ids_cache.add(finding.finding_id)
                    self.findings[idx] = finding
                    self._notify_checkpoint("finding_updated")
                else:
                    logger.debug("Skip semantic duplication vulnerability: %s", finding.title)
                return False

        # Additional skill tracebacks (if not explicitly provided and there is currently an active selection). Deep copy to avoid the
        # The references_loaded list is shared with active_skill_selection - otherwise after
        # record_loaded_reference() will retroactively modify the traceback of recorded vulnerabilities.
        if finding.skill_provenance is None and self.active_skill_selection is not None:
            finding.skill_provenance = copy.deepcopy(self.active_skill_selection)

        # Add to tracking collections and lists
        self._finding_ids_cache.add(finding.finding_id)
        self.findings.append(finding)

        # Sync to substate
        self._vulnerabilities.findings = self.findings
        self._vulnerabilities._finding_ids_cache = self._finding_ids_cache

        self._notify_checkpoint("finding_added")
        return True

    def get_verified_findings(self) -> list[VulnerabilityFinding]:
        """Get a list of verified vulnerabilities, delegated to VulnerabilityStore."""
        return self._vulnerabilities.get_verified_findings()

    def get_rejected_findings(self) -> list[VulnerabilityFinding]:
        """Get a list of rejected vulnerabilities, delegated to VulnerabilityStore."""
        return self._vulnerabilities.get_rejected_findings()

    def get_pending_findings(self) -> list[VulnerabilityFinding]:
        """Get the list of vulnerabilities to be verified and delegate it to VulnerabilityStore."""
        return self._vulnerabilities.get_pending_findings()

    def get_candidate_findings(self) -> list[VulnerabilityFinding]:
        """Get candidate vulnerabilities and delegate to VulnerabilityStore."""
        return self._vulnerabilities.get_candidate_findings()

    def get_pending_verification_findings(self) -> list[VulnerabilityFinding]:
        """Get the vulnerability to be verified and delegate it to VulnerabilityStore."""
        return self._vulnerabilities.get_pending_verification_findings()

    def get_manual_review_findings(self) -> list[VulnerabilityFinding]:
        """Obtain vulnerabilities that require manual review and entrust them to VulnerabilityStore."""
        return self._vulnerabilities.get_manual_review_findings()

    def add_recon_subdomain(self, subdomain: str) -> None:
        """Records discovered subdomains.

        [P17 Refactor] Also update self.recon_data to maintain backward compatibility.
        """
        if "subdomains" not in self.recon_data:
            self.recon_data["subdomains"] = []
        if subdomain and subdomain not in self.recon_data["subdomains"]:
            self.recon_data["subdomains"].append(subdomain)
        # Sync to substate
        self._recon.recon_data = self.recon_data

    def mark_recon_dimension(self, dimension: str) -> None:
        """Mark the recon dimension as completed.

        [P17 Refactor] Also update self.recon_dimensions_completed to maintain backward compatibility.
        """
        if dimension in self.recon_dimensions_completed:
            self.recon_dimensions_completed[dimension] = True
            # Sync to substate
            self._recon.recon_dimensions_completed = self.recon_dimensions_completed

    def is_recon_complete(self) -> bool:
        """Check if recon is complete, delegate to ReconState."""
        return self._recon.is_recon_complete()

    def get_recon_status_text(self) -> str:
        """Get reconnaissance state text, delegate to ReconState."""
        return self._recon.get_recon_status_text()

    def add_constraint_violation(self, message: str) -> None:
        """Log constraint violations.

        [P17 Refactor] Also update self.constraint_violations to maintain backward compatibility.
        """
        if not message:
            return
        if message not in self.constraint_violations:
            self.constraint_violations.append(message)
        elif self.constraint_violations and self.constraint_violations[-1] != message:
            self.constraint_violations.append(message)
        # Keep the last 20 items
        self.constraint_violations = self.constraint_violations[-20:]
        # Sync to substate
        self._constraints.constraint_violations = self.constraint_violations

    def add_constraint_violation_event(
        self,
        *,
        source: str,
        action: str = "",
        tool_name: str = "",
        code: str = "",
        severity: str = "medium",
        summary: str,
        detail: str = "",
    ) -> None:
        """Log structured constraint violations.

        [P17 Refactor] Also update self.constraint_violation_events to maintain backward compatibility.
        """
        phase_str = self.phase.value if hasattr(self.phase, "value") else str(self.phase)
        event = ConstraintViolationEvent(
            source=source,
            action=action,
            tool_name=tool_name,
            code=code,
            severity=severity,
            phase=phase_str,
            summary=summary,
            detail=detail or summary,
        )
        self.constraint_violation_events.append(event)
        self.constraint_violation_events = self.constraint_violation_events[-20:]
        self.add_constraint_violation(summary)
        # Sync to substate
        self._constraints.constraint_violation_events = self.constraint_violation_events

    def add_step(
        self,
        step: str,
        action: str = "",
        target: str = "",
        result: str = "",
        status: StepStatus = StepStatus.INFO,
        detail: str = "",
    ) -> None:
        """Record the execution steps.

        [P18 Modification] Only write step_records, no longer write executed_steps.
        executed_steps is now a @property, dynamically generated from step_records.
        """
        # [P18 Modification] Always create structured records, use step as the default value of action
        record = StepRecord(
            phase=self.phase,
            round=len(self.step_records) + 1,
            action=action or step[:60],
            target=target,
            result=result or step[:60],
            status=status,
            detail=detail,
        )
        self.step_records.append(record)
        # Sync to substate
        self._history.step_records = self.step_records

    def get_step_summary(self) -> dict[str, Any]:
        """Generate attack path summary, delegated to ExecutionHistory."""
        return self._history.get_step_summary()

    def add_note(self, note: str) -> None:
        """Add session notes.

        [P17 Refactor] Also update self.notes to maintain backward compatibility.
        """
        # Reject notes that are primarily code/symbols
        chinese = re.findall(r"[\u4e00-\u9fff]", note)
        code_symbols = re.findall(
            r"[{}()=+*/<>\-\\[\\]|;|import |def |return |print\(|requests\.|socket\.|re\.|sys\.]",
            note,
        )
        if len(note) > 20 and len(code_symbols) > len(chinese) * 0.5:
            return
        # Reject very short notes
        if len(note) < 5 or note in ("---", "**", ">>>", "..."):
            return
        self.notes.append(note)
        # Sync to substate
        self._history.notes = self.notes

    def set_active_skill_selection(self, provenance: Optional[dict[str, Any]]) -> bool:
        """Record the active skill selection; emit a run event when it changes.

        Args:
            provenance: A ``SkillSelection.to_provenance()`` dict (or None).

        Returns:
            True if the selection changed from the previous turn.
        """
        prev = self.active_skill_selection
        changed = (prev or {}).get("primary") != (provenance or {}).get("primary") or (
            (prev or {}).get("supporting") != (provenance or {}).get("supporting")
        )
        # Same bundle as last turn: carry over references already loaded under it
        # so provenance keeps a complete record across turns.
        if not changed and prev is not None and provenance is not None:
            loaded = prev.get("references_loaded")
            if loaded and not provenance.get("references_loaded"):
                provenance = {**provenance, "references_loaded": list(loaded)}
        self.active_skill_selection = provenance
        if changed:
            event = {
                "kind": "skill_selection_changed" if provenance is not None else "skill_selection_cleared",
                "timestamp": datetime.now().isoformat(),
                "primary": (provenance or {}).get("primary"),
                "supporting": (provenance or {}).get("supporting", []),
                "reason": (provenance or {}).get("reason", ""),
                "confidence": (provenance or {}).get("confidence", 0.0),
            }
            self.skill_selection_events.append(event)
            self.skill_selection_events = self.skill_selection_events[-50:]
        self._notify_checkpoint("skill_selection_changed")
        return changed

    def record_loaded_reference(self, skill_name: str, ref_name: str) -> None:
        """Track a reference loaded under the current skill selection."""
        if self.active_skill_selection is None:
            return
        entry = f"{skill_name}/{ref_name}" if skill_name else ref_name
        loaded = self.active_skill_selection.setdefault("references_loaded", [])
        if entry and entry not in loaded:
            loaded.append(entry)

    def add_confirmed_fact(self, fact: str) -> None:
        """Add confirmed facts.

        [P17 Refactoring] Update self.confirmed_facts and self.reasoning at the same time,
        Maintain backward compatibility.
        """
        if fact and fact not in self.confirmed_facts:
            self.confirmed_facts.append(fact)
        if fact:
            self.reasoning.add_fact(
                key=self._fact_key_from_text(fact),
                value=fact,
                source="confirmed_fact",
                confidence=0.9,
            )
        # Sync to substate
        self._reasoning_snapshot.confirmed_facts = self.confirmed_facts
        self._reasoning_snapshot.reasoning = self.reasoning

    def _fact_key_from_text(self, fact: str) -> str:
        """Infer fact type keys from fact text."""
        text = fact.lower()
        if "cve-" in text:
            return "cve"
        if "http://" in text or "https://" in text:
            return "url"
        if "port" in text or "port" in fact:
            return "port"
        if "server" in text or "x-powered-by" in text:
            return "service"
        if "waf" in text:
            return "waf"
        return "confirmed_fact"

    def add_assumption(self, assumption: str) -> None:
        """Add untested hypothesis."""
        if assumption and assumption not in self.unverified_assumptions:
            self.unverified_assumptions.append(assumption)
        # Sync to substate
        self._reasoning_snapshot.unverified_assumptions = self.unverified_assumptions

    def get_constraints_prompt_block(self) -> str:
        """Get the constraint hint block and delegate to TaskConstraints."""
        return self.task_constraints.to_prompt_block()

    def advance_phase(self, phase: PentestPhase) -> None:
        """Switch to a new stage."""

        old_phase = self.phase
        self.phase = phase
        old_display = phase_display_name(old_phase)
        new_display = phase_display_name(phase)
        # Recording phase switching
        self.add_step(
            step=_("step.phase_transition", phase=new_display),
            action=_("step.phase_transition.action"),
            target=f"{old_display} → {new_display}",
            result=_("step.phase_transition.result", phase=new_display),
            status=StepStatus.INFO,
        )
        self._notify_checkpoint("phase_transition")

    def save(self, path: Optional[Path] = None) -> Path:
        """Save session state to JSON file.

        [P18 Modification] Ensure executed_steps is serialized into JSON,
        Maintain backward compatibility.
        [Perf] Compare MD5 content hashes, skip unchanged writes.
        """
        if path is None and self._save_path is not None:
            path = self._save_path
        if path is None:
            from cyberclaw.config.settings import SESSIONS_DIR

            safe_target = (self.target or "unknown").replace("/", "_").replace(":", "_")
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = SESSIONS_DIR / f"{timestamp}_{safe_target}.json"
        else:
            path = Path(path)
        self._save_path = path

        path.parent.mkdir(parents=True, exist_ok=True)
        # [P18 Compatible] Get serialized data and add executed_steps
        data = self.model_dump(mode="json")
        if self._checkpoint_transform is not None:
            data = self._checkpoint_transform(self, data)
        data["executed_steps"] = self.executed_steps
        content = json.dumps(data, ensure_ascii=False, indent=2)

        content_hash = hashlib.md5(content.encode("utf-8")).hexdigest()
        if content_hash == self._content_hash:
            return path
        self._content_hash = content_hash

        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return path

    def set_save_path(self, path: Path) -> None:
        """Pin future no-argument saves to one collision-free checkpoint."""

        self._save_path = Path(path)

    @classmethod
    def load(cls, path: Path) -> "SessionState":
        """Load session state from a JSON file.

        [P18 Modification] Process old format JSON (including executed_steps field),
        Convert it to step_records format.
        """
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        # [P18 compatible] If there is only executed_steps, convert to step_records
        if "executed_steps" in data and "step_records" not in data:
            data["step_records"] = [
                StepRecord.from_legacy_string(s) for s in data["executed_steps"]
            ]

        # [P18 Compatible] Remove executed_steps field to avoid Pydantic validation errors
        data.pop("executed_steps", None)

        state = cls(**data)
        state.set_save_path(path)
        return state

# ==============================================================================
# [P17 Reconstruction ends] SessionState combination mode reconstruction
# ==============================================================================


class ContextManager:
    """Manages conversation context and session state."""

    def __init__(
        self,
        max_history: int = 200,
        memory_store: Any = None,
        *,
        max_tokens: int = 32000,
        search_max_chars: int = 6000,
    ) -> None:
        self.max_history = max(1, int(max_history))
        self.max_tokens = max(256, int(max_tokens))
        self.search_max_chars = max(256, int(search_max_chars))
        self.messages: list[dict[str, Any]] = []
        self.state = SessionState()
        self.memory_store = memory_store
        # Context Vault: selective, model-driven archiving layered on top of the
        # deterministic compactor.  Initialized lazily so tool dispatch and the
        # budget pipeline can attach it without import cycles.
        self.vault: Any = None
        self.vault_output_dir: Path | None = None

    def ensure_vault(self) -> Any:
        """Lazily create the vault manager for this session."""
        if self.vault is None:
            from cyberclaw.agent.context_vault import VaultConfig, VaultManager

            self.vault = VaultManager(
                output_dir=self.vault_output_dir,
                config=VaultConfig(),
            )
        return self.vault

    def attach_vault(self, vault: Any, output_dir: Path | None = None) -> None:
        """Attach an externally-created vault (used by tests and CLI wiring)."""
        self.vault = vault
        if output_dir is not None:
            self.vault_output_dir = output_dir
            setter = getattr(vault, "set_output_dir", None)
            if callable(setter):
                setter(output_dir)

    def add_user_message(self, content: str) -> None:
        """Add a user message to context."""
        self.messages.append({"role": "user", "content": content})
        self._trim()

    def add_assistant_message(self, content: str) -> None:
        """Add an assistant message to context."""
        self.messages.append({"role": "assistant", "content": content})
        self._trim()

    def add_message(self, message: dict[str, Any]) -> None:
        """Add a raw chat message to context.

        Tool-call transcripts need fields such as ``tool_calls`` and
        ``tool_call_id``.  Keeping the original Chat Completions message shape
        lets later model turns see the same cause/effect structure that produced
        the evidence, instead of only a lossy text summary.
        """
        if not isinstance(message, dict):
            return
        role = str(message.get("role", "") or "").strip()
        if not role:
            return
        stored_message = copy.deepcopy(message)
        if role == "tool":
            stored_message = self._offload_large_tool_message(stored_message)
        self.messages.append(stored_message)
        self._trim()

    def add_system_message(self, content: str) -> None:
        """Add a system message (inserted at beginning)."""
        # System messages are handled separately in the API call
        pass

    def get_messages(self) -> list[dict[str, Any]]:
        """Get conversation messages for API call."""
        return copy.deepcopy(self.messages)

    def reset(self) -> None:
        """Reset context and session state."""
        self.messages = []
        self.state = SessionState()
        if self.memory_store is not None:
            new_scope = getattr(self.memory_store, "new_scope", None)
            if callable(new_scope):
                new_scope()

    def _memory_scope(self) -> str:
        return str(getattr(self.memory_store, "session_id", "") or "")

    def _archive_messages(self, messages: list[dict[str, Any]], *, kind: str) -> str:
        if not messages or self.memory_store is None:
            return ""
        try:
            return str(
                self.memory_store.archive_messages(
                    copy.deepcopy(messages),
                    scope=self._memory_scope(),
                    target=str(self.state.target or ""),
                    kind=kind,
                )
                or ""
            )
        except (OSError, ValueError, TypeError) as exc:
            logger.warning("Cold-memory archive failed; retaining hot history: %s", exc)
            return ""

    def _offload_large_tool_message(self, message: dict[str, Any]) -> dict[str, Any]:
        from cyberclaw.agent.token_counter import estimate_message_tokens

        if self.memory_store is None or estimate_message_tokens(message) <= self.max_tokens // 2:
            return message
        record_id = self._archive_messages([message], kind="large_tool_result")
        if not record_id:
            return message
        content = str(message.get("content", "") or "")
        preview = content[:2000]
        if len(content) > len(preview):
            preview += "..."
        message["content"] = (
            f"[cold-memory:{record_id}] Large tool result archived. "
            f"Use memory_search with query '{record_id}' for a bounded excerpt.\n{preview}"
        )
        return message

    def _over_hot_limit(self, messages: list[dict[str, Any]]) -> bool:
        from cyberclaw.agent.token_counter import estimate_tokens

        return len(messages) > self.max_history or estimate_tokens(messages) > self.max_tokens

    def _trim(self) -> None:
        """Spill old messages to cold memory at the hot-history cap.

        Normal request-time compaction is driven by the token budget manager.
        This remains a safety net for callers that keep adding messages without
        issuing an LLM request.
        """
        if not self._over_hot_limit(self.messages):
            return

        from cyberclaw.agent.token_counter import group_conversation_turns, group_tool_exchanges

        candidate = list(self.messages)
        turns = group_conversation_turns(candidate)
        archived_messages: list[dict[str, Any]] = []
        while self._over_hot_limit(candidate) and len(turns) > 1:
            archived = turns.pop(0)
            archived_messages.extend(archived)
            candidate = candidate[len(archived) :]

        # A single automated subtask can itself contain hundreds of tool
        # exchanges. Keep its user instruction as a hot anchor, then spill the
        # oldest complete exchanges until the window is bounded.
        exchanges = group_tool_exchanges(candidate)
        while self._over_hot_limit(candidate) and len(exchanges) > 2:
            remove_at = 1 if exchanges[0][0].get("role") == "user" else 0
            archived = exchanges.pop(remove_at)
            archived_messages.extend(archived)
            candidate = [message for exchange in exchanges for message in exchange]

        if not archived_messages:
            return
        if self.memory_store is not None and not self._archive_messages(
            archived_messages, kind="history"
        ):
            return
        self.messages = candidate

    def search_cold_memory(self, query: str, *, limit: int = 5) -> list[dict[str, Any]]:
        """Retrieve relevant archived turns only when explicitly requested."""
        if self.memory_store is None:
            return []
        return self.memory_store.search_messages(
            query,
            limit=limit,
            max_chars=self.search_max_chars,
            scope=self._memory_scope(),
            target=str(self.state.target or ""),
        )

    @staticmethod
    def _is_context_digest_message(message: dict[str, Any]) -> bool:
        content = str(message.get("content", "") or "")
        return message.get("role") == "system" and content.startswith("[context digest")

    def replace_history_with_digest(
        self,
        digest_message: dict[str, Any],
        recent_messages: list[dict[str, Any]],
    ) -> None:
        """Atomically replace older history with a prompt-safe context digest."""
        cleaned_recent = [
            copy.deepcopy(message)
            for message in recent_messages
            if isinstance(message, dict) and not self._is_context_digest_message(message)
        ]
        self.messages = [copy.deepcopy(digest_message), *cleaned_recent]

    def compact_messages(self, *, max_recent: int = 24, note: str = "") -> str:
        """Compact older conversation message groups for `/compact` or safety fallback."""
        from cyberclaw.agent.token_counter import group_messages

        groups = group_messages(self.messages)
        if len(groups) <= max_recent:
            return "No compaction needed."

        recent_groups: list[list[dict[str, Any]]] = []
        recent_count = 0
        while groups and recent_count < max_recent:
            group = groups.pop()
            recent_groups.insert(0, group)
            recent_count += len(group)
        recent = [message for group in recent_groups for message in group]
        old = [message for group in groups for message in group]
        summary = self._compress_messages(old) or "(older conversation omitted)"
        if note:
            summary = f"{note}\n{summary}"
        digest = {"role": "system", "content": f"[context digest v1]\n{summary}"}
        self.replace_history_with_digest(digest, recent)
        agent_state = getattr(self.state, "agent_state", None)
        if agent_state is not None:
            evidence_ids = [item.id for item in getattr(agent_state, "evidence", [])[-12:]]
            if hasattr(agent_state, "update_context_digest"):
                agent_state.update_context_digest(summary, evidence_ids)
            else:
                agent_state.compact_summary = summary
        return summary

    @staticmethod
    def _compress_messages(messages: list[dict[str, Any]]) -> str:
        """Compress a list of messages into a concise summary.

        Extracts key findings, tool results, and discoveries from the
        conversation history so the LLM doesn't completely lose context.
        """
        key_parts = []

        for msg in messages:
            content = msg.get("content", "")
            # Extract tool call/result information — these contain actual findings
            if "Call tool:" in content or "Tool results:" in content:
                key_parts.append(content[:300])

            # Extract lines that look like findings/discoveries
            for line in content.split("\n"):
                stripped = line.strip()
                if any(
                    marker in stripped
                    for marker in [
                        "[+]",
                        "[!]",
                        "[-]",
                        "Discover",
                        "loopholes",
                        "flag",
                        "CVE",
                        "port",
                        "open",
                        "Serve",
                        "path",
                        "Give way",
                        "injection",
                        "Status:",
                        "Headers:",
                        "Body",
                        # ★ Negative/failure markers — critical for CTF to avoid repeating
                        "fail",
                        "invalid",
                        "No",
                        "returns the same",
                        "intercepted",
                        "Unsuccessful",
                        "does not exist",
                        "mistake",
                        "404",
                        "timeout",
                        # ★ Confirmed fact markers — verified by actual tool output
                        "Confirmed",
                        "confirm",
                        "Verification successful",
                        "verified",
                        "confirmed",
                        # ★ Assumption markers — things the LLM assumed but didn't verify
                        "hypothesis",
                        "should",
                        "possible",
                        "Speculate",
                        "guess",
                        "estimate",
                    ]
                ):
                    key_parts.append(stripped[:200])

        if not key_parts:
            return ""

        # Limit total summary size to avoid context bloat
        summary = "\n".join(key_parts)
        if len(summary) > 3000:
            summary = summary[:3000] + "\\n...(More historical records have been omitted)"

        return summary

    def trim_messages(self, max_messages: int = 20) -> None:
        """Forcefully trim conversation history to a specific size.

        Used when context overflow causes repeated LLM errors.
        """
        original_limit = self.max_history
        try:
            self.max_history = max(1, max_messages)
            self._trim()
        finally:
            self.max_history = original_limit
