---
name: redteam-evasion-detail-pack
description: "Domain routing and boundary guidance for authorized defense evasion and bypass testing, including WAF bypass, AV/EDR evasion, logging considerations, and traffic obfuscation. Use when a task belongs to the evasion domain and needs scope, evidence, pivot, or exit criteria."
---

# Defensive Evasion and Bypassing Techniques

## Domain

We are currently working in the field of defensive evasion and bypass techniques.
You are currently conducting a defensive evasion test. The scope of the test is limited to bypassing security protections (including WAF bypass, AV/EDR evasion, log deletion, traffic obfuscation, etc.).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

|------|--------|
| WAF Bypass | Encoding/Chunking/HPP |
| AV Avoidance | Loader/In-memory Execution |
| EDR Bypass | Unhooking/Direct System Calls |
| Log evasion | Time window/legitimate camouflage |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- The target security protection facilities shall not be permanently disabled.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If the WAF rules are strict, encoding variants, chunked transfer encoding, HTTP parameter pollution, and protocol-layer bypasses may pose challenges.
- If detected by AV/EDR, loader obfuscation, memory execution, or legitimate tools such as LOLBins are used.
- If log monitoring is comprehensive, low-frequency operations, legitimate traffic masquerading, and exploitation of time windows can be detected.
- If all evasion techniques are detected, record the characteristics of the detection mechanism and roll back to the previous level.
- WAF → encoded variants → AV → memory execution → EDR → syscall → revert up one level

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Technical description and implementation steps for avoidance measures
- Successfully bypassed the proof-of-concept (payload execution without triggering an alert)
- Assessment of the types of bypassed protective measures and residual detection capabilities

When it is impossible to bypass the mechanism, submit a negative report: describe the attempted circumvention methods + the characteristics of the detection mechanism → revert to the higher-level layer.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
