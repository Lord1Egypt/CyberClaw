"""Web authentication hardening (CC-004, CC-008, CC-022)."""

from __future__ import annotations

import os
import stat

import pytest

pytest.importorskip("fastapi")
httpx = pytest.importorskip("httpx")

import cyberclaw.config.settings as settings_mod  # noqa: E402
import cyberclaw.web.auth as auth  # noqa: E402


@pytest.fixture(autouse=True)
def auth_home(monkeypatch, tmp_path):
    monkeypatch.setattr(auth, "TOKEN_DIR", tmp_path)
    monkeypatch.setattr(auth, "TOKEN_FILE", tmp_path / "web_token")
    monkeypatch.setattr(auth, "LOGIN_CODES_FILE", tmp_path / "web_login_codes.json")
    for name in ("CYBERCLAW_WEB_TRUST_LOOPBACK", "CYBERCLAW_WEB_ALLOWED_HOSTS",
                 "CYBERCLAW_WEB_SESSION_HOURS"):
        monkeypatch.delenv(name, raising=False)
    auth._SESSIONS.clear()
    yield tmp_path
    auth._SESSIONS.clear()


def test_token_lives_in_the_configured_config_dir():
    import importlib

    fresh = importlib.reload(auth)
    try:
        assert fresh.TOKEN_FILE == settings_mod.CONFIG_DIR / "web_token"
    finally:
        importlib.reload(auth)


@pytest.mark.skipif(os.name == "nt", reason="POSIX permission bits")
def test_token_file_is_owner_only(auth_home):
    auth.generate_token()
    assert stat.S_IMODE((auth_home / "web_token").stat().st_mode) == 0o600


def test_rotation_replaces_token_and_ends_sessions():
    old = auth.generate_token()
    session = auth.create_session()
    new = auth.rotate_token()
    assert new != old
    assert auth.verify_token(new) and not auth.verify_token(old)
    assert not auth.session_is_valid(session)


def test_sessions_expire(monkeypatch):
    now = [1_000_000.0]
    monkeypatch.setattr(auth.time, "time", lambda: now[0])
    session = auth.create_session()
    assert auth.session_is_valid(session)
    now[0] += auth.session_ttl_seconds() + 1
    assert not auth.session_is_valid(session)


def test_session_store_is_bounded():
    for _ in range(auth.MAX_SESSIONS + 10):
        auth.create_session()
    assert len(auth._SESSIONS) == auth.MAX_SESSIONS


def test_login_codes_are_single_use_expiring_and_hashed(monkeypatch, auth_home):
    code = auth.issue_login_code()
    assert code not in (auth_home / "web_login_codes.json").read_text(encoding="utf-8")
    assert auth.consume_login_code(code) is True
    assert auth.consume_login_code(code) is False

    now = [2_000_000.0]
    monkeypatch.setattr(auth.time, "time", lambda: now[0])
    expiring = auth.issue_login_code(ttl_seconds=60)
    now[0] += 61
    assert auth.consume_login_code(expiring) is False
    assert auth.consume_login_code("") is False


class _Req:
    class _URL:
        def __init__(self, path):
            self.path = path

    class _Client:
        def __init__(self, host):
            self.host = host

    def __init__(self, path="/api/tasks", client="127.0.0.1", headers=None, method="GET", cookies=None):
        self.url = self._URL(path)
        self.client = self._Client(client)
        self.headers = headers or {}
        self.method = method
        self.cookies = cookies or {}


async def _dispatch(request):
    async def call_next(_req):
        return "PASSED"

    result = await auth.AuthMiddleware(None).dispatch(request, call_next)
    return result if result == "PASSED" else result.status_code


@pytest.mark.parametrize("headers,expected", [
    ({"host": "127.0.0.1:7788"}, "PASSED"),
    ({"host": "localhost:7788"}, "PASSED"),
    ({"host": "[::1]:7788"}, "PASSED"),
    ({}, "PASSED"),
    ({"host": "rebind.attacker.test:7788"}, 401),
    ({"host": "127.0.0.1:7788", "x-forwarded-for": "203.0.113.9"}, 401),
    ({"host": "127.0.0.1:7788", "forwarded": "for=203.0.113.9"}, 401),
])
async def test_loopback_trust_requires_local_host_and_no_proxy(headers, expected):
    assert await _dispatch(_Req(headers=headers)) == expected


async def test_loopback_trust_can_be_disabled(monkeypatch):
    monkeypatch.setenv("CYBERCLAW_WEB_TRUST_LOOPBACK", "false")
    assert await _dispatch(_Req(headers={"host": "127.0.0.1:7788"})) == 401


