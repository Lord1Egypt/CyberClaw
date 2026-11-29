# Changelog

All notable changes to CyberClaw are documented in this file.

## [0.1.1] - unreleased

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
