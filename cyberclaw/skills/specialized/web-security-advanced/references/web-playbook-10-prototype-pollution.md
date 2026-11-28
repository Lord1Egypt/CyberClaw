# Prototype Chain Pollution
English: Prototype Pollution
- Entry Count: 3
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Server-Side Prototype Chain Pollution to RCE
- ID: proto-server-rce
- Difficulty: advanced
- Subcategory: Server-side exploitation
- Tags: prototype chain, Prototype Pollution, RCE, Node.js, `__proto__`
- Original Extracted Source: original extracted web-security-wiki source/proto-server-rce.md
Description:
By corrupting the prototype chain of JavaScript objects (`__proto__`/`constructor.prototype`) to inject malicious properties, remote code execution can be achieved on the Node.js server side by leveraging gadget chains in template engines such as `child_process` or EJS/Pug.
Prerequisites:
- The target uses Node.js.
- JSON merging/deep copying operations are performed.
- Controllable JSON input
Execution Outline:
1.1 Detecting pollution points in the prototype chain
2.2. EJS Template Engine RCE Gadget
3.3. Pug Template Engine RCE Gadget
4.4. General DoS/Information Disclosure Gadget
## From Client-Side Prototype Chain Pollution to XSS
- ID: proto-client-xss
- Difficulty: advanced
- Subcategory: Client-side exploitation
- Tags: Prototype chain, XSS, client-side, jQuery, DOM, Prototype Pollution
- Original Extracted Source: original extracted web-security-wiki source/proto-client-xss.md
Description:
The front-end JavaScript prototype chain is compromised through URL parameters, `postMessage`, or DOM manipulations, enabling XSS to be implemented on the client side by exploiting gadgets in jQuery or DOM manipulation libraries. Attackers can induce victims to trigger the vulnerability via carefully crafted URL links.
Prerequisites:
- The target front end uses JS libraries that are susceptible to vulnerabilities.
- There is logic for converting URL parameters into objects.
Execution Outline:
1.1 Identify client-side pollution sources
2. 2. jQuery html Gadget
3.3. DOMPurify Bypasses Gadget Vulnerabilities
4.4. Automated Testing Scripts
## Prototype Chain Pollution in Combination with NoSQL Injection
- ID: proto-nosql-injection
- Difficulty: expert
- Subcategory: Combined utilization
- Tags: prototype chain, NoSQL, MongoDB, authentication bypass, combination attack
- Original Extracted Source: original extracted web-security-wiki source/proto-nosql-injection.md
Description:
Combine prototype chain pollution with MongoDB/NoSQL injection attacks. By corrupting the attributes in the prototype chain of query objects, one can bypass authentication logic or construct malicious query conditions, thereby achieving authentication bypass and data leakage.
Prerequisites:
- The objective is to use MongoDB.
- A prototype chain pollution vulnerability exists.
- Existence query construction logic
Execution Outline:
1.1 Identify MongoDB query injection points
2.2 Bypassing query validation through prototype chain pollution
3.3 Extraction of Boolean blind-bet data
4.4 Database Enumerations and Exporting

