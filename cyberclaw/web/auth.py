"""Authentication for the CyberClaw Web UI.

Credentials
    * **API token** — long-lived bearer token stored owner-only in
      ``<CYBERCLAW_CONFIG_DIR>/web_token`` (``~/.cyberclaw`` by default,
      ``/data`` in the container). It is never printed; API clients read it
      from the file and send ``Authorization: Bearer <token>``.
    * **Sign-in links** — single-use codes that expire after
      ``LOGIN_CODE_TTL_SECONDS``. ``cyberclaw web`` prints one at startup and
      ``cyberclaw web --login-link`` issues another for a running server. Only
      a hash of each code is stored, in ``web_login_codes.json``.
    * **Browser sessions** — opening ``/?login=<code>`` (or ``/?token=<token>``)
      creates a random server-side session that expires after
      ``CYBERCLAW_WEB_SESSION_HOURS`` (default 12). The cookie holds only the
      session id, ``HttpOnly`` and ``SameSite=Strict``, never the API token.
      Sessions end on logout, token rotation or server restart.

A session cookie exists because the shipped browser UI cannot send a bearer
header: ``fetch`` here adds none and an SSE ``EventSource`` cannot attach one.

Local trust
    A loopback client is treated as the local operator only when the request
    also names a loopback host (defeats DNS rebinding), carries no proxy
    forwarding headers (a reverse proxy on localhost makes every remote client
    look local) and ``CYBERCLAW_WEB_TRUST_LOOPBACK`` is not disabled. State-
    changing requests whose ``Origin`` differs from their ``Host`` are refused
    regardless, so another web page cannot drive the local API from the
    operator's browser. ``CYBERCLAW_WEB_ALLOWED_HOSTS`` (comma-separated)
    restricts the accepted ``Host`` values for remote deployments.
"""

from __future__ import annotations

import hashlib
import hmac
import ipaddress
import json
import os
import secrets
import threading
import time
from pathlib import Path
from urllib.parse import urlsplit

from cyberclaw.config.settings import CONFIG_DIR, write_private_text

try:
    from starlette.middleware.base import BaseHTTPMiddleware
    from starlette.requests import Request
    from starlette.responses import JSONResponse

    _HAS_STARLETTE = True
except ImportError:  # pragma: no cover
    _HAS_STARLETTE = False

TOKEN_DIR = CONFIG_DIR
TOKEN_FILE = TOKEN_DIR / "web_token"
LOGIN_CODES_FILE = TOKEN_DIR / "web_login_codes.json"

#: Name of the session cookie that carries the browser session id.
SESSION_COOKIE = "cyberclaw_session"
LOGIN_CODE_TTL_SECONDS = 600
MAX_SESSIONS = 256
_LOOPBACK_HOST_NAMES = frozenset({"localhost", "127.0.0.1", "::1"})
_PROXY_HEADERS = ("forwarded", "x-forwarded-for", "x-forwarded-host", "x-real-ip")
_UNSAFE_METHODS = frozenset({"POST", "PUT", "PATCH", "DELETE"})

_LOCK = threading.RLock()
_SESSIONS: dict[str, float] = {}


def _truthy(name: str, default: bool) -> bool:
    value = os.environ.get(name, "").strip().lower()
    if not value:
        return default
    return value in {"1", "true", "yes", "on"}


def _token_path() -> Path:
    """Return the token file path, ensuring the parent directory exists."""
    TOKEN_DIR.mkdir(mode=0o700, parents=True, exist_ok=True)
    return TOKEN_FILE


def _read_token() -> str:
    path = _token_path()
    try:
        return path.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return ""


def generate_token() -> str:
    """Return the persisted API token, creating it owner-only if missing."""
    with _LOCK:
        existing = _read_token()
        if existing:
            return existing
        token = secrets.token_urlsafe(32)
        write_private_text(_token_path(), token)
        return token


