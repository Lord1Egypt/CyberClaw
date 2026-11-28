"""Constraint policy helpers for task, phase, and tool enforcement."""

from __future__ import annotations

# Here, the shared policy function is imported from `config` and then re-exported.
from cyberclaw.config.domain_models import (
    PHASE_TO_ACTION,
    PentestPhase,
    TaskConstraints,
    normalize_action_name,
    phase_display_name,
    validate_action_constraints,
)

# Re-export for backward compatibility
__all__ = [
    "PHASE_TO_ACTION",
    "PentestPhase",
    "TaskConstraints",
    "normalize_action_name",
    "validate_action_constraints",
    "validate_phase_transition",
    "validate_tool_action",
    "infer_tool_action",
]


def validate_phase_transition(
    next_phase: PentestPhase,
    constraints: TaskConstraints,
) -> str | None:
    """Return a constraint violation message when a phase transition is out of scope."""
    action = PHASE_TO_ACTION.get(next_phase)
    if action is None:
        return None
    violation = validate_action_constraints(action, constraints)
    if violation is None:
        return None
    return f"{violation} (phase transition to {phase_display_name(next_phase)})"


# Purely local/knowledge-based tools: do not interact with the target and are not subject to the "action scope" constraint.
LOCAL_META_TOOLS = {
    "evidence_list",
    "evidence_search",
    "evidence_view",
    "load_skill_reference",
    "crypto_decode",
    "source_extract",
    "runtime_diff_probe",
    "agent_run",
    "agent_job",
}

# The actual attack payload characteristics that represent the intent of "exploitation" —independent of the transmission method (HTTP method/network library).
EXPLOIT_PAYLOAD_MARKERS = [
    "union select",
    " or 1=1",
    "'or'",
    "../",
    "..\\",
    "<script",
    "cmd=",
    "php://",
    "data://",
    "extractvalue(",
    "updatexml(",
    "load_file(",
    "into outfile",
    "{{",  # SSTI
    "${",  # SSTI/EL
    "%00",
    "/etc/passwd",
    "/bin/sh",
    "bash -i",
    "nc -e",
    "powershell -e",
]

# The feature in `python_execute` that represents the execution of local commands or the establishment of a reverse shell.
PYTHON_EXPLOIT_MARKERS = [
    "os.system",
    "subprocess",
    "pty.spawn",
    "/bin/sh",
    "bash -i",
    "nc -e",
    "reverse_shell",
]


def infer_tool_action(tool_name: str, args: dict[str, object]) -> str:
    """Infer the effective action class of a tool invocation.

    Key principle: Only the "actual attack payload" is inferred as an exploit; HTTP methods and whether requests/urllib are used are not considered in this determination.
    Such transmission details do not constitute an intent to exploit (during the reconnaissance/scanning phase, POST or OPTIONS requests are already necessary; the use of requests to probe is part of this process).
    """
    normalized_tool = (tool_name or "").strip().lower()

    if normalized_tool in LOCAL_META_TOOLS:
        return "recon"  # Local operations only, in conjunction with the validate_tool_action exemption.

    # Intel tools: read-only lookups (no target egress) and active recon
    # (low-impact target/3rd-party contact) both classify as passive "recon".
    from cyberclaw.intel.tools import READ_ONLY_INTEL_TOOLS, RECON_INTEL_TOOLS

    if normalized_tool in READ_ONLY_INTEL_TOOLS or normalized_tool in RECON_INTEL_TOOLS:
        return "recon"

    if normalized_tool == "nmap_scan":
        return "recon"

    if normalized_tool == "fetch":
        url = str(args.get("url", "") or "").lower()
        method = str(args.get("method", "GET") or "GET").upper()
        payload_surface = " ".join(
            str(args.get(key, "") or "").lower()
            for key in ("body", "data", "form", "json", "params", "headers")
        )
        if any(marker in url or marker in payload_surface for marker in EXPLOIT_PAYLOAD_MARKERS):
            return "exploit"
        # The methods themselves do not imply exploitation: GET/HEAD/OPTIONS are reconnaissance methods; the others (such as POST for form testing, etc.) are scanning methods.
        if method in ("GET", "HEAD", "OPTIONS"):
            return "recon"
        return "scan"

    if normalized_tool == "http_probe_batch":
        requests = args.get("requests", [])
        if not isinstance(requests, list):
            requests = []
        joined_parts: list[str] = []
        methods: list[str] = []
        for item in requests:
            if not isinstance(item, dict):
                continue
            methods.append(str(item.get("method", "GET") or "GET").upper())
            for key in ("url", "raw_url", "params", "data", "body", "json"):
                joined_parts.append(str(item.get(key, "") or "").lower())
        joined = " ".join(joined_parts)
        if any(marker in joined for marker in EXPLOIT_PAYLOAD_MARKERS):
            return "exploit"
        if all(method in ("GET", "HEAD", "OPTIONS") for method in methods or ["GET"]):
            return "recon"
        return "scan"

    if normalized_tool == "python_execute":
        code = str(args.get("code", "") or "").lower()
        if any(marker in code for marker in EXPLOIT_PAYLOAD_MARKERS + PYTHON_EXPLOIT_MARKERS):
            return "exploit"
        # Using `requests`, `httpx`, `urllib`, or `socket` to perform HTTP probing constitutes scanning rather than exploitation.
        if any(m in code for m in ("requests.", "httpx.", "urllib", "http.client", "socket")):
            return "scan"
        return "recon"

    if normalized_tool == "shell_command":
        command = str(args.get("command", "") or args.get("cmd", "") or "").lower()
        if any(marker in command for marker in EXPLOIT_PAYLOAD_MARKERS + PYTHON_EXPLOIT_MARKERS):
            return "exploit"
        if any(
            marker in command
            for marker in (
                "curl ",
                "wget ",
                "invoke-webrequest",
                "invoke-restmethod",
                "iwr ",
                "irm ",
                "http://",
                "https://",
            )
        ):
            return "scan"
        return "recon"

    if normalized_tool == "brute_force_login":
        return "scan"

    return "scan"


def validate_tool_action(
    tool_name: str, args: dict[str, object], constraints: TaskConstraints
) -> str | None:
    """Return a constraint violation when a tool invocation implies a blocked action."""
    # Purely local/knowledge-based tools are not subject to action-range constraints (loading documents or encoding/decoding operations do not interfere with the target).
    if (tool_name or "").strip().lower() in LOCAL_META_TOOLS:
        return None
    inferred = infer_tool_action(tool_name, args)
    violation = validate_action_constraints(inferred, constraints)
    if violation is None:
        return None
    return f"{violation} (tool '{tool_name}' inferred action '{inferred}')"
