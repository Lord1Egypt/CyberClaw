"""In-memory task manager for the Web UI backend.

Lifecycle: ``pending -> [restoring ->] running -> completed | failed | stopped``.
Terminal states never change once reached, so a late cancellation or a second
completion cannot rewrite an outcome or emit a duplicate terminal event.

Events carry a per-task sequence number. Each subscriber reads the bounded
per-task history from its own cursor, so there is no shared queue for
consumers to compete over, nothing accumulates without a subscriber, and a
reconnecting client resumes after the last ``seq`` it saw.
"""

from __future__ import annotations

import asyncio
import json
import logging
import os
import time
from collections import deque
from datetime import datetime
from uuid import uuid4

from cyberclaw.config.settings import WEB_TASKS_FILE, ensure_dirs, write_private_text
from cyberclaw.web.schemas import TaskCreateRequest, TaskEvent, TaskRecord, TaskSummary

logger = logging.getLogger(__name__)

TERMINAL_STATUSES = frozenset({"completed", "failed", "stopped"})
HISTORY_LIMIT = 500
INTERRUPTED_ERROR = "Interrupted: the Web server stopped before this task finished."
# Non-lifecycle events (round output) are persisted at most this often; status
# changes are always written immediately so terminal outcomes are durable.
PERSIST_INTERVAL_SECONDS = 1.0


class TaskCapacityError(RuntimeError):
    """Raised when the global limit on active Web tasks is reached."""


def max_active_tasks() -> int:
    raw = os.environ.get("CYBERCLAW_WEB_MAX_ACTIVE_TASKS", "")
    try:
        value = int(raw)
    except ValueError:
        return 3
    return min(max(value, 1), 16)


