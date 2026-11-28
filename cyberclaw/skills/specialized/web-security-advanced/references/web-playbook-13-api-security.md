#APIsafe
English: API Security
- Entry Count: 12
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## JWT Security Vulnerability
- ID: jwt-security
- Difficulty: intermediate
- Subcategory: JWT
- Tags: jwt, token, authentication
- Original Extracted Source: original extracted web-security-wiki source/jwt-security.md
Description:
Exploitation of JSON Web Token security vulnerabilities
Prerequisites:
- Use JWT for authentication
- There is an issue with JWT configuration or validation.
Execution Outline:
1.1. decoding JWT
2.2. None-algorithmic attacks
3.3. Weak-key cryptanalysis
4.4 Key Confusion Attack
## GraphQL Injection Attacks
- ID: graphql-injection
- Difficulty: intermediate
- Subcategory: GraphQL
- Tags: graphql, api, injection, introspection
- Original Extracted Source: original extracted web-security-wiki source/graphql-injection.md
Description:
GraphQL API Injection and Information Disclosure Attacks
Prerequisites:
- The objective is to use the GraphQL API.
- There are unauthorized access points or injection points.
Execution Outline:
1.1 Exploring GraphQL endpoints
2.2. Inner Reflection Inquiry
3.3. Batch Query Attack
4.4 SQL Injection
## GraphQL introspection attacks
- ID: graphql-introspection
- Difficulty: beginner
- Subcategory: GraphQL introspection
- Tags: graphql, introspection, enumeration, api
- Original Extracted Source: original extracted web-security-wiki source/graphql-introspection.md
Description:
Use GraphQL's introspection feature to retrieve the API structure.
Prerequisites:
- The objective is to use GraphQL.
- The introspection feature is not disabled.
Execution Outline:
1.1 Basic introspection
2. 2. Complete introspection
3.3 Use of tool-based analysis
## GraphQL Batch Query Attacks
- ID: graphql-batching
- Difficulty: intermediate
- Subcategory: GraphQL batch queries
- Tags: graphql, batching, rate-limit, bypass
- Original Extracted Source: original extracted web-security-wiki source/graphql-batching.md
Description:
Using GraphQL batch queries to bypass rate limits
Prerequisites:
- The objective is to use GraphQL.
- Rate limiting is in effect
Execution Outline:
1.1 Alias Batch Query
2.2 Batch Query for Arrays
3.3. Brute-force cracking
## REST API Security Testing
- ID: rest-api-security
- Difficulty: intermediate
- Subcategory: REST API
- Tags: rest, api, security, testing
- Original Extracted Source: original extracted web-security-wiki source/rest-api-security.md
Description:
REST API Security Testing and Vulnerability Exploitation
Prerequisites:
- The objective is to use the REST API.
- Understand the API endpoints
Execution Outline:
1.1 API Endpoint Discovery
2.2. Certification Testing
3.3 HTTP Method Testing
4.4 Parameter Pollution
## JWT None Algorithm Attack
- ID: jwt-none-alg
- Difficulty: beginner
- Subcategory: JWT Security
- Tags: jwt, none, algorithm, bypass
- Original Extracted Source: original extracted web-security-wiki source/jwt-none-alg.md
Description:
Bypassing signature verification using the JWT None algorithm
Prerequisites:
- The goal is to use JWT authentication.
- The server did not correctly validate the algorithm.
Execution Outline:
1.1. decoding JWT
2.2 Construct the None algorithm token
3.3. Modify user permissions
4.4. Sending malicious tokens
## JWT Key Obfuscation Attack
- ID: jwt-key-confusion
- Difficulty: intermediate
- Subcategory: JWT Security
- Tags: jwt, algorithm, confusion, rs256
- Original Extracted Source: original extracted web-security-wiki source/jwt-key-confusion.md
Description:
Using JWT algorithm obfuscation to bypass signature verification
Prerequisites:
- The objective is to use the RS256 algorithm.
- The public key can be obtained.
Execution Outline:
1.1 Obtain the public key
2.2 Algorithmic obfuscation attacks
3.3 Sending malicious tokens
## IDOR: Insecure Direct Object Reference
- ID: api-idor
- Difficulty: beginner
- Subcategory: IDOR
- Tags: idor, api, authorization, bypass
- Original Extracted Source: original extracted web-security-wiki source/api-idor.md
Description:
Accessing unauthorized resources by exploiting an IDOR vulnerability
Prerequisites:
- The target uses an ID reference to the resource.
- There is a defect in the authorization check mechanism.
Execution Outline:
1.1 Identify the ID parameter
2.2 Enumeration ID
3.3 Batch Testing
4.4. Cross-user access
## Bypassing API Rate Limits
- ID: api-rate-limit
- Difficulty: intermediate
- Subcategory: Rate Limiting
- Tags: api, rate-limit, bypass, brute-force
- Original Extracted Source: original extracted web-security-wiki source/api-rate-limit.md
Description:
Carry out brute-force attacks by bypassing API rate limits
Prerequisites:
- The target has a rate limit.
- The implementation of the restriction is defective.
Execution Outline:
1.1 Detection Rate Limit
2.2 IP Bypassing
3.3 Distributed Bypassing
4.4 Other bypass techniques
## Batch Assignment Vulnerability
- ID: api-mass-assignment
- Difficulty: beginner
- Subcategory: Batch Assignment
- Tags: api, mass-assignment, privilege-escalation
- Original Extracted Source: original extracted web-security-wiki source/api-mass-assignment.md
Description:
Exploiting batch assignment vulnerabilities to modify sensitive fields
Prerequisites:
- The API accepts JSON input.
- Unfiltered fields are present.
Execution Outline:
1.1 Identify the input fields
2.2. Add sensitive fields
3.3 Update Operation
4.4. Nested Objects
## BOLA Object-Level Authorization Bypass
- ID: api-bola
- Difficulty: intermediate
- Subcategory: BOLA
- Tags: api, bola, authorization, idor
- Original Extracted Source: original extracted web-security-wiki source/api-bola.md
Description:
Accessing unauthorized objects by exploiting the BOLA vulnerability
Prerequisites:
- Use the object ID in the API
- Authorized defect inspection
Execution Outline:
1.1 Object Access Identification
2.2 Test Authorization
3.3 Horizontal access
4.4. Modification/Deletion Operations
## API Injection Attacks
- ID: api-injection
- Difficulty: intermediate
- Subcategory: API injection
- Tags: api, injection, sqli, nosqli
- Original Extracted Source: original extracted web-security-wiki source/api-injection.md
Description:
Various injection attacks in API endpoints
Prerequisites:
- The API accepts user input.
- Input was not filtered correctly.
Execution Outline:
1.1 SQL Injection
2.2. NoSQL injection
3.3 LDAP Injection
4.4. Command Injection

