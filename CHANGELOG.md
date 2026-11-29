# Changelog

All notable changes to CyberClaw are documented in this file.

## [0.1.2] - unreleased

- Licensing: THIRD_PARTY_NOTICES.md now carries the verified source and MIT
  notice for codex-redteam-mode (the red-team skill packs) and
  secknowledge-skill; the red-team source URL lost in translation is
  restored in `cyberclaw/skills/CODEX_REDTEAM_MODE_SOURCE.md`.
- VPS Compose: the app container gets outbound access on a separate egress
  network (no published ports).

## [0.1.1] - 2026-11-29

Engineering remediation from the independent audit; no change to skills,
prompts or agent behavior beyond punctuation in skill documents.

- Security: Web sessions use expiring server-side ids instead of the API
  token; the token is no longer printed (single-use sign-in links instead);
  loopback trust checks Host, proxy headers and Origin; config, token and
  task files are written atomically and owner-only; environment-only keys
  are no longer persisted.
- Reliability: Web task lifecycle (ordered per-subscriber events, immutable
  terminal states, restart reconciliation, active-task limit, crash-safe
  state), lost updates in shared agent memory, shadowed target routes.
- Fixes: `/help` in the REPL; no-credential runs fail immediately instead
  of calling the provider with a placeholder key; regexes and newlines
  broken by the translation; WSL curl selection in tests.
- Distribution: original MIT notice restored and third-party notices added;
  the wheel bundles the production Web UI; the release gate builds and
  verifies the exact tree, checks every component version and clean-installs
  the wheel.
- A saved API key is kept on provider switch but not sent until confirmed
  (`cyberclaw config confirm-key`).
- All Chinese characters removed from tracked files (escapes where Chinese
  input must still be recognized).

## [0.1.0] - 2026-11-28

Initial CyberClaw release.

- Rebranded and fully translated to English.
- AI-powered penetration testing CLI built on an LLM agent loop plus an MCP
  toolchain, with optional skill reference material.
- Model-led solve engine, parallel sub-agent fan-out, evidence-backed memory,
  and structured reporting with Python PoC generation.
- Interactive REPL, full-screen TUI workbench, headless run mode, and a local
  web UI.
- Built-in security knowledge base, plugin runtime, and specialized skill packs
  covering web, intranet, reverse engineering, CTF, and AI/MCP security.
