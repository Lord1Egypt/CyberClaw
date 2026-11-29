"""RT-004: missing credentials fail fast and locally, never as a provider call."""

from __future__ import annotations

import asyncio
import time

import pytest

from cyberclaw.config.token_provider import (
    LOCAL_ENDPOINT_PLACEHOLDER_KEY,
    MissingCredentialsError,
    client_api_key,
)


@pytest.mark.parametrize("base_url", [
    "https://api.openai.com/v1", "https://api.deepseek.com", "http://10.0.0.5:8000/v1", "", None,
])
def test_remote_endpoint_without_key_is_refused(base_url):
    with pytest.raises(MissingCredentialsError) as info:
        client_api_key("", base_url)
    assert "CYBERCLAW_LLM_API_KEY" in str(info.value)


@pytest.mark.parametrize("base_url", [
    "http://localhost:11434/v1", "http://127.0.0.1:8080/v1", "http://[::1]:8000/v1",
])
def test_local_endpoint_without_key_keeps_working(base_url):
    assert client_api_key("", base_url) == LOCAL_ENDPOINT_PLACEHOLDER_KEY


def test_configured_key_is_used_unchanged():
    assert client_api_key("dummy-key", "https://api.openai.com/v1") == "dummy-key"


def test_agent_core_refuses_to_build_a_remote_client_without_key(monkeypatch):
    from cyberclaw.agent.core import AgentCore
    from cyberclaw.config.schema import CyberClawConfig

    built = []
    monkeypatch.setattr("cyberclaw.agent.core.make_openai_client",
                        lambda **kw: built.append(kw) or object())
    config = CyberClawConfig()
    config.llm.api_key = ""
    config.llm.api_keys = []
    agent = AgentCore.__new__(AgentCore)
    agent.config = config
    agent._client = None
    agent._key_pool = []
    agent._key_index = 0
    with pytest.raises(MissingCredentialsError):
        agent._get_client()
    assert built == []


async def test_retry_loop_does_not_retry_missing_credentials():
    from cyberclaw.agent.llm_client import _call_with_persistent_retries_unbudgeted

    calls = []

    def request():
        calls.append(1)
        raise MissingCredentialsError("no key")

    agent = type("A", (), {"_key_pool": []})()
    started = time.monotonic()
    with pytest.raises(MissingCredentialsError):
        await asyncio.wait_for(_call_with_persistent_retries_unbudgeted(agent, request, "test"), 5)
    assert calls == [1]
    assert time.monotonic() - started < 2


@pytest.mark.parametrize("status", [401, 403])
async def test_rejected_key_is_not_retried_whatever_the_wording(status):
    import httpx
    import openai

    from cyberclaw.agent.llm_client import _call_with_persistent_retries_unbudgeted

    calls = []
    cls = openai.AuthenticationError if status == 401 else openai.PermissionDeniedError

    def request():
        calls.append(1)
        response = httpx.Response(status, request=httpx.Request("POST", "http://127.0.0.1:1/v1"))
        raise cls(message="Error code: %d - mock failure" % status, response=response, body=None)

    agent = type("A", (), {"_key_pool": []})()
    with pytest.raises(cls):
        await asyncio.wait_for(_call_with_persistent_retries_unbudgeted(agent, request, "test"), 5)
    assert calls == [1]
