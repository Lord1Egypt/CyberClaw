# XXE Entity Injection
English: XXE Entity Injection
- Entry Count: 9
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Basic XXE Attack
- ID: xxe-basic
- Difficulty: intermediate
- Subcategory: Basic Attack
- Tags: xxe, xml, external, entity
- Original Extracted Source: original extracted web-security-wiki source/xxe-basic.md
Description:
Basic Attack Techniques for XML External Entity Injection
Prerequisites:
- XML parsing functionality is available.
- The external entity has not been disabled.
Execution Outline:
1.1 Detecting XXE
2. 2. Reading the file
3.3. Reading PHP source code
4.4 SSRF Attack
## Blind XXE Attack
- ID: xxe-blind
- Difficulty: intermediate
- Subcategory: Blind XXE injection
- Tags: xxe, blind, oob, xml
- Original Extracted Source: original extracted web-security-wiki source/xxe-blind.md
Description:
Non-echo XXE attack techniques
Prerequisites:
- XML parsing is present
- No direct echo
Execution Outline:
1.1 External Entity Detection
2.2 Parameter Entity
3.3 OOB Out-of-Band Data
## XXE OOB Out-of-Band Attack
- ID: xxe-oob
- Difficulty: intermediate
- Subcategory: OOB takeaway
- Tags: xxe, oob, exfiltration, xml
- Original Extracted Source: original extracted web-security-wiki source/xxe-oob.md
Description:
Exploit OOB techniques to exfiltrate XXE data
Prerequisites:
- An XXE vulnerability exists.
- Can initiate external requests
Execution Outline:
1. 1. HTTP offloading
2.2. External FTP transfer
3.3 DNS offloading
## XXE + SSRF Combined Attack
- ID: xxe-ssrf
- Difficulty: intermediate
- Subcategory: XXE+SSRF
- Tags: xxe, ssrf, combination, xml
- Original Extracted Source: original extracted web-security-wiki source/xxe-ssrf.md
Description:
Carrying out an SSRF attack using XXE
Prerequisites:
- An XXE vulnerability exists.
- Accessible via the internal network
Execution Outline:
1.1 Scan internal network ports
2.2. Accessing internal network services
## From XXE to RCE
- ID: xxe-rce
- Difficulty: advanced
- Subcategory: XXE to RCE
- Tags: xxe, rce, php, expect
- Original Extracted Source: original extracted web-security-wiki source/xxe-rce.md
Description:
Achieving remote code execution using XXE
Prerequisites:
- An XXE vulnerability exists.
- Loading the PHP `expect` extension
Execution Outline:
1.1 Expect extension RCE
2.2. Writing the WebShell
## XXE File Reading
- ID: xxe-file-read
- Difficulty: beginner
- Subcategory: File Reading
- Tags: xxe, file, read, lfi
- Original Extracted Source: original extracted web-security-wiki source/xxe-file-read.md
Description:
Using XXE to read server files
Prerequisites:
- An XXE vulnerability exists.
- Has file read permissions
Execution Outline:
1.1. Reading Linux files
2.2. Reading Windows files
3.3. Reading Web Configuration
4.4 Reading the source code
## Exploitation of XXE External DTDs
- ID: xxe-dtd
- Difficulty: intermediate
- Subcategory: External DTD
- Tags: xxe, dtd, external, xml
- Original Extracted Source: original extracted web-security-wiki source/xxe-dtd.md
Description:
Conducting an XXE attack using an external DTD file
Prerequisites:
- An XXE vulnerability exists.
- Access to external DTDs is permitted.
Execution Outline:
1.1 Hosting malicious DTDs
2.2. Referencing an External DTD
3.3 Multi-step take-out service
4.4. Leakage of error messages
## XXE in XLSX files
- ID: xxe-xlsx
- Difficulty: intermediate
- Subcategory: XXE in XLSX files
- Tags: xxe, xlsx, excel, office
- Original Extracted Source: original extracted web-security-wiki source/xxe-xlsx.md
Description:
Carrying out an XXE attack using an XLSX file
Prerequisites:
- Parse XLSX files
- An XXE vulnerability exists.
Execution Outline:
1.1 Extract the XLSX file.
2.2. Injecting an XXE payload
## DOCX File XXE
- ID: xxe-docx
- Difficulty: intermediate
- Subcategory: XXE in DOCX files
- Tags: xxe, docx, word, office
- Original Extracted Source: original extracted web-security-wiki source/xxe-docx.md
Description:
Conducting an XXE attack using a DOCX file
Prerequisites:
- Parse DOCX files in the application
- An XXE vulnerability exists.
Execution Outline:
1.1 Extract the DOCX file.
2.2. Injecting an XXE payload

