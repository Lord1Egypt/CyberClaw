# XSS: Cross-Site Scripting
English: XSS Cross-Site Scripting
- Entry Count: 12
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Reflected XSS
- ID: xss-reflected
- Difficulty: beginner
- Subcategory: Reflective type
- Tags: xss, reflected, javascript
- Original Extracted Source: original extracted web-security-wiki source/xss-reflected.md
Description:
Reflective Cross-Site Scripting Attack Techniques
Prerequisites:
- User input is reflected on the page.
- The input has not been filtered or encoded.
Execution Outline:
1.1 Detecting XSS injection vectors
2.2. Event Processor Bypass
3.3. Label Bypassing
4. 4. Stealing Cookies
## Stored XSS
- ID: xss-stored
- Difficulty: intermediate
- Subcategory: Storage-type
- Tags: xss, stored, persistent
- Original Extracted Source: original extracted web-security-wiki source/xss-stored.md
Description:
Stored Cross-Site Scripting Attack Techniques
Prerequisites:
- Data storage functionality is available.
- Stored data is displayed without filtering.
Execution Outline:
1.1 Detection storage point
2. 2. Hidden Payload
3.3 Persistence Control
4. 4. BeEF Hook
## DOM-based XSS
- ID: xss-dom
- Difficulty: intermediate
- Subcategory: DOM type
- Tags: xss, dom, javascript
- Original Extracted Source: original extracted web-security-wiki source/xss-dom.md
Description:
Cross-site scripting attacks based on DOM
Prerequisites:
- Dynamic DOM manipulation using JavaScript is possible.
- User input is written directly into the DOM.
Execution Outline:
1.1 Detecting DOM XSS
2.2 Common Sink Points
3.3 Utilization of `location.hash`
4.4. Use of postMessage
##CSPbypass
- ID: xss-csp-bypass
- Difficulty: advanced
- Subcategory: CSP Bypass
- Tags: xss, csp, bypass
- Original Extracted Source: original extracted web-security-wiki source/xss-csp-bypass.md
Description:
XSS techniques for bypassing Content Security Policy (CSP)
Prerequisites:
- An XSS vulnerability exists.
- A CSP policy is present, but it is improperly configured.
Execution Outline:
1.1. Analysis of the CSP strategy
2.2. Using `unsafe-inline`
3.3. Utilizing unsafe-eval
4.4. Bypassing JSONP
## Mutated XSS (mXSS)
- ID: xss-mxss
- Difficulty: advanced
- Subcategory: Mutant type
- Tags: xss, mxss, mutation, bypass
- Original Extracted Source: original extracted web-security-wiki source/xss-mxss.md
Description:
XSS attacks resulting from browser parsing discrepancies
Prerequisites:
- An HTML output point exists.
- Browser parsing differences
Execution Outline:
1.1 Basic mXSS Detection
2. 2. SVG mXSS
3. 3. Math mXSS
4.4. DOM clobbering coordination
## Unicode XSS
- ID: xss-unicode
- Difficulty: intermediate
- Subcategory: Unicode encoding
- Tags: xss, unicode, encoding, bypass
- Original Extracted Source: original extracted web-security-wiki source/xss-unicode.md
Description:
Bypassing filters by exploiting the characteristics of Unicode encoding
Prerequisites:
- An XSS injection vulnerability exists.
- Filter keyword inspection
Execution Outline:
1.1 Unicode escape sequences
2.2. HTML Entity Encoding
3.3. Unicode normalization attacks
4.4.UTF-7 encoding
## Bypassing XSS Filters
- ID: xss-filter-bypass
- Difficulty: intermediate
- Subcategory: Filter bypass
- Tags: xss, filter, bypass, waf
- Original Extracted Source: original extracted web-security-wiki source/xss-filter-bypass.md
Description:
Various techniques for bypassing XSS filters
Prerequisites:
- An XSS injection vulnerability exists.
- A filtering mechanism is in place.
Execution Outline:
1.1 Case sensitivity confusion
2. 2. Double-writing bypass
3.3. Confusion in Annotations
4.4. Null-byte truncation
## XSS Encoding Bypasses
- ID: xss-encoding
- Difficulty: intermediate
- Subcategory: Encoding Bypassing
- Tags: xss, encoding, bypass
- Original Extracted Source: original extracted web-security-wiki source/xss-encoding.md
Description:
Using various encoding techniques to bypass XSS filters
Prerequisites:
- An XSS injection vulnerability exists.
- Encoding processing exists
Execution Outline:
1.1.URL encoding
2.2. HTML Entity Encoding
3.3 JavaScript Coding
4.4.CSS encoding
## Polyglot XSS
- ID: xss-polyglot
- Difficulty: intermediate
- Subcategory: Polyglot
- Tags: xss, polyglot, universal
- Original Extracted Source: original extracted web-security-wiki source/xss-polyglot.md
Description:
A cross-environment XSS payload
Prerequisites:
- An XSS injection vulnerability exists.
- The specific environmental conditions are uncertain.
Execution Outline:
1.1 Classic Polyglot
2. 2. Short Polyglot
3.3. Attribute Injection Polyglot
4.4 URL Parameter Polyglot
## XSS Cookie Stealing
- ID: xss-cookie-theft
- Difficulty: beginner
- Subcategory: Cookie theft
- Tags: xss, cookie, theft, session
- Original Extracted Source: original extracted web-security-wiki source/xss-cookie-theft.md
Description:
Stealing user cookies using XSS
Prerequisites:
- An XSS vulnerability exists.
- The cookie is not configured with the HttpOnly flag.
Execution Outline:
1.1 Basic Cookie Stealing
2.2. Fetch API Stealing
3.3. XMLHttpRequest Stealing
4.4. Encoded Transmission
## XSS Keyboard Logging
- ID: xss-keylogger
- Difficulty: intermediate
- Subcategory: Keyboard logging
- Tags: xss, keylogger, credential
- Original Extracted Source: original extracted web-security-wiki source/xss-keylogger.md
Description:
Using XSS to record user keyboard input
Prerequisites:
- Stored XSS exists.
- The target page contains sensitive input fields.
Execution Outline:
1.1 Basic keyboard logging
2.2. Complete keyboard logging
3.3. Form Stealing
4.4. Form submission hijacking
## Utilization of the BeEF Framework
- ID: xss-beef
- Difficulty: advanced
- Subcategory: BeEF utilization
- Tags: xss, beef, framework, exploitation
- Original Extracted Source: original extracted web-security-wiki source/xss-beef.md
Description:
Exploiting XSS using the BeEF framework
Prerequisites:
- An XSS vulnerability exists.
- Deploy the BeEF server
Execution Outline:
1.1. Deploy BeEF
2.2. Injecting the Hook script
3.3 Common Commands
4.4 Module Utilization

