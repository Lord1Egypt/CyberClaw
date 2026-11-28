---
name: web-security-advanced
description: Advanced Web Security Testing — Injection Attack Families, Protocol Security, Authentication and Logical Vulnerabilities, File and Deployment Security, Modern Web Attack Surface, including a complete Playbook.
routing:
  target_types: [web, api]
  phases: [vuln_discovery, exploitation]
  task_types: [pentest, audit]
  vulnerability_classes:
    - sqli
    - xss
    - ssrf
    - ssti
    - xxe
    - rce
    - deserialization
    - idor
    - csrf
    - cors
    - file_upload
    - path_traversal
    - auth_bypass
    - jwt
    - oauth
    - graphql
    - websocket
    - request_smuggling
    - prototype_pollution
    - business_logic
  exclude_signals: ["Cannot replay", "Signature blocked", "Replay blocked"]
---

# Web Advanced Security Testing Skill

Use this Skill when the target is a web application, API, gateway, or browser-facing service, and systematic vulnerability testing is required.

**Precondition**: If the request is still under the control of the client and replay has not stabilized, first use `client-reverse` Skill.

## CTF Scenario Routing

> When the target is a CTF challenge (where the flag is known but specific filters need to be bypassed), prioritize using `ctf-web` Skill to obtain the specific bypass value and payload:

| CTF Scenario | Routing to ctf-web | Reference Documentation |
|---------|---------------|---------|
| PHP Weak Comparison/Type Bypass | `ctf-web` | `references/php-bypass-cheatsheet.md` |
| Command injection with space-based bypass | `ctf-web` | `references/command-injection-bypass.md` |
| eval Echo/No echo | `ctf-web` | `references/eval-and-rce-techniques.md` |
| PHP Code Audit | `ctf-web` | `references/php-code-audit-checklist.md` |
| SSTI injection chain | `ctf-web` | `references/ssti-injection-chains.md` |
| Deserialization Exploit Chain | `ctf-web` | `references/deserialization-playbook.md` |
| File Upload → RCE | This Skill | `references/web-playbook-08-file-vulnerabilities.md` |

**This skill focuses on penetration testing methodologies.**For CTF practical examples of bypass values and payload templates, please refer to `ctf-web`.

## Scenario Routing

| Attack Surface Type | Preferred Reference |
|-----------|---------|
| Parameter injection (SQLi/XSS/command execution/SSTI/XXE) | `references/web-injection.md` |
| Protocol Security (CORS/GraphQL/WebSocket/OAuth/request smuggling) | `references/web-modern-protocols.md` |
| Authentication and Logic (IDOR/Privilege Escalation/Payment/Password Reset/Auth Bypass) | `references/web-logic-auth.md` |
| Files and Infrastructure (uploading/traversing/inclusion/deployment/caching/CDN/cloud) | `references/web-file-infra.md` |
| Deployment Security | `references/web-deployment-security.md` |

## Testing Process

### 1. Input Validation Testing
- SQL injection: boolean/time-based/error-based/union query/stacked queries
- XSS: Reflection/Storage/DOM/CSP bypasses
- Command injection: delimiter bypass, encoding bypass
- SSTI: Template engine detection + RCE chain
- XXE: entity injection, OOB data out-of-band transmission
- Deserialization: Java/PHP/Python chain

### 2. Authentication and Session Testing
- Default credentials and brute-force attacks
- Session management vulnerabilities (fixed/hijacked/unsecure cookies)
- JWT security (algorithm tampering/key brute-forcing/none algorithm)
- OAuth/OIDC configuration vulnerabilities
- MFAbypass

### 3. Logical Vulnerability Testing
- Unauthorized access (horizontal/vertical)
- Bypassing business logic (payments/coupons/voting)
- Competitive conditions
- IDOR (Insecure Direct Object Reference)

### 4. Protocol Security Testing
- CORS configuration error
- GraphQL introspection/injection
- WebSocket Authentication and Injection
- HTTP request smuggling
- SSRF (internal network detection/cloud metadata)

### 5. File and Deployment Security
- Bypassing file uploads
- Path traversal
- LFI/RFI
- CDN/cache poisoning
- Supply chain attacks
- Cloud Security Configuration

## Reference Documents

- `references/web-injection.md` — Detailed reference on injection attacks
- `references/web-modern-protocols.md` — Modern protocol security
- `references/web-logic-auth.md` — Authentication and logical vulnerabilities
- `references/web-file-infra.md` — File and Infrastructure Security
- `references/web-deployment-security.md` — Deployment Security
- `references/web-ai-attack-map.md` — Web and AI Attack Mapping
- `references/web-playbook-*.md` — Various specialized Playbooks (23 in total)
