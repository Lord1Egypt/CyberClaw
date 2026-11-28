---
name: crypto-toolkit
description: Encoding/decoding and encryption/decryption tools — base64/URL/Hex/HTML entity encoding and decoding, MD5/SHA hashing, AES/DES/RSA encryption and decryption, JWT parsing, Caesar/ROT13 ciphers, columnar/Vigenère ciphers, Unicode escaping, Morse code, etc.
---

# Encoding, Decoding, and Encryption/Decryption Skills

To address common scenarios involving encoding, encryption, and obfuscation in penetration testing, we provide comprehensive encoding/decoding and encryption/decryption capabilities.
**Important**: When encountering any encoded or encrypted string, prioritize using `crypto_decode` tool for decoding rather than relying on intuitive guessing.

## Core Principles

1.**Tool Priority**— When encountering strings such as base64, hex, or URL-encoded strings, invoke `crypto_decode` tool to decode them; do not attempt to decode them manually based on your own assumptions.
2.**Attempt multiple formats**— If the result of one decoding method is unreasonable, try other encoding formats.
3.**Chain decoding**— Multi-layer encoding commonly encountered in CTFs (e.g., base64 → hex → ROT13): after decoding, check whether the resulting output still requires further decoding.
4.**Validation Results**— The plausibility of the validation results after decoding (whether they constitute readable text, and whether they resemble paths, URLs, flags, etc.)

## 1. Encoding Recognition and Decoding

### Recognition of Common Encoding Features

| Encoding Type | Feature | Example |
|---------|------|------|
| Base64 | `A-Za-z0-9+/=` Often ends with `=` padding | `TnNTY1RmLnBocA==` |
| Base32 | `A-Z2-7=` | `OBZHK5DFN2A====` |
| Hex | `0-9a-f` Even length | `4e73536354662e706870` |
| URL Encoding | `%XX` Format | `%2F%61%64%6D%69%6E` |
| HTML entity | `&#xNN;` or `&#NNN;` | `&#x3C;script&#x3E;` |
| Unicode escape sequence | `\uXXXX` or `\UXXXXXXXX` | `\u003c\u0073\u0063` |
| JWT | three segments `.` separated by base64 | `eyJhbG...` |

### Decoding Strategy

1. Identify the encoding type → invoke tool `crypto_decode` to specify the corresponding operation.
2. Check whether the decoded result is readable and reasonable.
3. If the format is inappropriate, try other encoding formats.
4. If the result still resembles the encoding, repeat steps 1–3.

## 2. Hashing and Hashing Functions

### Common Hash Types

| Type | Output Length | Features |
|------|---------|------|
| MD5 | 32 hex | `e10adc3949ba59abbe56e057f20f883e` |
| SHA1 | 40 hex | `aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d` |
| SHA256 | 64 hex | `2c26b46b68ffc68ff99b453c1d30413413422d7064...` |
| SHA512 | 128 hex digits | Longer hexadecimal string |
| NTLM | 32 hex | Windows hash |
| MySQL5 | 41 characters | `*E6CC90B878B948C35E92B003C792C46758BF4` |

### Hash Processing Strategy

- Identify the hash type (based on length and character set)
- Attempt an online rainbow table lookup (by accessing CrackStation or similar services using the fetch tool).
- For hashes with a known salt value, attempt brute-force cracking using that salt value.

## 3. Symmetric Encryption

### AES/DES/3DES

- A key and a mode of operation (such as ECB, CBC, CTR, etc.) are required.
- The CBC mode requires an IV.
- Common padding schemes: PKCS7/ZeroPadding
- During penetration testing, hardcoded keys are often encountered; prioritize extracting them from the source code.

## 4. Asymmetric Encryption

### RSA

- Extract parameters from the public key/private key files.
- RSA with an excessively small modulus can be factored.
- The known private key can be used directly to decrypt the data.

## 5. Classical Ciphers

| Type | Features | Cracking Method |
|------|------|---------|
| Caesar/ROT13 | Letter Shift | 25 Types of Brute-Force Shifts |
| Vigenère | Polyalphabetic substitution | Kasiski/frequency analysis |
| Fence cipher | Character grouping and recombination | Try common column counts |
| Bacon Code | AB Quintuple | Lookup Table |
| Morse | `.-` dots and dashes | Consult the table |

## 6. JWT Handling

- Decode the header + payload (base64url)
- Algorithm check: `none` Algorithm bypassing; RS256→HS256 algorithm obfuscation
- Attempt weak-key signature forgery
- Check time-related statements such as `exp/nbf`.

## Tool Usage

### `crypto_decode` Tools

When you encounter operations that require encoding/decoding/encryption/decryption, invoke this tool:

```
crypto_decode(operation="base64_decode", input="TnNTY1RmLnBocA==")
```

List of supported operations:
-**Encoding**: `base64_encode`, `base32_encode`, `hex_encode`, `url_encode`, `html_encode`, `unicode_encode`, `rot13_encode`, `morse_encode`, `caesar_encode`, `base58_encode`
-**decoding**: `base64_decode`, `base32_decode`, `hex_decode`, `url_decode`, `html_decode`, `unicode_decode`, `rot13_decode`, `morse_decode`, `caesar_decode`, `base58_decode`
-**Hash**: `md5_hash`, `sha1_hash`, `sha256_hash`, `sha512_hash`
-**Encryption/Decryption**: `aes_encrypt`, `aes_decrypt`, `des_encrypt`, `des_decrypt`, `rsa_encrypt`, `rsa_decrypt`
- **JWT**: `jwt_decode`, `jwt_encode`
-**Automatic recognition of**: `auto_decode` (automatically identifies the encoding type and decodes the data)

## CTF Cryptographic Attack Route

> When encountering a cryptographic attack scenario (where the encryption algorithm is known and the plaintext or key needs to be recovered), prioritize the use of `ctf-crypto` Skill:

| Attack Scenario | Routing to ctf-crypto | Reference Documentation |
|---------|-----------------|---------|
| RSA Small Exponent/Common-Mode/Wiener | `ctf-crypto` | `references/rsa-attacks-cheatsheet.md` |
| AES Padding Oracle/ECB Flip | `ctf-crypto` | `references/aes-and-block-cipher-attacks.md` |
| ECC Subgroup/Discrete Logarithm | `ctf-crypto` | `references/ecc-attacks-cheatsheet.md` |
| PRNG/MT19937 Prediction | `ctf-crypto` | `references/prng-and-stream-cipher-attacks.md` |
| Classical ciphers (Vigenère/XOR) | `ctf-crypto` | `references/classic-cipher-attacks.md` |
| Gröbner attack/LWE | `ctf-crypto` | `references/lattice-and-lwe-attacks.md` |

**This skill focuses on encoding and decoding operation tools**; for specific cryptographic attack methods and parameters, please refer to `ctf-crypto`.

## Reference Documents

- `references/encoding-cheatsheet.md` — Encoding Recognition Quick-Reference Table
- `references/crypto-attacks.md` — Cryptographic attack techniques
- `references/crypto-attacks-roadmap.md` — Classification of cryptographic attacks: routing (selecting the attack method based on the characteristics of the problem)

