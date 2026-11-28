#clickjacking
English: Clickjacking
- Entry Count: 2
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Basic Click Hijacking
- ID: clickjacking-basic
- Difficulty: beginner
- Subcategory: Basic
- Tags: clickjacking, ui-redressing, iframe
- Original Extracted Source: original extracted web-security-wiki source/clickjacking-basic.md
Description:
Using a transparent iframe to overlay and lure users into clicking hidden malicious buttons or links without their knowledge.
Prerequisites:
- The target site allows itself to be nested within an iframe.
- The target did not set the X-Frame-Options response header.
- The target has not configured a CSP `frame-ancestors` policy.
- Basic HTML/CSS Knowledge
Execution Outline:
1. Detect X-Frame-Options and CSP
2. Basic transparent iframe overlaying the POC
3. Multi-step drag-and-drop hijacking
4. Bypassing using CSS `pointer-events`
## Clickjacking + XSS
- ID: clickjacking-xss
- Difficulty: intermediate
- Subcategory: XSS
- Tags: clickjacking, xss
- Original Extracted Source: original extracted web-security-wiki source/clickjacking-xss.md
Description:
By combining clickjacking with XSS attacks, the clickjacking mechanism is first used to trigger the XSS attack vector, thereby gaining deeper levels of control.
Prerequisites:
- The target contains an XSS vulnerability.
- The target allows nesting within iframes.
- The XSS payload can be triggered by clicking on it.
Execution Outline:
1. Identify exploitable combinations of XSS and clickjacking vulnerabilities.
2. Combined exploitation of Self-XSS and Clickjacking
3. Reflected XSS + iframe nesting exploitation

