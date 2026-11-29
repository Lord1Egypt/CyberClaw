"""Bilingual regression tests for phase headings in prompts and reports."""

from __future__ import annotations

from pathlib import Path

import pytest

from cyberclaw.agent.context import PentestPhase, SessionState
from cyberclaw.agent.prompts import build_system_prompt
from cyberclaw.i18n import current_lang, init_i18n
from cyberclaw.i18n.phases import canonical_phase_id, localized_phase_name
from cyberclaw.report.generator import generate_persistent_cycle_report, generate_report


@pytest.mark.parametrize(
    ("phase", "phase_id"),
    [
        (PentestPhase.IDLE, "idle"),
        (PentestPhase.RECON, "recon"),
        (PentestPhase.VULN_DISCOVERY, "vuln_discovery"),
        (PentestPhase.EXPLOITATION, "exploitation"),
        (PentestPhase.POST_EXPLOITATION, "post_exploitation"),
        (PentestPhase.REPORTING, "reporting"),
    ],
)
def test_phase_lookup_uses_canonical_id_for_enum_and_legacy_value(phase, phase_id):
    assert canonical_phase_id(phase) == phase_id
    assert canonical_phase_id(phase.value) == phase_id


@pytest.mark.parametrize(
    ("language", "expected_names"),
    [
        (
            "en",
            {
                PentestPhase.RECON: "Recon",
                PentestPhase.VULN_DISCOVERY: "Vulnerability Discovery",
                PentestPhase.EXPLOITATION: "Exploitation",
                PentestPhase.POST_EXPLOITATION: "Post-exploitation",
                PentestPhase.REPORTING: "Reporting",
            },
        ),
        (
            "zh",
            {
                PentestPhase.RECON: "information gathering",
                PentestPhase.VULN_DISCOVERY: "Vulnerability Discovery",
                PentestPhase.EXPLOITATION: "exploit",
                PentestPhase.POST_EXPLOITATION: "Post-permeation",
                PentestPhase.REPORTING: "report generating",
            },
        ),
    ],
)
def test_all_prompt_phase_headings_follow_explicit_language(language, expected_names, monkeypatch):
    previous_lang = current_lang()
    monkeypatch.setenv("LANG", "fr_FR.UTF-8")
    init_i18n(lang=language)
    try:
        for phase, expected_name in expected_names.items():
            prompt = build_system_prompt(phase=phase)
            assert f"## Current Phase: {expected_name}" in prompt
            assert localized_phase_name(phase.name.lower()) == expected_name
    finally:
        init_i18n(lang=previous_lang)


@pytest.mark.parametrize(
    ("language", "expected_headings", "unexpected_heading"),
    [
        (
            "en",
            ("### Recon (1 step)", "### Exploitation (2 steps)"),
            "### Exploiting the vulnerability (2 steps in total)",
        ),
        (
            "zh",
            ("### information gathering (total of 1 steps)", "### exploit (total of 2 steps)"),
            "### Exploitation (2 steps)",
        ),
    ],
)
def test_standard_and_cycle_report_phase_headings_follow_explicit_language(
    language, expected_headings, unexpected_heading, monkeypatch, tmp_path
):
    previous_lang = current_lang()
    monkeypatch.setenv("LANG", "fr_FR.UTF-8")
    monkeypatch.setattr(
        "cyberclaw.report.generator._generate_attack_summary_from_session",
        lambda session: "",
    )
    init_i18n(lang=language)
    try:
        session = SessionState(target="https://example.test")
        for phase in (
            PentestPhase.RECON,
            PentestPhase.VULN_DISCOVERY,
            PentestPhase.EXPLOITATION,
        ):
            session.advance_phase(phase)
        session.add_step("verified exploit", action="verify exploit", result="confirmed")

        report_path = generate_report(session, str(tmp_path / "report.md"))
        cycle_path = generate_persistent_cycle_report(
            session,
            cycle_num=1,
            total_findings=0,
            new_findings=0,
            total_steps=1,
            rounds_per_cycle=1,
            output_path=str(tmp_path / "cycle.md"),
        )

        for output_path in (report_path, cycle_path):
            content = Path(output_path).read_text(encoding="utf-8")
            for expected_heading in expected_headings:
                assert expected_heading in content
            assert unexpected_heading not in content
    finally:
        init_i18n(lang=previous_lang)


def _has_chinese(text: str) -> bool:
    return any("\u4e00" <= ch <= "\u9fff" for ch in text)


@pytest.mark.parametrize(
    ("language", "expected_action", "expected_step_fragment"),
    [
        ("en", "Phase transition", "Phase transition"),
        ("zh", "Stage transition", "Stage transition"),
    ],
)
def test_phase_transition_step_record_follows_explicit_language(
    language, expected_action, expected_step_fragment, monkeypatch
):
    previous_lang = current_lang()
    monkeypatch.setenv("LANG", "fr_FR.UTF-8")
    init_i18n(lang=language)
    try:
        session = SessionState(target="https://example.test")
        session.advance_phase(PentestPhase.RECON)
        record = session.step_records[-1]
        step_text = session.executed_steps[-1]

        assert record.action == expected_action
        assert expected_step_fragment in step_text
        if language == "en":
            assert not _has_chinese(step_text)
            assert not _has_chinese(record.action)
            assert not _has_chinese(record.result)
    finally:
        init_i18n(lang=previous_lang)
