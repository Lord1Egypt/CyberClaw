---
name: redteam-csrf-detail-pack
description: "Domain routing and boundary guidance for authorized CSRF testing, including token bypasses, SameSite bypasses, and JSON CSRF. Use when a task belongs to the CSRF testing domain and needs scope, evidence, pivot, or exit criteria."
---

# CSRF Cross-Site Request Forgery Testing

## Domain

We are currently working in the field of CSRF (Cross-Site Request Forgery) testing.
You are conducting a CSRF vulnerability test. The scope of the test is limited to cross-site request forgery (including Token bypass, SameSite bypass, JSON CSRF, etc.).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

| Variant | Typical Scenario |
|------|--------|
| No Token protection | Form submitted directly |
| The token can bypass validation | Even after deletion/emptying, validation still passes |
| JSON CSRF | Bypassing Content-Type restrictions |
| Bypassing SameSite | Subdomain/Top-level navigation |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- CSRF attacks must not be launched against genuine users.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If a CSRF token exists, check whether it is predictable, whether it is bound to the session, and whether the request still passes after the token is deleted.
- If SameSite=Strict, identify controllable subdomain points, leverage top-level navigation, and examine the side effects of GET requests.
- If there are Content-Type restrictions, try text/plain, multipart/form-data, or fetch redirect.
- If a Referer check is performed, an empty Referer (data: URI) or substring matching can be used to bypass the check.
- If all sensitive operations are adequately protected, revert to the higher-level knowledge base and select the test direction again.
- Strict token authentication → bypassing SameSite → bypassing Referer → leveraging subdomains → fallback to the parent domain

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- CSRF PoC HTML (capable of triggering sensitive operations)
- Proof of successful execution of the cross-origin request
- Affected operations and impact assessment

When the vulnerability cannot be proven, submit a negative report: list of tested endpoints + reasons for failure → revert to the previous level.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
