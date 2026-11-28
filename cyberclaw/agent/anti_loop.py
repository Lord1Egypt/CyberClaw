"""Anti-loop and phase-detection helpers for AgentCore."""

from __future__ import annotations

import re
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from cyberclaw.agent.agent_context import AgentContext


from cyberclaw.agent.context import PentestPhase

FAILED_ACCESS_PATTERNS = [
    "SSLError",
    "ReadTimeout",
    "Connection timeout",
    "connection timed out",
    "timed out",
    "connection fail",
    "502 Bad Gateway",
    "502",
    "503",
    "Unable to access",
    "Access failed",
    "Connection refused",
    "ConnectionError",
    "TimeoutError",
    "Name or service not known",
    "No route to host",
    "SSL: CERTIFICATE_VERIFY_FAILED",
    "overtime",
    "connection timed out",
    "connection failed",
    "cannot access",
    "access failed",
    "unreachable",
    "connection reset",
    "timed out",
]


def detect_phase_from_output(output: str) -> Optional[PentestPhase]:
    """Detect phase transition signals from LLM output."""
    output_lower = output.lower()
    transitions = [
        (
            PentestPhase.VULN_DISCOVERY,
            ["Proceed to vulnerability discovery", "Start vulnerability scanning", "Vulnerability detection", "Switch to Vulnerability Discovery", "phase: vuln_discovery", "vulnerability discovery", "start vulnerability scan", "scanning for vulnerabilities", "vuln scan", "vulnerability scanning"],
        ),
        (
            PentestPhase.EXPLOITATION,
            ["Entering the exploit phase", "Begin utilizing", "Begin exploiting", "Attempt to utilize", "Switch to exploit mode.", "phase: exploitation", "starting exploitation", "begin exploitation", "attempting exploit", "try to exploit", "exploitation phase", "exploiting the vulnerability"],
        ),
        (
            PentestPhase.POST_EXPLOITATION,
            ["Enter the post-penetration phase", "Intranet penetration testing", "lateral movement", "Switch to post-permeation mode.", "phase: post_exploitation", "post-exploitation", "pivot", "privilege escalation"],
        ),
        (
            PentestPhase.REPORTING,
            ["Generate report", "Organized results", "The penetration test has been completed.", "Switch to the report", "phase: reporting", "generate report", "write report", "compile results", "pentest complete", "reporting phase"],
        ),
    ]

    for phase, signals in transitions:
        if any(signal in output_lower for signal in signals):
            return phase
    return None


def is_completion_signal(output: str) -> bool:
    """Check if the LLM output signals task completion."""
    completion_signals = [
        "[DONE]",
        "[COMPLETE]",
        "The penetration testing has been completed.",
        "EOT",
        "completion of task",
        "pentest completed",
        "testing complete",
        "task completed",
        "all tasks completed",
    ]
    return any(signal in output for signal in completion_signals)


def track_failed_target(agent: AgentContext, response_text: str) -> Optional[str]:
    """Track target-level failures and detect repeatedly failed targets."""
    hostname = None
    url_match = re.search(r'https?://([^\s/<>"\')\]]+)', response_text)
    if url_match:
        hostname = url_match.group(1)

    if not hostname:
        return None

    lowered = response_text.lower()
    is_failed_access = any(pattern.lower() in lowered for pattern in FAILED_ACCESS_PATTERNS)

    if is_failed_access:
        agent.runtime.failed_targets[hostname] = agent.runtime.failed_targets.get(hostname, 0) + 1
        if agent.runtime.failed_targets[hostname] >= 3:
            agent.runtime.blocked_targets.add(hostname)
            return hostname
    else:
        if hostname in agent.runtime.failed_targets and agent.runtime.failed_targets[hostname] > 0:
            agent.runtime.failed_targets[hostname] -= 1

    return None


def is_meaningful_step(step: str) -> bool:
    """Check if a step represents meaningful progress (not just a failed retry)."""
    failure_only_keywords = [
        "SSLError",
        "ReadTimeout",
        "Connection timeout",
        "connection fail",
        "502 Bad Gateway",
        "Unable to access",
        "Access failed",
        "Connection refused",
        "ConnectionError",
        "TimeoutError",
        "The request failed.",
    ]
    progress_keywords = [
        "find",
        "affirm",
        "leak",
        "port",
        "way",
        "flag",
        "success",
        "CVE",
        "let out",
        "bypass",
        "Verification successful",
        "Confirmed",
    ]

    if any(keyword in step for keyword in progress_keywords):
        return True
    if any(keyword in step for keyword in failure_only_keywords):
        return False
    return True


def detect_attack_path(output: str) -> Optional[str]:
    """Detect the current attack path/technique from LLM output."""
    output_lower = output.lower()
    path_patterns = [
        (
            "regex_bypass",
            ["preg_replace", "preg_match", "Regular expression bypass", "Ignore case sensitivity", "Array bypassing", "Double-writing bypass"],
        ),
        (
            "file_inclusion",
            ["php://filter", "The file contains:", "include", "require", "Pseudo-protocol", "php://input", "data://"],
        ),
        ("rce", ["eval(", "system(", "exec(", "passthru(", "shell_exec(", "Command execution", "rce"]),
        ("sqli", ["sql injection", "union select", "information_schema", "sqli", "sqlmap"]),
        ("ssti", ["ssti", "template", "jinja2", "twig", "{{", "Template injection"]),
        ("deserialization", ["Deserialization", "unserialize", "serialize", "popchain", "wakeup"]),
        ("file_upload", ["File Upload", "upload", "webshell", "A one-line Trojan horse"]),
        ("ssrf", ["ssrf", "gopher://", "dict://", "Intranet access"]),
        ("xxe", ["xxe", "XML external entity", "entity"]),
        ("info_leak", ["Source code leak", ".git", ".svn", "back-up file", "Directory traversal", "robots.txt"]),
        ("brute_force", ["blow up", "Weak passwords", "dictionary", "brute"]),
    ]

    for path_name, keywords in path_patterns:
        if any(keyword in output_lower for keyword in keywords):
            return path_name
    return None
