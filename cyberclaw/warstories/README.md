# 🦞 War Stories — CyberClaw practical experience library

CyberClaw’s real penetration testing/CTF problem solving battle reports are stored here.

Each battle report records the complete attack chain: from information collection to the final flag, including the detours taken and the key breakthroughs.

## File naming rules

```
YYYY-MM-DD_Question Type_Keywords.md
```

For example: `2026-04-19_php-deserialization_regex-bypass.md`

## Battle report template

Each battle report should contain:

| Block | Content |
|------|------|
| **Meta Information** | Date, target, type, keywords, number of rounds, toolchain |
| **Attack Chain** | What was done at each step and what was found |
| **Key Breakthrough** | Which step is decisive and why |
| **Detours** | Which attempts failed and why |
| **Payload** | Final reproducible exploit code |
| **Experience Summary** | Methodology that can be transferred to similar questions |

## Battle report index

| Date | Title | Type | Number of rounds | Link |
|------|------|------|------|------|
| 2026-04-19 | NSSCTF PHP Regex Bypass | Web / PHP / Regex Bypass | 14 | [→](./2026-04-19_php-deserialization_regex-bypass.md) |
