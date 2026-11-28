---
name: redteam-cors-miscfg-detail-pack
description: "Domain routing and boundary guidance for authorized CORS misconfiguration testing, including reflected origins, null origins, subdomain trust, and credential exposure. Use when a task belongs to the CORS testing domain and needs scope, evidence, pivot, or exit criteria."
---

# CORS Configuration Error Test

## Domain

We are currently in the CORS configuration error testing phase.
You are conducting a CORS configuration security test. The scope of the test is limited to CORS configuration errors (including Origin reflection, allowing null origins, subdomain trust, credential leakage, etc.).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

|------|--------|
| Origin Reflection | Arbitrary Origin Echo |
| null Allowed | sandbox iframe exploitation |
| Subdomain trust | XSS + CORS combination |
| Wildcard + credential | Configure conflict resolution |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- The CORS vulnerability must not be exploited to steal data from real users.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If the Origin whitelist is strict, try using subdomains, special prefixes/suffixes, or a null Origin value.
- If the credentials flag is not present, assess whether non-sensitive data may still be exposed.
- If the preflight request is blocked, check whether the simple request bypasses it.
- If the CORS configuration is secure for all endpoints, fall back to the higher-level knowledge base and reselect the test direction.
- Strict whitelist → null Origin → subdomain XSS → prefix matching → fallback to parent level

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Malicious Origin request and response headers (Access-Control-Allow-*):
- Cross-domain data reading PoC
- Assessment of the scope of potentially leaked data

When the vulnerability cannot be proven, submit a negative report: list of tested endpoints + reasons for failure → revert to the previous level.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