@pytest.mark.parametrize("origin,expected", [
    ("http://127.0.0.1:7788", "PASSED"),
    ("http://evil.test", 403),
    ("null", 403),
])
async def test_cross_origin_writes_are_refused(origin, expected):
    request = _Req(method="POST", headers={"host": "127.0.0.1:7788", "origin": origin})
    assert await _dispatch(request) == expected


async def test_remote_client_needs_valid_credentials():
    token = auth.generate_token()
    remote = {"host": "cyberclaw.example.test"}
    assert await _dispatch(_Req(client="203.0.113.7", headers=remote)) == 401
    bad = {**remote, "Authorization": "Bearer wrong"}
    assert await _dispatch(_Req(client="203.0.113.7", headers=bad)) == 403
    good = {**remote, "Authorization": f"Bearer {token}"}
    assert await _dispatch(_Req(client="203.0.113.7", headers=good)) == "PASSED"
    cookie = {auth.SESSION_COOKIE: auth.create_session()}
    assert await _dispatch(_Req(client="203.0.113.7", headers=remote, cookies=cookie)) == "PASSED"


async def test_allowed_hosts_reject_other_host_headers(monkeypatch):
    monkeypatch.setenv("CYBERCLAW_WEB_ALLOWED_HOSTS", "cyberclaw.example.test")
    assert await _dispatch(_Req(client="203.0.113.7", headers={"host": "other.test"})) == 400
    assert await _dispatch(_Req(headers={"host": "127.0.0.1:7788"})) == "PASSED"


async def test_health_stays_public_and_minimal():
    assert await _dispatch(_Req(path="/api/health", client="203.0.113.7")) == "PASSED"


# ── End-to-end sign-in flow through the ASGI app ──────────────────────────


@pytest.fixture
def client(monkeypatch, tmp_path):
    import cyberclaw.web.app as web_app
    import cyberclaw.web.task_manager as tm

    monkeypatch.setattr(tm, "WEB_TASKS_FILE", tmp_path / "web_tasks.json")
    monkeypatch.setattr(web_app, "task_manager", tm.WebTaskManager())
    monkeypatch.setattr(web_app, "get_public_config", lambda: type(
        "V", (), {"model_dump": lambda self, mode="json": {"ok": True}})())
    app = web_app.create_app()
    # A remote browser: not loopback, so it must sign in.
    transport = httpx.ASGITransport(app=app, client=("203.0.113.7", 50000))
    return httpx.AsyncClient(transport=transport, base_url="http://cyberclaw.example.test")


async def test_login_link_creates_session_without_exposing_token(client):
    token = auth.generate_token()
    code = auth.issue_login_code()
    async with client:
        assert (await client.get("/api/config")).status_code == 401
        signed_in = await client.get(f"/?login={code}")
        assert signed_in.status_code == 303
        assert "login=" not in signed_in.headers["location"]
        set_cookie = signed_in.headers["set-cookie"]
        assert token not in set_cookie and code not in set_cookie
        assert "httponly" in set_cookie.lower() and "max-age" in set_cookie.lower()
        assert (await client.get("/api/config")).status_code == 200

        client.cookies.clear()
        reused = await client.get(f"/?login={code}")
        assert reused.status_code == 401

        token_login = await client.get(f"/?token={token}")
        assert token_login.status_code == 303
        assert (await client.get("/api/config")).status_code == 200
        assert (await client.post("/api/logout")).status_code == 200
        client.cookies.clear()
        assert (await client.get("/api/config")).status_code == 401


def test_web_startup_output_contains_no_long_lived_token(monkeypatch, auth_home):
    from typer.testing import CliRunner

    import cyberclaw.cli.main as cli_main

    uvicorn = pytest.importorskip("uvicorn")
    monkeypatch.setattr(uvicorn, "run", lambda *a, **k: None)
    token = auth.generate_token()
    result = CliRunner().invoke(
        cli_main.app, ["web", "--host", "0.0.0.0", "--port", "7788", "--allow-remote"]
    )
    assert result.exit_code == 0, result.output
    assert token not in result.output
    assert "?login=" in result.output

    link = CliRunner().invoke(cli_main.app, ["web", "--login-link"])
    assert link.exit_code == 0 and "?login=" in link.output and token not in link.output

    rotated = CliRunner().invoke(cli_main.app, ["web", "--rotate-token"])
    assert rotated.exit_code == 0
    assert not auth.verify_token(token)
