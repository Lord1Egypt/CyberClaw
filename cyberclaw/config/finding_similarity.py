"""CyberClaw Finding Similarity — lightweight semantic deduplication.

Vulnerability discovery and semantic deduplication implemented in pure Python without introducing any external NLP library.

"""

from __future__ import annotations

import re
from typing import TYPE_CHECKING, Optional
from urllib.parse import parse_qs, urlsplit

if TYPE_CHECKING:
    from cyberclaw.config.domain_models import VulnerabilityFinding


# ── Normalized mapping of vulnerability types ────────────────────────────────────────────────

# Alias -> canonical type. Keys are unified to lowercase and spaces are removed.
_VULN_TYPE_ALIASES: dict[str, str] = {
    # SQL injection
    "sqli": "sql_injection",
    "sql injection": "sql_injection",
    "blind sqli": "sql_injection",
    "blind bet": "sql_injection",
    "injection vulnerability": "sql_injection",
    "sql_injection": "sql_injection",
    # XSS
    "xss": "cross_site_scripting",
    "cross-site scripting": "cross_site_scripting",
    "reflective xss": "cross_site_scripting",
    "stored xss": "cross_site_scripting",
    "xss cross-site scripting": "cross_site_scripting",
    "cross site scripting": "cross_site_scripting",
    "cross_site_scripting": "cross_site_scripting",
    # SSRF
    "ssrf": "server_side_request_forgery",
    "server request forgery": "server_side_request_forgery",
    "server side request forgery": "server_side_request_forgery",
    "server_side_request_forgery": "server_side_request_forgery",
    # RCE
    "rce": "remote_code_execution",
    "command execution": "remote_code_execution",
    "remote code execution": "remote_code_execution",
    "command injection": "remote_code_execution",
    "remote_code_execution": "remote_code_execution",
    # LFI/file contains
    "lfi": "local_file_inclusion",
    "file contains": "local_file_inclusion",
    "the file contains": "local_file_inclusion",
    "rfi": "local_file_inclusion",
    "path traversal": "local_file_inclusion",
    "file inclusion/traversal": "local_file_inclusion",
    "local file inclusion": "local_file_inclusion",
    "local_file_inclusion": "local_file_inclusion",
    # IDOR / ultra vires
    "idor": "insecure_direct_object_reference",
    "ultra vires": "insecure_direct_object_reference",
    "exceed one's power or authority": "insecure_direct_object_reference",
    "exceeding authority": "insecure_direct_object_reference",
    "horizontal ultra vires": "insecure_direct_object_reference",
    "vertical ultra vires": "insecure_direct_object_reference",
    "insecure direct object reference": "insecure_direct_object_reference",
    "insecure_direct_object_reference": "insecure_direct_object_reference",
    # CSRF
    "csrf": "cross_site_request_forgery",
    "cross-site request forgery": "cross_site_request_forgery",
    "cross site request forgery": "cross_site_request_forgery",
    # Authentication bypass
    "authentication bypass": "auth_bypass",
    "unauthorized": "auth_bypass",
    "unauthorized access": "auth_bypass",
    "not certified": "auth_bypass",
    "no certification required": "auth_bypass",
    # information leakage
    "information leakage": "info_disclosure",
    "data breach": "info_disclosure",
    "sensitive information leaked": "info_disclosure",
    "info disclosure": "info_disclosure",
}


def normalize_vuln_type(vuln_type: str) -> str:
    """Normalize vulnerability types, mapping common aliases to canonical names.

    Args:
        vuln_type: Original vulnerability type string (any uppercase or lowercase/Chinese and English/including spaces).

    Returns:
        The normalized type; if there is no matching alias, the original value with spaces removed and lowercase is returned.
    """
    if not vuln_type:
        return ""
    key = re.sub(r"\s+", " ", vuln_type.strip().lower()).strip(":\uff1a.,; ")
    if key in _VULN_TYPE_ALIASES:
        return _VULN_TYPE_ALIASES[key]
    # Try swapping separators (spaces, underscores, hyphens) before matching
    for candidate in (
        key.replace(" ", "_"),
        key.replace("-", "_"),
        key.replace(" ", "_").replace("-", "_"),
        key.replace("_", " "),
        key.replace("-", " "),
    ):
        if candidate in _VULN_TYPE_ALIASES:
            return _VULN_TYPE_ALIASES[candidate]
    return key.replace(" ", "_").replace("-", "_")


