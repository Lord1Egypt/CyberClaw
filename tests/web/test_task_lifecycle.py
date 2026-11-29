"""Web task lifecycle, SSE delivery and persistence (CC-009..CC-014, CC-020, CC-039)."""

from __future__ import annotations

import asyncio
import json

import pytest

import cyberclaw.web.task_manager as tm
from cyberclaw.web.schemas import TaskCreateRequest

REQUEST = TaskCreateRequest(command="recon", target="https://example.test")


@pytest.fixture
def storage(monkeypatch, tmp_path):
    path = tmp_path / "web_tasks.json"
    monkeypatch.setattr(tm, "WEB_TASKS_FILE", path)
    monkeypatch.setattr(tm, "ensure_dirs", lambda: None)
    monkeypatch.delenv("CYBERCLAW_WEB_MAX_ACTIVE_TASKS", raising=False)
    return path


async def _collect(manager, task_id, after_seq=0):
    return [e async for e in manager.stream_events(task_id, after_seq=after_seq)]


# ── SSE order, count, subscribers ─────────────────────────────────────────


async def test_stream_yields_each_event_once_in_order(storage):
    manager = tm.WebTaskManager()
    task_id = manager.create_task(REQUEST).task_id
    manager.set_running(task_id)
    manager.publish(task_id, "round_output", {"round": 1})
    manager.publish(task_id, "round_output", {"round": 2})
    manager.set_completed(task_id, latest_message="done")

    events = await _collect(manager, task_id)
    assert [e.event for e in events] == [
        "task_created", "task_started", "round_output", "round_output", "task_completed",
    ]
    assert [e.seq for e in events] == [1, 2, 3, 4, 5]


async def test_two_live_subscribers_each_receive_every_event(storage):
    manager = tm.WebTaskManager()
    task_id = manager.create_task(REQUEST).task_id
    first = asyncio.create_task(_collect(manager, task_id))
    second = asyncio.create_task(_collect(manager, task_id))
    await asyncio.sleep(0)
    manager.set_running(task_id)
    for i in range(20):
        manager.publish(task_id, "round_output", {"round": i})
        await asyncio.sleep(0)
    manager.set_completed(task_id)
    a, b = await asyncio.wait_for(asyncio.gather(first, second), 5)
    assert [e.seq for e in a] == [e.seq for e in b] == list(range(1, 24))


async def test_reconnect_resumes_after_last_seen_event(storage):
    manager = tm.WebTaskManager()
    task_id = manager.create_task(REQUEST).task_id
    manager.set_running(task_id)
    manager.publish(task_id, "round_output", {"round": 1})
    manager.set_completed(task_id)
    resumed = await _collect(manager, task_id, after_seq=2)
    assert [e.event for e in resumed] == ["round_output", "task_completed"]
    assert await _collect(manager, task_id, after_seq=4) == []


async def test_events_without_subscribers_stay_bounded_and_keep_terminal(storage):
    manager = tm.WebTaskManager()
    task_id = manager.create_task(REQUEST).task_id
    for i in range(5000):
        manager.publish(task_id, "round_output", {"round": i})
    manager.set_failed(task_id, "synthetic failure")
    assert len(manager._history[task_id]) == tm.HISTORY_LIMIT
    assert not hasattr(manager, "_queues")
    events = await _collect(manager, task_id)
    assert events[-1].event == "task_failed"


async def test_slow_subscriber_still_gets_terminal_event(storage):
    manager = tm.WebTaskManager()
    task_id = manager.create_task(REQUEST).task_id
    received = []

    async def slow():
        async for event in manager.stream_events(task_id):
            received.append(event)
            await asyncio.sleep(0.001)

    consumer = asyncio.create_task(slow())
    await asyncio.sleep(0)
    for i in range(2000):
        manager.publish(task_id, "round_output", {"round": i})
    manager.set_completed(task_id)
    await asyncio.wait_for(consumer, 10)
    assert received[-1].event == "task_completed"
    seqs = [e.seq for e in received]
    assert seqs == sorted(set(seqs))


async def test_sse_frames_carry_event_ids(storage):
    from cyberclaw.web.stream import encode_sse

    manager = tm.WebTaskManager()
    task_id = manager.create_task(REQUEST).task_id
    frame = encode_sse(manager._history[task_id][0])
    assert frame.startswith("id: 1\nevent: task_created\n")


# ── Terminal states and cancellation ──────────────────────────────────────


