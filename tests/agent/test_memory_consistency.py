"""Durable memory must not lose other instances' keys (CC-021)."""

from __future__ import annotations

import json
import multiprocessing
import os
import stat

import pytest

from cyberclaw.agent.memory import MemoryStore


def test_two_instances_saving_different_keys_both_survive(tmp_path):
    first = MemoryStore(store_dir=tmp_path)
    second = MemoryStore(store_dir=tmp_path)
    first.save("alpha", 1)
    second.save("beta", 2)
    reloaded = MemoryStore(store_dir=tmp_path)
    assert reloaded.retrieve("alpha") == 1
    assert reloaded.retrieve("beta") == 2


def test_delete_in_one_instance_does_not_drop_keys_from_another(tmp_path):
    first = MemoryStore(store_dir=tmp_path)
    second = MemoryStore(store_dir=tmp_path)
    first.save("keep", "x")
    second.save("remove", "y")
    first.delete("remove")
    assert set(MemoryStore(store_dir=tmp_path).list_keys()) == {"keep"}


def test_corrupt_store_is_preserved_before_overwrite(tmp_path):
    (tmp_path / "long_term.json").write_text("{not json", encoding="utf-8")
    store = MemoryStore(store_dir=tmp_path)
    assert store.list_keys() == []
    store.save("fresh", True)
    corrupt = list(tmp_path.glob("long_term.corrupt-*.json"))
    assert len(corrupt) == 1
    assert corrupt[0].read_text(encoding="utf-8") == "{not json"
    assert json.loads((tmp_path / "long_term.json").read_text())["fresh"]["value"] is True


@pytest.mark.skipif(os.name == "nt", reason="POSIX permission bits")
def test_store_file_is_private(tmp_path):
    MemoryStore(store_dir=tmp_path).save("k", "v")
    assert stat.S_IMODE((tmp_path / "long_term.json").stat().st_mode) == 0o600


def _writer(store_dir: str, prefix: str, count: int) -> None:
    from pathlib import Path

    store = MemoryStore(store_dir=Path(store_dir))
    for i in range(count):
        store.save(f"{prefix}-{i}", i)


def test_concurrent_processes_do_not_lose_updates(tmp_path):
    ctx = multiprocessing.get_context("spawn")
    procs = [ctx.Process(target=_writer, args=(str(tmp_path), f"p{n}", 15)) for n in range(3)]
    for proc in procs:
        proc.start()
    for proc in procs:
        proc.join(60)
        assert proc.exitcode == 0
    keys = set(MemoryStore(store_dir=tmp_path).list_keys())
    assert keys == {f"p{n}-{i}" for n in range(3) for i in range(15)}
