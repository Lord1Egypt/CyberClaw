---
name: rapid-checklist
description: Quick Reference for Penetration Testing and Payloads — the Rapid Payload Family, alert bypass techniques, verification sequences, and common test cards; designed for rapid lookup once the testing direction is known.
---

# Penetration Testing Quick Reference and Payload Skills

Use**only after the routing has been clearly defined. This Skill is intended for rapid identification and does not replace the selection of methodologies or workflows.

##usage scenario

- To quickly recall what one should look at first when considering a particular type of vulnerability or bottleneck, start with the relevant initial points of inspection.
- Quickly filter the Payload family, bypass directionality, and verify the sequence.
- Quickly verify common test cards for AI, MCP, containers, WebSocket, JWT, files, authentication, SSRF, and other areas.
- Move from "I know what needs to be tested" to "Which category should I start verifying first?"

## Scenarios in Which This Does Not Apply

- Alternative scenario diversion → Use `pentest-flow`
- Alternative methodological decision → Use the corresponding specialized skill.
- Blind testing when the request cannot be captured or the replay is not stable → Start by using `client-reverse`

## CTF Special Quick Reference

> For CTF challenges, prioritize the `ctf-web` / `ctf-crypto` / `ctf-misc` Skill levels. The following are quick-reference cards:

| Scenario | Rapid Localization |
|------|---------|
| PHP weak comparison → MD5 value starting with 0e | `ctf-web` → `php-bypass-cheatsheet.md` |
| Command injection with space-based bypass → ${IFS}/$IFS$9/<| `ctf-web` → `command-injection-bypass.md` |
| eval no echo → write file/DNS out-of-band | `ctf-web` → `eval-and-rce-techniques.md` |
| Small RSA exponent → cube root/Coppersmith | `ctf-crypto` → `rsa-attacks-cheatsheet.md` |
| Python Jail → `__import__`/func_globals | `ctf-misc` → `python-jail-escape.md` |
| Encoding chain → base64 → hex → ROT13 multi-layer | `ctf-misc` → `encoding-chain-reference.md` |

## Quick Routing Card

### Web Injection / Output Execution
- SQLi → `'`, `"`, `)`: boolean-based, time-based, and error-based techniques.
- XSS → `<script>`, `<img onerror>`, `javascript:`, DOM sink
- Command injection → `;id`, `|id`, `` `id` ``, `$(id)`
- SSTI → `{{7*7}}`, `${7*7}`, `<%= 7*7 %>`, template engine fingerprint
- XXE → `<!ENTITY>`, parameter entity, OOB out-of-band

### Authentication / Logic / Token
- JWT → no algorithm; algorithm tampering; brute-force key cracking; JWK/X.5U injection
- CSRF → Missing token, predictable token, and vulnerability inreferer validation
- IDOR → Modify the ID parameter and perform batch iteration.
- Payment logic → amount tampering, negative values, race conditions

### Browser Fingerprinting / Anti-Crawling Measures
- First, use `client-reverse` to stabilize playback.
- Stages: locate → recover → runtime → validation

### Android Runtime / Signature Recovery
- First, use the `client-reverse` runtime-first path.
- Only perform reverse engineering when the packet cannot be captured, encrypted, or when replay is not possible.

### AI / MCP
- Prompt injection → direct/indirect/CoT interference
- Tool abuse → MCP poisoning/command overriding
- Identity theft → Role boundary crossing/privilege drift

### Intranet / AD
- First, use `intranet-pentest-advanced`
- If the tool's status is uncertain, review it again `pentest-tools`

## Reference Documents

- `references/08-rapid-checklists-and-payloads.md` — Quick-reference and Payload Integration Reference
- `references/testing-methodology.md` — Testing Methodology
