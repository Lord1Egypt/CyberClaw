"""CyberClaw Knowledge Updater — update and seed the knowledge base."""

from __future__ import annotations

from cyberclaw.kb.store import KnowledgeStore


def seed_knowledge_base(store: KnowledgeStore) -> None:
    """Seed the knowledge base with initial data.

    This populates the KB with essential security knowledge for MVP.
    """
    # ── CVE Entries ──────────────────────────────────────────────

    cves = [
        {
            "id": "CVE-2026-21858",
            "title": "n8n Arbitrary File Read via Public Form",
            "description": "n8n versions >= 1.65.0 and < 1.121.0 allow unauthenticated "
            "arbitrary file read through public form submission endpoints when "
            "a workflow contains a Form Ending node returning a binary file.",
            "severity": "Critical",
            "affected": "n8n >= 1.65.0, < 1.121.0",
            "tags": ["n8n", "file-read", "rce", "critical"],
            "exploitation_steps": [
                "Identify a public form path on the n8n instance",
                "Send POST request with forged files object containing filepath",
                "Read server files including /etc/passwd, config, database",
                "Extract encryption key from config",
                "Use extracted credentials to login",
                "Create malicious workflow with expression injection for RCE",
            ],
            "remediation": "Upgrade to n8n >= 1.121.0",
        },
        {
            "id": "CVE-2025-68613",
            "title": "n8n Authenticated Expression Injection RCE",
            "description": "Authenticated expression injection in n8n allows RCE via "
            "malicious workflow expressions.",
            "severity": "Critical",
            "affected": "n8n >= 0.211.0, < 1.120.4",
            "tags": ["n8n", "rce", "expression-injection", "critical"],
            "exploitation_steps": [
                "Login with valid credentials",
                "Create a workflow with manualTrigger + set node",
                "Insert expression payload: ={{ (function(){...execSync(cmd)...})() }}",
                "Run the workflow",
                "Read execution result for command output",
            ],
            "remediation": "Upgrade to n8n >= 1.120.4 or 1.121.1",
        },
    ]

    for cve in cves:
        existing = store.get_entry("cve", cve["id"])
        if not existing:
            store.add_entry("cve", cve["id"], cve)

    # ── Technique Entries ────────────────────────────────────────

    techniques = [
        {
            "id": "sqli-bypass",
            "title": "SQL Injection Bypass Techniques",
            "description": "Methods for constructing SQL injection payloads to bypass WAFs",
            "tags": ["sqli", "waf-bypass", "web"],
            "bypass_methods": [
                "Mixed case: SeLeCt",
                "Inline comment: S/*!ELECT*/",
                "Dual encoding:%2565",
                "Equivalent function: Use GROUP_CONCAT instead of concat_ws.",
            ],
        },
        {
            "id": "sqli-one-pass-playbook",
            "title": "A Practical Quick-Reference Guide to Passing SQL Injection Challenges in One Attempt",
            "description": "A process for manual SQL injection verification, SQLMap acceleration, tampering/WAF bypass, and evidence recording, based on a secondary compilation of publicly available articles by fushuling.",
            "source": {
                "title": "Master SQL injection in one go!",
                "url": "https://fushuling.com/index.php/2023/04/07/sql%E6%B3%A8%E5%85%A5%E4%B8%80%E5%91%BD%E9%80%9A%E5%85%B3/",
                "published": "2023-04-07",
            },
            "tags": [
                "sqli",
                "sqlmap",
                "tamper",
                "waf-bypass",
                "ctf-web",
                "evidence",
            ],
            "workflow": [
                "First, identify the actual input source: HTML forms, GET/POST parameters, XHR/API calls, cookies, or HTTP headers.",
                "Establish a baseline, then use true/false responses, error messages, delays, or union-based echo responses to verify whether the query has entered the SQL semantic layer.",
                "The joint query operates based on the number of columns, echo flag, database name, table name, column name, and data advancement; when no echo is present, it switches between Boolean and time-based blind SQL injection modes.",
                "When filtering is clearly evident, select the smallest bypass option based on the intercepted token: blank, comment, encoding, comparison operator, keyword form, or custom tampering.",
                "After manually verifying the parameter and response differences, use sqlmap to accelerate enumeration or data extraction.",
            ],
            "tool_guidance": [
                "Use `fetch` for a single request.",
                "Use `http_probe_batch` for batch payload comparisons.",
                "Use `python_execute` for blind injection loops, complex encoding, or response parsing.",
                "When a clear form or an ID parameter is identified, prioritize testing that entry point; do not begin with meaningless directory scanning first.",
            ],
            "evidence_required": [
                "URL, HTTP method, parameter name, and baseline response summary.",
                "True/false, error/time, or union echo differences.",
                "Status code, length, hash, key body fragment, or response time.",
                "Ultimately, the flag/sensitive data must be extracted verbatim from the tool's output.",
            ],
            "reference_file": "cyberclaw/skills/specialized/secknowledge-skill/references/web-sqli-fushuling-one-pass.md",
        },
        {
            "id": "rce-bypass-php",
            "title": "Techniques for Bypassing PHP Command Execution",
            "description": "Constructing a command execution payload to bypass the PHP WAF",
            "tags": ["rce", "waf-bypass", "php", "web"],
            "bypass_methods": [
                "Base64-encoded function name: $f=base64_decode('c3lzdGVt');$f('id');",
                "String concatenation: $f='sys'.'tem';$f('id');",
                "Split path: '/va'. 'r/ww'. 'w/ht'. 'ml'",
                "Reverse the string: $f=strrev('metsys');$f('id');",
            ],
        },
        {
            "id": "xss-bypass",
            "title": "XSS Bypass Techniques",
            "description": "Payload construction to bypass WAF/XSS filters",
            "tags": ["xss", "waf-bypass", "web"],
            "bypass_methods": [
                "Event handler: <img src=x onerror=alert(1)>",
                "SVG tag: `<svg onload=alert(1)>`",
                "HTML entity encoding",
                "Unicode encoding",
            ],
        },
        {
            "id": "cmd-injection-bypass",
            "title": "Command Injection Bypass Techniques",
            "description": "Methods for bypassing command-injection filters",
            "tags": ["command-injection", "waf-bypass", "web"],
            "bypass_methods": [
                "Line break character: id\\\\nwhoami",
                "Pipeline symbol: id|whoami",
                "Variable concatenation: a=i; b=d; ab",
                "Wildcard patterns: /bin/ca? /etc/pas?d",
            ],
        },
    ]

    for tech in techniques:
        existing = store.get_entry("techniques", tech["id"])
        if not existing:
            store.add_entry("techniques", tech["id"], tech)

    # ── Tool Guides ──────────────────────────────────────────────

    tools = [
        {
            "id": "nmap",
            "title": "Quick Reference Guide for Nmap Port Scanning",
            "description": "Common Nmap scanning commands and parameters",
            "tags": ["nmap", "recon", "scanning"],
            "commands": [
                "`nmap-sV-sC-p-TARGET` # Full-port scan + version detection",
                "nmap-sS-TOP_PORTS 1000 TARGET # SYN scan of the top 1,000 ports",
                "nmap--script vuln TARGET # vulnerability scanning script",
                "nmap-sU-TOP_PORTS 100 TARGET # UDP scan",
            ],
        },
        {
            "id": "burp",
            "title": "Burp Suite Workflow",
            "description": "Burp Suite Penetration Testing Workflow",
            "tags": ["burp", "proxy", "web"],
            "workflow": [
                "Configure browser proxy → Burp",
                "Browse the target site and collect requests.",
                "Analyze the parameters and endpoints in the request.",
                "Perform fuzz testing using Intruder",
                "Manually exploit the vulnerability using a Repeater.",
            ],
        },
    ]

    for tool in tools:
        existing = store.get_entry("tools", tool["id"])
        if not existing:
            store.add_entry("tools", tool["id"], tool)
