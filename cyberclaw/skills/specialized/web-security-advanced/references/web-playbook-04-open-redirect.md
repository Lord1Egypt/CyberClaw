# Open Redirect
English: Open Redirect
- Entry Count: 3
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Basic Open Redirect
- ID: redirect-basic
- Difficulty: beginner
- Subcategory: Basic
- Tags: redirect, url, phishing
- Original Extracted Source: original extracted web-security-wiki source/redirect-basic.md
Description:
URL redirection vulnerability exploitation
Prerequisites:
- Target parameter-controlled redirect URL
Execution Outline:
1. Direct redirection
2. Bypassing verification
3. Bypassing the slash symbol
## Redirect Bypassing
- ID: redirect-bypass
- Difficulty: intermediate
- Subcategory: Bypass
- Tags: redirect, bypass
- Original Extracted Source: original extracted web-security-wiki source/redirect-bypass.md
Description:
Open Redirect Bypass Techniques
Prerequisites:
- A redirect parameter exists.
Execution Outline:
1.URL code
2.@ symbol
3. Backslash
## Redirect to SSRF
- ID: redirect-ssrf
- Difficulty: intermediate
- Subcategory: SSRF
- Tags: redirect, ssrf
- Original Extracted Source: original extracted web-security-wiki source/redirect-ssrf.md
Description:
Exploit the open redirect vulnerability as a springboard to steer SSRF detection toward the internal network, thereby bypassing the SSRF URL whitelist/blacklist restrictions.
Prerequisites:
- The target contains an Open Redirect vulnerability.
- The target contains SSRF functionality points (such as URL parameters, webhooks, etc.).
- SSRF filtering only checks the initial URL and does not track redirects.
Execution Outline:
1. Identify open redirection points
2. Bypass SSRF filtering via redirection
3. Short-link and DNS rebinding assistance
4. Complete utilization chain: redirection → SSRF → internal network probing