# ── Text normalization and similarity ───────────────────────────────────────────────

_URL_RE = re.compile(r'https?://[^\s<>"\')\]]+', re.IGNORECASE)
_TOKEN_RE = re.compile(r"[a-z0-9\u4e00-\u9fff]+", re.IGNORECASE)
# Punctuation boundary markers (such as [automatic], [confirmed]) should be removed before word segmentation to avoid contaminating the word collection
_NOISE_TAGS = ("[automatic]", "[Confirmed]", "[not verified]")


def _normalize_url_path(url: str) -> str:
    """Standardized URL: Remove scheme, remove trailing slash, keep host+path."""
    try:
        parts = urlsplit(url)
    except ValueError:
        return url.lower()
    host = (parts.hostname or "").lower()
    path = parts.path or ""
    if len(path) > 1:
        path = path.rstrip("/")
    return f"{host}{path}"


def normalize_text(text: str) -> str:
    """Normalize text: lowercase, merge whitespace, normalize embedded URL paths.

    Args:
        text: any free text (description/evidence/title).

    Returns:
        Normalized text.
    """
    if not text:
        return ""
    result = text
    for tag in _NOISE_TAGS:
        result = result.replace(tag, " ")
    # Replace embedded URLs with the normalized host+path form
    result = _URL_RE.sub(lambda m: _normalize_url_path(m.group(0)), result)
    result = result.lower()
    result = re.sub(r"\s+", " ", result).strip()
    return result


def _tokenize(text: str) -> set[str]:
    """Divide the normalized text into word sets."""
    return set(_TOKEN_RE.findall(text))


def text_similarity(a: str, b: str) -> float:
    """Jaccard similarity based on word sets.

    Args:
        a: text A.
        b: Text B.

    Returns:
        The similarity between [0.0, 1.0]. Returns 1.0 if both are empty; returns 0.0 if only one is empty.
    """
    na, nb = normalize_text(a), normalize_text(b)
    if not na and not nb:
        return 1.0
    if not na or not nb:
        return 0.0
    ta, tb = _tokenize(na), _tokenize(nb)
    if not ta and not tb:
        return 1.0
    if not ta or not tb:
        return 0.0
    inter = len(ta & tb)
    union = len(ta | tb)
    return inter / union if union else 0.0


def url_similarity(a: str, b: str) -> float:
    """Compare the host / path / query parameter similarity of two URLs.

    Weight: host 0.3 + path 0.4 + query parameter name set 0.3.
    Non-URL string fallback is to do Jaccard text similarity to the original text.

    Args:
        a: URL or location string A.
        b: URL or location string B.

    Returns:
        The similarity between [0.0, 1.0].
    """
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0

    pa, pb = urlsplit(a.strip()), urlsplit(b.strip())
    # If neither of them looks like a URL (no scheme, netloc, or path separation), the text comparison
    if not (pa.scheme or pa.netloc) and not (pb.scheme or pb.netloc):
        return text_similarity(a, b)

    # host comparison
    ha, hb = (pa.hostname or "").lower(), (pb.hostname or "").lower()
    if not ha and not hb:
        host_sim = 1.0
    elif not ha or not hb:
        host_sim = 0.0
    else:
        host_sim = 1.0 if ha == hb else 0.0

    # path comparison: segment by "/" to do Jaccard
    seg_a = {s for s in pa.path.split("/") if s}
    seg_b = {s for s in pb.path.split("/") if s}
    if not seg_a and not seg_b:
        path_sim = 1.0
    elif not seg_a or not seg_b:
        path_sim = 0.0
    else:
        path_sim = len(seg_a & seg_b) / len(seg_a | seg_b)

    # Query parameter name set comparison (specific values are ignored, different paging/IDs are regarded as the same interface)
    qa = set(parse_qs(pa.query).keys())
    qb = set(parse_qs(pb.query).keys())
    if not qa and not qb:
        query_sim = 1.0
    elif not qa or not qb:
        query_sim = 0.0
    else:
        query_sim = len(qa & qb) / len(qa | qb)

    return host_sim * 0.3 + path_sim * 0.4 + query_sim * 0.3


