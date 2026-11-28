---
name: ctf-misc
description: CTF Miscellaneous Knowledge Base — Python Jail escape, Bash Jail escape, encoding chain identification and decoding, QR/audio/image steganography, game VM reverse engineering, CTFd API navigation, Linux privilege escalation
---

# CTF Miscellaneous Knowledge Base

A practical knowledge base for CTF miscellaneous challenges, covering various types of tasks such as**sandbox escape, encoding-chain identification, steganography, and game reverse engineering**.

## Scenario Routing

| Scenario | Reference Document | Core Content |
|------|---------|---------|
| Python sandbox escape | `python-jail-escape.md` | `__import__`/func\_globals/eval chain |
| Bash sandbox escape | `bash-jail-escape.md` | HISTFILE/ctypes.sh/vi editor escape |
| Encoding Chain Identification and Decoding | `encoding-chain-reference.md` | Base64 → Hex → ROT13 multi-layer nesting |
| Game/Custom VM Reverse Engineering | `game-and-vm-reverse.md` | WASM/Brainfuck/Z3 Constraint Solving |
| CTFd Platform Operations | `ctfd-platform-guide.md` | API: Download attachments/Submit flags |
| Linux privilege escalation | `linux-privesc-quick.md` | SUID/sudo/cron/kernel vulnerabilities |

## Quick Problem Classification

| Question Characteristics | Potential Exam Topics | Recommended References |
|---------|---------|---------|
| Python exec/eval input field | PyJail escape | python-jail-escape.md |
| Command-line restricted bash | BashJail escape | bash-jail-escape.md |
| Strange encoded string | Encoding-chain decoding | encoding-chain-reference.md |
| QR code/audio file | steganography | encoding-chain-reference.md |
| Game binary/WASM | Custom VM reverse engineering | game-and-vm-reverse.md |
| CTFtime / CTFd Platform | Platform API | ctfd-platform-guide.md |
| Given a shell | Linux privilege escalation | linux-privesc-quick.md |
