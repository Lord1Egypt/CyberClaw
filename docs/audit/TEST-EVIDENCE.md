# Test evidence: CyberClaw remediation

All commands ran locally on 2026-11-29 with no live provider credentials,
against no external target, and with outbound network blocked (dead
`HTTPS_PROXY`) wherever the agent could start. Only the remediation branch
was used. Logs stay in the operator's scratch area and are not committed.

## Environment

| Item | Version |
|---|---|
| Host | Windows + WSL2 (kernel 6.18.58.1-microsoft-standard-WSL2), Ubuntu 24.04.4 |
| Python | 3.13.13 (venv); 3.10.22 and 3.12.16 in `python:*-slim` containers |
| Node / npm | 25.8.1 / 11.18.0 (Docker image uses Node 20) |
| Rust | rustc / cargo 1.98.0 |
| Docker | 29.9.3 (Docker Desktop), Compose 5.7.1 |
| Build tools | build 1.6.1, hatchling 1.33.0, ruff 0.17.6, pytest 9.2.0 |

## Commits

- Remediation base: `57b23d24b29d7af79a35e2b2440de6d56de70717` (Gitea `main` == GitHub `main`).
- Candidate commit (the gate built from it on a clean tree): `8b5fb6d84b4172b00f14844ac477be05fb906437`. The
  report commit that follows changes only `docs/audit/`, which is not part of
  either artifact.

## Results

| Check | Command | Result |
|---|---|---|
| Python baseline (before changes) | `pytest -q` | 1905 passed, 5 skipped, **14 failed** (all `test_fetch_reproduction.py`, WSL curl) |
| Python suite, 3.13 + coverage | `pytest -q --cov=cyberclaw` | **2087 passed, 5 skipped, 0 failed; coverage 77.39%** (floor 70%), measured before CC-007; the final gate run at `8b5fb6d` passed 2101 tests, 5 skipped |
| Python suite, 3.10 (container) | `pytest -q` | 2086 passed, 6 skipped, 0 failed |
| Python suite, 3.12 (container) | `pytest -q` | 2086 passed, 6 skipped, 0 failed |
| WSL curl replay (CC-038) | `pytest tests/report/test_fetch_reproduction.py` | 14 failed before, 34 passed after (real WSL2) |
| Lint | `ruff check cyberclaw tests scripts` | clean |
| Execution boundary | `scripts/verify_execution_boundary.py` | OK, 25 reviewed spawn sites (3 line keys moved with unchanged calls) |
| Rust | `cargo fmt --check`, `cargo clippy --locked --all-targets -D warnings`, `cargo test --locked` | clean, clean, 147 passed |
| Frontend | `npm ci && npm run build` (tsc -b + vite 6.4.6) | passed |
| Release gate | `scripts/release_preflight.py --build` | **all checks passed** at `8b5fb6d` |
| Artifact verification | `verify_dist_artifacts.py --require-web-ui --smoke` | passed (metadata, deps incl. typer, licenses, package data, path safety, clean install outside checkout) |
| PyPI metadata | `twine check dist/*` | PASSED (wheel, sdist) |
| Dependency audit | `pip-audit -r constraints/runtime.txt` | no known vulnerabilities |
| | `npm audit` | 0 vulnerabilities (after `npm audit fix` and vite 6.4.6) |
| | `cargo audit` | 0 vulnerabilities; 3 warnings: `paste` unmaintained, `lru` unsound x2, all via ratatui 0.29 |
| Protected manifest | `protected_manifest.py --compare` | 300 files checked; 25 changed (punctuation only, see the report); inventory: only `POST /api/logout` and `POST /api/config/confirm-key` added |

The 4 Python warnings are pre-existing: one pydantic serializer warning in a
config-panel test, and three httpx deprecation warnings in the replay test.

## GitHub Actions and native Windows (after the merge to `main`)

The owner authorized the merge; `main` was fast-forwarded on Gitea and GitHub.