def rotate_token() -> str:
    """Replace the API token and end every browser session."""
    with _LOCK:
        token = secrets.token_urlsafe(32)
        write_private_text(_token_path(), token)
        _SESSIONS.clear()
        return token


def verify_token(token: str) -> bool:
    """Return *True* if *token* matches the stored API token (timing-safe)."""
    stored = _read_token()
    if not stored or not token:
        return False
    return hmac.compare_digest(stored.encode("utf-8"), token.encode("utf-8"))


def session_ttl_seconds() -> int:
    try:
        hours = float(os.environ.get("CYBERCLAW_WEB_SESSION_HOURS", "12"))
    except ValueError:
        hours = 12.0
    return int(min(max(hours, 0.25), 24 * 30) * 3600)


def create_session() -> str:
    """Start a browser session and return its id."""
    now = time.time()
    with _LOCK:
        for sid, expiry in list(_SESSIONS.items()):
            if expiry <= now:
                del _SESSIONS[sid]
        while len(_SESSIONS) >= MAX_SESSIONS:
            del _SESSIONS[min(_SESSIONS, key=_SESSIONS.__getitem__)]
        session_id = secrets.token_urlsafe(32)
        _SESSIONS[session_id] = now + session_ttl_seconds()
        return session_id


def revoke_session(session_id: str) -> None:
    with _LOCK:
        _SESSIONS.pop(session_id, None)


def session_is_valid(session_id: str) -> bool:
    if not session_id:
        return False
    with _LOCK:
        expiry = _SESSIONS.get(session_id)
        if expiry is None:
            return False
        if expiry <= time.time():
            del _SESSIONS[session_id]
            return False
        return True


def _code_digest(code: str) -> str:
    return hashlib.sha256(code.encode("utf-8")).hexdigest()


