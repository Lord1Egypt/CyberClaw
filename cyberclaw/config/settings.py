"""CyberClaw configuration management — load, save, and access settings."""

from __future__ import annotations

import logging
import os
import secrets
import shutil
import threading
from contextlib import contextmanager, suppress
from datetime import datetime
from pathlib import Path
from typing import Any, Iterator
from urllib.parse import urlsplit

import yaml
from pydantic import ValidationError

from .schema import (
    BUILTIN_MCP_SERVERS,
    PROVIDER_PRESETS,
    CyberClawConfig,
    LLMProvider,
    MCPServerConfig,
    MCPServersConfig,
    MCPTransportConfig,
)

logger = logging.getLogger(__name__)

_SUBAGENT_ENV_FIELDS: tuple[tuple[str, str, type], ...] = (
    ("leaf_timeout_seconds", "CYBERCLAW_SUBAGENT_LEAF_TIMEOUT_SECONDS", float),
    ("group_timeout_seconds", "CYBERCLAW_SUBAGENT_GROUP_TIMEOUT_SECONDS", float),
    (
        "finalization_timeout_seconds",
        "CYBERCLAW_SUBAGENT_FINALIZATION_TIMEOUT_SECONDS",
        float,
    ),
    ("max_background_groups", "CYBERCLAW_SUBAGENT_MAX_BACKGROUND_GROUPS", int),
    (
        "max_concurrent_leaf_total",
        "CYBERCLAW_SUBAGENT_MAX_CONCURRENT_LEAF_TOTAL",
        int,
    ),
    (
        "max_concurrent_leaf_per_group",
        "CYBERCLAW_SUBAGENT_MAX_CONCURRENT_LEAF_PER_GROUP",
        int,
    ),
    ("max_leaf_per_group", "CYBERCLAW_SUBAGENT_MAX_LEAF_PER_GROUP", int),
    ("max_waves_per_group", "CYBERCLAW_SUBAGENT_MAX_WAVES_PER_GROUP", int),
    ("max_steps_per_leaf", "CYBERCLAW_SUBAGENT_MAX_STEPS_PER_LEAF", int),
    ("leaf_max_tool_rounds", "CYBERCLAW_SUBAGENT_LEAF_MAX_TOOL_ROUNDS", int),
    ("result_max_chars", "CYBERCLAW_SUBAGENT_RESULT_MAX_CHARS", int),
    (
        "max_model_tokens_per_solve",
        "CYBERCLAW_SUBAGENT_MAX_MODEL_TOKENS_PER_SOLVE",
        int,
    ),
    (
        "max_model_tokens_per_group",
        "CYBERCLAW_SUBAGENT_MAX_MODEL_TOKENS_PER_GROUP",
        int,
    ),
    (
        "merge_max_evidence_per_group",
        "CYBERCLAW_SUBAGENT_MERGE_MAX_EVIDENCE_PER_GROUP",
        int,
    ),
)

# ── Paths ──────────────────────────────────────────────────────────

CONFIG_DIR = Path(os.environ.get("CYBERCLAW_CONFIG_DIR", str(Path.home() / ".cyberclaw")))
CONFIG_FILE = CONFIG_DIR / "config.yaml"
SESSIONS_DIR = CONFIG_DIR / "sessions"
TARGETS_DIR = CONFIG_DIR / "targets"
RUNS_DIR = CONFIG_DIR / "runs"
KB_DIR = CONFIG_DIR / "kb"
SKILLS_DIR = CONFIG_DIR / "skills"
WEB_TASKS_FILE = CONFIG_DIR / "web_tasks.json"
PYTHON_EXECUTE_AUDIT_FILE = CONFIG_DIR / "python_execute_audit.jsonl"
DEFAULT_OPENAI_USER_AGENT = "Mozilla/5.0"


def ensure_dirs() -> None:
    """Create CyberClaw config directories if they don't exist.

    New directories are private to the owner (POSIX mode 0700); existing
    directories keep the permissions the operator gave them.
    """
    for d in [CONFIG_DIR, SESSIONS_DIR, TARGETS_DIR, RUNS_DIR, KB_DIR, SKILLS_DIR]:
        d.mkdir(mode=0o700, parents=True, exist_ok=True)


def openai_default_headers() -> dict[str, str]:
    return {"User-Agent": os.environ.get("CYBERCLAW_LLM_USER_AGENT", DEFAULT_OPENAI_USER_AGENT)}


def make_openai_client(api_key: str, base_url: str, timeout: float | None = None):
    from openai import OpenAI

    kwargs: dict[str, Any] = {
        "api_key": api_key,
        "base_url": base_url,
        "default_headers": openai_default_headers(),
    }
    if timeout is not None:
        kwargs["timeout"] = timeout
    try:
        return OpenAI(**kwargs)
    except TypeError as exc:
        if "proxies" in str(exc):
            import httpx
            import openai as _openai

            raise RuntimeError(
                f"openai {_openai.__version__} is incompatible with httpx {httpx.__version__}:"
                "openai <1.55.3 will pass httpx when constructing the default HTTP client 0.28 Deleted"
                "proxies parameters. Please execute: pip install -U openai httpx"
                "(requires openai>=1.66, or lowers httpx to <0.28)"
            ) from exc
        raise


