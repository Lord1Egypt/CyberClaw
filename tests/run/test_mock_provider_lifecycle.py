"""RT-005: ordinary agent lifecycle against a deterministic local mock provider.

The provider is an OpenAI-compatible HTTP server on 127.0.0.1 that returns a
fixed text answer, so the real client, request building, streaming parser,
state handling and the Web task path all run without credentials, external
network or any tool execution.
"""

from __future__ import annotations

import asyncio
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from cyberclaw.config.schema import CyberClawConfig

ANSWER = "Mock provider answer: no action needed."


class _Provider(BaseHTTPRequestHandler):
    status = 200
    requests: list[dict] = []

    def log_message(self, *args):  # keep test output quiet
        pass

    def do_GET(self):
        self._json(200, {"object": "list", "data": [{"id": "mock-model", "object": "model"}]})

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        _Provider.requests.append(body)
        if _Provider.status != 200:
            self._json(_Provider.status, {"error": {"message": "mock failure", "type": "invalid_request_error"}})
            return
        if body.get("stream"):
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.end_headers()
            for piece in (ANSWER[:20], ANSWER[20:]):
                chunk = {"id": "c1", "object": "chat.completion.chunk", "created": 0, "model": "mock-model",
                         "choices": [{"index": 0, "delta": {"content": piece}, "finish_reason": None}]}
                self.wfile.write(f"data: {json.dumps(chunk)}\n\n".encode())
            end = {"id": "c1", "object": "chat.completion.chunk", "created": 0, "model": "mock-model",
                   "choices": [{"index": 0, "delta": {}, "finish_reason": "stop"}]}
            self.wfile.write(f"data: {json.dumps(end)}\n\ndata: [DONE]\n\n".encode())
            return
        self._json(200, {
            "id": "c1", "object": "chat.completion", "created": 0, "model": "mock-model",
            "choices": [{"index": 0, "finish_reason": "stop",
                         "message": {"role": "assistant", "content": ANSWER}}],
            "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
        })

    def _json(self, status, payload):
        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


@pytest.fixture
def provider():
    _Provider.status = 200
    _Provider.requests = []
    server = ThreadingHTTPServer(("127.0.0.1", 0), _Provider)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}/v1"
    finally:
        server.shutdown()
        server.server_close()


class _NoMCP:
    def __init__(self, config=None):
        self.stopped = 0

    def start_enabled_servers(self):
        return 0

    def stop_all(self):
        self.stopped += 1

    def list_available_tools(self):
        return []

    def get_tool_schemas(self, *args, **kwargs):
        return []

    def __getattr__(self, name):
        raise AttributeError(name)


def _config(base_url, tmp_path) -> CyberClawConfig:
    config = CyberClawConfig()
    config.llm.provider = "custom"
    config.llm.base_url = base_url
    config.llm.model = "mock-model"
    config.llm.api_key = ""  # loopback endpoint: no key needed
    config.llm.api_keys = []
    config.session.output_dir = tmp_path / "out"
    config.session.language = "en"
    config.safety.enable_python_execute = False
    return config


async def test_chat_round_trip_through_the_real_client(provider, tmp_path):
    from cyberclaw.agent.core import AgentCore

    agent = AgentCore(_config(provider, tmp_path), None)
    result = await asyncio.wait_for(agent.chat("Summarize the session status."), 60)
    assert ANSWER in result.output
    assert _Provider.requests and _Provider.requests[0]["model"] == "mock-model"
    roles = [m["role"] for m in _Provider.requests[0]["messages"]]
    assert roles[0] == "system" and "user" in roles


async def test_provider_rejection_fails_fast_with_a_clear_error(provider, tmp_path):
    from cyberclaw.agent.core import AgentCore

    _Provider.status = 401
    agent = AgentCore(_config(provider, tmp_path), None)
    result = await asyncio.wait_for(agent.chat("hello"), 10)
    assert "Agent error" in result.output and "401" in result.output
    assert len(_Provider.requests) == 1  # rejected keys are not retried


async def test_web_task_lifecycle_with_mock_provider(provider, tmp_path, monkeypatch):
    """Create -> run -> complete -> persist -> restart, through the Web task service."""
    pytest.importorskip("fastapi")
    import cyberclaw.web.services.task_service as task_service
    import cyberclaw.web.task_manager as tm
    from cyberclaw.web.schemas import TaskCreateRequest

    monkeypatch.setattr(tm, "WEB_TASKS_FILE", tmp_path / "web_tasks.json")
    monkeypatch.setattr(task_service, "load_config", lambda: _config(provider, tmp_path))
    monkeypatch.setattr(task_service, "MCPLifecycleManager", _NoMCP)

    seen_chat = []

    async def fake_execute(agent, prepared, **callbacks):
        # The shared task runner drives a whole engagement; for the lifecycle
        # check one ordinary model round through the real agent is enough.
        callbacks["before_action"]()
        reply = await agent.chat("Summarize the session status.")
        seen_chat.append(reply.output)
        callbacks["on_step"](1, type("R", (), {"phase": "Recon", "output": reply.output})())
        run = type("Run", (), {"summary": {"target": prepared.request.target, "command": prepared.request.command}})()
        return type("Exec", (), {"action_result": reply, "run": run})()

    monkeypatch.setattr(task_service, "execute_task", fake_execute)

    manager = tm.WebTaskManager()
    task_id = task_service.start_task(
        manager, TaskCreateRequest(command="recon", target="lab.example.test")
    )
    await asyncio.wait_for(manager._running[task_id], 60)
    record = manager.get_task(task_id)
    assert record.status == "completed", record.error
    assert ANSWER in seen_chat[0]
    events = [e.event for e in manager._history[task_id]]
    assert events[0] == "task_created" and events[1] == "task_started"
    assert events[-1] == "task_completed" and "round_output" in events

    restored = tm.WebTaskManager()
    assert restored.get_task(task_id).status == "completed"
    assert [e.event for e in restored._history[task_id]] == events


async def test_cancelling_a_task_waiting_on_the_provider(provider, tmp_path, monkeypatch):
    pytest.importorskip("fastapi")
    import cyberclaw.web.services.task_service as task_service
    import cyberclaw.web.task_manager as tm
    from cyberclaw.web.schemas import TaskCreateRequest

    monkeypatch.setattr(tm, "WEB_TASKS_FILE", tmp_path / "web_tasks.json")
    monkeypatch.setattr(task_service, "load_config", lambda: _config(provider, tmp_path))
    instances = []
    monkeypatch.setattr(task_service, "MCPLifecycleManager",
                        lambda config: instances.append(_NoMCP()) or instances[-1])

    async def slow_execute(agent, prepared, **callbacks):
        callbacks["before_action"]()
        await asyncio.sleep(60)

    monkeypatch.setattr(task_service, "execute_task", slow_execute)
    manager = tm.WebTaskManager()
    task_id = task_service.start_task(manager, TaskCreateRequest(command="recon", target="lab.example.test"))
    for _ in range(100):
        if manager.get_task(task_id).status == "running":
            break
        await asyncio.sleep(0.01)
    assert await manager.stop_task(task_id) is True
    assert manager.get_task(task_id).status == "stopped"
    assert [m.stopped for m in instances] == [1]
