"""Input analysis helpers for AgentCore."""

from __future__ import annotations

import re
from typing import Optional

from cyberclaw.agent.context import PentestPhase, TaskConstraints
from cyberclaw.i18n import _

# A ``/skill`` launch is dispatched as the prompt ``Use CyberClaw skill <name>. …``
# (see ``dispatch_skill_slash_command``). Captured so we can tell a self-discovering
# skill launch apart from an ordinary target-first task.
_SKILL_LAUNCH_RE = re.compile(r"^\s*Use CyberClaw skill\s+([A-Za-z0-9_-]+)\.", re.IGNORECASE)


def _is_self_discovering_skill_launch(text: str) -> bool:
    """Return True when ``text`` launches a ``requires_target: false`` skill.

    Such a skill (e.g. ``hackerone``) receives a *discovery seed* — a scope link —
    rather than a scan target. Deriving ``allowed_hosts`` from that seed would lock
    the run to the seed's host (e.g. ``hackerone.com``) and block the in-scope assets
    the skill later discovers, so the implicit host constraint is skipped for these
    launches. The skill's own scope-guard, plus ``BLOCKED_PATTERNS`` /
    ``RESERVED_IP_RANGES`` / target validation, remain in force. Explicit constraint
    language in the prompt is unaffected.
    """
    match = _SKILL_LAUNCH_RE.match(text or "")
    if not match:
        return False
    try:
        from cyberclaw.skills.loader import load_skill_by_name

        skill = load_skill_by_name(match.group(1))
    except Exception:
        return False
    return bool(skill) and skill.get("requires_target", True) is False


def _keyword_hit(keyword: str, text: str) -> bool:
    """Whole-word keyword match so 'port' does not fire inside 'report'."""
    return re.search(rf"(?<![a-z0-9]){re.escape(keyword)}(?![a-z0-9])", text) is not None


def detect_phase(user_input: str) -> Optional[PentestPhase]:
    """Detect pentest phase from user input using keyword matching."""
    input_lower = user_input.lower()
    phase_keywords = {
        PentestPhase.RECON: [
            "information gathering",
            "information collection",
            "gather information",
            "collect information",
            "reconnaissance",
            "recon",
            "port scan",
            "subdomain",
            "fingerprint",
            "directory scan",
            "port scanning",
            "directory scanning",
            "nmap",
            "collect information",
            "osint",
            "enumerate",
            "host discovery",
            "attack surface",
        ],
        PentestPhase.VULN_DISCOVERY: [
            "vulnerability discovery",
            "vulnerability scan",
            "what vulnerabilities are there",
            "what loopholes are there",
            "cve",
            "security testing",
            "vulnerability",
            "vulnerabilities",
            "loopholes",
            "injection",
            "xss",
            "sqli",
            "find vulnerabilities",
            "security audit",
            "weakness",
        ],
        PentestPhase.EXPLOITATION: [
            "exploit",
            "exploitation",
            "exploiting",
            "poc",
            "authentication vulnerability",
            "execute command",
            "rce",
            "getshell",
            "get permission",
            "utilize",
            "attempt",
            "try",
            "get a shell",
            "get shell",
            "command execution",
            "execute commands",
            "pwn",
            "verify the vulnerability",
            "verify",
        ],
        PentestPhase.POST_EXPLOITATION: [
            "post penetration",
            "post-permeation",
            "post-exploitation",
            "intranet",
            "lateral",
            "horizontal",
            "elevate privileges",
            "privilege escalation",
            "privesc",
            "maintain",
            "persistence",
            "pivot",
            "tunnel",
            "proxy",
            "lateral movement",
        ],
        PentestPhase.REPORTING: [
            "report",
            "summarize",
            "summary",
            "tidy",
            "generate report",
            "write-up",
            "writeup",
            "documentation",
            "final report",
        ],
    }
    for phase, keywords in phase_keywords.items():
        if any(_keyword_hit(keyword, input_lower) for keyword in keywords):
            return phase
    for pattern in (r"\d{1,3}(?:\.\d{1,3}){3}", r"https?://\S+"):
        if re.search(pattern, user_input):
            return PentestPhase.RECON
    return None


