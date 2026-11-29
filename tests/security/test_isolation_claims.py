"""CC-023: the UI and schema must not advertise isolation that is not enforced."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
CLAIMS = ("restricts file i/o", "restrict file i/o", "block file i/o", "controlled labs", "sandboxed")


@pytest.mark.parametrize("locale", ["en", "zh"])
def test_python_mode_labels_do_not_claim_isolation(locale):
    strings = json.loads((ROOT / f"frontend/src/i18n/{locale}.json").read_text(encoding="utf-8"))
    for key in ("settings.safe_mode_copy", "settings.lab_mode_copy", "settings.trusted_mode_copy"):
        text = strings[key].lower()
        assert not any(claim in text for claim in CLAIMS), (key, text)
    assert "legacy" in strings["settings.safe_mode"].lower()
    assert "legacy" in strings["settings.lab_mode"].lower()


def test_schema_descriptions_do_not_claim_isolation():
    from cyberclaw.config.schema import SafetyConfig

    for name in ("python_execute_restricted", "python_execute_mode"):
        description = SafetyConfig.model_fields[name].description.lower()
        assert not any(claim in description for claim in CLAIMS), (name, description)


def test_legacy_modes_still_warn_and_default_approval_stays_ask():
    from cyberclaw.config.schema import SafetyConfig

    with pytest.warns(DeprecationWarning):
        SafetyConfig(python_execute_mode="safe")
    assert SafetyConfig().permission_mode == "ask"
