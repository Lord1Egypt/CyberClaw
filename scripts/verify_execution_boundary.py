#!/usr/bin/env python3
"""Mechanical execution-boundary verifier for C-1/C-2 hardening.

Scans every module under ``cyberclaw/`` for process-spawn call sites and
checks each against a reviewed allowlist. Any *new* spawn site must be
added to the allowlist together with an owner and a purpose statement —
the script exits 1 otherwise, so review of new execution paths cannot be
skipped silently.

This is an architectural regression alarm, not a sandbox: it documents and
freezes the current attack surface. The model-reachable sites listed here
(shell_command / python_execute / PHP diff probe / generated-PoC verifier)
are the exact paths the ExecutionGate must cover.

What a green result does NOT show (it is static, AST-based):
- spawns reached through dynamic dispatch (getattr, importlib, eval), or
  inside third-party packages and MCP servers, which run as separate
  processes outside this scan;
- anything the code given to python_execute or shell_command does at
  runtime: those are approval-gated, not sandboxed;
- that the ExecutionGate is actually consulted on each path; that is covered
  by the runtime tests in tests/security/.
Entries are keyed by file and line, so a moved call site must be re-checked
and its key updated in the same change.

Usage:
    python scripts/verify_execution_boundary.py            # scan cyberclaw/
    python scripts/verify_execution_boundary.py --json     # machine output
"""

from __future__ import annotations

import argparse
import ast
import json
import sys
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCAN_ROOT = REPO_ROOT / "cyberclaw"

# Callables that create (or can create) an OS process.
_SPAWN_CALLS = {
    # subprocess module
    "subprocess.run",
    "subprocess.Popen",
    "subprocess.call",
    "subprocess.check_call",
    "subprocess.check_output",
    "subprocess.getoutput",
    "subprocess.getstatusoutput",
    # os family
    "os.system",
    "os.popen",
    "os.exec",
    "os.execv",
    "os.execve",
    "os.execvp",
    "os.execvpe",
    "os.execl",
    "os.execle",
    "os.execlp",
    "os.execlpe",
    "os.spawnl",
    "os.spawnle",
    "os.spawnlp",
    "os.spawnlpe",
    "os.spawnv",
    "os.spawnve",
    "os.spawnvp",
    "os.spawnvpe",
    "os.posix_spawn",
    "os.posix_spawnp",
    # asyncio / multiprocessing / pty
    "asyncio.create_subprocess_exec",
    "asyncio.create_subprocess_shell",
    "multiprocessing.Process",
    "pty.spawn",
    "pty.fork",
}

# Reviewed baseline, keyed by exact ``file:line:call`` so adding another spawn
# to an already-reviewed file still fails CI and requires an owner decision.
# "model-reachable" sites are exactly those the ExecutionGate must gate;
# "operator control plane" sites run fixed commands chosen by the local
# operator (doctor probes, TUI launcher).
ALLOWED_SPAWN_SITES: dict[str, str] = {
    "cyberclaw/agent/builtin_tools.py:434:subprocess.Popen": (
        "shared gated process runner for shell/python/PHP execution"
    ),
    "cyberclaw/agent/builtin_tools.py:619:subprocess.run": (
        "fixed Windows taskkill fallback for the gated process runner"
    ),
    "cyberclaw/agent/builtin_tools.py:1615:subprocess.run": (
        "fixed Windows nmap path lookup"
    ),
    "cyberclaw/agent/builtin_tools.py:1694:subprocess.run": (
        "structured argv nmap execution constrained by the nmap tool schema"
    ),
    "cyberclaw/agent/builtin_tools.py:1702:subprocess.run": (
        "structured argv non-privileged nmap retry"
    ),
    "cyberclaw/report/verifier.py:487:subprocess.run": (
        "generated-PoC verification after synchronous ExecutionGate approval"
    ),
    "cyberclaw/cli/tui.py:499:subprocess.call": (
        "operator control plane: native TUI binary launcher"
    ),
    "cyberclaw/cli/tui.py:1761:subprocess.run": (
        "operator control plane: fixed version diagnostic"
    ),
    "cyberclaw/cli/tui.py:2647:subprocess.run": (
        "operator control plane: Windows Get-Clipboard via powershell for /config paste"
    ),
    "cyberclaw/cli/tui.py:2683:subprocess.run": (
        "operator control plane: Unix pbpaste/wl-paste/xclip/xsel for /config paste"
    ),
    "cyberclaw/cli/main.py:2738:subprocess.run": (
        "operator control plane: fixed Node.js version diagnostic"
    ),
    # First-run setup wizard (merged from dev): operator-driven fixed argv
    # probes/installers; never model-reachable.
    "cyberclaw/cli/wizard.py:100:os.system": (
        "operator control plane: Windows terminal clear (cls)"
    ),
    "cyberclaw/cli/wizard.py:102:os.system": (
        "operator control plane: POSIX terminal clear (clear)"
    ),
    "cyberclaw/cli/wizard.py:300:subprocess.run": (
        "fixed java -version probe during wizard Java detection"
    ),
    "cyberclaw/cli/wizard.py:360:subprocess.run": (
        "fixed winget install of Temurin JDK 17 package on user confirm"
    ),
    "cyberclaw/cli/wizard.py:877:subprocess.run": (
        "git clone of the constant PortSwigger mcp-server repo"
    ),
    "cyberclaw/cli/wizard.py:912:subprocess.run": (
        "gradlew embedProxyJar in the cloned constant repo (Windows shell)"
    ),
    "cyberclaw/cli/wizard.py:922:subprocess.run": (
        "gradlew embedProxyJar in the cloned constant repo (POSIX argv)"
    ),
    "cyberclaw/cli/wizard.py:1085:subprocess.Popen": (
        "launch local Chrome with fixed argv for remote debugging"
    ),
    "cyberclaw/cli/wizard.py:1104:subprocess.Popen": (
        "macOS open-URL launcher with fixed argv"
    ),
    "cyberclaw/cli/wizard.py:1106:subprocess.Popen": (
        "Linux xdg-open URL launcher with fixed argv"
    ),
    "cyberclaw/cli/wizard.py:1116:subprocess.Popen": (
        "macOS open-path launcher with fixed argv"
    ),
    "cyberclaw/cli/wizard.py:1118:subprocess.Popen": (
        "Linux xdg-open path launcher with fixed argv"
    ),
    "cyberclaw/agent/network_scan.py:452:subprocess.run": (
        "fixed local wireless-interface diagnostic"
    ),
    "cyberclaw/agent/network_scan.py:493:subprocess.run": (
        "fixed local IPv4-interface diagnostic"
    ),
}


