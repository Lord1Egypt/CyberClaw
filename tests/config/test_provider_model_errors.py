"""CC-030: model listing reports why it failed, without leaking the key."""

from __future__ import annotations

import httpx
import openai
import pytest

import cyberclaw.config.settings as settings_mod

DUMMY_KEY = "dummy-provider-key-123"


def _status_error(cls, status):
    request = httpx.Request("GET", "http://127.0.0.1:1/v1/models")
    response = httpx.Response(status, request=request, json={"error": {"message": DUMMY_KEY}})
    return cls(message=f"echo {DUMMY_KEY}", response=response, body=None)


def _client_raising(exc):
    class Models:
        def list(self):
            raise exc

    return type("Client", (), {"models": Models()})()


def _client_returning(items):
    class Models:
        def list(self):
            return items

    return type("Client", (), {"models": Models()})()


@pytest.mark.parametrize("exc,category", [
    (_status_error(openai.AuthenticationError, 401), "auth"),
    (_status_error(openai.PermissionDeniedError, 403), "auth"),
    (_status_error(openai.NotFoundError, 404), "not_found"),
    (_status_error(openai.InternalServerError, 500), "provider_error"),
    (openai.APITimeoutError(request=httpx.Request("GET", "http://127.0.0.1:1")), "timeout"),
    (openai.APIConnectionError(request=httpx.Request("GET", "http://127.0.0.1:1")), "connection"),
    (ValueError(f"garbage {DUMMY_KEY}"), "invalid_response"),
])
def test_failures_are_categorized(monkeypatch, exc, category):
    monkeypatch.setattr(settings_mod, "make_openai_client", lambda **kw: _client_raising(exc))
    models, error = settings_mod.list_provider_models("http://127.0.0.1:1/v1", DUMMY_KEY)
    assert (models, error) == ([], category)
    assert DUMMY_KEY not in settings_mod.PROVIDER_MODEL_ERRORS[error]


def test_empty_and_normal_results(monkeypatch):
    model = type("M", (), {})
    a, b = model(), model()
    a.id, b.id = "b-model", "a-model"
    monkeypatch.setattr(settings_mod, "make_openai_client", lambda **kw: _client_returning([a, b]))
    assert settings_mod.list_provider_models("http://127.0.0.1:1/v1", DUMMY_KEY) == (["a-model", "b-model"], "")
    monkeypatch.setattr(settings_mod, "make_openai_client", lambda **kw: _client_returning([]))
    assert settings_mod.list_provider_models("http://127.0.0.1:1/v1", DUMMY_KEY) == ([], "")
    assert settings_mod.fetch_provider_models("http://127.0.0.1:1/v1", DUMMY_KEY) == []


def test_web_response_carries_safe_category(monkeypatch):
    pytest.importorskip("fastapi")
    import cyberclaw.web.services.provider_service as provider_service
    from cyberclaw.config.schema import CyberClawConfig
    from cyberclaw.web.schemas import ProviderModelsRequest

    config = CyberClawConfig()
    config.llm.provider = "custom"
    config.llm.base_url = "http://127.0.0.1:1/v1"
    config.llm.api_key = DUMMY_KEY
    monkeypatch.setattr(provider_service, "load_config", lambda: config)
    monkeypatch.setattr(settings_mod, "make_openai_client",
                        lambda **kw: _client_raising(_status_error(openai.AuthenticationError, 401)))
    monkeypatch.setattr(provider_service, "list_provider_models", settings_mod.list_provider_models)
    response = provider_service.fetch_models(
        ProviderModelsRequest(provider="custom", base_url="http://127.0.0.1:1/v1")
    )
    assert response.error == "auth"
    assert DUMMY_KEY not in response.model_dump_json()
