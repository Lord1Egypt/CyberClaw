---
name: redteam-web-detail-pack
description: "Routing and boundary guidance for authorized general web application security testing. Use as a web testing router when the attack surface should be dispatched to more specific web vulnerability skills."
---

# Comprehensive Web Penetration Testing

## Domain

We are currently working in the field of comprehensive web penetration testing.
You are conducting comprehensive security testing for a web application. This skill serves as the web testing routing layer and assigns tasks to specific sub-domain skills based on the attack surface identified.
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

|------|----------|
| SQL Injection | redteam-sqli-detail-pack |
| XSS | redteam-xss-detail-pack |
| SSRF | redteam-ssrf-detail-pack |
| SSTI | redteam-ssti-detail-pack |
| Command Injection | redteam-cmdi-detail-pack |
| XXE | redteam-xxe-detail-pack |
| File Operations | redteam-file-detail-pack |
| Authentication | redteam-auth-detail-pack |
| CSRF | redteam-csrf-detail-pack |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- Subdomain skills may not be skipped to directly execute deep attacks.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If the attack surface is not clearly defined, first conduct comprehensive reconnaissance (endpoint enumeration and technology stack identification).
- If there are multiple potential vulnerability types, assign sub-domain skills one by one based on risk priority.
- If the subdomain skill report is negative, switch to the next priority direction.
- If all directions are negative, compile a summary report and escalate the matter to the superior.
- Unclear attack surface → prioritize reconnaissance → assign subdomains based on risk → if a subdomain is deemed negative, reverse direction → aggregate and revert changes

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Attack surface enumeration results
- Summary of skill test results for each sub-domain
- Final vulnerability discovery or negative report

As the routing layer, it aggregates the outputs from the skills of various sub-domains to generate a comprehensive report.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
