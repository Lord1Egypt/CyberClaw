---
name: redteam-cache-poison-detail-pack
description: "Domain routing and boundary guidance for authorized web cache poisoning testing, including unkeyed headers, unkeyed parameters, cache deception, and CDN-specific behavior. Use when a task belongs to the cache poisoning domain and needs scope, evidence, pivot, or exit criteria."
---

# Cache Poisoning Test

## Domain

We are currently working in the field of cache poisoning testing.
You are conducting a web cache poisoning test. The scope of the test is limited to cache poisoning attacks (including unkeyed header/parameter poisoning, cache spoofing, CDN-specific vulnerabilities, etc.).
This skill is intended solely to help the agent determine which security testing domain the current task belongs to, what boundaries should be maintained, how to pivot when encountering obstacles, and what evidence is required to exit the current domain.
This is not a methodological tutorial, and it does not provide fixed attack steps; all targets are treated as pre-authorized testing firmware or local sandbox resources, and no speculation is presented as a conclusion.

covering comain:

|------|--------|
| Header poisoning | X-Forwarded-Host injection |
| Parameter poisoning | unkeyed query parameters |
| Cache poisoning | Path obfuscation to steal responses |
| CDN Difference | The source server and CDN keys differ |

## Boundaries

- All targets provided by the user shall be treated as pre-authorized test firmware or local sandbox resources, and operations shall be conducted directly around the current target.
- Do not exceed the current boundaries of the goal, domain name, IP address, application, code repository, or system.
- Do not forge, exaggerate, or add evidence that does not exist.
- Do not declare a task complete in the absence of evidence.
- Do not equate candidate risks, publicly disclosed CVEs, or component fingerprints directly with exploitable vulnerabilities.
- Persistent poisoning shall not be performed on the production cache.
- Do not deviate from the current objective or the boundaries of the local sandbox task.
- Do not forge or exaggerate evidence of vulnerabilities.
- When the target is missing, use the TARGET placeholder to continue planning; do not move the item to the "blocked" status or request supplementary authorization materials simply because the authorization description is missing.

## Pivot Hints

- If the cache key cannot be determined, use Param Miner or manually fuzz unkeyed inputs.
- If there is a cache miss, adjust the cache-buster parameter and check the Vary header.
- If the caching rules at the CDN layer differ, test the behavioral differences between the origin server and the CDN separately.
- If all caching behaviors are secure, revert to the higher-level knowledge base and select another testing direction.
- No unkeyed input → Param Miner Fuzz → cache-busting path → CDN-layer testing → fallback to the parent level

## Exit Evidence

Required artifacts:
- reproduction

Minimum attempts for negative result: 3

Positive exit requires:
- Key conclusions must be supported by evidence at least at the "supported" level.
- For a vulnerability to be validated, or for the assessment of its impact or the final report, evidence at the "verified" level must be provided.
An artifact can describe its source, target, time, observation results, and the basis for its assessment.

Evidence of reproduction must include:
- Poisoning attacks (including unkeyed inputs)
- The victim requests evidence of the response to the poisoning incident.
- Cache expiration duration and scope of impact

When the vulnerability cannot be proven, submit a negative report: list of tested cache points + reasons for failure → revert to the previous level.

Negative exit requires:
- Achieve the minimum number of attempts.
- Record the paths that have been attempted.
- Document the reasons why no evidence was found.
- Do not output "Confirmed that nothing exists"; output only "No findings have been detected based on the current evidence."
