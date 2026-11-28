---
name: redteam-deserialize-detail-pack
description: "Domain routing and boundary guidance for authorized insecure deserialization testing, including Java, PHP, Python, .NET, and gadget-chain analysis. Use when a task belongs to the deserialization testing domain and needs scope, evidence, pivot, or exit criteria."
---

# Deserialization Vulnerability Testing

## Domain

We are currently working in the field of deserialization vulnerability testing.
You are conducting a deserialization vulnerability test. The scope of the test is limited to insecure deserialization (including Java/PHP/Python/.NET deserialization, gadget chain construction, etc.).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

|----------|--------|
| Java | Commons-Collections/JNDI |
| PHP | __wakeup/__destruct chain |
| Python | pickle/yaml.load |
| .NET | TypeNameHandling/BinaryFormatter |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- Destuctive operations must not be performed via RCE.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If the serialization format is unknown, check the magic bytes (AC ED 00 05 = Java, O:/a:=PHP) and the base64-encoded data in cookies or parameters.
- If it is known that the gadget is unavailable, attempt chain attacks, JNDI injection, and secondary deserialization using different library versions.
- If the WAF intercepts the payload, encoded variants, chunked transfer encoding, or Content-Type obfuscation may occur.
- If all deserialization points are secure, revert to the parent knowledge base and reselect the testing direction.
- The gadget is unavailable → switch to another chain → JNDI injection → blind probing (with delay) → backtrack to the higher-level component

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Complete request (including the serialized payload)
- RCE/File Reading/SSRF Execution Proof
- Gadget chain labeling and impact assessment

When the vulnerability cannot be proven, submit a negative report: list of tested deserialization points + reason for failure → revert to the previous version.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
