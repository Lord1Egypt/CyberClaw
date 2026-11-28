---
name: redteam-open-redirect-detail-pack
description: "Domain routing and boundary guidance for authorized open redirect testing, including parameter redirects, meta or JavaScript redirects, and OAuth redirect_uri abuse. Use when a task belongs to the open redirect domain and needs scope, evidence, pivot, or exit criteria."
---

# Open Redirect Test

## Domain

We are currently in the Open Redirect Testing phase.
You are conducting testing for the open redirect vulnerability. The scope of the test is limited to URL redirect bypasses (including parameter-based redirects, Meta/JS redirects, OAuth `redirect_uri` exploitation, etc.).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

|------|--------|
| Parameter redirection |?url=//evil.com |
| OAuth redirect | manipulation of redirect_uri |
| Meta Refresh | HTML Meta Tags |
| JS redirection | `location.href` is controllable |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- Redirects must not be used to carry out phishing attacks against genuine users.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If URL whitelist validation is applied, try using the @ symbol, backslash, URL encoding, or double encoding.
- If relative-path restrictions are in place, attempt to use protocol-relative URLs (//evil.com) and path traversal attacks.
- If only same-domain requests are allowed, look for subdomain takeover or open redirect chains.
- If all redirection points are safe, revert to the parent knowledge base and select the test direction again.
- Strict whitelist → URL encoding → path obfuscation → chained redirection → fallback to the parent level

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Complete request URL (including the redirect payload)
- Proof of successful redirection to the external domain
- Scenario-based assessment (OAuth token leakage/phishing assistance)

When the vulnerability cannot be proven, submit a negative report: list of tested redirect points + reason for failure → revert to the previous version.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
