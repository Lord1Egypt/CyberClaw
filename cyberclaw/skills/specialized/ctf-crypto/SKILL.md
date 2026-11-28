---
name: ctf-crypto
description: CTF Cryptographic Attack Knowledge Base — RSA attacks (small exponent, common modulus, Wiener, Coppersmith), AES attacks (padding oracle, ECB byte flipping, GCM nonce reuse), ECC attacks, LFSR/LCG/PRNG attacks, classical ciphers, LWE lattice attacks
routing:
  target_types: [ctf, crypto]
  task_types: [ctf, crypto]
---

# CTF Cryptographic Attack Knowledge Base

This practical attack knowledge base for CTF crypto challenges provides**specific attack parameters, mathematical formulas, and Python code snippets**.

The difference between**and `crypto-toolkit`:**:
- `crypto-toolkit` → Encoding/decoding tool (base64 decoding, MD5 hashing, AES encryption and decryption)
- `ctf-crypto` → Cryptographic attack knowledge (how to carry out RSA small-exponent attacks, how to exploit Padding Oracle attacks)

## Core Principles

1. First, identify the encryption system**— examine the key length, encryption mode, and known information to determine the direction of the attack.
2.**Tool Verification**— Use `python_execute` to execute the attack code, and use `crypto_decode` for auxiliary encoding and decoding.
3.**Parameter sensitivity**— Cryptographic attacks are extremely sensitive to parameters; they must be calculated with precision.

## Scenario Routing

| Scenario | Reference Document | Core Attack |
|------|---------|---------|
| RSA Attack | `rsa-attacks-cheatsheet.md` | Small-e/Common-Modulus/Wiener/Pollard/Fermat/Coppersmith |
| AES/block cipher attacks | `aes-and-block-cipher-attacks.md` | ECB bit-flipping/Padding Oracle/GCM nonce reuse |
| ECC Attack | `ecc-attacks-cheatsheet.md` | Subgroup/invalid curve/Smart/Pohlig-Hellman |
| PRNG/stream cipher attacks | `prng-and-stream-cipher-attacks.md` | MT19937/LCG/LFSR/RC4 |
| Classical Ciphers | `classic-cipher-attacks.md` | Vigenère/XOR Frequency Analysis / OTP Reuse |
| Gram-Schmidt attack | `lattice-and-lwe-attacks.md` | LLL/BKZ/HNP/LWE embedding |

## Quick Decision-Making Guide

| Question Characteristics | Potential Attacks | Recommended References |
|---------|---------|---------|
| Given n, e, c | RSA | rsa-attacks-cheatsheet.md |
| e = 3 or e is very small | RSA small-exponent attack | rsa-attacks-cheatsheet.md |
| Multiple sets (n, e, c) with the same n | RSA common modulus attack | rsa-attacks-cheatsheet.md |
| n is large but e is large | Wiener attack | rsa-attacks-cheatsheet.md |
| AES-CBC + decryption oracle | Padding Oracle | aes-and-block-cipher-attacks.md |
| AES-ECB + controllable plaintext | ECB byte swapping | aes-and-block-cipher-attacks.md |
| Elliptic Curve Parameters | ECC Attacks | ecc-attacks-cheatsheet.md |
| Given a random-number sequence | PRNG prediction | prng-and-stream-cipher-attacks.md |
| Given the ciphertext and part of the plaintext | XOR/stream cipher | classic-cipher-attacks.md |
| Matrix/Vector Operations | Lattice Attacks | lattice-and-lwe-attacks.md |
