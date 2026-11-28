"""CyberClaw MCP Router — route natural language requests to MCP tool calls."""

from __future__ import annotations

import re
from typing import Any, Optional

from cyberclaw.i18n import _

# ── Request → Tool mapping ──────────────────────────────────────────

INTENT_TOOL_MAP: dict[str, list[dict[str, Any]]] = {
    # Browser automation
    "open web page|visit url|visit page|navigate|open url|open page|browse|web page|open the page": [
        {"tool": "new_page", "server": "chrome-devtools"},
        {"tool": "navigate", "server": "chrome-devtools"},
    ],
    "screenshot|take a screenshot|capture screen": [
        {"tool": "screenshot", "server": "chrome-devtools"},
    ],
    "execute js|eval js|run javascript": [
        {"tool": "evaluate_js", "server": "chrome-devtools"},
    ],
    # HTTP requests
    "send request|send a request|http request|fetch|access interface|access this interface|call api|make request|request to access": [
        {"tool": "fetch", "server": "fetch"},
        {"tool": "send_http1_request", "server": "burp"},
    ],
    # Burp Suite
    "packet capture|capture this request|capture the request|view request|intercept request|proxy|intercept requests": [
        {"tool": "get_proxy_http_history", "server": "burp"},
    ],
    "modify data packet|replay|tamper": [
        {"tool": "send_http1_request", "server": "burp"},
    ],
    # Memory
    "remember|record|save memory": [
        {"tool": "save", "server": "memory"},
    ],
    "Memories|Query records|retrieve memory": [
        {"tool": "retrieve", "server": "memory"},
    ],
}


class MCPRouter:
    """Routes natural language requests to MCP tool calls."""

    def route(self, user_input: str) -> list[dict[str, Any]]:
        """Analyze user input and return suggested tool calls.

        Returns a list of dicts with keys: tool, server, confidence.
        """
        input_lower = user_input.lower()
        results = []

        for pattern, tools in INTENT_TOOL_MAP.items():
            keywords = [kw.strip().lower() for kw in pattern.split("|")]
            if any(kw and kw in input_lower for kw in keywords):
                for tool_entry in tools:
                    results.append(
                        {
                            "tool": tool_entry["tool"],
                            "server": tool_entry["server"],
                            "confidence": 0.8,
                        }
                    )

        return results

    def extract_url(self, text: str) -> Optional[str]:
        """Extract URL from text."""
        url_match = re.search(r"(https?://\S+)", text)
        return url_match.group(1) if url_match else None

    def extract_ip(self, text: str) -> Optional[str]:
        """Extract IP address from text."""
        ip_match = re.search(r"(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})", text)
        return ip_match.group(1) if ip_match else None

    def suggest_tools_for_phase(self, phase: str) -> list[dict[str, Any]]:
        """Suggest tools based on pentest phase."""
        # NOTE: the outer dict keys ("information collection" / "vulnerability discovery" / "vulnerability exploitation") are
        # matching identifiers passed in by callers (see PHASE_TOOLS callers /
        # tests) and must stay in Chinese. Only the "reason" values are
        # display text, so those go through i18n.
        phase_tools = {
            "Information collection": [
                {"tool": "fetch", "server": "fetch", "reason": _("mcp.router.reason.http_probe_target")},
                {"tool": "new_page", "server": "chrome-devtools", "reason": _("mcp.router.reason.browser_visit_target")},
                {"tool": "screenshot", "server": "chrome-devtools", "reason": _("mcp.router.reason.screenshot_target")},
            ],
            "Vulnerability discovery": [
                {"tool": "fetch", "server": "fetch", "reason": _("mcp.router.reason.send_vuln_probe")},
                {"tool": "send_http1_request", "server": "burp", "reason": _("mcp.router.reason.proxy_detect_request")},
            ],
            "exploit": [
                {"tool": "send_http1_request", "server": "burp", "reason": _("mcp.router.reason.build_exploit_request")},
                {"tool": "fetch", "server": "fetch", "reason": _("mcp.router.reason.send_exploit_payload")},
                {"tool": "evaluate_js", "server": "chrome-devtools", "reason": _("mcp.router.reason.browser_exploit")},
            ],
        }

        return phase_tools.get(phase) or phase_tools.get(_normalize_phase_key(phase), [])


_PHASE_ALIASES = {
    "information gathering": "Information collection",
    "information collection": "Information collection",
    "recon": "Information collection",
    "reconnaissance": "Information collection",
    "vulnerability discovery": "Vulnerability discovery",
    "vuln_discovery": "Vulnerability discovery",
    "exploit": "exploit",
    "exploitation": "exploit",
    "vulnerability exploitation": "exploit",
}


def _normalize_phase_key(phase: Any) -> str:
    key = str(phase or "").strip().lower()
    return _PHASE_ALIASES.get(key, phase)