| Run | Commit | Result |
|---|---|---|
| [CI 46275823614](https://github.com/Lord1Egypt/CyberClaw/actions/runs/46275823614) | `28cbe5f` | all 14 jobs passed |
| [CI 46289962800](https://github.com/Lord1Egypt/CyberClaw/actions/runs/46289962800) | `1be4dfd` | all jobs passed |
| [Release 46289971595](https://github.com/Lord1Egypt/CyberClaw/actions/runs/46289971595) | `1be4dfd` (tag `v0.1.2`) | gate passed, release created |
| [Release Preflight 46289971485](https://github.com/Lord1Egypt/CyberClaw/actions/runs/46289971485) | `1be4dfd` | passed |

Results of run 46275823614:

| Job | Result |
|---|---|
| Python 3.10, 3.11, 3.12, 3.13, 3.14 on `windows-latest` | each 2091 passed, 16 skipped (POSIX-only tests), 0 failed |
| Python 3.10, 3.11, 3.12, 3.13, 3.14 on `ubuntu-latest` | each 2100 passed, 7 skipped, 0 failed; coverage 77.13% (3.12) |
| Rust TUI on `windows-latest` and `ubuntu-latest` | fmt, clippy, 147 tests passed |
| Web build, dependency audit | passed |

The only annotations were GitHub notices that some actions still target Node.js 20.

## Release 0.1.2

Tag `v0.1.2` on `1be4dfd` (code identical to `11891af`; the tag commit only
dates the changelog). The GitHub release workflow ran the full gate and
published its own build. Those files are **byte-identical** to the local gate
build, and the same files were attached to the Gitea release.

- GitHub: https://github.com/Lord1Egypt/CyberClaw/releases/tag/v0.1.2
- Gitea: http://192.168.1.104:3001/lord1egypt/CyberClaw/releases/tag/v0.1.2

## Published release 0.1.1

The owner uploaded `cyberclaw 0.1.1` with twine. The PyPI file digests match the
gate-built files exactly (wheel `ebc42de0…bc59000`, sdist `d39928ec…a6993`), and a
clean `pip install "cyberclaw[web]==0.1.1"` from PyPI runs `--version`,
`web --dry-run` and includes the Web UI.

## Release 0.1.2 artifacts (GitHub, Gitea and PyPI)

The owner uploaded 0.1.2 to PyPI with twine. The PyPI digests match the table
below exactly, and a clean `pip install "cyberclaw[web]==0.1.2"` from PyPI
reports 0.1.2, completes `web --dry-run`, and contains the Web UI,
`LICENSE` and `THIRD_PARTY_NOTICES.md`.

Release gate at `11891af`: 2102 passed, 5 skipped; Rust 147 passed;
`twine check` PASSED.

| File | SHA-256 | Bytes |
|---|---|---|
| `cyberclaw-0.1.2-py3-none-any.whl` | `435ec0780e6c8d185f6166e5b0590ea7a66bef791ef57b1a1ac529a0c3a80c2b` | 1841169 |
| `cyberclaw-0.1.2.tar.gz` | `8352727d28f5778b94887097aafac5dd185339fd6207ba599f87bb5b860f6dcb` | 1897673 |

## Candidate artifacts 0.1.1 (published)

From `dist/SHA256SUMS.json`, built by the gate from a clean tree at `8b5fb6d`:

| File | SHA-256 | Bytes |
|---|---|---|
| `cyberclaw-0.1.1-py3-none-any.whl` | `ebc42de06a19138100be3c4ea9f23d795ae3d90c4264d9f47cd1dada6bc59000` | 1840379 |
| `cyberclaw-0.1.1.tar.gz` | `d39928ec0f661e06f004ce0d917c13af3f233981c8b3e4845eb3a49ef84a6993` | 1896348 |

GitHub's published `v0.1.0` assets (metadata only, not downloaded) were
recorded in the audit as wheel `9eb3ec59…c4f029` and sdist `330da207…7a45063c`.
The tag had been moved from `572fe93e` to `57b23d24`. Neither was changed.

## Runtime checks

| Area | How | Result |
|---|---|---|
| REPL `/help` (RT-003) | PTY session, isolated HOME/config | help panel shown; `exit` returns 0 |
| No credentials (RT-004) | PTY REPL, network blocked | immediate "No LLM API key is configured…" message, no provider call |
| Rejected key (RT-004) | local mock provider returning 401 | one request, immediate `Agent error … 401` |
| Mock-provider lifecycle (RT-005) | `tests/run/test_mock_provider_lifecycle.py` | chat, failure, Web task create/run/complete/persist/restart, cancellation: pass |
| Key bound to endpoint (CC-007) | real CLI: `config provider deepseek` keeps the key and withholds it; `config confirm-key` re-binds | pass |
| Native TUI (RT-006) | built binary in a PTY: start, resize 140x40 to 100x30, Ctrl+C | exit 0; alternate screen left, mouse capture off, bracketed paste off, cursor shown, ECHO+ICANON restored |
| Missing TUI binary | `cyberclaw tui` from the installed wheel | accurate build instructions, exit 1 |
| Installed wheel Web UI (CC-033) | `cyberclaw web` from a venv outside the checkout | React UI served (`<title>CyberClaw Web UI`), JS asset 200, no fallback page |
| KB hint (RT-001) | runtime output | `pip install cyberclaw[kb]`, no stray backslash |

## Docker checks (local image `cyberclaw-remediation:test`)

| Check | Result |
|---|---|
| Runs as uid 1000; writes to `/app` | `Permission denied` (CC-026) |
| `/data` writable and persists across containers | yes |
| cgroup limits with Compose defaults | `memory.max` 4294967296, `cpu.max` 200000/100000, `pids.max` 512 (CC-027) |
| `/api/health` / unauthenticated `/api/config` via Docker NAT | 200 / 401 |
| Web token | `/data/web_token`, mode 600, **absent from container logs** (CC-022) |
| Sign-in link from the logs | 303 + session cookie; API 200 with the session; reuse 401; cross-origin POST 403 |
| VPS network layout (CC-025) | dummy provider on an isolated network: internal-only **blocked**, with an egress network **reachable** |

## Deviation

During the first RT-004 reproduction, before outbound access was blocked,
the REPL sent one test prompt ("hello there" plus the built-in system prompt)
to `api.openai.com` with the literal key `placeholder` and received 401. No
secrets or project data were sent. It also started the chrome-devtools MCP
server via `npx`. That behavior is what RT-004 now prevents, and every later
runtime check ran with outbound access blocked.

## Not verified

- Windows file ACLs on the config directory, and interactive use of the TUI in Windows terminals
  (CI ran the Python suite and the Rust tests on Windows, not an interactive terminal).
- A clean wheel install on Windows (CI installs from the checkout).
- Real hosted LLM providers (no credentials, by design).
- Browser-level frontend behavior (no frontend test framework, OBS-006).
