"""Release gate for CyberClaw: every check runs on the exact working tree.

    python scripts/release_preflight.py           # tests, lint, typecheck, Rust
    python scripts/release_preflight.py --build   # also build and verify dists

``--build`` produces the production Web UI, copies it into the package so
the wheel serves the full interface, builds into a freshly emptied ``dist/``
(no artifact from an earlier commit can be picked up), then verifies the
archives and clean-installs the wheel. Any failing step stops the gate.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"
TUI = ROOT / "tui"
PACKAGED_UI = ROOT / "cyberclaw" / "web" / "frontend_dist"


def run_step(name: str, command: list[str], cwd: Path | None = None) -> None:
    print(f"[preflight] {name}: {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=str(cwd or ROOT), check=True)


def _tool(name: str) -> str:
    found = shutil.which(name) or shutil.which(f"{name}.cmd")
    if not found:
        raise FileNotFoundError(f"{name} was not found in PATH")
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Run CyberClaw release preflight checks.")
    parser.add_argument("--build", action="store_true", help="Also build and verify dist artifacts")
    args = parser.parse_args()

    py = sys.executable
    run_step("version-check", [py, "-m", "pytest", "-q", "tests/meta/test_release.py"])
    run_step("lint", [py, "-m", "ruff", "check", "cyberclaw", "tests", "scripts"])
    run_step("execution-boundary", [py, "scripts/verify_execution_boundary.py"])
    run_step("backend-tests", [py, "-m", "pytest", "-q"])

    npm = _tool("npm")
    run_step("frontend-install", [npm, "ci", "--no-audit", "--no-fund"], cwd=FRONTEND)
    run_step("frontend-build", [npm, "run", "build"], cwd=FRONTEND)

    cargo = _tool("cargo")
    run_step("rust-fmt", [cargo, "fmt", "--", "--check"], cwd=TUI)
    run_step("rust-clippy", [cargo, "clippy", "--locked", "--all-targets", "--", "-D", "warnings"], cwd=TUI)
    run_step("rust-tests", [cargo, "test", "--locked"], cwd=TUI)

    if args.build:
        dist = ROOT / "dist"
        shutil.rmtree(dist, ignore_errors=True)
        shutil.rmtree(PACKAGED_UI, ignore_errors=True)
        shutil.copytree(FRONTEND / "dist", PACKAGED_UI)
        try:
            # Separate builds: by default the wheel is built from the sdist, which
            # (by design) does not contain the git-ignored Web UI build.
            run_step("build-sdist", [py, "-m", "build", "--sdist", "--outdir", str(dist)])
            run_step("build-wheel", [py, "-m", "build", "--wheel", "--outdir", str(dist)])
        finally:
            shutil.rmtree(PACKAGED_UI, ignore_errors=True)
        run_step("verify-dist", [py, "scripts/verify_dist_artifacts.py", "--require-web-ui", "--smoke"])
    print("[preflight] all checks passed", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
