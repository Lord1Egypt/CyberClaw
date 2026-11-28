"""Agent-facing traffic tools (in-process builtins).

``traffic_list`` / ``traffic_view`` / ``traffic_repeat`` / ``traffic_sitemap``
read and write the in-sandbox store directly — no MCP round-trip. They return
agent-readable strings (like ``python_execute``), with ``request_id`` surfaced
so the model can chain list → view → repeat and cite a capture in a finding.
"""

from __future__ import annotations

from typing import Any

from cyberclaw.traffic.replay import ReplayError, replay_request
from cyberclaw.traffic.store import TrafficStore

TRAFFIC_TOOL_NAMES = frozenset(
    {"traffic_list", "traffic_view", "traffic_repeat", "traffic_sitemap"}
)

_MAX_BLOB_CHARS = 4000


def traffic_tool_schemas() -> list[dict[str, Any]]:
    return [
        {
            "type": "function",
            "function": {
                "name": "traffic_list",
                "description": (
                    "List the HTTP requests/responses captured during this run (from a proxy, browser, or manual replay)."
                    "Used to view traffic indices and filter by method, host, status code, or source."
                    "and obtain the `request_id` so that it can be referenced by `traffic_view` / `traffic_repeat`."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "method": {"type": "string", "description": "Filter based on HTTP methods, such as GET/POST."},
                        "host": {"type": "string", "description": "Filter by host name, such as app.test."},
                        "status": {"type": "integer", "description": "Filter by response status code, such as 200."},
                        "source": {
                            "type": "string",
                            "description": "Filter by source: proxy/browser/manual-replay",
                        },
                        "limit": {"type": "integer", "description": "Maximum number of records to return (default: 50)"},
                    },
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "traffic_view",
                "description": (
                    "View the original request and response packets for a specific captured request (identified by the `request_id`)."
                    "It is used to confirm vulnerability evidence, extract response details, and serve as the discovered http_capture evidence."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "request_id": {"type": "string", "description": "The request_id returned by traffic_list"}
                    },
                    "required": ["request_id"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "traffic_repeat",
                "description": (
                    "Replay a previously captured request; the method, URL, headers, and body can be overridden to verify vulnerabilities."
                    "Modify the parameters to test or compare differences in the responses. The replay results will be recorded in the traffic storage with the tag `source=manual-replay`."
                    "and return a new `request_id`."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "request_id": {"type": "string", "description": "The original request_id to be replayed"},
                        "method": {"type": "string", "description": "Covered HTTP methods (optional)"},
                        "url": {"type": "string", "description": "Coverage Request URL (optional)"},
                        "headers": {
                            "type": "object",
                            "description": "Override/add request headers (a value of null indicates that the header should be removed)",
                        },
                        "body": {"type": "string", "description": "Request body coverage (optional)"},
                    },
                    "required": ["request_id"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "traffic_sitemap",
                "description": (
                    "View the sitemap of the sites crawled during this run: group by host, and display the paths, methods, and number of hits."
                    "Used to quickly gain an understanding of the target attack surface and the endpoints already covered."
                ),
                "parameters": {"type": "object", "properties": {}},
            },
        },
    ]


def traffic_list(
    store: TrafficStore,
    *,
    method: str | None = None,
    host: str | None = None,
    status: int | None = None,
    source: str | None = None,
    limit: int = 50,
) -> str:
    rows = store.entries()
    if method:
        rows = [r for r in rows if str(r.get("method", "")).upper() == method.upper()]
    if host:
        rows = [r for r in rows if host.lower() in str(r.get("host", "")).lower()]
    if status is not None:
        rows = [r for r in rows if int(r.get("status", 0)) == int(status)]
    if source:
        rows = [r for r in rows if str(r.get("source", "")) == source]

    total = len(rows)
    if limit and limit > 0:
        rows = rows[-limit:]
    if not rows:
        return "[traffic] No matching packet capture record found."

    lines = [f"[traffic] A total of {total} packet capture records (displaying {len(rows)} records):"]
    for r in rows:
        lines.append(
            f"  {r.get('request_id')}  {r.get('method')} {r.get('url')} "
            f"-> {r.get('status')} [{r.get('source')}] {r.get('content_length')}B"
        )
    return "\n".join(lines)


def _truncate(text: str) -> str:
    if len(text) <= _MAX_BLOB_CHARS:
        return text
    return text[:_MAX_BLOB_CHARS] + f"\n... [truncated {len(text) - _MAX_BLOB_CHARS} chars]"


def traffic_view(store: TrafficStore, request_id: str) -> str:
    view = store.view(request_id)
    if view is None:
        return f"[traffic] request_id {request_id} not found."
    parts = [
        f"[traffic] {request_id}  {view.get('method')} {view.get('url')} "
        f"-> {view.get('status')} [{view.get('source')}]",
        "── Request ──",
        _truncate(view.get("request_text", "")) or "(empty)",
    ]
    if view.get("response_text"):
        parts += ["── Response ──", _truncate(view["response_text"])]
    return "\n".join(parts)


def traffic_repeat(
    store: TrafficStore,
    request_id: str,
    overrides: dict[str, Any] | None = None,
    *,
    transport: Any | None = None,
) -> str:
    try:
        record = replay_request(store, request_id, overrides, transport=transport)
    except ReplayError as exc:
        return f"[traffic] Replay failed: {exc}"
    except Exception as exc:  # network / transport errors
        return f"[traffic] Replay request failed: {exc}"
    return (
        f"[traffic] Replayed {request_id} -> New request_id={record.request_id}"
        f"({record.method} {record.url} -> {record.status}, source=manual-replay)"
    )


def traffic_sitemap(store: TrafficStore) -> str:
    sitemap = store.sitemap()
    if not sitemap:
        return "[traffic] The site map is empty (no packet captures have been collected yet)."
    lines = ["[traffic] Site Map:"]
    for host, paths in sitemap.items():
        lines.append(f"  {host}")
        for leaf in paths:
            methods = ",".join(leaf["methods"])
            lines.append(f"    [{methods}] {leaf['path']} (x{leaf['count']})")
    return "\n".join(lines)


def dispatch_traffic_tool(
    store: TrafficStore, tool_name: str, args: dict[str, Any]
) -> str:
    """Route a traffic tool call to its handler and return an agent string."""
    if tool_name == "traffic_list":
        status = args.get("status")
        return traffic_list(
            store,
            method=args.get("method"),
            host=args.get("host"),
            status=int(status) if status not in (None, "") else None,
            source=args.get("source"),
            limit=int(args.get("limit", 50) or 50),
        )
    if tool_name == "traffic_view":
        return traffic_view(store, str(args.get("request_id", "")))
    if tool_name == "traffic_repeat":
        overrides: dict[str, Any] = {}
        for key in ("method", "url", "headers", "body"):
            if key in args and args[key] is not None:
                overrides[key] = args[key]
        return traffic_repeat(store, str(args.get("request_id", "")), overrides)
    if tool_name == "traffic_sitemap":
        return traffic_sitemap(store)
    return f"[traffic] Unknown tool: {tool_name}"
