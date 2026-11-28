# Request for Smuggling
English: Request Smuggling
- Entry Count: 4
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## CL-TE Request Smuggling
- ID: smuggling-cl-te
- Difficulty: advanced
- Subcategory: CL-TE
- Tags: smuggling, request, http
- Original Extracted Source: original extracted web-security-wiki source/smuggling-cl-te.md
Description:
Content-Length and Transfer-Encoding smuggling
Prerequisites:
- The objective uses a multilayer proxy.
- Differences in front-end and back-end processing
Execution Outline:
1. CL-TE Foundation
2. TE-CL Foundation
3. TE-TE
## CL-CL Smuggling
- ID: smuggling-cl-cl
- Difficulty: advanced
- Subcategory: CL-CL
- Tags: smuggling, cl-cl, http
- Original Extracted Source: original extracted web-security-wiki source/smuggling-cl-cl.md
Description:
HTTP request smuggling is achieved by having the front-end proxy and the back-end server process the Content-Length header simultaneously, while differing in how they handle multiple CL headers.
Prerequisites:
- An architecture featuring a front-end proxy (such as HAProxy/Nginx) + back-end servers
- There are differences in how the two endpoints parse the Content-Length header.
- Understand the principle of HTTP request smuggling.
Execution Outline:
1. Assess the conditions conducive to CL-CL smuggling.
2. CL-CL request for POC smuggling
3. Use CL-CL smuggling to bypass front-end access control.
## TE-CL Smuggling
- ID: smuggling-te-cl
- Difficulty: expert
- Subcategory: TE-CL
- Tags: smuggling, te-cl, http
- Original Extracted Source: original extracted web-security-wiki source/smuggling-te-cl.md
Description:
HTTP request smuggling is achieved by exploiting the difference between using Transfer-Encoding on the frontend and Content-Length on the backend.
Prerequisites:
- The frontend proxy should prioritize processing Transfer-Encoding.
- The backend server gives priority to processing the Content-Length header.
- Understand the chunked encoding format
Execution Outline:
1. Detect TE-CL differences
2. TE-CL smuggling POC
3. TE-CL smuggling enables request hijacking
## TE-TE Smuggling
- ID: smuggling-te-te
- Difficulty: expert
- Subcategory: TE-TE
- Tags: smuggling, te-te, http
- Original Extracted Source: original extracted web-security-wiki source/smuggling-te-te.md
Description:
Achieve request smuggling by exploiting differences in how the frontend and backend handle different obfuscated variants of the Transfer-Encoding header.
Prerequisites:
- Both the frontend and the backend support Transfer-Encoding.
- TE header obfuscation can be used to cause one end to ignore the TE.
- Understand the principles of chunked encoding and HTTP smuggling.
Execution Outline:
1. TE confusion variant detection
2. TE-TE smuggling and exploitation (front-end obfuscation of TE is ignored)
3. TE-TE cache poisoning attack

