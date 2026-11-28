---
name: redteam-ssrf-detail-pack
description: "Domain routing and boundary guidance for authorized SSRF testing, including basic SSRF, blind SSRF, protocol smuggling, and cloud metadata access paths. Use when a task belongs to the SSRF domain and needs scope, evidence, pivot, or exit criteria."
---

# SSRF Server-Side Request Forgery Testing

## Domain

We are currently working in the field of SSRF (Server-Side Request Forgery) testing.
You are conducting an SSRF vulnerability test. The scope of the test is limited to server-side request forgery (including basic SSRF, blind SSRF, protocol smuggling, cloud metadata access, etc.).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

| Variant | Typical Scenario |
|------|---------|
| Basic SSRF | Direct internal network access |
| Blind SSRF | OOB callback confirmation |
| Protocol smuggling | exploitation of gopher/dict |
| DNS rebinding | whitelist bypass |
| Cloud metadata | AWS/GCP/Azure IMDSv1 |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- Access to external systems other than the current target must not be granted via SSRF.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If URL whitelist restrictions are in place, try DNS rebinding, URL resolution discrepancies, redirect hops, and IPv6 mapping.
- If the protocol imposes restrictions, switch to another protocol (file://, gopher://, dict://) or use redirection to switch protocols.
- If the internal network is unreachable, try accessing the cloud metadata endpoint (169.254.169.254) or enumerate local services.
- If none of the request points are usable, revert to the higher-level knowledge base and select the test direction again.
- Do not repeatedly attempt the same ineffective method of circumventing the restriction.
- The whitelist cannot be bypassed → DNS rebinding → redirection → protocol switching → fallback to the upstream level

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Complete HTTP request (including the SSRF payload URL)
- Evidence that the server initiated the request (internal network response content/DNS callback/delay discrepancy)
- Reachability assessment (internal network segments, cloud metadata, local files)

When the vulnerability cannot be proven, submit a negative report: list of tested URL parameters + reason for failure → revert to the previous level.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