@dataclass(frozen=True)
class SpawnSite:
    file: str
    line: int
    call: str

    def key(self) -> str:
        return f"{self.file}:{self.line}:{self.call}"

    def as_dict(self) -> dict[str, object]:
        return {"file": self.file, "line": self.line, "call": self.call}


def _dotted_name(node: ast.AST) -> str | None:
    """Return 'a.b.c' for a pure attribute/name chain, else None."""
    parts: list[str] = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
        return ".".join(reversed(parts))
    return None


def _call_target(call: ast.Call) -> str | None:
    name = _dotted_name(call.func)
    if name is None:
        return None
    if name in _SPAWN_CALLS:
        return name
    # subprocess.getoutput("cmd") style is covered above; os.spawn* variants
    # with suffixes we did not enumerate still end in "spawn" via os.
    if name.startswith(("os.exec", "os.spawn")):
        return name
    return None


def scan_file(path: Path) -> list[SpawnSite]:
    # utf-8-sig accepts the BOM present in a few legacy modules. Real parse or
    # decode errors must fail CI rather than silently hiding every spawn in the
    # affected file.
    tree = ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
    rel = path.relative_to(REPO_ROOT).as_posix()
    sites: list[SpawnSite] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            target = _call_target(node)
            if target is not None:
                sites.append(SpawnSite(file=rel, line=node.lineno, call=target))
    return sites


def scan_tree() -> list[SpawnSite]:
    all_sites: list[SpawnSite] = []
    for path in sorted(SCAN_ROOT.rglob("*.py")):
        if "__pycache__" in path.parts:
            continue
        all_sites.extend(scan_file(path))
    return all_sites


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit JSON report")
    args = parser.parse_args()

    sites = scan_tree()
    violations = [s for s in sites if s.key() not in ALLOWED_SPAWN_SITES]

    if args.json:
        print(
            json.dumps(
                {
                    "ok": not violations,
                    "reviewed_sites": [
                        {**s.as_dict(), "purpose": ALLOWED_SPAWN_SITES[s.key()]}
                        for s in sites
                        if s.key() in ALLOWED_SPAWN_SITES
                    ],
                    "violations": [s.as_dict() for s in violations],
                    "allowlist": ALLOWED_SPAWN_SITES,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0 if not violations else 1

    if violations:
        print("execution-boundary check FAILED — unreviewed spawn sites:\n")
        for v in violations:
            print(f"  {v.file}:{v.line}  {v.call}()")
        print(
            "\nEvery new process-spawn call site must be reviewed and added to\n"
            "ALLOWED_SPAWN_SITES in scripts/verify_execution_boundary.py with an\n"
            "owner/purpose note before it can merge.\n"
        )
        return 1

    print(
        f"execution-boundary OK — {len(sites)} spawn site(s), "
        f"all inside the reviewed allowlist."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
