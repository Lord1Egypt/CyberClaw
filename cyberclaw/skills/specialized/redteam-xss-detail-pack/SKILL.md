---
name: redteam-xss-detail-pack
description: "Domain routing and boundary guidance for authorized cross-site scripting testing, including reflected, stored, DOM-based, mXSS, and CSP bypass variants. Use when a task belongs to the XSS domain and needs scope, evidence, pivot, or exit criteria."
---

# XSS Cross-Site Scripting Testing

## Domain

We are currently working in the field of XSS (Cross-Site Scripting) testing.
You are conducting XSS vulnerability testing. The scope of the test is limited to cross-site scripting attacks (including reflected, stored, DOM-based, mXSS, and CSP bypass variants).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

| Variant | Typical Scenario |
|------|---------|
| Reflected XSS | URL parameter echo |
| Stored XSS | Comment/profile persistence |
| DOM-based XSS | JS sink/source chain |
| mXSS | Parser Difference Exploitation |
| CSP Bypass | JSONP/trusted-types |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- You may not launch actual phishing attacks against other users.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If input filtering/encoding is applied, attempt to bypass it using HTML entity encoding, event handlers, SVG/MathML tags, and template literals.
- If the CSP is strict, look for JSONP endpoints, unsafe-eval gadgets, unrestricted base-uri values, and resources from trusted domains.
- If the framework performs automatic escaping, look for sinks such as `dangerouslySetInnerHTML`, `v-html`, or `[innerHTML]`.
- If all reflection points have been handled safely, revert to the higher-level knowledge base and select a new test direction.
- Do not repeatedly attempt the same failed payload variant.
- Filtering cannot bypass → Replace the tag/event → Locate the DOM sink → CSP gadget → Fall back to the parent level

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- A complete HTTP request or DOM operation sequence (including the XSS payload)
- Proof of script execution (screenshots of access to alerts/console/cookies)
- XSS type annotation (reflected/storage/DOM) and brief description of the impact (session hijacking / feasibility of data theft)

When the vulnerability cannot be proven, submit a negative report: list of tested reflection points + reason for failure → escalate to the next level up.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