@pytest.mark.parametrize("first,second", [
    ("completed", "failed"), ("completed", "stopped"), ("failed", "completed"),
    ("stopped", "completed"), ("stopped", "stopped"),
])
async def test_terminal_state_is_immutable(storage, first, second):
    manager = tm.WebTaskManager()
    task_id = manager.create_task(REQUEST).task_id
    setters = {
        "completed": lambda: manager.set_completed(task_id),
        "failed": lambda: manager.set_failed(task_id, "boom"),
        "stopped": lambda: manager.set_stopped(task_id),
    }
    setters[first]()
    setters[second]()
    manager.set_running(task_id)
    assert manager.get_task(task_id).status == first
    terminal = [e for e in manager._history[task_id] if e.event.startswith("task_") and
                e.event not in ("task_created",)]
    assert len(terminal) == 1


async def _start(manager, body):
    task_id = manager.create_task(REQUEST).task_id
    runtime = asyncio.create_task(body(task_id))
    manager.bind_runtime_task(task_id, runtime)
    return task_id, runtime


async def test_stop_running_task_is_idempotent(storage):
    manager = tm.WebTaskManager()
    started = asyncio.Event()

    async def body(task_id):
        manager.set_running(task_id)
        started.set()
        try:
            await asyncio.sleep(60)
        except asyncio.CancelledError:
            manager.set_stopped(task_id)
            raise

    task_id, _ = await _start(manager, body)
    await started.wait()
    assert await manager.stop_task(task_id) is True
    assert await manager.stop_task(task_id) is False
    assert manager.get_task(task_id).status == "stopped"
    assert [e.event for e in manager._history[task_id]].count("task_stopped") == 1
    assert task_id not in manager._running


async def test_stop_before_start(storage):
    manager = tm.WebTaskManager()

    async def body(task_id):
        manager.set_running(task_id)

    task_id, _ = await _start(manager, body)
    assert await manager.stop_task(task_id) is True
    assert manager.get_task(task_id).status == "stopped"


async def test_stop_after_completion_does_not_rewrite_outcome(storage):
    manager = tm.WebTaskManager()

    async def body(task_id):
        manager.set_running(task_id)
        manager.set_completed(task_id)

    task_id, runtime = await _start(manager, body)
    await runtime
    assert await manager.stop_task(task_id) is False
    assert manager.get_task(task_id).status == "completed"
    assert task_id not in manager._running


async def test_completion_racing_cancellation_keeps_first_outcome(storage):
    manager = tm.WebTaskManager()

    async def body(task_id):
        manager.set_running(task_id)
        try:
            await asyncio.sleep(60)
        finally:
            manager.set_completed(task_id)  # cleanup path wins the race

    task_id, _ = await _start(manager, body)
    await asyncio.sleep(0)
    await manager.stop_task(task_id)
    assert manager.get_task(task_id).status == "completed"
    assert [e.event for e in manager._history[task_id]].count("task_stopped") == 0


# ── Admission limit ───────────────────────────────────────────────────────


def test_active_task_limit_rejects_excess(storage, monkeypatch):
    monkeypatch.setenv("CYBERCLAW_WEB_MAX_ACTIVE_TASKS", "2")
    manager = tm.WebTaskManager()
    first = manager.create_task(REQUEST).task_id
    manager.create_task(REQUEST)
    with pytest.raises(tm.TaskCapacityError):
        manager.create_task(REQUEST)
    manager.set_completed(first)
    manager.create_task(REQUEST)  # a finished task frees its slot


@pytest.mark.parametrize("raw,expected", [("", 3), ("junk", 3), ("0", 1), ("999", 16), ("5", 5)])
def test_active_task_limit_parsing(monkeypatch, raw, expected):
    monkeypatch.setenv("CYBERCLAW_WEB_MAX_ACTIVE_TASKS", raw)
    assert tm.max_active_tasks() == expected


# ── Persistence and restart ───────────────────────────────────────────────


async def test_restart_marks_unfinished_tasks_interrupted(storage, monkeypatch):
    monkeypatch.setenv("CYBERCLAW_WEB_MAX_ACTIVE_TASKS", "4")
    manager = tm.WebTaskManager()
    ids = {name: manager.create_task(REQUEST).task_id for name in ("pending", "restoring", "running", "done")}
    manager.set_restoring(ids["restoring"])
    manager.set_running(ids["running"])
    manager.set_completed(ids["done"], latest_message="ok")

    restored = tm.WebTaskManager()
    for name in ("pending", "restoring", "running"):
        record = restored.get_task(ids[name])
        assert record.status == "failed"
        assert record.error == tm.INTERRUPTED_ERROR
        last = restored._history[ids[name]][-1]
        assert last.event == "task_failed" and last.payload["interrupted"] is True
        # The stream ends instead of waiting forever on a task nobody runs.
        events = await asyncio.wait_for(_collect(restored, ids[name]), 2)
        assert events[-1].event == "task_failed"
    assert restored.get_task(ids["done"]).status == "completed"
    assert restored.active_count() == 0
    # New events continue the sequence rather than restarting it.
    assert restored._history[ids["running"]][-1].seq == 3