def detect_target(user_input: str) -> Optional[str]:
    """Extract target from user input."""
    for pattern in (
        r"(https?://[a-zA-Z0-9][-a-zA-Z0-9.:]*)",
        r"(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})",
        r"([a-zA-Z0-9][-a-zA-Z0-9]*(?:\.[a-zA-Z0-9][-a-zA-Z0-9]*)+)",
    ):
        match = re.search(pattern, user_input)
        if match:
            return match.group(1).rstrip("/.") if match.groups() else match.group(0)
    return None


def extract_task_constraints(user_input: str) -> TaskConstraints:
    """Extract structured hard constraints from natural-language user input."""
    text = user_input or ""
    lowered = text.lower()
    constraints = TaskConstraints()
    detected_target = detect_target(text)

    allowed_port_patterns = [
        r"(?:test|scan)\s+only\s+(?:port\s+)?(\d{1,5})",
        r"only\s+(?:test|scan)\s+(?:port\s+)?(\d{1,5})",
        r"(?:only|just)\s+(?:test|scan)\s+(?:port\s+)?(\d{1,5})",
        r"port\s+(\d{1,5})\s+only",
    ]
    for pattern in allowed_port_patterns:
        for match in re.findall(pattern, text, flags=re.IGNORECASE):
            port = int(match)
            if 0 < port <= 65535 and port not in constraints.allowed_ports:
                constraints.allowed_ports.append(port)

    blocked_group_patterns = [
        r"(?:do not touch|do not test|disable testing|disable scanning|do not scan)\s*([0-9,\s]+)(?:\s*port)?",
    ]
    for pattern in blocked_group_patterns:
        for group in re.findall(pattern, text, flags=re.IGNORECASE):
            for match in re.findall(r"\d{1,5}", group):
                port = int(match)
                if 0 < port <= 65535 and port not in constraints.blocked_ports:
                    constraints.blocked_ports.append(port)

    if any(
        token in lowered for token in ["recon only", "only recon", "only information collection", "only information gathering"]
    ):
        constraints.allowed_actions = ["recon"]
    if any(token in lowered for token in ["do not exploit", "no exploit", "don't exploit", "do not attack"]):
        constraints.blocked_actions.append("exploit")

    allow_match = re.search(r"only allowed actions:\s*([a-z_,\s-]+)", lowered)
    if allow_match:
        constraints.allowed_actions = [
            item.strip() for item in allow_match.group(1).split(",") if item.strip()
        ]

    block_match = re.search(r"blocked actions:\s*([a-z_,\s-]+)", lowered)
    if block_match:
        constraints.blocked_actions.extend(
            [
                item.strip()
                for item in block_match.group(1).split(",")
                if item.strip() and item.strip() not in constraints.blocked_actions
            ]
        )

    if any(
        token in lowered
        for token in ["only test this path", "test only the path", "only this path", "path only"]
    ):
        path_match = re.search(r"https?://[^\s]+(/[^\s?#]*)", text)
        if not path_match:
            path_match = re.search(r"(/[A-Za-z0-9._/\-]+)", text)
        if path_match:
            path = path_match.group(1).rstrip(".,;:\u3002").rstrip("/")
            if path and path not in constraints.allowed_paths:
                constraints.allowed_paths.append(path)

    blocked_host_match = re.search(r"blocked host\s+([a-z0-9.-]+)", lowered)
    if blocked_host_match:
        host = blocked_host_match.group(1).strip().rstrip(".")
        if host and host not in constraints.blocked_hosts:
            constraints.blocked_hosts.append(host)

    allowed_host_match = re.search(
        r"(?:only test host|allowed host)\s+([a-z0-9.-]+)", lowered
    )
    if allowed_host_match:
        host = allowed_host_match.group(1).strip().rstrip(".")
        if host and host not in constraints.allowed_hosts:
            constraints.allowed_hosts.append(host)

    allowed_path_match = re.search(r"(?:only test path|allowed path)\s+(/[^\s]+)", lowered)
    if allowed_path_match:
        path = allowed_path_match.group(1).rstrip(".,;\u3002").rstrip("/") or "/"
        if path not in constraints.allowed_paths:
            constraints.allowed_paths.append(path)

    blocked_path_match = re.search(r"blocked path\s+(/[^\s]+)", lowered)
    if blocked_path_match:
        path = blocked_path_match.group(1).rstrip(".,;\u3002").rstrip("/")
        if path and path not in constraints.blocked_paths:
            constraints.blocked_paths.append(path)

    if detected_target and not _is_self_discovering_skill_launch(text):
        target_lower = detected_target.lower()
        if target_lower.startswith("http://") or target_lower.startswith("https://"):
            host_match = re.search(r"^https?://([^/:?#]+)", target_lower)
            if host_match:
                host = host_match.group(1)
                if host and host not in constraints.allowed_hosts:
                    constraints.allowed_hosts.append(host)
        elif "." in target_lower:
            if target_lower not in constraints.allowed_hosts:
                constraints.allowed_hosts.append(target_lower)

    if (
        constraints.allowed_ports
        or constraints.blocked_ports
        or constraints.allowed_hosts
        or constraints.blocked_hosts
        or constraints.allowed_paths
        or constraints.blocked_paths
        or constraints.allowed_actions
        or constraints.blocked_actions
    ):
        constraints.strict_mode = True

    return constraints


