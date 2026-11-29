"""Release gate and artifact verification (CC-003, CC-034, RT-002, RT-007)."""

from __future__ import annotations

import io
import tarfile
import zipfile
from pathlib import Path

import pytest
import yaml

from scripts import verify_dist_artifacts as vda

ROOT = Path(__file__).resolve().parents[2]
VERSION = "9.8.7"


def _metadata(version: str = VERSION, deps=("typer>=0.12", "rich", "openai", "httpx", "pydantic", "mcp<2"),
              licenses=("LICENSE", "THIRD_PARTY_NOTICES.md")) -> str:
    lines = ["Metadata-Version: 2.4", "Name: cyberclaw", f"Version: {version}"]
    lines += [f"Requires-Dist: {d}" for d in deps]
    lines += [f"License-File: {name}" for name in licenses]
    return "\n".join(lines) + "\n\n"


def _wheel(path: Path, *, version: str = VERSION, metadata: str | None = None,
           extra: dict[str, str] | None = None, drop: tuple[str, ...] = ()) -> Path:
    info = f"cyberclaw-{version}.dist-info"
    files = {name: "x" for name in vda.REQUIRED_WHEEL_FILES}
    files[f"{info}/METADATA"] = metadata or _metadata(version)
    for name in vda.REQUIRED_LICENSE_FILES:
        files[f"{info}/licenses/{name}"] = "license"
    files.update(extra or {})
    for name in drop:
        files.pop(name, None)
    wheel = path / f"cyberclaw-{version}-py3-none-any.whl"
    with zipfile.ZipFile(wheel, "w") as archive:
        for name, content in files.items():
            archive.writestr(name, content)
    return wheel


def _sdist(path: Path, *, version: str = VERSION, extra_member: tarfile.TarInfo | None = None) -> Path:
    prefix = f"cyberclaw-{version}/"
    files = {"PKG-INFO": _metadata(version), "pyproject.toml": "", "cyberclaw/__init__.py": ""}
    files.update({name: "license" for name in vda.REQUIRED_LICENSE_FILES})
    sdist = path / f"cyberclaw-{version}.tar.gz"
    with tarfile.open(sdist, "w:gz") as archive:
        for name, content in files.items():
            data = content.encode()
            info = tarfile.TarInfo(prefix + name)
            info.size = len(data)
            archive.addfile(info, io.BytesIO(data))
        if extra_member is not None:
            archive.addfile(extra_member, io.BytesIO(b""))
    return sdist


def test_valid_synthetic_artifacts_pass(tmp_path):
    vda.inspect_wheel(_wheel(tmp_path), VERSION)
    vda.inspect_sdist(_sdist(tmp_path), VERSION)


@pytest.mark.parametrize("kwargs,message", [
    ({"metadata": _metadata("0.0.1")}, "metadata version"),
    ({"metadata": _metadata(deps=("type>=0.12", "rich", "openai", "httpx", "pydantic", "mcp"))}, "typer"),
    ({"metadata": _metadata(licenses=("LICENSE",))}, "license files"),
    ({"drop": ("cyberclaw/protocol/tui-v1.schema.json",)}, "missing package files"),
    ({"extra": {"cyberclaw/.env": "SECRET=1"}}, "unexpected local file"),
    ({"extra": {"../escape.py": ""}}, "unsafe archive path"),
    ({"extra": {"cyberclaw/__pycache__/x.pyc": ""}}, "unexpected local file"),
    ({"extra": {"cyberclaw/web/frontend_dist/index.html": "<html>"}}, "without its assets"),
])
def test_bad_wheels_are_rejected(tmp_path, kwargs, message):
    with pytest.raises(vda.ArtifactError, match=message):
        vda.inspect_wheel(_wheel(tmp_path, **kwargs), VERSION)


def test_web_ui_can_be_required(tmp_path):
    with pytest.raises(vda.ArtifactError, match="production Web UI"):
        vda.inspect_wheel(_wheel(tmp_path), VERSION, require_web_ui=True)
    ui = {"cyberclaw/web/frontend_dist/index.html": "<html>",
          "cyberclaw/web/frontend_dist/assets/app.js": "x"}
    vda.inspect_wheel(_wheel(tmp_path, extra=ui), VERSION, require_web_ui=True)


def test_corrupt_wheel_is_rejected(tmp_path):
    bad = tmp_path / f"cyberclaw-{VERSION}-py3-none-any.whl"
    bad.write_bytes(b"not a zip")
    with pytest.raises(zipfile.BadZipFile):
        vda.inspect_wheel(bad, VERSION)


def test_sdist_with_link_member_is_rejected(tmp_path):
    link = tarfile.TarInfo(f"cyberclaw-{VERSION}/evil")
    link.type = tarfile.SYMTYPE
    link.linkname = "/etc/passwd"
    with pytest.raises(vda.ArtifactError, match="link member"):
        vda.inspect_sdist(_sdist(tmp_path, extra_member=link), VERSION)


def test_manifest_records_hashes_and_commit(tmp_path):
    artifacts = [_wheel(tmp_path), _sdist(tmp_path)]
    manifest = vda.write_manifest(artifacts, tmp_path, VERSION)
    import hashlib
    import json

    data = json.loads(manifest.read_text())
    assert len(data["git_commit"]) == 40
    for path in artifacts:
        assert data["artifacts"][path.name]["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()


def _workflow(name: str) -> dict:
    return yaml.safe_load((ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8"))


def test_release_publishes_only_after_the_gate_with_its_artifacts():
    release = _workflow("release.yml")
    assert release["permissions"] == {"contents": "read"}
    gate, publish = release["jobs"]["gate"], release["jobs"]["publish"]
    assert publish["needs"] == "gate"
    assert publish["permissions"] == {"contents": "write"}
    assert "permissions" not in gate
    gate_runs = " ".join(step.get("run", "") for step in gate["steps"])
    assert "release_preflight.py --build" in gate_runs
    assert 'GITHUB_REF_NAME}" = "v${version}"' in gate_runs
    publish_steps = " ".join(str(step) for step in publish["steps"])
    assert "download-artifact" in publish_steps and "SHA256SUMS.json" in publish_steps
    assert not any("build" in step.get("run", "") for step in publish["steps"])


def test_ci_is_read_only_and_runs_the_required_checks():
    ci = _workflow("ci.yml")
    assert ci["permissions"] == {"contents": "read"}
    assert all("permissions" not in job for job in ci["jobs"].values())
    text = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    for required in ("cargo clippy --locked", "cargo test --locked", "npm run build",
                     "pip-audit", "npm audit", "cargo audit"):
        assert required in text
