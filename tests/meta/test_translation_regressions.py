"""Regressions introduced by the Chinese-to-English rebrand.

The translation doubled backslashes inside raw-string regexes (so ``\\d``
matched a literal backslash instead of a digit) and broke a case-sensitive
prefix check. These tests pin the restored behavior.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("evidence", [
    "Status code: 503", "Response code\uff1a500", "Difference: 12",
    "CVE-2021-44228", "10.0.0.1", "42 bytes",
])
def test_proof_patterns_match_numeric_evidence(evidence):
    from cyberclaw.agent.finding_parser import PROOF_PATTERNS

    assert any(re.search(p, evidence) for p in PROOF_PATTERNS)


@pytest.mark.parametrize("noise", ["## Reflection\n", "Round 3 ", "Stage transition -> exploit"])
def test_report_filter_strips_reasoning_markers(noise):
    from cyberclaw.report.filter import filter_report_content

    cleaned = filter_report_content(f"Finding A\n{noise}Finding B")
    assert noise.strip() not in cleaned


def test_unverified_prefix_is_not_stacked():
    from cyberclaw.config.domain_models import VulnerabilityFinding

    finding = VulnerabilityFinding(title="Bare finding")
    assert finding.title == "[Not verified] Bare finding"
    again = VulnerabilityFinding(title=finding.title)
    assert again.title == "[Not verified] Bare finding"


_DOUBLED = re.compile(r'''\br(["'])(?:(?!\1).)*\\\\[dswSWD](?:(?!\1).)*\1''')


@pytest.mark.parametrize("path", [
    "cyberclaw/agent/finding_parser.py",
    "cyberclaw/report/filter.py",
    "cyberclaw/config/domain_models.py",
])
def test_no_doubled_regex_escapes_in_raw_strings(path):
    text = (ROOT / path).read_text(encoding="utf-8")
    assert not _DOUBLED.search(text)


def test_tracked_files_contain_no_chinese_characters():
    """Owner requirement: CJK text is written as escapes, never as glyphs."""
    cjk = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\u3000-\u303f\uff00-\uffef]")
    files = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.split("\n")
    offenders = []
    for name in filter(None, files):
        try:
            text = (ROOT / name).read_text(encoding="utf-8")
        except (UnicodeDecodeError, FileNotFoundError, IsADirectoryError):
            continue
        if cjk.search(text):
            offenders.append(name)
    assert offenders == []
