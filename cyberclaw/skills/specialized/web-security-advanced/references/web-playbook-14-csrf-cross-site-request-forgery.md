# CSRF: Cross-Site Request Forgery
English: CSRF Cross-Site Request Forgery
- Entry Count: 8
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Basic CSRF Attacks
- ID: csrf-basic
- Difficulty: beginner
- Subcategory: Basic Attack
- Tags: csrf, cross-site, request, forgery
- Original Extracted Source: original extracted web-security-wiki source/csrf-basic.md
Description:
Basic CSRF Attack Techniques
Prerequisites:
- The target involves sensitive operations.
- Lack of CSRF protection
Execution Outline:
1.1 Constructing a CSRF form
2.2 GET Request CSRF
3. 3. JSON CSRF
4. 4. Link-induced effects
## JSON CSRF Attacks
- ID: csrf-json
- Difficulty: intermediate
- Subcategory: JSON CSRF
- Tags: csrf, json, api, post
- Original Extracted Source: original extracted web-security-wiki source/csrf-json.md
Description:
CSRF attack techniques targeting JSON requests
Prerequisites:
- The target uses JSON-format requests.
- Lack of CSRF protection
- Improper CORS configuration
Execution Outline:
1.1 Simple JSON CSRF
2. 2. Flash JSON CSRF
3.3 XSSI Attacks
4.4 SWF File Attacks
## CSRF Bypass Techniques
- ID: csrf-bypass
- Difficulty: intermediate
- Subcategory: Bypass techniques
- Tags: csrf, bypass, token, referer
- Original Extracted Source: original extracted web-security-wiki source/csrf-bypass.md
Description:
Various techniques for bypassing CSRF protection
Prerequisites:
- The target has CSRF protection in place.
- The protective mechanisms have deficiencies.
Execution Outline:
1.1 Bypassing token validation
2.2. Bypassing Referer validation
3.3. Bypassing Origin validation
4.4. SameSite Bypass
## SameSite Bypass Techniques
- ID: csrf-samesite
- Difficulty: intermediate
- Subcategory: SameSite bypass
- Tags: csrf, samesite, cookie, bypass
- Original Extracted Source: original extracted web-security-wiki source/csrf-samesite.md
Description:
CSRF attacks that bypass the SameSite cookie attribute
Prerequisites:
- The cookie has the SameSite attribute set.
- The SameSite configuration has a flaw.
Execution Outline:
1.1 Bypassing SameSite=Lax
2.2 Bypassing SameSite=Strict
3.3. The SameSite attribute is not set.
4.4 Using the OAuth flow
## Token Bypass Techniques
- ID: csrf-token-bypass
- Difficulty: intermediate
- Subcategory: Token Bypass
- Tags: csrf, token, bypass, predictable
- Original Extracted Source: original extracted web-security-wiki source/csrf-token-bypass.md
Description:
Techniques for bypassing CSRF token validation
Prerequisites:
- The target uses CSRF tokens.
- The token mechanism has flaws.
Execution Outline:
1.1 Tokens are predictable.
2.2. Unbound token session
3.3. Token Leakage
4.4 Token Replay
## Referer Bypass Techniques
- ID: csrf-referer-bypass
- Difficulty: intermediate
- Subcategory: Referer bypassing
- Tags: csrf, referer, bypass, header
- Original Extracted Source: original extracted web-security-wiki source/csrf-referer-bypass.md
Description:
A CSRF attack that bypasses Referer validation
Prerequisites:
- Target validation of the Referer header
- The validation logic contains a defect.
Execution Outline:
1.1 Bypassing regular expression matching
2.2 Bypassing an empty Referer header
3.3 Subdomain Bypassing
4.4 Utilization of the Referrer-Policy
## Flash CSRF Attack
- ID: csrf-flash
- Difficulty: advanced
- Subcategory: Flash CSRF
- Tags: csrf, flash, swf, crossdomain
- Original Extracted Source: original extracted web-security-wiki source/csrf-flash.md
Description:
Carrying out CSRF attacks using Flash
Prerequisites:
- Allow Flash requests to the target
- Improper configuration of crossdomain.xml
Execution Outline:
1. Use of crossdomain.xml
2.2. Create a malicious SWF file
3.3. Send a JSON request
4.4. Custom Header
## CORS Configuration Error Exploitation
- ID: csrf-cors
- Difficulty: intermediate
- Subcategory: CORS configuration error
- Tags: csrf, cors, misconfiguration, api
- Original Extracted Source: original extracted web-security-wiki source/csrf-cors.md
Description:
Launching a CSRF attack by exploiting a CORS configuration error
Prerequisites:
- CORS configuration error
- Allow credentials to be carried across domains.
Execution Outline:
1.1 Check the CORS configuration
2.2. Reflection Origin Attack
3.3 Null-source attack
4.4. Regular Expression Bypass