def extract_user_vuln_hint(user_input: str) -> str:
    """Extract explicit vulnerability hints from user input."""
    vuln_keywords = [
        "SQL injection",
        "SQLi",
        "XSS",
        "RCE",
        "command injection",
        "File contains",
        "path traversal",
        "LFI",
        "RFI",
        "SSRF",
        "CSRF",
        "weak password",
        "Brute force cracking",
        "Authentication bypass",
        "Unauthorized",
        "information leakage",
        "Sensitive information leaked",
    ]
    user_lower = user_input.lower()
    found_vulns = [v for v in vuln_keywords if v.lower() in user_lower]
    if not found_vulns:
        return ""
    url_match = re.search(r"https?://\S+", user_input)
    path_match = re.search(r"/[\w\-./?=&%#]+", user_input)
    target = url_match.group(0) if url_match else (path_match.group(0) if path_match else "")
    vuln_str = "/".join(found_vulns[:3])
    if target:
        return (
            f"{_('input_analysis.hint_header_round1')}\n"
            f"{_('input_analysis.hint_target_vuln', target=target, vuln_str=vuln_str)}\n"
            f"\n"
            f"{_('input_analysis.hint_directive_1')}\n"
            f"{_('input_analysis.hint_directive_2')}\n"
            f"{_('input_analysis.hint_directive_3')}\n"
            f"\n"
            f"{get_payload_examples(found_vulns, target)}"
        )
    return (
        f"{_('input_analysis.hint_header_plain')}\n"
        f"{_('input_analysis.hint_vuln_only', vuln_str=vuln_str)}\n"
        f"{_('input_analysis.hint_directive_no_target')}"
    )


def get_payload_examples(found_vulns: list[str], target: str) -> str:
    """Return concrete PoC payload examples for the given vulnerability types."""
    lines = [_("input_analysis.payload_examples_header")]
    for vuln in found_vulns[:2]:
        if "SQL" in vuln:
            lines += [
                _("input_analysis.payload_sql_boolean_header"),
                _("input_analysis.payload_sql_boolean_1", target=target),
                _("input_analysis.payload_sql_boolean_2", target=target),
                _("input_analysis.payload_sql_error_header"),
                _("input_analysis.payload_sql_error_1", target=target),
            ]
        elif "XSS" in vuln:
            lines += [
                _("input_analysis.payload_xss_header"),
                _("input_analysis.payload_xss_1", target=target),
                _("input_analysis.payload_xss_2", target=target),
            ]
        elif "RCE" in vuln or "command injection" in vuln:
            lines += [
                _("input_analysis.payload_rce_header"),
                _("input_analysis.payload_rce_1", target=target),
                _("input_analysis.payload_rce_2", target=target),
            ]
        elif "File contains" in vuln or "path traversal" in vuln:
            lines += [
                _("input_analysis.payload_lfi_header"),
                _("input_analysis.payload_lfi_1", target=target),
                _("input_analysis.payload_lfi_2", target=target),
            ]
        elif "SSRF" in vuln:
            lines += [
                _("input_analysis.payload_ssrf_header"),
                _("input_analysis.payload_ssrf_1", target=target),
                _("input_analysis.payload_ssrf_2", target=target),
            ]
    return "\n".join(lines[:12])


def build_user_vuln_directive(user_input: str) -> str:
    """Backward-compatible alias for explicit vulnerability hint extraction."""
    return extract_user_vuln_hint(user_input)
