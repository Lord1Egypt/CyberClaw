# Classification of Cryptographic Attacks in Routing

Based on the given information in the question, quickly determine which attack method should be used.

## decision tree

```
known conditions
├── Do you know the plaintext and the ciphertext?
│ ├── Encrypting multiple times using the same key? → XOR/stream cipher analysis
│ └── Single encryption? → Analyze the encryption mode
├── Do you know the ciphertext and the key?
│ ├── Symmetric encryption → Direct decryption
│ └── Asymmetric encryption → RSA/ECC attacks
├── Given n, e, and c (in RSA)?
│ ├── e is very small → small-exponent attack
│ ├── Multiple groups with a total of n → Common-mode attack
│ ├── d is very small → Wiener attack
│ ├── p-1 smoothing → Pollard's p-1 algorithm
│   └── Attempt online factorization (factordb)
├── Elliptic curve parameters?
│ ├── Hierarchical smooth → Pohlig-Hellman
│ ├── Anomalous curve → Smart attack
│ └── ECDSA nonce reuse → private key recovery
├── Is the PRNG output sequence known?
│ ├── MT19937 → State recovery
│ ├── LCG → Parameter recovery
│   └── LFSR → Berlekamp-Massey
└── Classical cryptography?
    ├── Caesar cipher/ROT13 → brute-force attack
    ├── Vigenère → Kasiski + frequency analysis
    └── Reuse of the One-Time Pad → statistical attack
```

## RSA Attack: Fast Exponentiation

| Known | Attack |
|------|------|
| n, e, c, e = 3 | Extract the root of the small exponent |
| Multiple groups (n, c), with e and the plaintext identical | Håstad broadcast |
| Multiple groups (n, c): n is the same, e varies | Common-mode attack |
| n, e, d: very small approximation | Wiener attack |
| n is composite, p ≈ q | Fermat factorization |
| n is composite, p-1 smooth | Pollard's p-1 algorithm |
| Known plaintext | Coppersmith |
| Can be checked on Factordb | Online factorization |

## Rapid Selection for AES/Block Cipher Attacks

| Scenario | Attack |
|------|------|
| ECB Mode | Mode Analysis + Block Rearrangement |
| CBC mode, controllable IV | IV flip attack |
| CBC mode, Padding Oracle | Padding Oracle attack |
| CTR/GCM, nonce reuse | keystream recovery |
| Known plaintext | XOR recovery of the keystream |

## PRNG Attack Fast Selection

| Scenario | Attack |
|------|------|
| Python `random`, 624 outputs | MT19937 state recovery |
| Three consecutive LCG outputs | Parameter recovery |
| LFSR Output Sequence | Berlekamp–Massey |
| RC4 (after discarding the first 3072 bytes) | RC4 Drop attack |

## Fast Selection of Classical Ciphers

| Ciphertext Features | Attack |
|---------|------|
| Single-character substitution | Frequency analysis |
| Multi-character shift | Caesar brute-force attack |
| Polygraphic substitution | Vigenère Kasiski |
| Binary XOR multi-byte | Frequency analysis + key length estimation |
| Reuse of one-time pad | XOR differential attack |
