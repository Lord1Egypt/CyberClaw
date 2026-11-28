---
name: redteam-logic-detail-pack
description: "Domain routing and boundary guidance for authorized business logic vulnerability testing, including race conditions, flow bypass, price tampering, permission logic errors, and bulk operation abuse. Use when a task belongs to the logic testing domain and needs scope, evidence, pivot, or exit criteria."
---

# Business Logic Vulnerability Testing

## Domain

We are currently working in the field of business logic vulnerability testing.
You are conducting business logic vulnerability testing. The scope of the test is limited to logical flaws (including race conditions, workflow skips, price manipulation, permission logic errors, abuse of batch operations, etc.).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

|------|--------|
| Race condition | Double submission/concurrent consumption |
| Skip process step | Bypass payment step |
| Price Tampering | Client-side Amount Modification |
| Permission Logic | Role check is incomplete |
| IDOR | Object reference privilege escalation |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- Must not result in actual financial losses.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If the process involves strict validation checks, analyze the state machine and identify any intermediate steps that could potentially be skipped.
- If the race window is extremely small, increase the number of concurrent threads and leverage HTTP/2's capability to handle multiple requests within a single packet.
- If the amount/quantity is subject to server-side validation, attempt to use negative values, extremely large numbers, test floating-point precision, or introduce confusion regarding currency units.
- If all business logic is secure, revert to the higher-level knowledge base and select the test direction again.
- Strict validation → race condition attack → parameter tampering → process analysis → revert to the higher-level component

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Complete sequence of operational steps
- Evidence of successful exploitation of logical vulnerabilities (changes in account balance / privilege escalation / bypassing of processes)
- Business Impact Assessment

When the vulnerability cannot be proven, submit a negative report: list of tested logic points + reasons for failure → roll back to the higher-level reviewer.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
