# CyberClaw Test Layout

The test directory is organized in layers according to the architecture of `cyberclaw/`; each subdirectory represents a test package (containing `__init__.py`).
Mirror the source-code package being tested. For new tests, place them in the corresponding layer to maintain a clean structure and facilitate identification and coverage assessment.

| Test Directory | Covered Source Code |
|----------|-----------|
| `tests/agent/` | `cyberclaw/agent/` — core agent, solve/team/rounds engine, tools, context, reasoning/reflection, CTF, roles, constraint strategies |
| `tests/cli/` | `cyberclaw/cli/` — CLI commands, non-interactive/headless workflows, TUI-related assertions |
| `tests/config/` | `cyberclaw/config/` — Configure the schema, settings, token provider, and domain models |
| `tests/i18n/` | `cyberclaw/i18n/` — Translation catalog consistency and phase localization |
| `tests/intel/` | `cyberclaw/intel/` — CVE / OSINT / Compliance / Topology / Remediation Recommendations |
| `tests/kb/` | `cyberclaw/kb/` — Knowledge-base retrieval and degradation fallback |
| `tests/mcp/` | `cyberclaw/mcp/` — MCP lifecycle, transmission probing, fetch cookies |
| `tests/meta/` | Project Metadata — Version Consistency, Release Workflow, Import Smoke Testing |
| `tests/plugins/` | `cyberclaw/plugins/` — Plugin Registration/Run-time/Integration/CLI |
| `tests/report/` | `cyberclaw/report/` — Report generation, PoC, validator, findings output, PDF |
| `tests/run/` | Runtime/Persistence Lifecycle — `orchestrator` / `run_context` / `target_state` / `headless` |
| `tests/skills/` | `cyberclaw/skills/` — Skill analysis, routing, flag skills |
| `tests/traffic/` | `cyberclaw/traffic/` — Traffic capture/normalization/playback/backend |
| `tests/web/` | `cyberclaw/web/` — Web UI backend, authentication, service layer |

agree on:
- Module-level i18n tests (such as `test_finding_parser_i18n`) are assigned to the corresponding layer along with their respective modules;
`tests/i18n/` Only include pure i18n content (such as directory consistency, etc.).
- Test files for each layer should be categorized according to the primary import of the module being tested.

##move

```bash
# full dose
pytest

# single layer
pytest tests/agent

# Coverage rate (opt-in; maintains normal operation at high speed)
pytest --cov=cyberclaw --cov-report=term-missing
```

The coverage configuration is specified in root `pyproject.toml`, `[tool.coverage.*]`; `fail_under = 70` is provided as
The lower bound will revert to approximately 74% currently; this level may be raised as coverage improves.
