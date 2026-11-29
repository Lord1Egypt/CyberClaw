"""Target listing, rollback and clearing (CC-016, CC-017, CC-018)."""

from __future__ import annotations

import json
import os

import pytest

import cyberclaw.target_state.store as store_mod
import cyberclaw.web.services.target_service as target_service
from cyberclaw.agent.context import SessionState
from cyberclaw.run_context import RunContext, create_run_context
from cyberclaw.targets import parse_target


@pytest.fixture
def targets_dir(monkeypatch, tmp_path):
    path = tmp_path / "targets"
    path.mkdir()
    monkeypatch.setattr(store_mod, "TARGETS_DIR", path)
    return path


def _save_legacy(target: str, phase_note: str = "") -> None:
    state = SessionState(target=target)
    if phase_note:
        state.executed_steps.append(phase_note)
    store_mod.save_target_state(target, state, command="recon")


def _save_indexed(target: str, runs_dir) -> RunContext:
    model = parse_target(target)
    ctx = create_run_context(command="recon", targets=[model], runs_dir=runs_dir)
    store_mod.save_target_state(
        target, SessionState(target=target), command="recon", run_context=ctx, target_model=model
    )
    return ctx


def _listed(limit: int = 50) -> set[str]:
    return {view.target for view in target_service.list_targets(limit=limit)}


def test_lists_legacy_indexed_and_mixed_targets(targets_dir, tmp_path):
    _save_legacy("legacy.example.test")
    _save_indexed("indexed.example.test", tmp_path / "runs")
    _save_legacy("mixed.example.test")
    _save_indexed("mixed.example.test", tmp_path / "runs")
    assert _listed() == {"legacy.example.test", "indexed.example.test", "mixed.example.test"}


def test_list_and_detail_read_the_same_state(targets_dir, tmp_path):
    _save_indexed("indexed.example.test", tmp_path / "runs")
    (view,) = target_service.list_targets()
    detail = target_service.get_target("indexed.example.test")
    assert detail is not None and detail.model_dump() == view.model_dump()


def test_corrupt_and_stale_entries_do_not_hide_other_targets(targets_dir, tmp_path):
    _save_legacy("good.example.test")
    bad = targets_dir / "corrupt"
    bad.mkdir()
    (bad / "state.json").write_text("{broken", encoding="utf-8")
    stale = targets_dir / "stale"
    stale.mkdir()
    (stale / "index.json").write_text(json.dumps({
        "raw": "stale.example.test", "run_dir": str(tmp_path / "gone"), "target_id": "t1",
    }), encoding="utf-8")
    assert _listed() == {"good.example.test"}
    assert (bad / "state.json").read_text(encoding="utf-8") == "{broken"  # left for recovery


def _snapshot_ids(target: str) -> list[str]:
    return [item["snapshot_id"] for item in store_mod.list_target_snapshots(target)]


@pytest.mark.parametrize("indexed", [False, True])
def test_rollback_keeps_newer_state_recoverable_and_updates_index(targets_dir, tmp_path, indexed):
    target = "rollback.example.test"
    if indexed:
        ctx = _save_indexed(target, tmp_path / "runs")
        first = _snapshot_ids(target)[-1]
        model = parse_target(target)
        store_mod.save_target_state(target, SessionState(target=target), command="scan",
                                    run_context=ctx, target_model=model)
    else:
        _save_legacy(target)
        first = _snapshot_ids(target)[-1]
        _save_legacy(target, "newer step")
    before = set(_snapshot_ids(target))
    current_before = store_mod.load_target_state(target)

    assert store_mod.rollback_target_state(target, first) is not None

    after = set(_snapshot_ids(target))
    (backup,) = after - before
    assert backup.endswith("_pre_rollback")
    assert store_mod.load_target_state(target, snapshot_id=backup) == current_before
    current = store_mod.load_target_state(target)
    assert current["resume_meta"]["rolled_back_to"] == first
    if indexed:
        index = json.loads((targets_dir / parse_target(target).state_key / "index.json").read_text())
        assert index["latest_snapshot_id"] == first


def test_rollback_to_unknown_snapshot_changes_nothing(targets_dir):
    _save_legacy("same.example.test")
    before = set(_snapshot_ids("same.example.test"))
    assert store_mod.rollback_target_state("same.example.test", "20990101_000000_000000_x") is None
    assert set(_snapshot_ids("same.example.test")) == before


def test_clear_removes_state_but_keeps_run_history(targets_dir, tmp_path):
    ctx = _save_indexed("clear.example.test", tmp_path / "runs")
    run_files_before = sorted(p.relative_to(ctx.run_dir) for p in ctx.run_dir.rglob("*"))
    assert store_mod.clear_target_state("clear.example.test") is True
    assert "clear.example.test" not in _listed()
    assert sorted(p.relative_to(ctx.run_dir) for p in ctx.run_dir.rglob("*")) == run_files_before
    assert store_mod.clear_target_state("clear.example.test") is False


@pytest.mark.skipif(os.name == "nt" or os.geteuid() == 0, reason="needs POSIX non-root permissions")
def test_failed_clear_is_reported_not_claimed(targets_dir):
    _save_legacy("locked.example.test")
    target_dir = targets_dir / parse_target("locked.example.test").state_key
    target_dir.chmod(0o500)
    try:
        with pytest.raises(OSError):
            store_mod.clear_target_state("locked.example.test")
    finally:
        target_dir.chmod(0o700)
    assert "locked.example.test" in _listed()
