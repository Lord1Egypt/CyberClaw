"""Verify built CyberClaw distributions before they are released.

    python scripts/verify_dist_artifacts.py            # presence + content checks
    python scripts/verify_dist_artifacts.py --smoke    # also clean-install the wheel
    python scripts/verify_dist_artifacts.py --require-web-ui

Content checks open the wheel and sdist and confirm the metadata name and
version, the declared runtime dependencies, the license notices, required
package data, archive path safety and the absence of local/secret files. A
SHA-256 manifest tied to the current git commit is written to
``dist/SHA256SUMS.json``. ``--smoke`` installs the wheel into a fresh virtual
environment outside the checkout and runs harmless CLI commands with an
empty, temporary config directory.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from email.parser import Parser
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
DIST_DIR = ROOT / "dist"
PYPROJECT = ROOT / "pyproject.toml"
CONSTRAINTS = ROOT / "constraints" / "runtime.txt"

REQUIRED_DEPENDENCIES = ("typer", "rich", "openai", "httpx", "pydantic", "mcp")
REQUIRED_WHEEL_FILES = (
    "cyberclaw/__init__.py",
    "cyberclaw/cli/main.py",
    "cyberclaw/protocol/tui-v1.schema.json",
    "cyberclaw/web/static/index.html",
    "cyberclaw/i18n/en.json",
)
REQUIRED_LICENSE_FILES = ("LICENSE", "THIRD_PARTY_NOTICES.md")
FORBIDDEN_PARTS = (".env", ".test-tmp", "__pycache__", "node_modules", ".git", ".venv", "web_token")
WEB_UI_INDEX = "cyberclaw/web/frontend_dist/index.html"


class ArtifactError(ValueError):
    """A built distribution failed verification."""


def read_project_version() -> str:
    version_line = next(
        line for line in PYPROJECT.read_text(encoding="utf-8").splitlines()
        if line.startswith("version = ")
    )
    return version_line.split('"')[1]


def verify_dist_artifacts(dist_dir: Path = DIST_DIR, version: str | None = None) -> list[Path]:
    """Return the wheel and sdist for *version*; raise if missing or empty."""
    resolved_version = version or read_project_version()
    if not dist_dir.exists():
        raise FileNotFoundError(f"dist directory not found: {dist_dir}")

    wheel_matches = list(dist_dir.glob(f"*{resolved_version}*.whl"))
    sdist_matches = list(dist_dir.glob(f"*{resolved_version}*.tar.gz"))

    if not wheel_matches:
        raise FileNotFoundError(f"wheel artifact for version {resolved_version} not found in {dist_dir}")
    if not sdist_matches:
        raise FileNotFoundError(f"sdist artifact for version {resolved_version} not found in {dist_dir}")

    artifacts = wheel_matches + sdist_matches
    empty = [path for path in artifacts if path.stat().st_size <= 0]
    if empty:
        names = ", ".join(path.name for path in empty)
        raise ValueError(f"empty dist artifacts detected: {names}")

    return artifacts


def _check_paths(names: list[str], artifact: str) -> None:
    for name in names:
        path = PurePosixPath(name)
        if path.is_absolute() or ".." in path.parts or "\\" in name:
            raise ArtifactError(f"{artifact}: unsafe archive path {name!r}")
        if any(part in FORBIDDEN_PARTS or part.startswith(".env.") for part in path.parts):
            if not name.endswith(".env.example"):
                raise ArtifactError(f"{artifact}: unexpected local file {name!r}")


def _check_metadata(text: str, version: str, artifact: str) -> None:
    meta = Parser().parsestr(text)
    if meta["Name"] != "cyberclaw":
        raise ArtifactError(f"{artifact}: metadata name is {meta['Name']!r}")
    if meta["Version"] != version:
        raise ArtifactError(f"{artifact}: metadata version {meta['Version']} != {version}")
    requires = {
        req.split(";")[0].split("[")[0].split("<")[0].split(">")[0].split("=")[0].split("!")[0]
        .strip().lower()
        for req in meta.get_all("Requires-Dist") or []
        if "extra ==" not in req
    }
    missing = [dep for dep in REQUIRED_DEPENDENCIES if dep not in requires]
    if missing:
        raise ArtifactError(f"{artifact}: missing runtime dependencies {missing}")
    licenses = set(meta.get_all("License-File") or [])
    if not set(REQUIRED_LICENSE_FILES) <= licenses:
        raise ArtifactError(f"{artifact}: license files declared {sorted(licenses)}")


def inspect_wheel(wheel: Path, version: str, *, require_web_ui: bool = False) -> None:
    with zipfile.ZipFile(wheel) as archive:
        names = archive.namelist()
        _check_paths(names, wheel.name)
        dist_info = f"cyberclaw-{version}.dist-info"
        try:
            metadata = archive.read(f"{dist_info}/METADATA").decode("utf-8")
        except KeyError:
            raise ArtifactError(f"{wheel.name}: no {dist_info}/METADATA") from None
        _check_metadata(metadata, version, wheel.name)
        for license_file in REQUIRED_LICENSE_FILES:
            if f"{dist_info}/licenses/{license_file}" not in names:
                raise ArtifactError(f"{wheel.name}: {license_file} not bundled")
        missing = [name for name in REQUIRED_WHEEL_FILES if name not in names]
        if missing:
            raise ArtifactError(f"{wheel.name}: missing package files {missing}")
        if require_web_ui and WEB_UI_INDEX not in names:
            raise ArtifactError(f"{wheel.name}: production Web UI ({WEB_UI_INDEX}) not bundled")
        if "cyberclaw/web/frontend_dist/index.html" in names:
            assets = [n for n in names if n.startswith("cyberclaw/web/frontend_dist/assets/")]
            if not assets:
                raise ArtifactError(f"{wheel.name}: Web UI index without its assets")


def inspect_sdist(sdist: Path, version: str) -> None:
    prefix = f"cyberclaw-{version}/"
    with tarfile.open(sdist, "r:gz") as archive:
        members = archive.getmembers()
        names = [m.name for m in members]
        _check_paths(names, sdist.name)
        for member in members:
            if member.issym() or member.islnk():
                raise ArtifactError(f"{sdist.name}: link member {member.name!r}")
            if not member.name.startswith(prefix):
                raise ArtifactError(f"{sdist.name}: member outside {prefix}: {member.name!r}")
        try:
            metadata = archive.extractfile(f"{prefix}PKG-INFO").read().decode("utf-8")
        except KeyError:
            raise ArtifactError(f"{sdist.name}: no PKG-INFO") from None
        _check_metadata(metadata, version, sdist.name)
        for required in (*REQUIRED_LICENSE_FILES, "pyproject.toml", "cyberclaw/__init__.py"):
            if f"{prefix}{required}" not in names:
                raise ArtifactError(f"{sdist.name}: missing {required}")


def write_manifest(artifacts: list[Path], dist_dir: Path, version: str) -> Path:
    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True
    ).stdout.strip()
    dirty = bool(subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=no"],
        cwd=ROOT, capture_output=True, text=True,
    ).stdout.strip())
    manifest = {
        "version": version,
        "git_commit": commit,
        "git_tree_dirty": dirty,
        "artifacts": {
            path.name: {
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "bytes": path.stat().st_size,
            }
            for path in sorted(artifacts)
        },
    }
    out = dist_dir / "SHA256SUMS.json"
    out.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return out


def smoke_install(wheel: Path, version: str) -> None:
    """Install *wheel* into a throwaway venv outside the checkout and run it."""
    with tempfile.TemporaryDirectory(prefix="cyberclaw-smoke-") as tmp:
        tmp_path = Path(tmp)
        venv = tmp_path / "venv"
        subprocess.run([sys.executable, "-m", "venv", str(venv)], check=True)
        bindir = venv / ("Scripts" if os.name == "nt" else "bin")
        python = bindir / ("python.exe" if os.name == "nt" else "python")
        install = [str(python), "-m", "pip", "install", "-q", str(wheel)]
        if CONSTRAINTS.is_file():
            install += ["-c", str(CONSTRAINTS)]  # the audited dependency set
        subprocess.run(install, check=True)
        env = {
            key: value for key, value in os.environ.items()
            if not key.startswith(("CYBERCLAW_", "OPENAI_", "ANTHROPIC_", "PYTHONPATH"))
        }
        env.update({
            "HOME": str(tmp_path / "home"),
            "USERPROFILE": str(tmp_path / "home"),
            "CYBERCLAW_CONFIG_DIR": str(tmp_path / "config"),
        })
        cli = bindir / ("cyberclaw.exe" if os.name == "nt" else "cyberclaw")

        def run(*args: str) -> str:
            done = subprocess.run(
                [str(cli), *args], cwd=tmp, env=env, capture_output=True, text=True, timeout=120
            )
            if done.returncode != 0:
                raise ArtifactError(f"`cyberclaw {' '.join(args)}` failed: {done.stderr[-2000:]}")
            return done.stdout

        if version not in run("--version"):
            raise ArtifactError("installed CLI reports a different version")
        run("--help")
        run("web", "--dry-run")
        run("config", "list")
        imported = subprocess.run(
            [str(python), "-c", "import cyberclaw, typer; print(cyberclaw.__file__)"],
            cwd=tmp, env=env, capture_output=True, text=True, check=True,
        ).stdout
        if str(ROOT) in imported:
            raise ArtifactError("smoke test imported the source checkout, not the wheel")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify CyberClaw dist artifacts.")
    parser.add_argument("--dist", type=Path, default=DIST_DIR)
    parser.add_argument("--smoke", action="store_true", help="clean-install the wheel and run it")
    parser.add_argument("--require-web-ui", action="store_true",
                        help="fail unless the wheel bundles the production Web UI")
    args = parser.parse_args()

    version = read_project_version()
    artifacts = verify_dist_artifacts(args.dist, version)
    wheels = [p for p in artifacts if p.suffix == ".whl"]
    sdists = [p for p in artifacts if p.name.endswith(".tar.gz")]
    if len(wheels) != 1 or len(sdists) != 1:
        raise ArtifactError(f"expected one wheel and one sdist for {version}, found {artifacts}")
    inspect_wheel(wheels[0], version, require_web_ui=args.require_web_ui)
    inspect_sdist(sdists[0], version)
    manifest = write_manifest(artifacts, args.dist, version)
    if args.smoke:
        smoke_install(wheels[0], version)
    print("[verify-dist] artifacts:")
    for path in artifacts:
        print(f"  - {path.name}")
    print(f"[verify-dist] manifest: {manifest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