class WebTaskManager:
    """Manage background task state and event streams."""

    def __init__(self) -> None:
        self._tasks: dict[str, TaskRecord] = {}
        self._history: dict[str, deque[TaskEvent]] = {}
        self._next_seq: dict[str, int] = {}
        self._changed: dict[str, asyncio.Event] = {}
        self._running: dict[str, asyncio.Task] = {}
        self._storage_path = WEB_TASKS_FILE
        self._last_persist = 0.0
        self._dirty = False
        self.load_error: str | None = None
        self._load_state()

    def active_count(self) -> int:
        return sum(1 for r in self._tasks.values() if r.status not in TERMINAL_STATUSES)

    def create_task(self, request: TaskCreateRequest) -> TaskRecord:
        if self.active_count() >= max_active_tasks():
            raise TaskCapacityError(
                f"{max_active_tasks()} Web task(s) already active; wait for one to finish "
                "or stop it (limit: CYBERCLAW_WEB_MAX_ACTIVE_TASKS)."
            )
        task_id = f"task_{uuid4().hex[:12]}"
        record = TaskRecord(
            task_id=task_id,
            command=request.command,
            target=request.target,
            status="pending",
            resume=request.resume,
            snapshot_id=request.snapshot_id,
            options=request.options,
        )
        self._tasks[task_id] = record
        self._history[task_id] = deque(maxlen=HISTORY_LIMIT)
        self.publish(
            task_id, "task_created", {"command": request.command, "target": request.target}
        )
        self._save_state()
        return record

    def get_task(self, task_id: str) -> TaskRecord | None:
        return self._tasks.get(task_id)

    def list_tasks(self) -> list[TaskRecord]:
        return list(self._tasks.values())

    def is_terminal(self, task_id: str) -> bool:
        record = self._tasks.get(task_id)
        return record is not None and record.status in TERMINAL_STATUSES

    def publish(self, task_id: str, event: str, payload: dict) -> None:
        seq = self._next_seq.get(task_id, 1)
        self._next_seq[task_id] = seq + 1
        evt = TaskEvent(event=event, task_id=task_id, payload=payload, seq=seq)
        self._history.setdefault(task_id, deque(maxlen=HISTORY_LIMIT)).append(evt)
        self._notify(task_id)
        self._persist_soon()

    def set_restoring(self, task_id: str, *, snapshot_id: str | None = None) -> None:
        record = self._tasks[task_id]
        if record.status in TERMINAL_STATUSES:
            return
        record.status = "restoring"
        self.publish(
            task_id,
            "task_restoring",
            {"status": record.status, "snapshot_id": snapshot_id or record.snapshot_id or ""},
        )
        self._save_state()

    def set_running(self, task_id: str) -> None:
        record = self._tasks[task_id]
        if record.status in TERMINAL_STATUSES:
            return
        record.status = "running"
        record.started_at = datetime.now().isoformat()
        self.publish(task_id, "task_started", {"status": record.status})
        self._save_state()

    def set_completed(
        self,
        task_id: str,
        latest_message: str | None = None,
        summary: dict | TaskSummary | None = None,
    ) -> None:
        record = self._tasks[task_id]
        if record.status in TERMINAL_STATUSES:
            return
        record.status = "completed"
        record.completed_at = datetime.now().isoformat()
        record.latest_message = latest_message
        if summary is not None:
            record.summary = summary if isinstance(summary, TaskSummary) else TaskSummary(**summary)
        payload = {"status": record.status, "message": latest_message or ""}
        if record.summary is not None:
            payload["summary"] = record.summary.model_dump(mode="json")
        self.publish(task_id, "task_completed", payload)
        self._save_state()

    def set_failed(self, task_id: str, error: str, *, interrupted: bool = False) -> None:
        record = self._tasks[task_id]
        if record.status in TERMINAL_STATUSES:
            return
        record.status = "failed"
        record.completed_at = datetime.now().isoformat()
        record.error = error
        record.latest_message = error
        payload: dict = {"status": record.status, "error": error}
        if interrupted:
            payload["interrupted"] = True
        self.publish(task_id, "task_failed", payload)
        self._save_state()

    def set_stopped(self, task_id: str) -> None:
        record = self._tasks[task_id]
        if record.status in TERMINAL_STATUSES:
            return
        record.status = "stopped"
        record.completed_at = datetime.now().isoformat()
        self.publish(task_id, "task_stopped", {"status": record.status})
        self._save_state()

    def update_progress(
        self, task_id: str, *, phase: str | None = None, message: str | None = None
    ) -> None:
        record = self._tasks[task_id]
        if phase:
            record.latest_phase = phase
        if message:
            record.latest_message = message
        self._persist_soon()

    async def stream_events(self, task_id: str, after_seq: int = 0):
        """Yield events with ``seq > after_seq`` until the task is terminal.

        Each call keeps its own cursor over the bounded history. A subscriber
        slower than ``HISTORY_LIMIT`` events skips the overwritten ones but
        always receives the terminal event, which is the last one published.
        """
        cursor = after_seq
        while True:
            changed = self._changed.setdefault(task_id, asyncio.Event())
            batch = [item for item in self._history.get(task_id, ()) if item.seq > cursor]
            if batch:
                for item in batch:
                    cursor = item.seq
                    yield item
                continue  # more may have arrived while the consumer was busy
            if self.is_terminal(task_id) or task_id not in self._tasks:
                return
            try:
                await asyncio.wait_for(changed.wait(), timeout=15)
            except (asyncio.TimeoutError, TimeoutError):
                # Python 3.10 raises asyncio.TimeoutError, 3.11+ the builtin.
                continue

    def bind_runtime_task(self, task_id: str, task: asyncio.Task) -> None:
        self._running[task_id] = task
        task.add_done_callback(lambda _t: self._running.pop(task_id, None))

    async def stop_task(self, task_id: str) -> bool:
        """Cancel a live task; returns False if it is unknown or already finished."""
        task = self._running.get(task_id)
        if task is None or task.done() or self.is_terminal(task_id):
            return False
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            pass
        except Exception:  # the task records its own failure
            logger.debug("task %s raised while being stopped", task_id, exc_info=True)
        self.set_stopped(task_id)
        return True

    async def shutdown(self) -> None:
        """Stop live tasks on server shutdown and flush state to disk."""
        for task_id in list(self._running):
            await self.stop_task(task_id)
        self._save_state()

    def _notify(self, task_id: str) -> None:
        # Wake every waiting subscriber, then arm a fresh event for the next wait.
        event = self._changed.pop(task_id, None)
        if event is not None:
            event.set()

    def _persist_soon(self) -> None:
        self._dirty = True
        if time.monotonic() - self._last_persist >= PERSIST_INTERVAL_SECONDS:
            self._save_state()

    def _save_state(self) -> None:
        ensure_dirs()
        payload = {
            "version": 2,
            "tasks": [task.model_dump(mode="json") for task in self._tasks.values()],
            "history": {
                task_id: [event.model_dump(mode="json") for event in history]
                for task_id, history in self._history.items()
            },
        }
        write_private_text(self._storage_path, json.dumps(payload, ensure_ascii=False))
        self._last_persist = time.monotonic()
        self._dirty = False

    def _load_state(self) -> None:
        ensure_dirs()
        self._storage_path.parent.mkdir(parents=True, exist_ok=True)
        if not self._storage_path.exists():
            return
        try:
            raw = json.loads(self._storage_path.read_text(encoding="utf-8"))
            tasks = [TaskRecord(**item) for item in raw.get("tasks", [])]
            history = {
                task_id: [TaskEvent(**item) for item in items]
                for task_id, items in raw.get("history", {}).items()
            }
        except (OSError, ValueError, TypeError, AttributeError) as exc:
            self._quarantine_state(exc)
            return

        for record in tasks:
            self._tasks[record.task_id] = record
        for task_id, items in history.items():
            # Version 1 files have no sequence numbers; number them in order.
            for index, item in enumerate(items, start=1):
                if item.seq == 0:
                    item.seq = index
            self._history[task_id] = deque(items, maxlen=HISTORY_LIMIT)
            self._next_seq[task_id] = max((i.seq for i in items), default=0) + 1

        # No runtime task survives a restart: anything still pending, restoring
        # or running is reported as interrupted rather than shown as live, and
        # is never re-executed automatically.
        interrupted = [r.task_id for r in tasks if r.status not in TERMINAL_STATUSES]
        for task_id in interrupted:
            self.set_failed(task_id, INTERRUPTED_ERROR, interrupted=True)

    def _quarantine_state(self, exc: Exception) -> None:
        backup = self._storage_path.with_name(
            f"{self._storage_path.name}.corrupt-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        )
        try:
            os.replace(self._storage_path, backup)
        except OSError:
            backup = self._storage_path
        self.load_error = f"Saved Web task history could not be read and was kept at {backup}"
        logger.error("%s (%s)", self.load_error, type(exc).__name__)