def _read_login_codes() -> dict[str, float]:
    try:
        data = json.loads(LOGIN_CODES_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return {}
    if not isinstance(data, dict):
        return {}
    now = time.time()
    return {k: float(v) for k, v in data.items() if isinstance(v, (int, float)) and v > now}


def issue_login_code(ttl_seconds: int = LOGIN_CODE_TTL_SECONDS) -> str:
    """Create a single-use sign-in code; only its hash is written to disk.

    Stored on disk rather than in memory so ``cyberclaw web --login-link`` can
    issue a code for a server already running in another process.
    """
    code = secrets.token_urlsafe(24)
    with _LOCK:
        codes = _read_login_codes()
        codes[_code_digest(code)] = time.time() + ttl_seconds
        write_private_text(LOGIN_CODES_FILE, json.dumps(codes))
    return code


def consume_login_code(code: str) -> bool:
    """Return True once for a valid, unexpired code and invalidate it."""
    if not code:
        return False
    digest = _code_digest(code)
    with _LOCK:
        codes = _read_login_codes()
        match = next((k for k in codes if hmac.compare_digest(k, digest)), None)
        if match is None:
            return False
        del codes[match]
        write_private_text(LOGIN_CODES_FILE, json.dumps(codes))
        return True


def web_cookie_secure() -> bool:
    """Whether browser sessions must be limited to HTTPS connections.

    The local UI intentionally supports plain HTTP.  A reverse-proxied VPS
    deployment sets ``CYBERCLAW_WEB_COOKIE_SECURE=true`` so a copied session
    cookie cannot be replayed over HTTP.
    """
    return _truthy("CYBERCLAW_WEB_COOKIE_SECURE", False)


def attach_session_cookie(response, session_id: str, *, secure: bool | None = None) -> None:  # type: ignore[no-untyped-def]
    """Store *session_id* on the browser as an HttpOnly session cookie.

    ``SameSite=Strict`` keeps the cookie off cross-site requests, guarding
    state-changing ``/api/`` routes against CSRF.
    """
    response.set_cookie(
        SESSION_COOKIE,
        session_id,
        max_age=session_ttl_seconds(),
        httponly=True,
        samesite="strict",
        path="/",
        secure=web_cookie_secure() if secure is None else secure,
    )


def request_has_valid_session(request) -> bool:  # type: ignore[no-untyped-def]
    """Whether *request* carries a live browser session cookie."""
    return session_is_valid(request.cookies.get(SESSION_COOKIE, ""))


def _client_is_loopback(client_host: str | None) -> bool:
    """Whether a peer address is a loopback (same-machine) client."""
    if not client_host:
        return False  # unknown origin — require auth
    try:
        return ipaddress.ip_address(client_host).is_loopback
    except ValueError:
        return client_host == "localhost"


def _hostname(host_header: str) -> str:
    """Hostname part of a Host header or URL netloc, lower-cased, no port."""
    parsed = urlsplit(f"//{host_header.strip()}")
    return (parsed.hostname or "").lower()


def _allowed_hosts() -> set[str]:
    raw = os.environ.get("CYBERCLAW_WEB_ALLOWED_HOSTS", "")
    return {item.strip().lower() for item in raw.split(",") if item.strip()}


def _is_trusted_local(request) -> bool:  # type: ignore[no-untyped-def]
    if not _truthy("CYBERCLAW_WEB_TRUST_LOOPBACK", True):
        return False
    if not _client_is_loopback(request.client.host if request.client else None):
        return False
    headers = request.headers
    if any(headers.get(name) for name in _PROXY_HEADERS):
        return False
    host = headers.get("host", "")
    return not host or _hostname(host) in _LOOPBACK_HOST_NAMES


def _cross_origin_write(request) -> bool:  # type: ignore[no-untyped-def]
    if getattr(request, "method", "GET").upper() not in _UNSAFE_METHODS:
        return False
    origin = request.headers.get("origin", "")
    if not origin:
        return False  # non-browser clients send no Origin
    host = request.headers.get("host", "")
    origin_netloc = urlsplit(origin).netloc.lower()
    return origin == "null" or not host or origin_netloc != host.strip().lower()


if _HAS_STARLETTE:

    class AuthMiddleware(BaseHTTPMiddleware):  # type: ignore[no-redef]
        """Enforce host, origin and credential checks on ``/api/`` routes.

        ``/api/health`` is always exempt so that uptime probes work without
        credentials.
        """

        # Exact paths — not prefixes — so an added route like /api/healthcheck
        # or /api/health-secret is never accidentally left unauthenticated.
        _EXEMPT_PATHS: frozenset[str] = frozenset({"/api/health"})

        async def dispatch(self, request: Request, call_next):  # type: ignore[override]
            allowed = _allowed_hosts()
            host = request.headers.get("host", "")
            if allowed and host and _hostname(host) not in allowed | _LOOPBACK_HOST_NAMES:
                return JSONResponse({"detail": "Host not allowed"}, status_code=400)

            path = request.url.path
            if not path.startswith("/api/") or path in self._EXEMPT_PATHS:
                return await call_next(request)
            if _cross_origin_write(request):
                return JSONResponse({"detail": "Cross-origin request refused"}, status_code=403)
            if _is_trusted_local(request) or request_has_valid_session(request):
                return await call_next(request)

            auth_header = request.headers.get("Authorization", "")
            if not auth_header.startswith("Bearer "):
                return JSONResponse(
                    {"detail": "Missing or malformed Authorization header"},
                    status_code=401,
                )
            if not verify_token(auth_header[len("Bearer ") :]):
                return JSONResponse({"detail": "Invalid token"}, status_code=403)
            return await call_next(request)

else:  # pragma: no cover

    class AuthMiddleware:  # type: ignore[no-redef]
        """Stub raised when Starlette is not installed."""

        def __init__(self, *args, **kwargs):  # type: ignore[no-untyped-def]
            raise RuntimeError(
                "Starlette is not installed. Install the web extra: "
                "pip install cyberclaw[web]"
            )