# ── Load / Save ────────────────────────────────────────────────────


def load_config() -> CyberClawConfig:
    """Load configuration from file + env vars.

    Priority: env vars > config file > built-in defaults.
    """
    ensure_dirs()

    # Start with built-in defaults + registered MCP servers
    servers: dict[str, MCPServerConfig] = {}
    for name, cfg in BUILTIN_MCP_SERVERS.items():
        servers[name] = _parse_mcp_server(name, cfg)

    config = CyberClawConfig(mcp=MCPServersConfig(servers=servers))
    file_invalid = False

    # Overlay from config file
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                raw = yaml.safe_load(f) or {}
            if not isinstance(raw, dict):
                raise ValueError("top-level value is not a mapping")
            config = _merge_config(config, raw)
        except (yaml.YAMLError, ValidationError, ValueError) as e:
            # Keep running on defaults, but never echo file contents: YAML and
            # validation errors quote the offending values, which may be keys.
            file_invalid = True
            logger.warning(
                "Ignoring invalid config file %s (%s); it will be backed up before "
                "the next save.",
                CONFIG_FILE,
                _describe_config_error(e),
            )

    config._persisted_keys = (config.llm.api_key, list(config.llm.api_keys))
    if any(config._persisted_keys) and not config.llm.api_key_origin:
        # Configs from before key binding: bind to the endpoint saved with them.
        config.llm.api_key_origin = endpoint_origin(config.llm.base_url)
    persisted = config.model_dump(mode="json")
    config = _overlay_env(config)
    config._env_overrides = _leaf_differences(persisted, config.model_dump(mode="json"))
    config._file_invalid = file_invalid

    return config


def save_config(config: CyberClawConfig) -> None:
    """Atomically save configuration to a private YAML file.

    Values that came only from ``CYBERCLAW_*`` environment variables are not
    written: an untouched override is replaced by the value the file had, so
    editing an unrelated setting cannot persist a transient credential. A file
    that failed to parse is kept as a timestamped backup instead of being lost.
    """
    ensure_dirs()
    raw = config.model_dump(mode="json")
    for path, (file_value, env_value) in config._env_overrides.items():
        if _get_path(raw, path) == env_value:
            _set_path(raw, path, file_value)
    _bind_saved_key(config, raw)
    # Remove default values to keep config clean
    _strip_defaults(raw)
    text = yaml.dump(raw, default_flow_style=False, allow_unicode=True)
    if config._file_invalid and CONFIG_FILE.exists():
        backup = CONFIG_FILE.with_name(
            f"{CONFIG_FILE.name}.invalid-{datetime.now().strftime('%Y%m%d%H%M%S')}"
            f"-{secrets.token_hex(4)}"
        )
        shutil.copyfile(CONFIG_FILE, backup)
        _restrict_file(backup)
        logger.warning("Backed up the unparseable config file to %s", backup)
        config._file_invalid = False
    write_private_text(CONFIG_FILE, text)


@contextmanager
def config_transaction() -> Iterator[CyberClawConfig]:
    """Load, let the caller modify, and save the config as one locked step.

    Concurrent writers (CLI, TUI and Web in separate processes) otherwise each
    save a stale full copy and silently drop each other's changes.
    """
    with config_lock():
        config = load_config()
        yield config
        save_config(config)


