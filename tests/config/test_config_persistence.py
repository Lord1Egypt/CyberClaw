"""Config persistence: private atomic writes, env overrides, invalid files, concurrency."""

from __future__ import annotations

import logging
import os
import stat
import threading

import pytest
import yaml

import cyberclaw.config.settings as settings_mod

DUMMY_ENV_KEY = "dummy-env-only-credential-0000"


@pytest.fixture
def config_home(monkeypatch, tmp_path):
    for name in ("CONFIG_DIR", "SESSIONS_DIR", "TARGETS_DIR", "RUNS_DIR", "KB_DIR", "SKILLS_DIR"):
        monkeypatch.setattr(settings_mod, name, tmp_path / name.lower())
    monkeypatch.setattr(settings_mod, "CONFIG_DIR", tmp_path)
    monkeypatch.setattr(settings_mod, "CONFIG_FILE", tmp_path / "config.yaml")
    for name in list(os.environ):
        if name.startswith("CYBERCLAW_LLM_"):
            monkeypatch.delenv(name, raising=False)
    return tmp_path


def _written(config_home) -> str:
    return (config_home / "config.yaml").read_text(encoding="utf-8")


def test_env_credential_is_not_persisted_when_unrelated_setting_changes(
    config_home, monkeypatch, caplog
):
    monkeypatch.setenv("CYBERCLAW_LLM_API_KEY", DUMMY_ENV_KEY)
    with caplog.at_level(logging.DEBUG):
        settings_mod.set_config_value("session.max_rounds", "7")
        config = settings_mod.load_config()
    assert config.llm.api_key == DUMMY_ENV_KEY  # still effective at runtime
    assert config.session.max_rounds == 7
    assert DUMMY_ENV_KEY not in _written(config_home)
    assert DUMMY_ENV_KEY not in caplog.text
    assert not [p for p in config_home.iterdir() if p.name.endswith(".tmp")]


def test_env_override_keeps_the_file_value_on_save(config_home, monkeypatch):
    settings_mod.set_config_value("llm.model", "file-model")
    monkeypatch.setenv("CYBERCLAW_LLM_MODEL", "env-model")
    config = settings_mod.load_config()
    assert config.llm.model == "env-model"
    config.session.max_rounds = 9
    settings_mod.save_config(config)
    saved = yaml.safe_load(_written(config_home))
    assert saved["llm"]["model"] == "file-model"
    assert saved["session"]["max_rounds"] == 9


def test_explicitly_changed_value_is_saved_despite_env_override(config_home, monkeypatch):
    monkeypatch.setenv("CYBERCLAW_LLM_API_KEY", DUMMY_ENV_KEY)
    config = settings_mod.load_config()
    config.llm.api_key = "dummy-explicit-key"
    settings_mod.save_config(config)
    text = _written(config_home)
    assert "dummy-explicit-key" in text
    assert DUMMY_ENV_KEY not in text


@pytest.mark.skipif(os.name == "nt", reason="POSIX permission bits")
def test_config_file_and_new_dir_are_owner_only(config_home):
    settings_mod.set_config_value("llm.api_key", "dummy-file-key")
    mode = stat.S_IMODE((config_home / "config.yaml").stat().st_mode)
    assert mode == 0o600
    assert stat.S_IMODE(settings_mod.SESSIONS_DIR.stat().st_mode) == 0o700


@pytest.mark.skipif(os.name == "nt", reason="POSIX permission bits")
def test_existing_world_readable_config_is_tightened_on_save(config_home):
    path = config_home / "config.yaml"
    path.write_text("llm:\n  model: m\n", encoding="utf-8")
    path.chmod(0o644)
    settings_mod.set_config_value("session.max_rounds", "3")
    assert stat.S_IMODE(path.stat().st_mode) == 0o600


def test_failed_write_leaves_previous_config_intact(config_home, monkeypatch):
    settings_mod.set_config_value("llm.model", "original-model")
    before = _written(config_home)

    def broken_replace(src, dst):
        raise OSError("simulated crash before replace")

    monkeypatch.setattr(settings_mod.os, "replace", broken_replace)
    with pytest.raises(OSError):
        settings_mod.set_config_value("llm.model", "new-model")
    assert _written(config_home) == before
    assert not [p for p in config_home.iterdir() if p.name.endswith(".tmp")]


@pytest.mark.parametrize("content", [
    "llm: [unclosed\n  api_key: dummy-secret-in-bad-yaml\n",
    "llm:\n  api_key: dummy-secret-in-bad-yaml\n  max_tokens: not-a-number\n",
    "- just\n- a list\n",
])
def test_invalid_config_is_backed_up_not_lost(config_home, caplog, content):
    path = config_home / "config.yaml"
    path.write_text(content, encoding="utf-8")
    with caplog.at_level(logging.WARNING):
        settings_mod.set_config_value("session.max_rounds", "4")
    assert "dummy-secret-in-bad-yaml" not in caplog.text
    backups = list(config_home.glob("config.yaml.invalid-*"))
    assert len(backups) == 1
    assert backups[0].read_text(encoding="utf-8") == content
    assert yaml.safe_load(_written(config_home))["session"]["max_rounds"] == 4


def test_concurrent_writers_do_not_lose_unrelated_updates(config_home):
    updates = {
        "session.max_rounds": "11",
        "llm.model": "concurrent-model",
        "session.show_thinking": "true",
        "llm.max_tokens": "1234",
    }
    barrier = threading.Barrier(len(updates))

    def write(key, value):
        barrier.wait()
        settings_mod.set_config_value(key, value)

    threads = [threading.Thread(target=write, args=item) for item in updates.items()]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    config = settings_mod.load_config()
    assert config.session.max_rounds == 11
    assert config.llm.model == "concurrent-model"
    assert config.session.show_thinking is True
    assert config.llm.max_tokens == 1234
