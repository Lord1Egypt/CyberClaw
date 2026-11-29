"""CyberClaw Finding Parser - three-layer vulnerability detection from LLM responses."""

from __future__ import annotations

import re

from cyberclaw.agent.context import ContextManager, VulnerabilityFinding
from cyberclaw.agent.runtime_state import RuntimeState
from cyberclaw.agent.think_filter import strip_think_tags
from cyberclaw.i18n import _

PROOF_PATTERNS: list[str] = [
    r"Difference[\uff1a: ]*\d+",
    r"\d+\s*bytes|\d+\s*bytes",
    r"(?:Status code|Response code)?[\uff1a: ]*5\d{2}",
    r"SQL.*error|mysql.*error|sql.*error",
    r"SLEEP\(|BENCHMARK\(|EXTRACTVALUE\(|UPDATEXML\(",
    r"Command execution successful |whoami|id\s+",
    r"root[:\s]|administrator",
    r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}",
    r"CVE-\d{4}-\d{4,}",
    r"successfully extracted|successfully obtained|retrieved|successfully extracted|successfully obtained|retrieved",
]

NATURAL_LANG_PATTERNS: list[tuple[str, str, str]] = [
    (r"SQL injection|SQLi|injection vulnerability|sql injection|injection vulnerability", "High", "SQL injection"),
    (r"RCE|Remote code execution|Command injection|Command execution|remote code execution|command injection|command execution|arbitrary code execution", "Critical", "remote code execution"),
    (r"Unauthorized|Unauthenticated|No authentication required|Authentication bypass|Authentication.*Bypass|unauthorized|unauthenticated|authentication bypass|auth bypass|no authentication required", "High", "Authentication bypass"),
    (r"SSRF|server-side request forgery|server-side request forgery", "High", "SSRF"),
    (r"XSS|cross-site scripting|stored XSS|reflected XSS|cross-site scripting|xss attack", "Medium", "XSS cross-site scripting"),
    (r"CSRF|cross-site request forgery|cross-site request forgery", "Medium", "CSRF"),
    (r"file inclusion|path traversal|LFI|RFI|file inclusion|path traversal|directory traversal|local file inclusion|remote file inclusion", "Medium", "File inclusion/traversal"),
    (r"Weak password|default password|default password|brute force|blasting|weak password|default password|default credentials|brute force|bruteforce", "Medium", "Weak password/brute force cracking"),
    (r"Configuration error|Configuration flaw|Leakage.*Configuration|misconfiguration|misconfigured|configuration flaw", "Medium", "Configuration error"),
    (r"sensitive directory|sensitive file.*find|directory.*find|sensitive directory|sensitive file|directory listing", "Info", "Sensitive directory/file discovery"),
    (r"version.*outdated|middleware version|fingerprint.*identification|outdated version|old version|middleware version|version disclosure|fingerprint", "Info", "Version information"),
    (r"CVE-\d{4}-\d{4,}", "High", "Known CVE vulnerabilities"),
]

ELEVATION_KEYWORDS: list[tuple[str, str, str]] = [
    (r"leak|sensitive information|data leakage|personal information|\d+ pieces of data|leak|leaked|sensitive information|data breach|personal data|records exposed", "High", "data breach"),
    (r"Unauthorized|Unauthenticated|Authentication bypass|No authentication required|unauthorized|unauthenticated|auth bypass|authentication bypass|no auth", "High", "Unauthorized access"),
    (r"RCE|Command execution|Remote code|remote code|arbitrary code|code execution", "Critical", "remote code execution"),
    (r"SQL injection|SQLi|injection|sql injection|injection", "High", "injection vulnerability"),
    (r"CVE-\d{4}-\d{4,}", "High", "Known CVE vulnerabilities"),
    (r"weak password|default password|brute force|weak password|default credentials|brute", "High", "Weak password/brute force cracking"),
    (r"XSS|cross-site scripting|cross-site scripting", "Medium", "XSS"),
    (r"file inclusion|path traversal|file inclusion|path traversal", "High", "File inclusion/traversal"),
    (r"Return 200.* does not exist | 200. * empty content | empty response. * bit | 200. * not found | empty response", "Medium", "Potential authorization bypass"),
    (r"403.*Interface|Interface exists.*403|403.*endpoint|endpoint.*403", "Medium", "403 authentication interception"),
]

