# Cryptographic Attack Techniques

## 1. Hash Attacks

### Rainbow Table Query
- crackstation.net — free; supports MD5/SHA1/SHA256
- cmd5.com — Chinese-language website with broad coverage
- hashes.org — community maintenance

### Hash-length extension attack
- Applicable to: MD5, SHA1, SHA256, and other hash functions based on the Merkle-Damgård construction.
- Condition: `H(message)` and `len(message)` are known, but the message itself is unknown.
- Tools: hashpump, hash_extender
- Scenario: Bypassing API signature verification

### Hash collisions
- MD5: fastcoll, HashClash
- SHA1: SHAttered (theoretically feasible)
- Scenario: Bypassing file integrity checks, certificate forgery

## 2. Symmetric Encryption Attacks

### ECB Mode Attack
- Identical plaintext blocks → Identical ciphertext blocks
- The plaintext can be rearranged by rearranging the ciphertext blocks.
- Can identify repetitive patterns (such as user role fields)

### CBC Byte Flip Attack
- Modifying IV or the previous ciphertext block can flip the corresponding byte in the next plaintext block.
- Formula: `P[i] = D(C[i]) XOR C[i-1]`
- Modify `C[i-1][j]` → `P[i][j]` flip
- Scenario: Modifying the encrypted User ID and Role fields

### Padding Oracle Attack
- Condition: The server returns whether the padding is correct.
- Restore the plaintext byte by byte without requiring a key.
- Tools: padbuster, padding-oracle-attacker
- Scenario: ASP.NET and Java serialization tokens

### IV Replay Attacks
- In CBC mode, identical IV + identical key → information leakage
- It is possible to infer whether the plaintexts are identical.

## 3. RSA Attacks

### Small Public-Key Exponent Attack
- When e = 3, if the plaintext m^3 <n, the cube root can be directly computed to recover the plaintext.
- Low encryption-exponent broadcast attack: the same plaintext is encrypted using the same e but different n values.

### Common-Mode Attack
- Encrypt the same plaintext using the same n but different e values.
- Recover the plaintext using the extended Euclidean algorithm.

### Wiener Attack
- When d <n^0.25, n can be factored.
- Suitable for scenarios involving small private-key exponents.

###Fermat decompose
- When p and q are close to each other, n can be factored quickly.
- Suitable for weak-key generation

### Known Key Files
- Extract parameters from.pem/ and.der files
- openssl rsa -text -noout -in key.pem

## 4. Classical Cryptographic Attacks

### Caesar brute-force attack
- Only 25 possibilities; simply iterate through them directly.
- Use word-frequency analysis to select the most likely result.

### Vigenère Analysis
- Kasiski test to determine key length
- Verification of key length using the coincidence index method
- Once the length has been determined, perform a Caesar cipher decryption on each column.

### Fence Cipher
- Common number of columns: 2–8
- Iterate through all possible numbers of columns
- Whether the test results are meaningful

### The Bacon Code
- Two font/styles → A/B encoding
- Decode one letter every five characters.

## 5. JWT Attacks

### None: Algorithm Bypassing
```json
{"alg": "none", "typ": "JWT"}
```
- Change the algorithm to none.
- Remove the signature section
- Some implementations will accept unsigned tokens.

### RS256 → HS256 Algorithm Obfuscation
- Change the algorithm from RS256 to HS256.
- Use the public key as the HMAC key for signing.
- If the server uses the public key to verify the HS256 signature → bypass it

### Weak-key brute-force attack
- jwt-tool, jwt-cracker
- Common weak passwords: "secret," "password," "123456," etc.

### JWK / jku injection
- Embed the public key in the Header (in the `jwk` field)
- or points to a JWK URL controlled by the attacker
- If the server trusts the key in the Header → forgery occurs

## 6. Encoding Chain Attack Patterns

### WAF Bypass Encoding
- Double URL encoding: `%2527` → `%27` → `'`
- Unicode standardization: fullwidth percent sign (U+FF05) followed by `27` → `%27` → `'` (full-width character converted to half-width character)
- HTML entities: `&#39;` → `'`
- Base64-encoded injection parameters

### Encoding in Deserialization
- PHP: a base64-encoded serialized object
- Java: A Base64-encoded serialized byte stream
- Python: base64 pickle payloads

## 7. Quick Reference Guide to Tools

| Scenario | Tool |
|------|------|
| General Encoding/Decoding | CyberChef |
| Hash cracking | hashcat, john |
| RSA Analysis | RsaCtfTool |
| JWT Analysis | jwt-tool |
| Padding Oracle | padbuster |
| Hash Extension | hashpump |
| Online decoding | base64decode.org, cyberchef.org |