def test_version_one_history_without_seq_is_numbered(storage):
    storage.write_text(json.dumps({
        "tasks": [{"task_id": "task_old", "command": "recon", "target": "t", "status": "completed"}],
        "history": {"task_old": [
            {"event": "task_created", "task_id": "task_old", "payload": {}},
            {"event": "task_completed", "task_id": "task_old", "payload": {}},
        ]},
    }), encoding="utf-8")
    manager = tm.WebTaskManager()
    assert [e.seq for e in manager._history["task_old"]] == [1, 2]
    manager.publish("task_old", "note", {})
    assert manager._history["task_old"][-1].seq == 3


@pytest.mark.parametrize("content", ["{not json", '{"tasks": [{"task_id": 1}]}', "[]"])
def test_corrupt_state_is_quarantined_and_reported(storage, content):
    storage.write_text(content, encoding="utf-8")
    manager = tm.WebTaskManager()
    assert manager.list_tasks() == []
    assert manager.load_error is not None
    backups = list(storage.parent.glob("web_tasks.json.corrupt-*"))
    assert len(backups) == 1 and backups[0].read_text(encoding="utf-8") == content


def test_interrupted_write_keeps_previous_state(storage, monkeypatch):
    manager = tm.WebTaskManager()
    task_id = manager.create_task(REQUEST).task_id
    manager.set_completed(task_id)
    before = storage.read_text(encoding="utf-8")

    import cyberclaw.config.settings as settings_mod

    def broken_replace(src, dst):
        raise OSError("simulated crash")

    monkeypatch.setattr(settings_mod.os, "replace", broken_replace)
    with pytest.raises(OSError):
        manager.create_task(REQUEST)
    assert storage.read_text(encoding="utf-8") == before
    assert tm.WebTaskManager().get_task(task_id).status == "completed"


def test_round_output_writes_are_throttled(storage, monkeypatch):
    manager = tm.WebTaskManager()
    task_id = manager.create_task(REQUEST).task_id
    manager.set_running(task_id)
    writes = []
    original = manager._save_state
    monkeypatch.setattr(manager, "_save_state", lambda: (writes.append(1), original()))
    for i in range(1000):
        manager.publish(task_id, "round_output", {"round": i})
        manager.update_progress(task_id, message=str(i))
    assert len(writes) <= 2
    manager.set_completed(task_id)
    saved = json.loads(storage.read_text(encoding="utf-8"))
    assert saved["tasks"][0]["status"] == "completed"
    assert saved["history"][task_id][-1]["event"] == "task_completed"


async def test_shutdown_stops_live_tasks_and_flushes(storage):
    manager = tm.WebTaskManager()

    async def body(task_id):
        manager.set_running(task_id)
        await asyncio.sleep(60)

    task_id, _ = await _start(manager, body)
    await asyncio.sleep(0)
    await manager.shutdown()
    saved = json.loads(storage.read_text(encoding="utf-8"))
    assert saved["tasks"][0]["status"] == "stopped"


# ── Task service initialization failures (CC-009) ─────────────────────────


class _Lifecycle:
    instances: list["_Lifecycle"] = []
    fail_start = False

    def __init__(self, config):
        self.stopped = 0
        _Lifecycle.instances.append(self)

    def start_enabled_servers(self):
        if _Lifecycle.fail_start:
            raise RuntimeError("synthetic MCP start failure")
        return 0

    def stop_all(self):
        self.stopped += 1


@pytest.mark.parametrize("stage", ["config", "mcp_start", "agent"])
async def test_initialization_failure_reaches_failed_and_cleans_up(storage, monkeypatch, stage):
    import cyberclaw.web.services.task_service as task_service
    from cyberclaw.config.schema import CyberClawConfig

    _Lifecycle.instances = []
    _Lifecycle.fail_start = stage == "mcp_start"

    def load_config():
        if stage == "config":
            raise RuntimeError("synthetic config failure")
        return CyberClawConfig()

    def agent(config, mcp):
        if stage == "agent":
            raise RuntimeError("synthetic agent failure")
        raise AssertionError("not reached in this test")

    monkeypatch.setattr(task_service, "load_config", load_config)
    monkeypatch.setattr(task_service, "MCPLifecycleManager", _Lifecycle)
    monkeypatch.setattr(task_service, "AgentCore", agent)

    manager = tm.WebTaskManager()
    task_id = task_service.start_task(manager, REQUEST)
    await asyncio.wait_for(manager._running[task_id], 5)
    record = manager.get_task(task_id)
    assert record.status == "failed"
    assert "synthetic" in record.error
    if stage == "config":
        assert _Lifecycle.instances == []
    else:
        assert [m.stopped for m in _Lifecycle.instances] == [1]
