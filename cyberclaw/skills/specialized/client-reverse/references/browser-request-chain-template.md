# Browser Request Chain Template

Use this template for browser-side sign, token, anti-bot, worker, wasm, cookie-hop, and replay tasks.

## Template

```markdown
# Browser Request Chain Record

# #essential information

- Target page:
- Target request:
- aiming field:
- trigger action:
- Current stage: locate / recover / runtime / validation
- Current status: 🟡 In progress / ✅ Closed / ⛔ Blocked
- target:
- restrain:

# # Samples and Phenomena

- Normally distributed sample:
- Risk-control state samples:
- Browser behavior:
- Local phenomenon:
- Current differences:

# # Request Chain Master Table

| Item | Description |
| --- | --- |
| writer |  |
| builder |  |
| entry |  |
| source |  |
| Upstream Dependence | |
| Status Carrier | |
| Risk Control Fork Point | |
| Current Conclusion | |

# # Key Evidence

| Type of Evidence | Location/Point | Content | Conclusion |
| --- | --- | --- | --- |
| Request Sample | | | |
| Call stack | | | |
| Breakpoint/Hook | | | |
| Median value | | | |
| Cookie/Storage |  |  |  |

# # Phased Supplemental Funding

# ## Locate Supplement

- Sink：
- Actual write point:
- Upstream request:
- Distinction between normal mode and risk-control mode:

# ## Recover Supplement

- Shielding layer type:
- Current recovery level: A / B / C
- Restored contract:
- The gap has still not closed:

# ## Runtime Supplement

- Missing object:
- Missing status:
- stationary source:
- The first point of divergence:
- Risk control / anti-debugging:

# ## Validation Supplement

| Checkpoint | Browser side | Local/Recovery side | Result | Evidence | Vulnerability |
| --- | --- | --- | --- | --- | --- |
| Checkpoint 1 | | | | | |

# # Burp Replay Baseline

- Method：
- Path：
- Query：
- Headers：
- Body：
- Required fields:
- Variable fields:
- initial status:

## Stage Handoff

--- Stage Handoff ---
From:
To:
Proven:
Open:
Invalidated:

# #next step

- Next action:
- Expected output:
- chokepoint:
```

## Minimum Required Fields

Even in a compact record, keep:

- target page and target request
- current stage
- `writer / builder / entry / source`
- one real request sample
- one concrete evidence row
- Burp replay baseline or explicit blocker
