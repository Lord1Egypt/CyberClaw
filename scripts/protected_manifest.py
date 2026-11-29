"""Protected-component integrity manifest for maintenance work.

Records SHA-256 hashes of model-facing and research-content files (skills,
prompts, role definitions, war stories, tool schemas) together with an
inventory of public identifiers (skills, built-in tools, providers, CLI
commands, Web routes, default MCP servers). Content is never copied into the
manifest, only paths, hashes and identifiers.

    python scripts/protected_manifest.py --out before.json
    python scripts/protected_manifest.py --compare before.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PROTECTED_PREFIXES = (
    "cyberclaw/skills/",
    "cyberclaw/warstories/",
    "tui/src/prompts/",
)
PROTECTED_FILES = (
    "cyberclaw/agent/prompts.py",
    "cyberclaw/agent/prompts_en.py",
    "cyberclaw/agent/prompts_zh.py",
    "cyberclaw/agent/system_prompt.py",
    "cyberclaw/agent/prompt_context.py",
    "cyberclaw/agent/roles.py",
    "cyberclaw/agent/solver.py",
    "cyberclaw/agent/skill_context.py",
    "cyberclaw/agent/kb_context.py",
    "cyberclaw/agent/experience_context.py",
    "cyberclaw/agent/ctf_mode.py",
    "cyberclaw/agent/reflexion.py",
    "cyberclaw/agent/correction_layer.py",
    "cyberclaw/agent/distiller.py",
    "cyberclaw/agent/tool_schemas.py",
    "cyberclaw/agent/subagent/integration.py",
    "cyberclaw/agent/subagent/solve.py",
    "cyberclaw/codescan/scanner.py",
    "cyberclaw/intel/remediation.py",
)


def _tracked_files() -> list[str]:
    out = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True
    ).stdout.decode("utf-8")
    return sorted(p for p in out.split("\0") if p)


def protected_paths() -> list[str]:
    return [
        p
        for p in _tracked_files()
        if p.startswith(PROTECTED_PREFIXES) or p in PROTECTED_FILES
    ]


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inventory() -> dict[str, list[str]]:
    sys.path.insert(0, str(ROOT))
    from cyberclaw.agent.tool_schemas import append_builtin_tool_schemas
    from cyberclaw.cli.main import app as cli_app
    from cyberclaw.config.schema import CyberClawConfig
    from cyberclaw.config.settings import list_providers
    from cyberclaw.skills import loader

    skills = sorted(
        f"{kind}/{p.name}"
        for kind, base in (("core", loader._CORE_SKILLS_DIR), ("specialized", loader._SPECIALIZED_SKILLS_DIR))
        for p in base.iterdir()
        if loader._is_directory_skill(p) or loader._is_flat_skill(p)
    )
    tools: list[str] = []
    append_builtin_tool_schemas(lambda schema: tools.append(schema["function"]["name"]))
    commands = sorted(
        (c.name or (c.callback.__name__ if c.callback else "")) for c in cli_app.registered_commands
    ) + sorted(f"group:{g.name}" for g in cli_app.registered_groups)
    routes: list[str] = []
    try:
        from cyberclaw.web.app import create_app

        for r in create_app().routes:
            methods = ",".join(sorted(getattr(r, "methods", None) or []))
            routes.append(f"{methods} {getattr(r, 'path', '')}".strip())
    except ImportError:
        routes.append("<web extra not installed>")
    return {
        "skills": skills,
        "builtin_tools": sorted(tools),
        "providers": sorted(p["provider"] for p in list_providers()),
        "cli_commands": commands,
        "web_routes": sorted(routes),
        "default_mcp_servers": sorted(CyberClawConfig().mcp.servers.keys()),
    }


def build() -> dict:
    files = {p: _sha256(ROOT / p) for p in protected_paths()}
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout.strip()
    return {"git_head": head, "protected_files": files, "inventory": inventory()}


def compare(before: dict, after: dict) -> list[str]:
    problems: list[str] = []
    b, a = before["protected_files"], after["protected_files"]
    for path in sorted(set(b) | set(a)):
        if path not in a:
            problems.append(f"protected file removed: {path}")
        elif path not in b:
            problems.append(f"protected file added: {path}")
        elif a[path] != b[path]:
            problems.append(f"protected file changed: {path}")
    for key in sorted(set(before["inventory"]) | set(after["inventory"])):
        old = set(before["inventory"].get(key, []))
        new = set(after["inventory"].get(key, []))
        for item in sorted(old - new):
            problems.append(f"{key} removed: {item}")
        for item in sorted(new - old):
            problems.append(f"{key} added: {item}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, help="write the manifest to this file")
    parser.add_argument("--compare", type=Path, help="compare the current tree with a saved manifest")
    args = parser.parse_args()
    current = build()
    if args.out:
        args.out.write_text(json.dumps(current, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.compare:
        problems = compare(json.loads(args.compare.read_text(encoding="utf-8")), current)
        for line in problems:
            print(line)
        print(f"{len(current['protected_files'])} protected files checked; {len(problems)} differences")
        return 1 if problems else 0
    if not args.out:
        print(json.dumps(current, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
