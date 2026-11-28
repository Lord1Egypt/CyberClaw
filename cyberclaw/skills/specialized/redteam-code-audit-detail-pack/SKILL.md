---
name: redteam-code-audit-detail-pack
description: "Domain routing and boundary guidance for authorized source code security review, including dangerous function tracing, data-flow analysis, logic flaw detection, and dependency review. Use when a task belongs to the code audit domain and needs scope, evidence, pivot, or exit criteria."
---

#code audit

## Domain

We are currently working in the field of code auditing.
You are conducting a source-code security audit. The scope of testing is limited to white-box code auditing (including tracking dangerous functions, data-flow analysis, identification of logical vulnerabilities, and review of third-party dependencies, among other activities).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

|------|--------|
| Injection type | SQL/CMD/LDAP sink |
| Authentication Defect | Hard-coded values/weak validation |
| Logical Vulnerability | Race Condition/Process Skipping |
| Dependency Risk | Known CVE/Supply Chain |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- The source code of the audit target may not be disclosed.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If the codebase is very large, prioritize auditing the entry points (routes/APIs/user input processing).
- If the framework encapsulation is deep, trace the framework's security mechanisms and identify potential bypass points.
- If dependencies are complex, check for known CVEs, insecure versions, and supply chain risks.
- If no high-risk vulnerabilities are detected, downgrade the assessment to medium or low risk and report the decision to revert the decision to the higher-level authority.
- Entry point priority → Hazard function → Data flow tracking → Dependency checking → Backtrack up the hierarchy

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Location of the vulnerable code (file: line number)
- Data flow path (source → sink)
- PoC or use-case description
- Repair Recommendations

When no vulnerabilities are identified, submit the audit report: audited scope + security assessment → escalate to the higher-level management.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
