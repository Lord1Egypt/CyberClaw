"""ASGI-level routing and responsiveness checks (CC-014, CC-015, CC-029)."""

from __future__ import annotations

import asyncio
import threading
import time

import pytest

pytest.importorskip("fastapi")
httpx = pytest.importorskip("httpx")

import cyberclaw.web.app as web_app  # noqa: E402
import cyberclaw.web.auth as auth  # noqa: E402
import cyberclaw.web.task_manager as tm  # noqa: E402

TOKEN = "dummy-route-test-token"
HEADERS = {"Authorization": f"Bearer {TOKEN}"}


@pytest.fixture
def app(monkeypatch, tmp_path):
    monkeypatch.setattr(auth, "verify_token", lambda token: token == TOKEN)
    monkeypatch.setattr(tm, "WEB_TASKS_FILE", tmp_path / "web_tasks.json")
    monkeypatch.setattr(web_app, "task_manager", tm.WebTaskManager())
    return web_app.create_app()


def _client(app):
    return httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://testserver")


class _View:
    def __init__(self, data):
        self.data = data

    def model_dump(self, mode="json"):
        return self.data


@pytest.mark.parametrize("target", ["example.test", "http://example.test/app", "a%2Fb"])
async def test_target_subresources_reach_their_own_handlers(app, monkeypatch, target):
    seen = []
    monkeypatch.setattr(web_app, "get_target", lambda t: seen.append(("detail", t)) or _View({"kind": "detail"}))
    monkeypatch.setattr(web_app, "get_target_raw", lambda t: seen.append(("raw", t)) or {"kind": "raw"})
    monkeypatch.setattr(web_app, "get_snapshots", lambda t: seen.append(("snapshots", t)) or [_View({"kind": "snap"})])
    async with _client(app) as client:
        detail = await client.get(f"/api/targets/{target}", headers=HEADERS)
        raw = await client.get(f"/api/targets/{target}/raw", headers=HEADERS)
        snaps = await client.get(f"/api/targets/{target}/snapshots", headers=HEADERS)
    assert detail.json() == {"kind": "detail"}
    assert raw.json() == {"kind": "raw"}
    assert snaps.json() == [{"kind": "snap"}]
    assert [kind for kind, _ in seen] == ["detail", "raw", "snapshots"]
    assert len({t for _, t in seen}) == 1  # every handler saw the same target id


async def test_missing_target_detail_returns_404_schema(app, monkeypatch):
    monkeypatch.setattr(web_app, "get_target", lambda t: None)
    async with _client(app) as client:
        response = await client.get("/api/targets/nope.test", headers=HEADERS)
    assert response.status_code == 404
    assert response.json() == {"detail": "Target not found"}


async def test_task_capacity_returns_429(app, monkeypatch):
    monkeypatch.setenv("CYBERCLAW_WEB_MAX_ACTIVE_TASKS", "1")
    monkeypatch.setattr(web_app, "start_task", lambda manager, request: (_ for _ in ()).throw(
        tm.TaskCapacityError("full")))
    async with _client(app) as client:
        response = await client.post(
            "/api/tasks/run", json={"command": "recon", "target": "t.test"}, headers=HEADERS
        )
    assert response.status_code == 429


async def test_stopping_a_finished_task_is_409_and_unknown_is_404(app):
    manager = web_app.task_manager
    from cyberclaw.web.schemas import TaskCreateRequest

    task_id = manager.create_task(TaskCreateRequest(command="recon", target="t.test")).task_id
    manager.set_completed(task_id)
    async with _client(app) as client:
        finished = await client.post(f"/api/tasks/{task_id}/stop", headers=HEADERS)
        unknown = await client.post("/api/tasks/task_missing/stop", headers=HEADERS)
    assert finished.status_code == 409
    assert unknown.status_code == 404
    assert manager.get_task(task_id).status == "completed"


async def test_stream_honours_last_event_id(app):
    manager = web_app.task_manager
    from cyberclaw.web.schemas import TaskCreateRequest

    task_id = manager.create_task(TaskCreateRequest(command="recon", target="t.test")).task_id
    manager.set_running(task_id)
    manager.set_completed(task_id)
    async with _client(app) as client:
        full = await client.get(f"/api/tasks/{task_id}/stream", headers=HEADERS)
        resumed = await client.get(
            f"/api/tasks/{task_id}/stream", headers={**HEADERS, "Last-Event-ID": "2"}
        )
    assert [line for line in full.text.splitlines() if line.startswith("id: ")] == [
        "id: 1", "id: 2", "id: 3",
    ]
    assert [line for line in resumed.text.splitlines() if line.startswith("event: ")] == [
        "event: task_completed",
    ]


async def test_slow_provider_lookup_does_not_block_other_requests(app, monkeypatch):
    release = threading.Event()

    def slow_fetch(request):
        release.wait(5)
        return _View({"models": []})

    monkeypatch.setattr(web_app, "fetch_models", slow_fetch)
    async with _client(app) as client:
        lookup = asyncio.create_task(client.post(
            "/api/provider-models",
            json={"base_url": "http://127.0.0.1:9/v1"},
            headers=HEADERS,
        ))
        await asyncio.sleep(0.05)
        started = time.monotonic()
        health = await client.get("/api/health")
        elapsed = time.monotonic() - started
        release.set()
        await lookup
    assert health.status_code == 200
    assert elapsed < 1.0
