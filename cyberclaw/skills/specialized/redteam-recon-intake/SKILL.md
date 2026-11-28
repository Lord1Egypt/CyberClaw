---
name: redteam-recon-intake
description: "Recon intake skill for first contact with a bare domain, URL, or IP address. Use to build an initial recon_profile and provide factual inputs for CVE lookup and attack-path routing."
---

# Recon Intake

## Domain

The bare domain name/URL/IP serves as the reconnaissance entry point during the initial phase of the security assessment.
Responsible for building the target asset profile (recon_profile) from scratch, providing factual basis for subsequent CVE lookup and attack path assignment.

Stage sequence:
1. DNS resolution + liveness detection
2. Port scanning + service fingerprinting
3. Subdomain Enumeration
4. Web directory/sensitive file detection
5. WAF/CDN Detection
6. Technical stack fingerprint (CMS/framework/middleware versions)

## Boundaries

- No active vulnerability exploitation will be performed.
- Do not send destructive requests (DELETE/DROP/shutdown).
- Detects only the current target and does not automatically expand to associated domain names or IP addresses that have not appeared in the task.
- Do not perform brute-force attacks or password spraying.
- Do not bypass the rate limit (if the rate is limited, the speed will decrease or the service will pause).
- The reconnaissance phase stops at information collection and does not proceed to the vulnerability verification stage.

## Pivot Hints

- WAF/CDN blocks direct connections → attempts to retrieve the actual IP address by searching historical DNS records, email headers, and certificates.
- Subdomain enumeration restrictions → Certificate Transparency logs, DNS zone transfers, and reverse lookups of associated domains
- Directory scanning blocked → reduce speed, change the User-Agent, and use a custom dictionary.
- Filter all ports → Check IPv6, attempt common high-numbered ports, confirm that the target is alive.
- Information collection saturation → Organize the existing information, generate the `recon_profile`, and proceed to the next stage.

## Exit Evidence

- Required: recon_profile, port_scan_result, service_fingerprint
- min_attempts: 4
