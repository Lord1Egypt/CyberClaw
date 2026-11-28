---
name: redteam-xxe-detail-pack
description: "Domain routing and boundary guidance for authorized XXE testing, including file read, SSRF, blind XXE, and parameter entity variants. Use when a task belongs to the XXE domain and needs scope, evidence, pivot, or exit criteria."
---

# XXE XML External Entity Injection Testing

## Domain

We are currently working in the domain of XXE XML external entity injection testing.
You are conducting an XXE vulnerability test. The scope of the test is limited to XML external entity injection (including file reading, SSRF, blind XXE, parameter entities, etc.).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

| Variant | Typical Scenario |
|------|---------|
| Classic XXE | External Entity File Reading |
| Blind XXE | OOB out-of-band data |
| Parameter Entity | DTD Embedded Nesting |
| XInclude | Injection in non-DTD environments |
| SVG/DOCX XXE | File upload triggered |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- It is prohibited to read system files outside the current target using XXE.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If DTDs are disabled, attempt to embed entities using XInclude or SVG/XSLT.
- If the external entity is blocked, attempt to use the parameter entity or the local DTD as a fallback.
- If there is no echo response, use blind XXE + OOB HTTP/FTP/DNS out-of-band exploitation.
- If the XML parser is strict, try encoding variants (UTF-16/UTF-7) and BOM headers.
- If all XML entries are secure, revert to the parent knowledge base and reselect the testing direction.
- DTD blocked → XInclude → SVG upload → blind XXE OOB → backtracking up the hierarchy

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Complete HTTP request (including the XXE payload XML)
- Entity parsing proof (document content/SSRF callback/OOB data)
- Readability scope assessment (file system/internal network/cloud metadata)

When the vulnerability cannot be proven, submit a negative report: list of tested XML input entries + reason for failure → roll back to the previous level.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
