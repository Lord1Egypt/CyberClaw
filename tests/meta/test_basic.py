"""CyberClaw basic integration tests: verify imports and version."""

import pytest


def test_import_cyberclaw():
    """Test that the main package can be imported."""
    from pathlib import Path

    import toml

    import cyberclaw

    # Read version from pyproject.toml to avoid hardcoding
    pyproject_path = Path(__file__).resolve().parents[2] / "pyproject.toml"
    pyproject = toml.load(pyproject_path)
    expected_version = pyproject["project"]["version"]

    assert cyberclaw.__version__ == expected_version


def test_no_import_errors():
    """Verify no module raises on import."""
    import importlib

    modules = [
        "cyberclaw",
        "cyberclaw.config.schema",
        "cyberclaw.config.settings",
        "cyberclaw.agent.context",
        "cyberclaw.agent.memory",
        "cyberclaw.agent.prompts",
        "cyberclaw.agent.core",
        "cyberclaw.mcp.registry",
        "cyberclaw.mcp.router",
        "cyberclaw.mcp.lifecycle",
        "cyberclaw.skills.loader",
        "cyberclaw.skills.dispatcher",
        "cyberclaw.kb.store",
        "cyberclaw.kb.retriever",
        "cyberclaw.kb.updater",
        "cyberclaw.report.generator",
        "cyberclaw.report.poc_builder",
        "cyberclaw.cli.main",
    ]
    for mod_name in modules:
        try:
            importlib.import_module(mod_name)
        except ImportError as e:
            pytest.fail(f"Failed to import {mod_name}: {e}")
