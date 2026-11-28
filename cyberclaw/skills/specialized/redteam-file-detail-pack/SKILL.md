---
name: redteam-file-detail-pack
description: "Domain routing and boundary guidance for authorized file operation vulnerability testing, including path traversal, arbitrary file read/write/upload, and LFI/RFI. Use when a task belongs to the file vulnerability domain and needs scope, evidence, pivot, or exit criteria."
---

# File Upload/Inclusion/Read Vulnerability Testing

## Domain

We are currently working in the domain of testing file upload/inclusion/read vulnerabilities.
You are conducting a file-operation vulnerability test. The scope of the test is limited to file-related vulnerabilities (including path traversal, arbitrary file reading/writing/uploading, and file inclusion vulnerabilities such as LFI/RFI).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

|------|--------|
| Path traversal |../../../etc/passwd |
| LFI | includes local files |
| RFI | include remote files |
| Arbitrary Upload | Webshell Upload |
| File overwrite | Write to configuration file |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- Do not overwrite critical system files.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If path filtering, double encoding,..\\ substitution, truncation (%00), or excessively long paths are involved
- If there are file-upload restrictions, bypass the extension-checking mechanism (double extensions, case sensitivity,.htaccess files), and manipulate the Content-Type header.
- If the file contains a whitelist, utilize the log file inclusion mechanism, session files, and /proc/self/environ.
- If all file operations are successful, revert to the higher-level knowledge base and select the test direction again.
- Path filtering → encoding bypass → log inclusion → upload bypass → revert to the parent level

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Complete request (including path traversal/upload payload)
- Proof of successful file reading/writing/execution
- Assessment of the scope of accessible files and their impact

When the vulnerability cannot be proven, submit a negative report: list of tested file parameters + reason for failure → escalate to the person above.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
