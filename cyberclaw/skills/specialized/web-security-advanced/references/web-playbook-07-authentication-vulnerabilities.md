# Authentication Vulnerability
English: Authentication Vulnerabilities
- Entry Count: 10
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Authentication Bypass
- ID: auth-bypass
- Difficulty: intermediate
- Subcategory: Authentication Bypass
- Tags: auth, bypass, authentication
- Original Extracted Source: original extracted web-security-wiki source/auth-bypass.md
Description:
Web application authentication bypass techniques
Prerequisites:
- The target has a certification mechanism.
- There are defects in the implementation of the authentication mechanism.
Execution Outline:
1. Bypassing SQL injection attacks
2. Array bypassing
3. Type Conversion
4. JSON Bypassing
## Brute-force cracking
- ID: auth-brute
- Difficulty: beginner
- Subcategory: brute-force cracking
- Tags: auth, brute-force, password
- Original Extracted Source: original extracted web-security-wiki source/auth-brute.md
Description:
Automated password-guessing attacks
Prerequisites:
- No CAPTCHA required
- No locking strategy
Execution Outline:
1. Pitchfork
2. Cluster bomb
3. Username enumeration based on response differences
4. CAPTCHA/OTP brute-force attacks and bypass techniques
## Session Hijacking
- ID: auth-session
- Difficulty: intermediate
- Subcategory: Session Management
- Tags: auth, session, hijack
- Original Extracted Source: original extracted web-security-wiki source/auth-session.md
Description:
Exploit session management vulnerabilities to hijack or forge user sessions and obtain unauthorized access privileges.
Prerequisites:
- The objective is to implement session management based on cookies or tokens.
- Session identifiers can be intercepted or predicted.
- Network communications are not fully encrypted (HTTP) or are vulnerable to XSS.
Execution Outline:
1. Analysis of Session Cookie Attributes
2. Session Fixation Attack
3. Session hijacking (HTTP sniffing)
4. Conversation prediction (weak randomness)
## Password Reset Vulnerability
- ID: auth-password-reset
- Difficulty: intermediate
- Subcategory: Logical Vulnerabilities
- Tags: auth, password-reset, logic
- Original Extracted Source: original extracted web-security-wiki source/auth-password-reset.md
Description:
Bypass the password reset process
Prerequisites:
- The password reset feature has a logical flaw.
Execution Outline:
1. Host header poisoning
2. Token bombing
3. Predictability Analysis of Password Reset Tokens
4. Logical flaw in the password reset process
## OAuth Vulnerability
- ID: auth-oauth
- Difficulty: advanced
- Subcategory: OAuth
- Tags: auth, oauth, redirect
- Original Extracted Source: original extracted web-security-wiki source/auth-oauth.md
Description:
OAuth authentication process vulnerability
Prerequisites:
- Sign in using OAuth
Execution Outline:
1. CSRF attack
2. Redirect URI
3. Missing/Observable OAuth state parameter CSRF vulnerability
4. Token theft and scope privilege escalation
## SAML Vulnerabilities
- ID: auth-saml
- Difficulty: advanced
- Subcategory: SAML
- Tags: auth, saml, xml
- Original Extracted Source: original extracted web-security-wiki source/auth-saml.md
Description:
SAML assertion attack
Prerequisites:
- Use SAML SSO
Execution Outline:
1. XML signature bypass
2. XXE attack
3. SAML Response Tampering and Replay Attacks
4. SAML signature bypass advanced techniques
## Bypassing 2FA
- ID: auth-2fa
- Difficulty: intermediate
- Subcategory: 2FA
- Tags: auth, 2fa, mfa
- Original Extracted Source: original extracted web-security-wiki source/auth-2fa.md
Description:
Bypass two-factor authentication
Prerequisites:
- Enable 2FA
Execution Outline:
1. Direct access
2. CAPTCHA brute-force attack
3. Logical Bypassing
## CAPTCHA Bypassing
- ID: auth-captcha
- Difficulty: beginner
- Subcategory: Verification code
- Tags: auth, captcha, bypass
- Original Extracted Source: original extracted web-security-wiki source/auth-captcha.md
Description:
Bypassing CAPTCHAs
Prerequisites:
- A CAPTCHA code is present.
Execution Outline:
1. Reuse
2. Null-value bypassing
3. Delete parameters
## Remember My Vulnerability
- ID: auth-remember-me
- Difficulty: intermediate
- Subcategory: Session Management
- Tags: auth, remember-me, cookie
- Original Extracted Source: original extracted web-security-wiki source/auth-remember-me.md
Description:
Vulnerability in the "Remember Me" feature
Prerequisites:
- Enable "Remember Me"
Execution Outline:
1. Cookie forgery
2.Base64 decoding
3. Reverse Engineering of Password Token Analysis
4. Shiro RememberMe Deserialization RCE
## JWT Authentication Vulnerability
- ID: auth-jwt
- Difficulty: intermediate
- Subcategory: JWT
- Tags: auth, jwt, token
- Original Extracted Source: original extracted web-security-wiki source/auth-jwt.md
Description:
Using JWTs (JSON Web Tokens) to forge or tamper with authentication tokens enables unauthorized access or privilege escalation.
Prerequisites:
- The objective is to use JWT for authentication.
- JWT tokens can be obtained or intercepted.
- The JWT library has known vulnerabilities or improper server-side configurations.
Execution Outline:
1. JWT Decoding and Analysis
2. Algorithm None Attack
3. HS256 key brute-force attack
4. RS256→HS256 algorithm obfuscation attack

