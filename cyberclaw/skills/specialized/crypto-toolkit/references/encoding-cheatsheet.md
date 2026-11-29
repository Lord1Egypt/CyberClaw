# Quick Reference Table for Code Identification

## Quick Identification Process

```
Input string
  ├─ Contains%XX → URL encoding → url_decode
  ├─ Contains &# or &#x → HTML entities → html_decode
  ├─ Contains \uXXXX → Unicode escape sequence → unicode_decode
  ├─ Contains only dots, dashes, and spaces → Morse → morse_decode
  ├─ Three segments in Base64, separated by dots → JWT → jwt_decode
  ├─ The end contains = padding + A-Za-z0-9+/ → Base64 → base64_decode
  ├─ The end contains = padding + A-Z2-7 → Base32 → base32_decode
  ├─ Pure hex characters (0–9, a–f) with an even length → Hex → hex_decode
  ├─ Composed solely of uppercase letters and digits, with no padding → possibly Base58 → use `base58_decode`
  ├─ Letter-shift characteristics (such as E→M, A→I) → Caesar → caesar_decode
  └─ Unable to determine → auto_decode
```

## Base64 Variants

| Variant | Character set | Purpose |
|------|--------|------|
| Standard Base64 | `A-Za-z0-9+/=` | Universal |
| URL-safe Base64 | `A-Za-z0-9-_` | URL parameters |
| Base64url (JWT) | `A-Za-z0-9_-` No padding | JWT |

## Base58

| Variant | Characters excluded | Purpose |
|------|---------|------|
| Bitcoin | `0OIl` | Address encoding |
| Flickr | `0OIl` | Short URL |
| Ripple | `0OIl` | Address encoding |

## Common Confusion Patterns

### Dual Coding
```
Original: admin
→ URL encoding:%61%64%6D%69%6E
→ Double URL encoding:%2561%2564%256D%2569%256E
```

### Base64 + Hex Chain
```
Original: NsScTf.php
→ Hex: 4e73536354662e706870
→ Base64: TnNTY1RmLnBocA==
```

### ROT13 Nesting
```
Original: password
→ ROT13: cnffjbeq
→ ROT13 again: password (ROT13 Self-inverse)
```

## Length and Encoding Comparison

| Original length | Base64 length | Hex length | Base32 length |
|---------|------------|---------|------------|
| 1 byte | 4 chars | 2 chars | 8 chars |
| 4 bytes | 8 chars | 8 chars | 8 chars |
| 8 bytes | 12 chars | 16 chars | 16 chars |
| 16 bytes | 24 chars | 32 chars | 28 chars |

## Common Encoding Chains in CTFs

1.**Base64 → plaintext**— the most common format
2.**Base64 → Hex → plaintext**— double encoding
3.**Base64 → Base64 → plaintext**— nested Base64 encoding
4.**Hex → Base64 → ROT13 → plaintext**— three-layer encoding
5.**URL encoding → Base64 → plaintext**— common in web scenarios
6.**Morse → Base64 → Hex → plaintext**— Crypto challenge

## Post-decoding verification

After decoding, check whether the result is:
- [] Readable ASCII/UTF-8 text
- [] Appears to look like a path (/xxx/yyy.php)
- [] Looks like a URL (`...)`
- [] Includes flag format (flag{...}, NSSCTF{...})
- [] Still encoded (requires further decoding)