VULN_TYPE_DISPLAY_KEYS: dict[str, str] = {
    "SQL injection": "agent.finding.type.sql_injection",
    "remote code execution": "agent.finding.type.remote_code_execution",
    "Authentication bypass": "agent.finding.type.authentication_bypass",
    "SSRF": "agent.finding.type.ssrf",
    "XSS cross-site scripting": "agent.finding.type.xss",
    "XSS": "agent.finding.type.xss",
    "CSRF": "agent.finding.type.csrf",
    "File inclusion/traversal": "agent.finding.type.file_inclusion_traversal",
    "Weak password/brute force cracking": "agent.finding.type.weak_credentials",
    "Configuration error": "agent.finding.type.misconfiguration",
    "Sensitive directory/file discovery": "agent.finding.type.sensitive_path_disclosure",
    "Version information": "agent.finding.type.version_disclosure",
    "Known CVE vulnerabilities": "agent.finding.type.known_cve",
    "data breach": "agent.finding.type.data_exposure",
    "Unauthorized access": "agent.finding.type.unauthorized_access",
    "injection vulnerability": "agent.finding.type.injection",
    "Potential authorization bypass": "agent.finding.type.potential_authorization_bypass",
    "403 authentication interception": "agent.finding.type.authentication_block",
}

URL_PATTERN = re.compile(r'https?://[^\s<>"\')\]]+')
PATH_PATTERN = re.compile(r"(?:/[\w%&=?\-]+)+")


def _display_vuln_type(vuln_type: str) -> str:
    key = VULN_TYPE_DISPLAY_KEYS.get(vuln_type)
    return _(key) if key else vuln_type


def _collect_location_summary(text: str, max_items: int = 4) -> str:
    seen: set[str] = set()
    items: list[str] = []

    for value in re.findall(URL_PATTERN, text):
        if value not in seen:
            seen.add(value)
            items.append(value)
        if len(items) >= max_items:
            return " | ".join(items)

    for value in re.findall(PATH_PATTERN, text):
        if value not in seen:
            seen.add(value)
            items.append(value)
        if len(items) >= max_items:
            break

    return " | ".join(items)


