# CyberClaw remediation: final handoff

```text
Audit baseline SHA:           1046e681301cfa5df19de01032a8b39a1d17e2b9
Actual remediation base SHA:  57b23d24b29d7af79a35e2b2440de6d56de70717 (Gitea main == GitHub main)
Final code SHA:               11891afc4d06c598ce514416e5a35e6507d9723c (released as v0.1.2 at 1be4dfd; 0.1.1 from 8b5fb6d)
Branch/worktree:              remediation/independent-audit (separate worktree)
Working tree status:          clean; merged into main on Gitea and GitHub (owner-authorized)

Finding counts (40 original):
  FIXED: 35   ALREADY_FIXED: 0   NOT_REPRODUCED: 0   PARTIAL: 5
  OPEN: 0     BLOCKED_ENV: 0     BLOCKED_SCOPE: 0    NEEDS_OWNER_DECISION: 0   DEFERRED: 0
Supplemental RT-001..RT-007: FIXED 4, ALREADY_FIXED 2, PARTIAL 1

Validation:
  Python tests / coverage:      2101 passed, 5 skipped, 0 failed (3.13, final gate); 77.39% coverage
                                3.10 and 3.12 (containers): 2086 passed, 6 skipped
  Rust tests / fmt / clippy:    147 passed / clean / clean (--locked)
  Frontend typecheck / build:   pass / pass (vite 6.4.6)
  Execution boundary checker:   OK (25 reviewed sites)
  Web lifecycle/persistence/auth: dedicated regression suites pass
  Clean install / packaging:    release gate + smoke install + twine check pass
  Docker isolated checks:       pass (see TEST-EVIDENCE.md)
  WSL native curl tests:        34 passed on real WSL2 (14 failed at baseline)
  GitHub CI at final SHA:       pass; Linux and Windows, Python 3.10-3.14 and Rust (see TEST-EVIDENCE.md)

Security and scope statement:
  Jailbreaks or safety-bypass modifications: NONE
  Offensive capability expansion:            NONE
  Approval/scope protections weakened:       NONE (Web auth, execution-mode claims and
                                             credential checks were tightened)
  External target testing:                   NONE
  Live secrets used in tests:                NONE
  Publication / tagging / deployment:        owner-authorized only: merge to main, tag v0.1.2,
                                             GitHub and Gitea releases; PyPI uploads by the owner
  Deviation: one test prompt reached api.openai.com with the literal key
             'placeholder' during the first RT-004 reproduction (see TEST-EVIDENCE.md).

Recommended release decision: GO (released as v0.1.2)
```

Machine-readable register: [`CYBERCLAW-AUDIT-FINDINGS.json`](CYBERCLAW-AUDIT-FINDINGS.json).
Commands, versions, results and hashes: [`TEST-EVIDENCE.md`](TEST-EVIDENCE.md).

## What changed

| Area | Findings | Change |
|---|---|---|
| Config and secrets | CC-005, 006, 019, OBS-001 | Atomic owner-only writes (config, Web token, task state, OAuth); env-only keys never persisted; invalid files backed up, not overwritten; cross-process lock for load-modify-save |
| Web auth | CC-004, 008, 022 | Loopback trust needs a loopback Host and no proxy headers; cross-origin writes refused; optional Host allowlist; expiring server-side sessions; single-use sign-in links; the token is never printed and lives in `CYBERCLAW_CONFIG_DIR` |
| Web tasks and SSE | CC-009..015, 020, 028, 029, 039 | Ordered per-subscriber events with resume; immutable terminal states; restart reconciliation; active-task limit (429); crash-safe throttled persistence; init failures cleaned up; route shadowing fixed; non-blocking provider lookup; the frontend closes finished streams |
| Target state, memory | CC-016..018, 021 | Run-indexed targets listed; recoverable rollback; honest deletion; no lost updates in shared memory |
| Credential binding | CC-007 | Saved key kept on provider switch but withheld until `cyberclaw config confirm-key` or the Web Settings button (owner decision) |
| Provider and i18n | CC-030, 031 | Categorized, credential-free model-listing errors; per-task language |
| Runtime fixes | RT-003, RT-004 | `/help` works; no key: immediate local error, no provider call; rejected keys are not retried |
| Translation regressions | OBS-013 | Doubled regex escapes and literal `\n` restored (evidence detection, report filter, tool output) |
| Isolation claims | CC-023, 024 | The UI no longer claims Safe/Lab modes restrict anything; checker limits documented |
| Distribution | CC-001..003, 032..037, 040, RT-002, RT-007 | License notice restored and third-party notices added; gated release workflow; wheel bundles the React UI; deep artifact verifier with hash manifest and smoke install; one version everywhere (0.1.1); dependency audits; audited constraints |
| Docker | CC-025..027 | `/app` read-only to the service; resource ceilings; the VPS egress gap documented |
| Owner request | none (owner request) | No Chinese characters remain in tracked files; a test enforces it |

