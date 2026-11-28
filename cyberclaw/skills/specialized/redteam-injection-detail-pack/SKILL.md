---
name: redteam-injection-detail-pack
description: "Domain routing and boundary guidance for authorized general injection testing outside SQL injection, including NoSQL, LDAP, XPath, and expression language injection. Use when a task belongs to the general injection domain and needs scope, evidence, pivot, or exit criteria."
---

# General Injection Testing

## Domain

We are currently working in the field of general-purpose injection testing.
You are conducting a general injection vulnerability test. The test scope covers non-SQL injection categories, including NoSQL injection, LDAP injection, XPath injection, expression language injection, and others.
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

|------|--------|
| NoSQL Injection | MongoDB $ne/$regex |
| LDAP Injection |) (| (uid=*) |
| XPath Injection | ` 'or' 1 '=' 1`|
| EL Injection | ${applicationScope} |
| Header Injection | CRLF/Host Injection |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- Destructive injection operations must not be performed.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If the backend type is unknown, use multiple injection probes to perform parallel testing ($ne/$gt, *), using operators such as | and 'or' 1 '=' 1'.
- If input is subject to strict filtering, encoding bypasses, Unicode normalization discrepancies, or HPP parameter pollution
- If there is no feedback, use error-based or time-based blind injection confirmation.
- If all injection points are secure, revert to the higher-level knowledge base and select a new testing direction.
- Unknown backend → multiple probes → encoding bypass → blind injection confirmation → rollback to the parent level

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Complete request (including the injected payload)
- Proof of successful injection execution
- Injection-type annotation and impact assessment

When the vulnerability cannot be proven, submit a negative report: list of tested injection points + reasons for failure → roll back to the previous version.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