class FindingParser:
    """Parses LLM responses to extract vulnerability findings and discoveries."""

    def __init__(self, context: ContextManager, runtime: RuntimeState) -> None:
        self.context = context
        self.runtime = runtime

    def parse(self, response: str) -> None:
        """Three-layer detection:
        1. Explicit [Severity] tags
        2. Natural-language vulnerability descriptions
        3. confirmed_facts elevation
        """
        existing_titles = {f.title for f in self.context.state.findings}

        severity_patterns = [
            (r"\[Critical\]\s*(.+?)(?:\n|$)", "Critical"),
            (r"\[High\]\s*(.+?)(?:\n|$)", "High"),
            (r"\[Medium\]\s*(.+?)(?:\n|$)", "Medium"),
            (r"\[Low\]\s*(.+?)(?:\n|$)", "Low"),
        ]
        for pattern, severity in severity_patterns:
            for match in re.findall(pattern, response):
                title = match.strip()
                title = re.sub(r"\*+", "", title).strip(" -—–")
                if title and title not in existing_titles:
                    self.context.state.add_finding(
                        VulnerabilityFinding(
                            title=title,
                            severity=severity,
                            evidence_level="L1",
                            lifecycle_status="candidate",
                        )
                    )
                    existing_titles.add(title)

        clean_response = strip_think_tags(response)
        notes = self.context.state.notes
        if notes:
            clean_notes = [strip_think_tags(n) for n in notes[-5:]]
            evidence_pool = clean_response + " " + " ".join(clean_notes)
        else:
            evidence_pool = clean_response

        for pattern, severity, vuln_type in NATURAL_LANG_PATTERNS:
            # Use stable vuln_type for dedup, not the localized title
            # (same vuln_type from different languages must dedupe correctly)
            if vuln_type in {f.vuln_type for f in self.context.state.findings if f.vuln_type}:
                continue

            canonical_title = _(
                "agent.finding.auto_title", vuln_type=_display_vuln_type(vuln_type)
            )

            vuln_matches = re.findall(pattern, clean_response, re.IGNORECASE)
            if not vuln_matches:
                continue

            has_proof = any(
                re.search(p, clean_response + " " + " ".join(notes[-3:]), re.IGNORECASE)
                for p in PROOF_PATTERNS
            )
            has_confirmed_fact = any(
                re.search(
                    p, " ".join(getattr(self.context.state, "confirmed_facts", [])), re.IGNORECASE
                )
                for p in PROOF_PATTERNS
            )
            if not has_proof and not has_confirmed_fact:
                continue

            proof_snippets: list[str] = []
            for pattern_text in PROOF_PATTERNS:
                for match in re.finditer(pattern_text, evidence_pool, re.IGNORECASE):
                    snippet = match.group(0).strip()[:80]
                    if snippet and snippet not in proof_snippets:
                        proof_snippets.append(snippet)
                    if len(proof_snippets) >= 3:
                        break

            location = _collect_location_summary(evidence_pool)
            proof_text = " | ".join(proof_snippets) if proof_snippets else ""
            evidence = (
                f"{location} | {proof_text}" if location and proof_text else location or proof_text
            )

            self.context.state.add_finding(
                VulnerabilityFinding(
                    title=canonical_title,
                    severity=severity,
                    vuln_type=vuln_type,
                    description=_(
                        "agent.finding.auto_description",
                        match=vuln_matches[0].strip()[:100],
                    )
                    if vuln_matches
                    else _("agent.finding.auto_description_fallback"),
                    evidence=evidence[:300],
                    evidence_level="L2",
                    lifecycle_status="needs_manual_review"
                    if severity in ("Critical", "High")
                    else "pending_verification",
                )
            )
            existing_titles.add(canonical_title)

        confirmed_facts = getattr(self.context.state, "confirmed_facts", [])
        for fact in confirmed_facts:
            for pattern, severity, vuln_type in ELEVATION_KEYWORDS:
                if re.search(pattern, fact, re.IGNORECASE):
                    title = _("agent.finding.confirmed_title", fact=fact.strip()[:120])
                    if title not in existing_titles:
                        location = _collect_location_summary(evidence_pool)
                        evidence = (
                            _("agent.finding.confirmed_evidence", fact=fact, location=location)
                            if location
                            else _("agent.finding.confirmed_description", fact=fact)
                        )
                        finding = VulnerabilityFinding(
                            title=title,
                            severity=severity,
                            vuln_type=vuln_type,
                            description=_("agent.finding.confirmed_description", fact=fact),
                            evidence=evidence[:300],
                            evidence_level="L4",
                            lifecycle_status="verified",
                        )
                        finding.mark_verified(note=fact[:200], evidence_level="L4")
                        added = self.context.state.add_finding(finding)
                        if not added:
                            for existing in self.context.state.findings:
                                if existing.finding_id == finding.finding_id or (
                                    existing.vuln_type == finding.vuln_type
                                    and existing.verification_status != "verified"
                                ):
                                    existing.title = finding.title
                                    existing.severity = finding.severity
                                    existing.vuln_type = finding.vuln_type
                                    existing.description = finding.description
                                    existing.evidence = finding.evidence
                                    existing.verified = True
                                    existing.verification_status = "verified"
                                    existing.lifecycle_status = "verified"
                                    existing.evidence_level = "L4"
                                    existing.verified_at = finding.verified_at
                                    existing.verification_note = finding.verification_note
                                    break
                        existing_titles.add(title)
                    break

        clean_response = strip_think_tags(response)
        discovery_markers = [
            r"\[\+\]\s*(.+?)(?:\n|$)",
            r"Found [\uff1a: ]\s*(.+?)(?:\n|$)",
            r"(flag\{[^}]+\})",
            r"(NSSCTF\{[^}]+\})",
            r"(CTF\{[^}]+\})",
        ]
        for pattern in discovery_markers:
            for match in re.findall(pattern, clean_response, re.IGNORECASE):
                note = match.strip()[:200]
                if note and note not in self.context.state.notes:
                    self.context.state.add_note(note)

        confirmed_markers = [
            r"Confirmed[\uff1a: ]\s*(.+?)(?:\n|$)",
            r"Confirm[\uff1a: ]\s*(.+?)(?:\n|$)",
            r"Verification successful [\uff1a: ]\s*(.+?)(?:\n|$)",
            r"\[✅\]\s*(.+?)(?:\n|$)",
            r"Confirm that .* exists",
            r"Vulnerability.*Confirmed",
            r"Already.*Verified.*Successful",
            r"payload.*difference[\uff1a: ]*\s*\d+",
            r"Difference[\uff1a:]*\s*\d+.*success",
            r"SLEEP\([^)]+\).*Time consuming",
            r"Successfully extracted [\uff1a: ]*\s*\S+",
            r"Extract to [\uff1a: ]*\s*\S+",
            r"Command execution successful",
            r"Can be extracted to [\uff1a: ]*\s*\S+",
            r"Boolean.*Success|Boolean.*Valid",
            r"Report error.*Success|Report error.*Valid",
            r"UNION.*Success|UNION.*Valid",
            r"Vulnerability confirmation",
        ]
        for pattern in confirmed_markers:
            for match in re.findall(pattern, response, re.IGNORECASE):
                fact = match.strip()[:200]
                if fact and hasattr(self.context.state, "add_confirmed_fact"):
                    self.context.state.add_confirmed_fact(fact)

        assumption_markers = [
            r"Assume [\uff1a: ]\s*(.+?)(?:\n|$)",
            r"Speculation[\uff1a: ]\s*(.+?)(?:\n|$)",
        ]
        for pattern in assumption_markers:
            for match in re.findall(pattern, response, re.IGNORECASE):
                assumption = match.strip()[:200]
                if assumption and assumption not in self.runtime.unverified_assumptions:
                    self.runtime.unverified_assumptions.append(assumption)
