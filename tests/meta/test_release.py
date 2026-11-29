from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


def _pyproject_version() -> str:
    version_line = next(
        line
        for line in (ROOT / "pyproject.toml").read_text(encoding="utf-8").splitlines()
        if line.startswith("version = ")
    )
    return version_line.split('"')[1]


def component_versions(root: Path = ROOT) -> dict[str, str]:
    """Every place a release version is written, keyed by component."""
    text = lambda rel: (root / rel).read_text(encoding="utf-8")  # noqa: E731
    lock = json.loads(text("frontend/package-lock.json"))
    cargo_lock = re.search(r'name = "cyberclaw-tui"\nversion = "([^"]+)"', text("tui/Cargo.lock"))
    return {
        "pyproject.toml": re.search(r'^version = "([^"]+)"', text("pyproject.toml"), re.M).group(1),
        "cyberclaw/__init__.py": re.search(r'_FALLBACK_VERSION = "([^"]+)"', text("cyberclaw/__init__.py")).group(1),
        "frontend/package.json": json.loads(text("frontend/package.json"))["version"],
        "frontend/package-lock.json": lock["version"],
        "frontend/package-lock.json packages['']": lock["packages"][""]["version"],
        "tui/Cargo.toml": re.search(r'^version = "([^"]+)"', text("tui/Cargo.toml"), re.M).group(1),
        "tui/Cargo.lock": cargo_lock.group(1) if cargo_lock else "",
        "version-manifest.txt": re.search(r"^VERSION=(\S+)", text("version-manifest.txt"), re.M).group(1),
    }


def test_package_version_matches_pyproject() -> None:
    import cyberclaw

    assert cyberclaw.__version__ == _pyproject_version()


def test_all_distribution_components_share_one_version() -> None:
    versions = component_versions()
    assert set(versions.values()) == {_pyproject_version()}, versions


def test_mismatched_component_is_detected(tmp_path) -> None:
    for rel in ("pyproject.toml", "cyberclaw/__init__.py", "frontend/package.json",
                "frontend/package-lock.json", "tui/Cargo.toml", "tui/Cargo.lock",
                "version-manifest.txt"):
        target = tmp_path / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text((ROOT / rel).read_text(encoding="utf-8"), encoding="utf-8")
    cargo = tmp_path / "tui/Cargo.toml"
    cargo.write_text(re.sub(r'^version = "[^"]+"', 'version = "9.9.9"',
                            cargo.read_text(encoding="utf-8"), count=1, flags=re.M), encoding="utf-8")
    versions = component_versions(tmp_path)
    assert versions["tui/Cargo.toml"] == "9.9.9"
    assert len(set(versions.values())) == 2


def test_web_app_reports_the_package_version() -> None:
    pytest.importorskip("fastapi")
    import cyberclaw
    from cyberclaw.web.app import create_app

    assert create_app().version == cyberclaw.__version__


def test_cli_dependency_is_typer_not_type() -> None:
    """RT-002: the translation once turned the ``typer`` dependency into ``type``."""
    import toml  # a runtime dependency; tomllib needs Python 3.11+

    deps = toml.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["dependencies"]
    names = {re.split(r"[<>=!~\[; ]", dep, maxsplit=1)[0].lower() for dep in deps}
    assert "typer" in names
    assert "type" not in names


def test_third_party_notices_name_every_imported_source() -> None:
    """CC-001: each bundled third-party source keeps its URL and MIT notice."""
    notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    for source in (
        "https://github.com/Netw0rkNoob/VulnClaw",
        "https://github.com/chAng-L19/codex-redteam-mode/",
        "https://github.com/Pa55w0rd/secknowledge-skill",
    ):
        assert source in notices
    assert notices.count("Permission is hereby granted, free of charge") >= 2
    assert "Copyright (c) 2026 UncleC" in (ROOT / "LICENSE").read_text(encoding="utf-8")
    source_note = (ROOT / "cyberclaw/skills/CODEX_REDTEAM_MODE_SOURCE.md").read_text(encoding="utf-8")
    assert "Source: https://github.com/chAng-L19/codex-redteam-mode/" in source_note
