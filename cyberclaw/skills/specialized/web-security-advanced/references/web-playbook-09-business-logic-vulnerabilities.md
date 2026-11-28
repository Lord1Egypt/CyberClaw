# Business Logic Vulnerability
English: Business Logic Vulnerabilities
- Entry Count: 5
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## IDOR: Unauthorized Access
- ID: biz-idor
- Difficulty: beginner
- Subcategory: Privilege Escalation Vulnerability
- Tags: IDOR, privilege escalation, business logic, OWASP, A01
- Original Extracted Source: original extracted web-security-wiki source/biz-idor.md
Description:
Insecure Direct Object Reference (IDOR) allows an attacker to gain unauthorized access to other users' data by tampering with the object ID in the request parameters. An attacker can iterate through parameters such as user IDs and order numbers to obtain unauthorized resources.
Prerequisites:
- The target includes ID-based resource access interfaces.
- Logged in to a standard user account
Execution Outline:
1.1. Identify traversable parameters
2.2 Horizontal privilege escalation testing
3.3 Vertical Privilege Escalation Testing
4.4. Parameter pollution and privilege escalation
## Race Condition Attack
- ID: biz-race-condition
- Difficulty: intermediate
- Subcategory: Race conditions
- Tags: race condition, TOCTOU, concurrency, business logic
- Original Extracted Source: original extracted web-security-wiki source/biz-race-condition.md
Description:
By exploiting the server-side TOCTOU (Time-of-Check to Time-of-Use) vulnerability, multiple instances of the same operation are triggered within the time window between the check and the execution phase through concurrent requests, thereby circumventing business logic controls such as duplicate coupon issuance, duplicate withdrawals, and excessive purchases.
Prerequisites:
- The target involves operations on quantifiable resources such as balances, points, or coupons.
- Python/Turbo Intruder environment
Execution Outline:
1.1 Identify the competing objectives
2.2 Python Concurrency Testing Script
3.3. Burp Turbo Intruder Test
4.4. Verify that the race condition was successfully resolved
## Tampering with Payment Logic
- ID: biz-payment-tamper
- Difficulty: intermediate
- Subcategory: Payment Security
- Tags: payment, amount tampering, business logic, zero-yuan purchase, e-commerce security
- Original Extracted Source: original extracted web-security-wiki source/biz-payment-tamper.md
Description:
The transaction logic can be manipulated by altering parameters such as the amount, quantity, and discount in the payment request. This practice is common in e-commerce platforms and online payment systems and can lead to serious operational risks, such as zero-cost purchases, negative prices, and the accumulation of multiple discounts.
Prerequisites:
- The target includes payment/order placement functionality.
- Can intercept and modify HTTP requests
Execution Outline:
1.1 Amount Tampering Test
2.2. Tampering with quantity and shipping costs
3.3. Coupon stacking and replacement
4.4. Payment callback tampering
## Password Reset Logic Vulnerability
- ID: biz-password-reset
- Difficulty: intermediate
- Subcategory: Certification Deficiencies
- Tags: password reset, authentication bypass, business logic, CAPTCHA, Host injection
- Original Extracted Source: original extracted web-security-wiki source/biz-password-reset.md
Description:
Logical vulnerabilities in the password reset process—including attacks such as leakage of reset tokens, brute-force exploitation of verification codes, manipulation of responses, and Host header injection—can enable the password reset for any user.
Prerequisites:
- The target includes a password reset/recovery function.
- Can intercept HTTP requests
Execution Outline:
1.1. Host-header injection to steal and reset the reset link
2.2. Verification code brute-forcing
3.3. Response manipulation bypass
4.4. Weak Randomness of Reset Tokens
## CAPTCHA Bypass Techniques
- ID: biz-captcha-bypass
- Difficulty: beginner
- Subcategory: CAPTCHA Security
- Tags: CAPTCHA, CAPTCHA verification, bypassing CAPTCHA, SMS verification codes, human-machine verification
- Original Extracted Source: original extracted web-security-wiki source/biz-captcha-bypass.md
Description:
Various technical methods used to bypass human-computer verification mechanisms such as graphical CAPTCHAs, SMS verification codes, and sliding puzzles, including response leakage, reuse attacks, OCR recognition, and exploitation of logical vulnerabilities.
Prerequisites:
- The target has CAPTCHA protection functionality.
- Python environment
Execution Outline:
1. 1. Leakage of CAPTCHA response data
2.2 CAPTCHA reuse attack
3.3. Remove the CAPTCHA parameter
4.4. Universal CAPTCHA

