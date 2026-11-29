"""OBS-001: OAuth tokens are stored atomically and owner-only."""

from __future__ import annotations

import json
import os
import stat

import pytest

import cyberclaw.config.settings as settings_mod
import cyberclaw.config.token_provider as tp


@pytest.fixture
def store(monkeypatch, tmp_path):
    monkeypatch.setenv("CYBERCLAW_CONFIG_DIR", str(tmp_path))
    return tmp_path / "oauth_tokens.json"


def test_round_trip(store):
    tp.save_oauth_tokens({"access_token": "dummy-access", "refresh_token": "dummy-refresh"})
    assert tp.load_oauth_tokens()["access_token"] == "dummy-access"


@pytest.mark.skipif(os.name == "nt", reason="POSIX permission bits")
def test_file_is_owner_only(store):
    tp.save_oauth_tokens({"access_token": "dummy"})
    assert stat.S_IMODE(store.stat().st_mode) == 0o600


def test_interrupted_write_keeps_previous_tokens(store, monkeypatch):
    tp.save_oauth_tokens({"access_token": "dummy-old"})

    def broken_replace(src, dst):
        raise OSError("simulated crash")

    monkeypatch.setattr(settings_mod.os, "replace", broken_replace)
    with pytest.raises(OSError):
        tp.save_oauth_tokens({"access_token": "dummy-new"})
    assert json.loads(store.read_text())["access_token"] == "dummy-old"
    assert not [p for p in store.parent.iterdir() if p.name.endswith(".tmp")]


def test_refresh_path_does_not_deadlock(store, monkeypatch):
    """_resolve_oauth_token holds the lock while refresh saves the bundle."""
    import threading

    tp.save_oauth_tokens({"access_token": "old", "refresh_token": "dummy-refresh", "expires_at": 1})
    monkeypatch.setattr(tp, "_refresh_oauth", lambda llm, refresh: (
        tp.save_oauth_tokens({"access_token": "new", "refresh_token": refresh}) or {"access_token": "new"}))
    result = {}
    worker = threading.Thread(target=lambda: result.setdefault("token", tp._resolve_oauth_token(None)))
    worker.start()
    worker.join(5)
    assert not worker.is_alive() and result["token"] == "new"
