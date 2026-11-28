---
name: redteam-cmdi-detail-pack
description: "Domain routing and boundary guidance for authorized operating system command injection testing, including direct injection, blind injection, out-of-band callbacks, and argument injection. Use when a task belongs to the command injection domain and needs scope, evidence, pivot, or exit criteria."
---

# OS Command Injection Testing

## Domain

We are currently working in the field of OS command-injection testing.
You are conducting an operating system command injection test. The scope of the test is limited to command injection (including direct injection, blind injection, OOB out-of-band injection, parameter injection, etc.).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

| Variant | Typical Scenario |
|------|---------|
| Direct injection | Command concatenation with controllable input |
| Blind injection | Delayed/OOB acknowledgment |
| Parameter Injection | --flag Injection |
| Environment variable injection | env override |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- Do not execute destructive system commands such as `rm-rf /` or `format`.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If the command delimiter is filtered, try using line-feed characters, $ substitution, backticks, or%0a encoding.
- If spaces are prohibited, use $IFS, `{cmd, arg}`, or tabs as alternatives.
- If using a command blacklist, employ wildcards (e.g., `c?t /etc/p?twd`), variable concatenation, or base64 encoding to execute the commands.
- If there is no echo response, perform DNS off-path testing, latency assessment, and write files to the web directory.
- If none of the entry points can be injected, revert to the parent knowledge base and select another test direction.
- Separator disabled → Change encoding → No echo, use OOB → Parameter injection → Roll back to the parent level

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Complete HTTP request (including the command-injection payload)
- Command execution evidence (echo output/DNS callback/time delay differences/file creation)
- Injection-type annotation and permission-level assessment

When the vulnerability cannot be proven, submit a negative report: list of tested parameters + reason for failure → escalate the issue to the higher-level team.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
