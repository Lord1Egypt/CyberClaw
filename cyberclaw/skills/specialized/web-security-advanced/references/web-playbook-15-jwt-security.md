#JWTsafe
English: JWT Security
- Entry Count: 4
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## JWT None Algorithm Attack
- ID: jwt-none-attack
- Difficulty: beginner
- Subcategory: Algorithmic attacks
- Tags: JWT, none algorithm, authentication bypass, token forgery, CVE-2015-2951
- Original Extracted Source: original extracted web-security-wiki source/jwt-none-attack.md
Description:
By exploiting a flaw in the JWT library's support for the "none" algorithm, the signing algorithm in the JWT header is changed to "none," after which the signature portion is removed; a forged token that can pass verification without requiring a key is then constructed. This is one of the most classic JWT vulnerabilities.
Prerequisites:
- The objective is to use JWT for identity authentication.
- the jwt_tool or the Python PyJWT library
Execution Outline:
1.1 Decode the existing JWT
2.2 Construct the None algorithm JWT
3.3. Automatic JWT attacks using jwt_tool
4.4. Verify the forged token
## JWT Key Obfuscation Attack (RS → HS)
- ID: jwt-key-confusion
- Difficulty: advanced
- Subcategory: Algorithmic attacks
- Tags: JWT, key obfuscation, RS256, HS256, algorithm tampering
- Original Extracted Source: original extracted web-security-wiki source/jwt-key-confusion.md
Description:
When the server uses the RSA public key to verify a JWT, an attacker can change the algorithm from RS256 to HS256. In this case, the server will erroneously use the RSA public key as the HMAC key for verification. Since the RSA public key is publicly available, the attacker can use it to sign any JWT.
Prerequisites:
- The target JWT uses the RS256/RS384/RS512 algorithms.
- RSA public key has been obtained.
- jwt_tool or Python
Execution Outline:
1.1 Obtain the RSA public key
2.2 Key Confusion Attacks
3.3. Automatic JWT attacks using jwt_tool
4.4 JWKS endpoint injection
## JWT Key Brute-Force Attack
- ID: jwt-secret-bruteforce
- Difficulty: intermediate
- Subcategory: Key cracking
- Tags: JWT, brute-force key cracking, HS256, weak keys, hashcat
- Original Extracted Source: original extracted web-security-wiki source/jwt-secret-bruteforce.md
Description:
When a JWT uses the HMAC symmetric algorithm (HS256/HS384/HS512) and the key is a weak password, the signing key can be recovered through dictionary or brute-force attacks, enabling an attacker to forge arbitrary JWT tokens.
Prerequisites:
- The target JWT uses the HMAC algorithm (such as HS256).
- A valid JWT sample has been obtained.
- hashcat or jwt_tool
Execution Outline:
1.1 Confirm the algorithm and structure
2.2. hashcat GPU-accelerated brute-force cracking
3.3 JWT_tool dictionary brute-force attack
4.4. Using a cracked key to forge a JWT
## JWT JKU/X5U header injection
- ID: jwt-jku-x5u-injection
- Difficulty: advanced
- Subcategory: Header injection
- Tags: JWT, JKU, X5U, header injection, JWKS, key hijacking
- Original Extracted Source: original extracted web-security-wiki source/jwt-jku-x5u-injection.md
Description:
By using the `jku` (JWK Set URL) or `x5u` (X.509 URL) parameters in the JWT header, the source of the key can be directed to a server controlled by the attacker. This enables the server to use the attacker's public key to verify the JWT, thereby facilitating token forgery.
Prerequisites:
- The target JWT supports the jku/x5u header parameters.
- The attacker possesses a public-facing server.
- Python environment
Execution Outline:
1.1 Detection of JKU/X5U support
2.2. Generate the attacker's key pair
3.3. Store the JWKS and sign the JWT
4.4. Verification Attack

