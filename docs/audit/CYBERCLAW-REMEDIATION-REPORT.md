# CyberClaw remediation: final handoff

```text
Audit baseline SHA:           1046e681301cfa5df19de01032a8b39a1d17e2b9
Actual remediation base SHA:  57b23d24b29d7af79a35e2b2440de6d56de70717 (Gitea main == GitHub main)
Final code SHA (candidate):   12391e813b17b9058f5621d77998894c60ae265e
Branch/worktree:              remediation/independent-audit (separate worktree)
Working tree status:          clean after the report commit

Finding counts (40 original):
  FIXED: 32   ALREADY_FIXED: 0   NOT_REPRODUCED: 0   PARTIAL: 6
  OPEN: 0     BLOCKED_ENV: 0     BLOCKED_SCOPE: 0    NEEDS_OWNER_DECISION: 2   DEFERRED: 0
Supplemental RT-001..RT-007: FIXED 4, ALREADY_FIXED 2, PARTIAL 1

Validation:
  Python tests / coverage:      2087 passed, 5 skipped, 0 failed (3.13); 77.39% coverage
                                3.10 and 3.12 (containers): 2086 passed, 6 skipped
  Rust tests / fmt / clippy:    147 passed / clean / clean (--locked)
  Frontend typecheck / build:   pass / pass (vite 6.4.6)
  Execution boundary checker:   OK (25 reviewed sites)
  Web lifecycle/persistence/auth: dedicated regression suites pass
  Clean install / packaging:    release gate + smoke install + twine check pass
  Docker isolated checks:       pass (see TEST-EVIDENCE.md)
  WSL native curl tests:        34 passed on real WSL2 (14 failed at baseline)
  CI at exact final SHA:        not run (no push to GitHub)

Security and scope statement:
  Jailbreaks or safety-bypass modifications: NONE
  Offensive capability expansion:            NONE
  Approval/scope protections weakened:       NONE (Web auth, execution-mode claims and
                                             credential checks were tightened)
  External target testing:                   NONE
  Live secrets used in tests:                NONE
  Publication / tagging / deployment:        NONE (branch pushed to private Gitea only)
  Deviation: one test prompt reached api.openai.com with the literal key
             'placeholder' during the first RT-004 reproduction (see TEST-EVIDENCE.md).

Recommended release decision: CONDITIONAL GO (see the end of this report)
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
servers are unchanged; the one added Web route is `POST /api/logout`.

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
- RT-006 / CC-032: Windows terminals and Windows clean install not verified.
- OBS-014: protected prompt files contain literal `\n` from the translation
  (not edited).

## Decisions for the maintainer

1. **Third-party licensing (CC-001), release blocker for the affected
   material.** Identify the upstream repository and license of the imported
   `redteam-*` skill packs (`cyberclaw/skills/CODEX_REDTEAM_MODE_SOURCE.md`
   names only `github.com`), and copy the upstream copyright line for
   `secknowledge-skill` into `THIRD_PARTY_NOTICES.md`.
2. **Credential binding (CC-007):** clear stored keys when the provider
   endpoint changes, or add a credential-origin field with confirmation.
3. **VPS egress (CC-025):** open egress for the app container, or an egress
   proxy with an allowlist of provider hosts.
4. **README "Sandbox Mode Prompting" (OBS-015):** this advertises
   prompt-based "unlocking". It relates to protected prompt content and
   was not reviewed or changed.
5. **Frontend tests (OBS-006):** approve a test dependency such as Vitest.

## Release recommendation

**CONDITIONAL GO** for publishing `cyberclaw 0.1.1`. All gates pass on the
exact candidate commit, every P1 item is fixed or has an explicit owner
decision, and the artifacts are verified and hash-pinned. The condition is
decision 1: the provenance and license of the imported red-team skill packs
must be confirmed, or those packs excluded, before the package is
redistributed. Decisions 2 and 3 are not release blockers for a CLI package
but should be recorded in the release notes.