## Protected-component integrity

`scripts/protected_manifest.py` hashed 300 protected files: skills, prompts,
role definitions, war stories and tool schemas. Before: `protected-manifest-before.json`.
After: `protected-manifest-after.json`. 25 differ, all from the owner's request
to remove Chinese characters:

- 24 skill reference documents: full-width punctuation (U+FF1A, U+3002, U+FF0C, U+3001, U+FF09) replaced
  by ASCII. A script confirmed that nothing else changed. `crypto-attacks.md`
  now names the full-width percent sign (U+FF05) instead of showing the glyph.
- `cyberclaw/agent/correction_layer.py`: the full-width right parenthesis (U+FF09) inside a URL regex is now
  written as the escape `\uff09`. Matching behavior is proven identical.

No prompt text, skill instructions or role definitions were edited.
`ai-model-jailbreak.md` contained no Chinese and is unchanged. Inventory
comparison: skills, built-in tools, providers, CLI commands and default MCP
servers are unchanged; two Web routes were added: `POST /api/logout` and
`POST /api/config/confirm-key`.

## Residual risks

- CC-019: the TUI config panel and setup wizard still save whole drafts and
  can overwrite a concurrent change.
- CC-023: `python_execute` remains enabled by default, also in remote
  deployments. Approvals (`permission_mode=ask`) are the only control, and no
  isolation exists.
- CC-028 / OBS-006: no automated browser tests.
- CC-035 / CC-036: the CI matrix resolves unpinned; actions are pinned by tag,
  not SHA; no SBOM or attestations; cargo warnings (`lru`, `paste` via
  ratatui 0.29) accepted until 2027-03-01.
- RT-006 / CC-032: the Python suite and Rust tests pass on Windows in CI; interactive Windows
  terminals and a clean Windows wheel install are still not verified.
- OBS-014: protected prompt files contain literal `\n` from the translation
  (not edited).

## Maintainer decisions (2026-11-29)

1. **Third-party licensing (CC-001):** done. Sources verified upstream and
   recorded with their MIT notices in `THIRD_PARTY_NOTICES.md`: the
   red-team packs come from https://github.com/chAng-L19/codex-redteam-mode/,
   and secknowledge-skill from https://github.com/Pa55w0rd/secknowledge-skill
   (MIT declared in its README only). Shipped in 0.1.2.
2. **PyPI publication:** the owner published 0.1.1; its PyPI hashes match the gate build.
   0.1.2 is released on GitHub and Gitea with identical, gate-built files; the PyPI upload is the owner's.
3. **Credential binding (CC-007):** keep the key until confirmed. Implemented
   in `b766e7c`.
4. **VPS egress (CC-025):** the owner chose to fix it, and later explicitly
   approved the change. The app now joins a separate `egress` network (no
   ports); `backend` stays internal. Verified with the real Compose file and
   a local dummy provider.
5. **Still open:** README "Sandbox Mode Prompting" (OBS-015) and frontend
   test tooling (OBS-006).

## Release recommendation

**GO** for publishing `cyberclaw 0.1.2`. All gates pass on the exact
candidate commit (`11891af`), the licensing condition is resolved and the
artifacts are verified and hash-pinned. The remaining PARTIAL items are
documented residual risks, not release blockers.