# ── Comprehensive finding similarity ─────────────────────────────────────────────

_LOCATION_RE = re.compile(r'(?:https?://[^\s<>"\')\]]+)|(?:/[\w%&=?\-./]+)')


def _extract_location(finding: "VulnerabilityFinding") -> str:
    """Extract the first URL or path from finding's evidence/description as the location."""
    for field in (finding.evidence or "", finding.description or ""):
        if not field:
            continue
        m = _LOCATION_RE.search(field)
        if m:
            return m.group(0)
    return ""


def _vuln_type_similarity(a: str, b: str) -> float:
    """Vulnerability type similarity: 1.0 for exact match, 0.8 for normalized match, 0.0 otherwise."""
    ra, rb = (a or "").strip().lower(), (b or "").strip().lower()
    if ra and rb and ra == rb:
        return 1.0
    na, nb = normalize_vuln_type(a), normalize_vuln_type(b)
    if na and nb and na == nb:
        return 0.8
    return 0.0


def finding_similarity(a: "VulnerabilityFinding", b: "VulnerabilityFinding") -> float:
    """Comprehensive comparison of the similarities found between the two vulnerabilities.

    Dimension weight:
        - vuln_type: 0.3 (exact match 1.0 / normalized match 0.8)
        - location/URL: 0.4 (extract from evidence/description and do url_similarity)
        - description: 0.3 (title + description text Jaccard)

    Args:
        a: Vulnerability discovery A.
        b: Vulnerability discovery B.

    Returns:
        Comprehensive similarity between [0.0, 1.0].
    """
    type_sim = _vuln_type_similarity(a.vuln_type, b.vuln_type)

    loc_a, loc_b = _extract_location(a), _extract_location(b)
    if not loc_a and not loc_b:
        # Neither has a clear position - this dimension is not comparable and is considered neutral (no points added or subtracted)
        loc_sim = 0.5
    else:
        loc_sim = url_similarity(loc_a, loc_b)

    desc_a = f"{a.title} {a.description}".strip()
    desc_b = f"{b.title} {b.description}".strip()
    desc_sim = text_similarity(desc_a, desc_b)

    return type_sim * 0.3 + loc_sim * 0.4 + desc_sim * 0.3


# ── Comparison of evidence strength and deduplication ───────────────────────────────────────────────

_EVIDENCE_LEVEL_RANK = {"L1": 1, "L2": 2, "L3": 3, "L4": 4}
_LIFECYCLE_RANK = {
    "rejected": 0,
    "candidate": 1,
    "pending_verification": 2,
    "needs_manual_review": 3,
    "verified": 4,
}


def _evidence_strength(finding: "VulnerabilityFinding") -> tuple:
    """Computes the strength of evidence for finding, used to decide which to keep when repeated.

    Sort key (bigger is stronger):
        1. Verified first (verified=True)
        2. Life cycle level
        3. Level of evidence L1-L4
        4. evidence text length (more detailed evidence)
    """
    return (
        1 if finding.verified else 0,
        _LIFECYCLE_RANK.get(finding.lifecycle_status, 1),
        _EVIDENCE_LEVEL_RANK.get(finding.evidence_level, 1),
        len(finding.evidence or ""),
    )


def deduplicate_findings(
    findings: list["VulnerabilityFinding"], threshold: float = 0.75
) -> list["VulnerabilityFinding"]:
    """Perform semantic deduplication on the vulnerability discovery list and retain the party with more sufficient evidence.

    Traverse findings and compare each new finding with the retained findings one by one.
    If the similarity exceeds the threshold, it is determined to be a duplicate; the one with higher evidence strength is retained.

    Args:
        findings: Original vulnerability discovery list.
        threshold: similarity threshold, default 0.75.

    Returns:
        The list after deduplication maintains the relative order of first occurrence.
    """
    kept: list["VulnerabilityFinding"] = []
    for cand in findings:
        dup_index: Optional[int] = None
        for idx, existing in enumerate(kept):
            if finding_similarity(cand, existing) >= threshold:
                dup_index = idx
                break
        if dup_index is None:
            kept.append(cand)
            continue
        # Hit duplication: retain the one with stronger evidence
        if _evidence_strength(cand) > _evidence_strength(kept[dup_index]):
            kept[dup_index] = cand
    return kept
