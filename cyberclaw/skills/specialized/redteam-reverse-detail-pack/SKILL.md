---
name: redteam-reverse-detail-pack
description: "Domain routing and boundary guidance for authorized reverse engineering analysis, including decompilation, debugging, protocol reversing, firmware extraction, and deobfuscation. Use when a task belongs to the reverse engineering domain and needs scope, evidence, pivot, or exit criteria."
---

# Reverse Engineering Analysis

## Domain

We are currently working in the field of reverse-engineering analysis.
You are conducting reverse-engineering analysis. The scope of testing is limited to binary reverse engineering (including decompilation, debugging, protocol reverse engineering, firmware extraction, de-obfuscation, etc.).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

|------|--------|
| Decompilation | Java/IL/.NET |
| Native reverse engineering | x86/ARM IDA/Ghidra |
| Protocol Reverse Engineering | Custom Protocol Analysis |
| Firmware extraction | binwalk/file system |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- The intellectual property content obtained through reverse engineering shall not be distributed.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- The findings shall not be fabricated or exaggerated.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If anti-debugging protection is enabled, patch the anti-debugging checks, use hardware breakpoints, or perform kernel debugging.
- If the code obfuscation is severe, perform symbol recovery, pattern matching, and dynamic tracing of key calls.
- If protection mechanisms such as packing are employed, dump the runtime memory and identify the type of packing to carry out targeted unpacking.
- If none of the protections can be bypassed, record the methods attempted and revert to the previous level.
- Anti-debugging → patch/hardware breakpoints → obfuscation → dynamic tracing → unpacking → revert to the parent level

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Reverse-engineering analysis report (key functions/protocols/algorithms)
- Security vulnerabilities discovered (hardcoded credentials/backdoors/weak algorithms)
- Utilizing a feasibility assessment

When no defects can be identified, submit an analysis report: reverse-engineered scope + security assessment → escalate to the next higher level.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