def write_private_text(path: Path, text: str) -> None:
    """Replace *path* with *text* atomically, created owner-only from the start.

    The temporary file lives in the destination directory so ``os.replace`` is
    atomic, and is opened with mode 0600 so the content is never readable by
    others even briefly. On Windows the mode only controls the read-only bit;
    access is governed by the ACL inherited from the user profile directory.
    """
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    tmp_path = path.with_name(f".{path.name}.{secrets.token_hex(8)}.tmp")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0)
    fd = os.open(tmp_path, flags, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        _restrict_file(tmp_path)
        os.replace(tmp_path, path)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise


def endpoint_origin(url: str | None) -> str:
    """``scheme://host[:port]`` of *url* (default ports dropped), or ``""``."""
    parts = urlsplit((url or "").strip())
    scheme = parts.scheme.lower()
    try:
        port = parts.port
    except ValueError:
        return ""
    if not scheme or not parts.hostname:
        return ""
    host = parts.hostname.lower()
    if ":" in host:
        host = f"[{host}]"
    default = {"http": 80, "https": 443}.get(scheme)
    return f"{scheme}://{host}" + (f":{port}" if port and port != default else "")


def _bind_saved_key(config: CyberClawConfig, raw: dict) -> None:
    """Record which endpoint a newly saved static key belongs to.

    A key that is new or changed in this save is bound to the base URL saved
    with it. A key that is kept while the provider or base URL changes keeps
    its old binding, so it is not sent to the new endpoint until confirmed.
    """
    llm = raw.setdefault("llm", {})
    keys = (llm.get("api_key", "") or "", llm.get("api_keys", []) or [])
    if not any(keys):
        llm["api_key_origin"] = ""
    elif keys != config._persisted_keys or not llm.get("api_key_origin"):
        llm["api_key_origin"] = endpoint_origin(llm.get("base_url"))
    config.llm.api_key_origin = llm["api_key_origin"]
    config._persisted_keys = keys


def _keys_from_env(config: CyberClawConfig) -> bool:
    return any(path[:2] in (("llm", "api_key"), ("llm", "api_keys")) for path in config._env_overrides)


def unconfirmed_key_message(config: CyberClawConfig) -> str:
    """Why the saved static key may not be sent to the current endpoint, or ``""``."""
    llm = config.llm
    if str(llm.auth_mode or "static").strip().lower() not in ("", "static"):
        return ""
    if not llm.primary_key() or _keys_from_env(config):
        return ""
    bound, current = llm.api_key_origin, endpoint_origin(llm.base_url)
    if not bound or bound == current:
        return ""
    return (
        f"The saved API key was confirmed for {bound}, but the endpoint is now "
        f"{current or 'not set'}. It will not be sent there until you confirm it: run "
        "`cyberclaw config confirm-key` (or use Confirm in Web Settings), or set a new key."
    )


def confirm_api_key_endpoint() -> CyberClawConfig:
    """Bind the saved static key to the currently configured endpoint."""
    with config_transaction() as config:
        config.llm.api_key_origin = endpoint_origin(config.llm.base_url)
    return config


def _saved_key_unconfirmed_for(api_key: str, base_url: str) -> bool:
    saved = load_config()
    if _keys_from_env(saved) or api_key not in (saved.llm.key_pool() or [saved.llm.api_key]):
        return False
    bound = saved.llm.api_key_origin
    return bool(bound) and bound != endpoint_origin(base_url)


def _restrict_file(path: Path) -> None:
    if os.name != "nt":
        os.chmod(path, 0o600)


_CONFIG_THREAD_LOCK = threading.RLock()


@contextmanager
def config_lock() -> Iterator[None]:
    """Hold the cross-process config lock around a load-modify-save."""
    ensure_dirs()
    with _CONFIG_THREAD_LOCK, open(CONFIG_DIR / ".config.lock", "a+b") as handle:
        handle.seek(0, os.SEEK_END)
        if handle.tell() == 0:
            handle.write(b"0")
            handle.flush()
        handle.seek(0)
        if os.name == "nt":
            import msvcrt

            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl

            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            handle.seek(0)
            if os.name == "nt":
                msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def _describe_config_error(exc: Exception) -> str:
    if isinstance(exc, ValidationError):
        locations = sorted({".".join(str(p) for p in err["loc"]) for err in exc.errors()})
        return "invalid values at: " + ", ".join(locations[:10])
    mark = getattr(exc, "problem_mark", None)
    if mark is not None:
        return f"YAML syntax error at line {mark.line + 1}, column {mark.column + 1}"
    return type(exc).__name__ if isinstance(exc, yaml.YAMLError) else str(exc)


def _leaf_differences(before: dict, after: dict, prefix: tuple = ()) -> dict:
    """Map each leaf path whose value differs to ``(before_value, after_value)``."""
    changed: dict[tuple, tuple[Any, Any]] = {}
    for key in set(before) | set(after):
        old, new = before.get(key), after.get(key)
        if isinstance(old, dict) and isinstance(new, dict):
            changed.update(_leaf_differences(old, new, prefix + (key,)))
        elif old != new:
            changed[prefix + (key,)] = (old, new)
    return changed


def _get_path(data: dict, path: tuple) -> Any:
    for key in path:
        if not isinstance(data, dict):
            return None
        data = data.get(key)
    return data


def _set_path(data: dict, path: tuple, value: Any) -> None:
    for key in path[:-1]:
        data = data.setdefault(key, {})
    if value is None:
        data.pop(path[-1], None)
    else:
        data[path[-1]] = value


def set_config_value(key: str, value: str) -> None:
    """Set a nested config value using dot notation.

    Example: set_config_value("llm.api_key", "sk-xxx")

    Supports traversal through both Pydantic model attributes *and* plain dict
    nodes (e.g. ``mcp.servers.chrome-devtools.enabled``).
    """
    with config_transaction() as config:
        _assign_config_value(config, key, value)


def _assign_config_value(config: CyberClawConfig, key: str, value: Any) -> None:
    parts = key.split(".")
    obj: Any = config
    for part in parts[:-1]:
        obj = obj[part] if isinstance(obj, dict) else getattr(obj, part)
    field_name = parts[-1]

    if isinstance(obj, dict):
        # Dict node — infer type from the existing value if present
        existing = obj.get(field_name)
        if isinstance(existing, bool):
            value = value.lower() in ("true", "1", "yes")
        elif isinstance(existing, int):
            value = int(value)
        elif isinstance(existing, float):
            value = float(value)
        obj[field_name] = value
    else:
        # Pydantic model node — use field annotation for type coercion
        model_fields = getattr(type(obj), "model_fields", {})
        if field_name in model_fields:
            field_info = model_fields[field_name]
            annotation = field_info.annotation
            if annotation is int:
                value = int(value)
            elif annotation is float:
                value = float(value)
            elif annotation is bool:
                value = value.lower() in ("true", "1", "yes")
            elif getattr(annotation, "__origin__", None) is list:
                # Accept a list as-is, or split a comma/newline-separated string.
                if isinstance(value, str):
                    value = [p.strip() for p in value.replace("\n", ",").split(",") if p.strip()]
                else:
                    value = list(value)
        setattr(obj, field_name, value)


# ── Helpers ─────────────────────────────────────────────────────────


def _parse_mcp_server(name: str, raw: dict[str, Any]) -> MCPServerConfig:
    """Parse a raw dict into MCPServerConfig."""
    transport_raw = raw.get("transport", {})
    return MCPServerConfig(
        name=raw.get("name", name),
        enabled=raw.get("enabled", True),
        priority=raw.get("priority", 1),
        description=raw.get("description", ""),
        transport=MCPTransportConfig(
            type=transport_raw.get("type", "stdio"),
            command=transport_raw.get("command"),
            args=transport_raw.get("args"),
            url=transport_raw.get("url"),
            env=transport_raw.get("env"),
            startup_timeout=transport_raw.get("startup_timeout", 30000),
            tool_timeout=transport_raw.get("tool_timeout", 300000),
        ),
    )


def _merge_config(base: CyberClawConfig, raw: dict[str, Any]) -> CyberClawConfig:
    """Merge raw dict into existing config, preserving unset defaults."""
    data = base.model_dump(mode="json")

    # Context compaction was initially exposed under solve-specific names but
    # never wired into runtime behavior. Preserve explicit legacy settings when
    # users upgrade, while allowing the new all-call-path settings to win.
    raw = dict(raw)
    raw_session = raw.get("session")
    if isinstance(raw_session, dict):
        session = dict(raw_session)
        if "context_auto_compact" not in session and "solve_auto_compact" in session:
            session["context_auto_compact"] = session["solve_auto_compact"]
        if (
            "context_compact_trigger_ratio" not in session
            and "solve_compact_trigger_ratio" in session
        ):
            session["context_compact_trigger_ratio"] = session["solve_compact_trigger_ratio"]
        raw["session"] = session

    # Deep merge
    _deep_merge(data, raw)

    return CyberClawConfig(**data)


def _deep_merge(base: dict, override: dict) -> None:
    """Recursively merge override into base (mutates base)."""
    for key, val in override.items():
        if key in base and isinstance(base[key], dict) and isinstance(val, dict):
            _deep_merge(base[key], val)
        else:
            base[key] = val


def _overlay_env(config: CyberClawConfig) -> CyberClawConfig:
    """Overlay environment variables onto config.

    Supported env vars (prefix CYBERCLAW_):
        LLM:        API_KEY, BASE_URL, MODEL, PROVIDER, MAX_TOKENS, MAX_CONTEXT_TOKENS, TEMPERATURE
        Session:    OUTPUT_DIR, AUTO_SAVE, REPORT_FORMAT, MAX_ROUNDS, SHOW_THINKING
        Safety:     PYTHON_EXECUTE_ENABLED, PYTHON_EXECUTE_RESTRICTED, PYTHON_EXECUTE_MODE,
                    PYTHON_EXECUTE_MAX_LINES, PYTHON_EXECUTE_SHOW_WARNING,
                    PYTHON_EXECUTE_MAX_OUTPUT_CHARS, PYTHON_EXECUTE_AUDIT_ENABLED
        Subagent:   ENABLED, MAX_TASKS_PER_CALL, MAX_CONCURRENT, MAX_STEPS_PER_CHILD,
                    CHILD_MAX_TOOL_ROUNDS, MAX_TOTAL_PER_SOLVE, MAX_DEPTH,
                    MERGE_MAX_EVIDENCE_PER_CHILD, RESULT_MAX_CHARS
    """
    # ── LLM ──────────────────────────────────────────────────────────
    if v := os.environ.get("CYBERCLAW_LLM_API_KEY"):
        config.llm.api_key = v
    if v := os.environ.get("CYBERCLAW_LLM_API_KEYS"):
        keys = [k.strip() for k in v.split(",") if k.strip()]
        if keys:
            config.llm.api_keys = keys
    if v := os.environ.get("CYBERCLAW_LLM_BASE_URL"):
        config.llm.base_url = v
    if v := os.environ.get("CYBERCLAW_LLM_MODEL"):
        config.llm.model = v
    if v := os.environ.get("CYBERCLAW_LLM_PROVIDER"):
        config.llm.provider = v
    if v := os.environ.get("CYBERCLAW_LLM_MAX_TOKENS"):
        with suppress(ValueError):
            config.llm.max_tokens = int(v)
    if v := os.environ.get("CYBERCLAW_LLM_MAX_CONTEXT_TOKENS"):
        with suppress(ValueError):
            config.llm.max_context_tokens = int(v)
    if v := os.environ.get("CYBERCLAW_LLM_TEMPERATURE"):
        with suppress(ValueError):
            config.llm.temperature = float(v)

    # ── LLM auth mode (static / oauth) ──────────────────────────────────
    if v := os.environ.get("CYBERCLAW_LLM_AUTH_MODE"):
        config.llm.auth_mode = v
    if v := os.environ.get("CYBERCLAW_LLM_CHATGPT_AUTO_PROXY"):
        config.llm.chatgpt_auto_proxy = v.lower() in ("1", "true", "yes", "on")

    # ── Session ──────────────────────────────────────────────────────
    if v := os.environ.get("CYBERCLAW_SESSION_OUTPUT_DIR"):
        config.session.output_dir = Path(v)
    if v := os.environ.get("CYBERCLAW_RUNS_DIR"):
        config.session.runs_dir = Path(v)
    if v := os.environ.get("CYBERCLAW_SESSION_RUNS_DIR"):
        config.session.runs_dir = Path(v)
    if v := os.environ.get("CYBERCLAW_SESSION_AUTO_SAVE"):
        config.session.auto_save = v.lower() in ("1", "true", "yes", "on")
    if v := os.environ.get("CYBERCLAW_SESSION_REPORT_FORMAT"):
        config.session.report_format = v
    if v := os.environ.get("CYBERCLAW_SESSION_MAX_ROUNDS"):
        with suppress(ValueError):
            config.session.max_rounds = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_SHOW_THINKING"):
        config.session.show_thinking = v.lower() in ("1", "true", "yes", "on")
    if v := os.environ.get("CYBERCLAW_SESSION_CONTEXT_AUTO_COMPACT"):
        config.session.context_auto_compact = v.lower() in ("1", "true", "yes", "on")
    if v := os.environ.get("CYBERCLAW_SESSION_CONTEXT_COMPACT_TRIGGER_RATIO"):
        with suppress(ValueError):
            config.session.context_compact_trigger_ratio = float(v)
    if v := os.environ.get("CYBERCLAW_SESSION_CONTEXT_COMPACT_TARGET_RATIO"):
        with suppress(ValueError):
            config.session.context_compact_target_ratio = float(v)
    if v := os.environ.get("CYBERCLAW_SESSION_CONTEXT_RECENT_MESSAGE_GROUPS"):
        with suppress(ValueError):
            config.session.context_recent_message_groups = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_CONTEXT_SUMMARY_MAX_TOKENS"):
        with suppress(ValueError):
            config.session.context_summary_max_tokens = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_CONTEXT_OUTPUT_RESERVE_TOKENS"):
        with suppress(ValueError):
            config.session.context_output_reserve_tokens = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_CONTEXT_COMPACTION_MODE"):
        config.session.context_compaction_mode = v
    if v := os.environ.get("CYBERCLAW_SESSION_CONTEXT_COMPACTION_AUDIT_ENABLED"):
        config.session.context_compaction_audit_enabled = v.lower() in ("1", "true", "yes", "on")
    if v := os.environ.get("CYBERCLAW_SESSION_REPL_PARALLEL_ENABLED"):
        config.session.repl_parallel_enabled = v.lower() in ("1", "true", "yes", "on")
    if v := os.environ.get("CYBERCLAW_SESSION_REPL_PARALLEL_AGENTS"):
        with suppress(ValueError):
            config.session.repl_parallel_agents = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_REPL_PARALLEL_DEPTH"):
        with suppress(ValueError):
            config.session.repl_parallel_depth = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_REPL_PARALLEL_WORKER_ROUNDS"):
        with suppress(ValueError):
            config.session.repl_parallel_worker_rounds = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_REPL_PARALLEL_SURFACE_LIMIT"):
        with suppress(ValueError):
            config.session.repl_parallel_surface_limit = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_STALE_ROUNDS_THRESHOLD"):
        with suppress(ValueError):
            config.session.stale_rounds_threshold = int(v)

    # ── Session: reasoning state / reflection engine / plug-in runtime ───────────────
    _truthy = ("1", "true", "yes", "on")
    if v := os.environ.get("CYBERCLAW_SESSION_REASONING_STATE_ENABLED"):
        config.session.reasoning_state_enabled = v.lower() in _truthy
    if v := os.environ.get("CYBERCLAW_SESSION_REFLEXION_ENABLED"):
        config.session.reflexion_enabled = v.lower() in _truthy
    if v := os.environ.get("CYBERCLAW_SESSION_REFLEXION_MAX_SAME_VULN_FAILS"):
        with suppress(ValueError):
            config.session.reflexion_max_same_vuln_fails = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_REFLEXION_MAX_TOTAL_NO_PROGRESS"):
        with suppress(ValueError):
            config.session.reflexion_max_total_no_progress = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_ESCALATION_MAX_LEVEL"):
        with suppress(ValueError):
            config.session.escalation_max_level = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_PLUGIN_RUNTIME_ENABLED"):
        config.session.plugin_runtime_enabled = v.lower() in _truthy
    if v := os.environ.get("CYBERCLAW_SESSION_PLUGIN_DEFAULT_TIMEOUT"):
        with suppress(ValueError):
            config.session.plugin_default_timeout = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_PLUGIN_MAX_REQUESTS_PER_TARGET"):
        with suppress(ValueError):
            config.session.plugin_max_requests_per_target = int(v)
    if v := os.environ.get("CYBERCLAW_SESSION_EVIDENCE_MIN_REPORT_LEVEL"):
        config.session.evidence_min_report_level = v

    # ── Safety ───────────────────────────────────────────────────────
    if v := os.environ.get("CYBERCLAW_SAFETY_PYTHON_EXECUTE_ENABLED"):
        config.safety.enable_python_execute = v.lower() in ("1", "true", "yes", "on")
    if v := os.environ.get("CYBERCLAW_SAFETY_PYTHON_EXECUTE_RESTRICTED"):
        config.safety.python_execute_restricted = v.lower() in ("1", "true", "yes", "on")
    if v := os.environ.get("CYBERCLAW_SAFETY_PYTHON_EXECUTE_MODE"):
        config.safety.python_execute_mode = v
    if v := os.environ.get("CYBERCLAW_SAFETY_PYTHON_EXECUTE_MAX_LINES"):
        with suppress(ValueError):
            config.safety.python_execute_max_lines = int(v)
    if v := os.environ.get("CYBERCLAW_SAFETY_PYTHON_EXECUTE_SHOW_WARNING"):
        config.safety.python_execute_show_warning = v.lower() in ("1", "true", "yes", "on")
    if v := os.environ.get("CYBERCLAW_SAFETY_PYTHON_EXECUTE_MAX_OUTPUT_CHARS"):
        with suppress(ValueError):
            config.safety.python_execute_max_output_chars = int(v)
    if v := os.environ.get("CYBERCLAW_SAFETY_PYTHON_EXECUTE_AUDIT_ENABLED"):
        config.safety.python_execute_audit_enabled = v.lower() in ("1", "true", "yes", "on")
    if v := os.environ.get("CYBERCLAW_SAFETY_PERMISSION_MODE"):
        candidate = v.strip().lower()
        if candidate in ("ask", "auto_review", "full_access"):
            config.safety.permission_mode = candidate
    if v := os.environ.get("CYBERCLAW_SAFETY_APPROVAL_TIMEOUT_SECONDS"):
        with suppress(ValueError):
            config.safety.approval_timeout_seconds = int(v)
    if v := os.environ.get("CYBERCLAW_SAFETY_TRUSTED_COMMANDS"):
        config.safety.trusted_commands = [
            item.strip() for item in v.split(",") if item.strip()
        ]

    # ── Model-driven sub-agents ──────────────────────────────────────
    if v := os.environ.get("CYBERCLAW_SUBAGENT_ENABLED"):
        config.subagent.enabled = v.lower() in ("1", "true", "yes", "on")
    for field, env_name, caster in _SUBAGENT_ENV_FIELDS:
        value = os.environ.get(env_name)
        if not value:
            continue
        try:
            setattr(config.subagent, field, caster(value))
        except (TypeError, ValueError) as exc:
            logger.warning(
                "Ignoring invalid %s=%r (%s); keeping %s=%s",
                env_name,
                value,
                exc,
                field,
                getattr(config.subagent, field),
            )
    # ── Recon: space-mapping API keys ────────────────────────────────
    # Accept both the short form (FOFA_KEY) and the prefixed form
    # (CYBERCLAW_RECON_FOFA_KEY); short form wins if both are set.
    for field, names in {
        "fofa_email": ("FOFA_EMAIL", "CYBERCLAW_RECON_FOFA_EMAIL"),
        "fofa_key": ("FOFA_KEY", "CYBERCLAW_RECON_FOFA_KEY"),
        "hunter_key": ("HUNTER_KEY", "CYBERCLAW_RECON_HUNTER_KEY"),
        "quake_key": ("QUAKE_KEY", "CYBERCLAW_RECON_QUAKE_KEY"),
        "zoomeye_key": ("ZOOMEYE_KEY", "CYBERCLAW_RECON_ZOOMEYE_KEY"),
        "shodan_key": ("SHODAN_KEY", "CYBERCLAW_RECON_SHODAN_KEY"),
        "zerozone_key": ("ZEROZONE_KEY", "CYBERCLAW_RECON_ZEROZONE_KEY"),
    }.items():
        for env_name in names:
            if v := os.environ.get(env_name):
                setattr(config.recon, field, v)
                break

    return config


def _strip_defaults(raw: dict) -> None:
    """Remove fields that match defaults to keep config file clean."""
    # Keep it simple — just strip known default values
    if raw.get("llm", {}).get("api_key") == "":
        raw["llm"].pop("api_key", None)
    if raw.get("llm", {}).get("api_keys") == []:
        raw["llm"].pop("api_keys", None)
    # website_url is preset-seeded metadata; an unset one carries no information.
    if raw.get("llm", {}).get("website_url") == "":
        raw["llm"].pop("website_url", None)
    if raw.get("llm", {}).get("api_key_origin") == "":
        raw["llm"].pop("api_key_origin", None)
    # Don't strip base_url/model if provider is set — they may be provider-specific.
    # Only strip when still at the OpenAI defaults, read from the preset so the
    # schema default and this stripper cannot drift apart.
    llm = raw.get("llm", {})
    if llm.get("provider") == LLMProvider.OPENAI.value:
        default_preset = PROVIDER_PRESETS[LLMProvider.OPENAI]
        if llm.get("base_url") == default_preset.get("base_url"):
            llm.pop("base_url", None)
        if llm.get("model") == default_preset.get("default_model"):
            llm.pop("model", None)


# ── Provider Management ─────────────────────────────────────────────


def apply_provider_preset(config: CyberClawConfig, provider_name: str) -> CyberClawConfig:
    """Apply a provider preset, auto-filling base_url and model.

    Only fills fields that haven't been explicitly changed from the previous
    provider's defaults. This way, if the user manually set a model, we don't
    overwrite it unless the provider itself changed.
    """
    # Resolve provider enum
    try:
        provider = LLMProvider(provider_name.lower())
    except ValueError:
        # Unknown provider — treat as custom, don't auto-fill
        config.llm.provider = provider_name
        return config

    preset = PROVIDER_PRESETS.get(provider)
    if not preset:
        return config

    old_provider = config.llm.provider
    config.llm.provider = provider.value

    # Auto-fill base_url and model only when switching providers
    # (or when they still match the old provider's defaults).
    # The outgoing provider may no longer be one this build knows — a preset can
    # be retired, and the name may also have been hand-edited — so an unknown
    # one simply has no preset to compare against.
    try:
        old_preset = PROVIDER_PRESETS.get(LLMProvider(old_provider)) if old_provider else None
    except ValueError:
        old_preset = None

    # Fill base_url: always fill from preset on provider switch
    if preset.get("base_url"):
        config.llm.base_url = preset["base_url"]

    # Fill model: fill from preset unless user has a custom model set
    # that doesn't match the old provider's default
    if old_preset and config.llm.model != old_preset.get("default_model", ""):
        # User has a custom model, keep it
        pass
    elif preset.get("default_model"):
        config.llm.model = preset["default_model"]

    # website_url is pure preset metadata with no user-customisable equivalent,
    # so it follows the preset unconditionally (``custom`` has none to offer).
    if preset.get("website_url"):
        config.llm.website_url = preset["website_url"]

    return config


def list_providers() -> list[dict[str, str]]:
    """Return all available provider presets as a list of dicts."""
    result = []
    for provider, preset in PROVIDER_PRESETS.items():
        result.append(
            {
                "provider": provider.value,
                "label": preset.get("label", provider.value),
                "base_url": preset.get("base_url", ""),
                "default_model": preset.get("default_model", ""),
                "website_url": preset.get("website_url", ""),
            }
        )
    return result


def normalize_base_url(value: str | None) -> str:
    """Validate an OpenAI-compatible HTTP(S) base URL, stripping a trailing slash.

    Mirrors the rule the Web UI applies in ``cyberclaw.web.schemas`` so both
    surfaces accept exactly the same strings; it lives here so the config layer
    keeps no dependency on the optional ``web`` extra.
    """
    if value is None:
        return ""
    normalized = value.strip().rstrip("/")
    if not normalized:
        return ""
    parsed = urlsplit(normalized)
    if parsed.scheme not in {"http", "https"}:
        raise ValueError("base_url must use http or https")
    if not parsed.netloc or not parsed.hostname:
        raise ValueError("base_url must include a host")
    if parsed.username or parsed.password:
        raise ValueError("base_url must not include credentials")
    if parsed.query or parsed.fragment:
        raise ValueError("base_url must not include query strings or fragments")
    return normalized


def provider_form_values(provider_name: str) -> dict[str, str]:
    """Field values a settings form adopts when a provider template is chosen.

    ``custom`` has no preset behind it, so it deliberately returns blanks for
    everything preset-derived — that is what clears the form for hand entry.
    """
    try:
        provider = LLMProvider(provider_name.strip().lower())
    except (AttributeError, ValueError):
        raise ValueError(f"unknown provider: {provider_name}") from None
    preset = PROVIDER_PRESETS[provider]
    return {
        "provider": provider.value,
        "website_url": preset.get("website_url", ""),
        "base_url": preset.get("base_url", ""),
        "model": preset.get("default_model", ""),
    }


def apply_llm_form(
    config: CyberClawConfig,
    *,
    provider: str,
    base_url: str,
    model: str,
    website_url: str = "",
) -> CyberClawConfig:
    """Write the LLM settings form onto *config*, validating before it lands.

    Blank fields fall back to the chosen preset so a half-filled form still
    saves; ``custom`` has no preset to fall back on and must stand alone.
    """
    try:
        resolved = LLMProvider(provider.strip().lower())
    except (AttributeError, ValueError):
        raise ValueError(f"unknown provider: {provider}") from None

    preset = PROVIDER_PRESETS[resolved]
    normalized = normalize_base_url(base_url) or preset.get("base_url", "")
    if not normalized:
        raise ValueError("a base URL is required for the custom provider")

    model_name = model.strip() or preset.get("default_model", "")
    if not model_name:
        raise ValueError("a model name is required")

    config.llm.provider = resolved.value
    config.llm.base_url = normalized
    config.llm.model = model_name
    config.llm.website_url = website_url.strip()
    return config


#: Safe, credential-free explanations for each model-listing failure category.
PROVIDER_MODEL_ERRORS: dict[str, str] = {
    "auth": "The provider rejected the API key (unauthorized or forbidden).",
    "timeout": "The provider did not answer in time.",
    "connection": "Could not connect to the provider (check the base URL and network).",
    "not_found": "The provider has no model-listing endpoint at this base URL.",
    "provider_error": "The provider returned an error.",
    "invalid_response": "The provider returned a response that is not a model list.",
    "unconfirmed": "The saved API key belongs to a different endpoint and was not sent. "
    "Confirm it first (cyberclaw config confirm-key) or enter a new key.",
}


def list_provider_models(
    base_url: str, api_key: str, timeout: float = 10.0
) -> tuple[list[str], str]:
    """Return ``(sorted model ids, error category)`` from an OpenAI-compatible API.

    The category is ``""`` on success (the list may be genuinely empty) or a
    key of :data:`PROVIDER_MODEL_ERRORS`. Exception text is never returned
    because provider errors can echo parts of the request, including keys.
    """
    if not base_url or not api_key:
        return [], ""
    if _saved_key_unconfirmed_for(api_key, base_url):
        return [], "unconfirmed"
    import openai

    try:
        client = make_openai_client(api_key=api_key, base_url=base_url, timeout=timeout)
        models_page = client.models.list()
        model_ids = [m.id for m in models_page if getattr(m, "id", None)]
    except (openai.AuthenticationError, openai.PermissionDeniedError):
        return [], "auth"
    except openai.APITimeoutError:
        return [], "timeout"
    except openai.APIConnectionError:
        return [], "connection"
    except openai.NotFoundError:
        return [], "not_found"
    except openai.APIStatusError:
        return [], "provider_error"
    except Exception:
        logger.debug("Unexpected model-list response from %s", base_url, exc_info=False)
        return [], "invalid_response"
    if not all(isinstance(m, str) for m in model_ids):
        return [], "invalid_response"
    return sorted(model_ids), ""


def fetch_provider_models(base_url: str, api_key: str, timeout: float = 10.0) -> list[str]:
    """Model ids from :func:`list_provider_models`; empty on any failure."""
    return list_provider_models(base_url, api_key, timeout)[0]


def fetch_provider_models_async(
    base_url: str,
    api_key: str,
    timeout: float = 10.0,
    on_result: Any = None,
):
    """Fetch provider models in a background thread.

    Calls ``fetch_provider_models()`` in a daemon thread.  When the
    fetch completes, *on_result* (if provided) is called with the
    model list on the **calling** thread via ``app.call_later()``-style
    scheduling — the caller is responsible for arranging thread-safe
    delivery (e.g. by passing a lambda that uses ``call_later``).

    Returns the ``Thread`` object so callers can track or join it.
    """
    import threading

    def _worker() -> None:
        models = fetch_provider_models(base_url, api_key, timeout)
        if on_result is not None:
            on_result(models)

    t = threading.Thread(target=_worker, daemon=True)
    t.start()
    return t
