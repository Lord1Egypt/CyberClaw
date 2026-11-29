"""CC-007: a saved key is kept on provider switch but not sent until confirmed."""

from __future__ import annotations

import os

import pytest
import yaml

import cyberclaw.config.settings as settings_mod
from cyberclaw.config.token_provider import MissingCredentialsError, UnconfirmedCredentialError

KEY = "dummy-bound-key"


@pytest.fixture
def config_home(monkeypatch, tmp_path):
    for name in ("SESSIONS_DIR", "TARGETS_DIR", "RUNS_DIR", "KB_DIR", "SKILLS_DIR"):
        monkeypatch.setattr(settings_mod, name, tmp_path / name.lower())
    monkeypatch.setattr(settings_mod, "CONFIG_DIR", tmp_path)
    monkeypatch.setattr(settings_mod, "CONFIG_FILE", tmp_path / "config.yaml")
    for name in list(os.environ):
        if name.startswith("CYBERCLAW_LLM_"):
            monkeypatch.delenv(name, raising=False)
    return tmp_path


def _saved() -> dict:
    return yaml.safe_load((settings_mod.CONFIG_FILE).read_text(encoding="utf-8"))


@pytest.mark.parametrize("url,origin", [
    ("https://api.openai.com/v1", "https://api.openai.com"),
    ("https://API.example.test:443/v1/", "https://api.example.test"),
    ("http://127.0.0.1:11434/v1", "http://127.0.0.1:11434"),
    ("http://[::1]:8000", "http://[::1]:8000"),
    ("not a url", ""),
])
def test_endpoint_origin(url, origin):
    assert settings_mod.endpoint_origin(url) == origin


def test_new_key_binds_to_the_current_endpoint(config_home):
    settings_mod.set_config_value("llm.api_key", KEY)
    assert _saved()["llm"]["api_key_origin"] == "https://api.openai.com"
    assert settings_mod.unconfirmed_key_message(settings_mod.load_config()) == ""


def test_provider_switch_keeps_the_key_but_withholds_it(config_home):
    settings_mod.set_config_value("llm.api_key", KEY)
    with settings_mod.config_lock():
        config = settings_mod.apply_provider_preset(settings_mod.load_config(), "deepseek")
        settings_mod.save_config(config)
    config = settings_mod.load_config()
    assert config.llm.api_key == KEY  # kept
    assert config.llm.api_key_origin == "https://api.openai.com"
    message = settings_mod.unconfirmed_key_message(config)
    assert "confirm-key" in message and KEY not in message


def test_confirm_allows_the_new_endpoint(config_home):
    settings_mod.set_config_value("llm.api_key", KEY)
    settings_mod.set_config_value("llm.base_url", "https://api.deepseek.com")
    assert settings_mod.unconfirmed_key_message(settings_mod.load_config())
    settings_mod.confirm_api_key_endpoint()
    config = settings_mod.load_config()
    assert config.llm.api_key_origin == "https://api.deepseek.com"
    assert settings_mod.unconfirmed_key_message(config) == ""


def test_entering_a_new_key_with_the_new_endpoint_binds_it(config_home):
    settings_mod.set_config_value("llm.api_key", KEY)
    with settings_mod.config_transaction() as config:
        config.llm.base_url = "https://api.deepseek.com"
        config.llm.api_key = "dummy-new-key"
    assert _saved()["llm"]["api_key_origin"] == "https://api.deepseek.com"


def test_existing_config_without_binding_binds_to_its_saved_endpoint(config_home):
    settings_mod.CONFIG_FILE.write_text(
        f"llm:\n  api_key: {KEY}\n  base_url: https://legacy.example.test/v1\n", encoding="utf-8"
    )
    config = settings_mod.load_config()
    assert config.llm.api_key_origin == "https://legacy.example.test"
    with settings_mod.config_lock():
        settings_mod.save_config(settings_mod.apply_provider_preset(settings_mod.load_config(), "openai"))
    assert settings_mod.unconfirmed_key_message(settings_mod.load_config())


def test_env_keys_are_not_bound(config_home, monkeypatch):
    settings_mod.set_config_value("llm.api_key", KEY)
    settings_mod.set_config_value("llm.base_url", "https://api.deepseek.com")
    monkeypatch.setenv("CYBERCLAW_LLM_API_KEY", "dummy-env-key")
    assert settings_mod.unconfirmed_key_message(settings_mod.load_config()) == ""


def test_agent_refuses_to_send_an_unconfirmed_key(config_home, monkeypatch):
    from cyberclaw.agent.core import AgentCore

    settings_mod.set_config_value("llm.api_key", KEY)
    settings_mod.set_config_value("llm.base_url", "https://api.deepseek.com")
    built = []
    monkeypatch.setattr("cyberclaw.agent.core.make_openai_client", lambda **kw: built.append(kw))
    agent = AgentCore.__new__(AgentCore)
    agent.config = settings_mod.load_config()
    agent._client = None
    agent._key_pool = agent.config.llm.key_pool()
    agent._key_index = 0
    with pytest.raises(UnconfirmedCredentialError):
        agent._get_client()
    assert built == []
    assert issubclass(UnconfirmedCredentialError, MissingCredentialsError)  # never retried


def test_model_listing_does_not_send_an_unconfirmed_key(config_home, monkeypatch):
    settings_mod.set_config_value("llm.api_key", KEY)
    called = []
    monkeypatch.setattr(settings_mod, "make_openai_client", lambda **kw: called.append(kw))
    models, error = settings_mod.list_provider_models("https://api.deepseek.com", KEY)
    assert (models, error, called) == ([], "unconfirmed", [])
    # A different, freshly typed key is not the saved one and is not withheld.
    settings_mod.list_provider_models("https://api.deepseek.com", "dummy-typed-key")
    assert called


def test_web_config_reports_and_confirms(config_home):
    pytest.importorskip("fastapi")
    from cyberclaw.web.services import config_service

    settings_mod.set_config_value("llm.api_key", KEY)
    settings_mod.set_config_value("llm.base_url", "https://api.deepseek.com")
    assert config_service.get_public_config().api_key_needs_confirmation is True
    assert config_service.confirm_saved_key().api_key_needs_confirmation is False
