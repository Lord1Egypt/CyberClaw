# SSRF: Server-Side Request Forgery
English: SSRF Server-Side Request Forgery
- Entry Count: 12
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Basic SSRF Attack
- ID: ssrf-basic
- Difficulty: intermediate
- Subcategory: Basic Attack
- Tags: ssrf, server-side, request
- Original Extracted Source: original extracted web-security-wiki source/ssrf-basic.md
Description:
Basic attack techniques for server-side request forgery
Prerequisites:
- A URL input point exists.
- The server will request the URL provided by the user.
Execution Outline:
1.1 SSRF Detection
2.2 Scan internal network ports
3.3. Accessing Internal Network Services
4.4. Reading Local Files
## AWS Metadata Attacks
- ID: ssrf-cloud-aws
- Difficulty: intermediate
- Subcategory: Cloud metadata
- Tags: ssrf, aws, metadata, cloud
- Original Extracted Source: original extracted web-security-wiki source/ssrf-cloud-aws.md
Description:
Accessing the AWS EC2 metadata service using SSRF
Prerequisites:
- An SSRF vulnerability is present.
- The target runs on AWS EC2.
Execution Outline:
1.1 Access the metadata service
2.2 Obtain IAM credentials
3.3 Obtaining User Data
4.4. Bypassing using IMDSv2
## GCP Metadata Attacks
- ID: ssrf-cloud-gcp
- Difficulty: intermediate
- Subcategory: GCP metadata
- Tags: ssrf, gcp, cloud, metadata
- Original Extracted Source: original extracted web-security-wiki source/ssrf-cloud-gcp.md
Description:
Exploiting an SSRF vulnerability to attack Google Cloud's metadata service
Prerequisites:
- An SSRF vulnerability is present.
- The target runs in a GCP environment.
Execution Outline:
1.1 Access the metadata service
2.2. Obtain an access token
3.3. Obtain service account information
4.4 Obtaining Project Information
## Azure Metadata Attack
- ID: ssrf-cloud-azure
- Difficulty: intermediate
- Subcategory: Azure metadata
- Tags: ssrf, azure, cloud, metadata
- Original Extracted Source: original extracted web-security-wiki source/ssrf-cloud-azure.md
Description:
Exploiting the Azure Metadata Service using an SSRF attack
Prerequisites:
- An SSRF vulnerability is present.
- The target runs in an Azure environment.
Execution Outline:
1.1 Access the metadata service
2.2. Obtain an access token
3.3. Obtain computational information
4.4. Retrieving Online Information
## SSRF Protocol Exploitation
- ID: ssrf-protocol
- Difficulty: intermediate
- Subcategory: Agreement-based utilization
- Tags: ssrf, protocol, file, gopher
- Original Extracted Source: original extracted web-security-wiki source/ssrf-protocol.md
Description:
Carrying out SSRF attacks using various protocols
Prerequisites:
- An SSRF vulnerability is present.
- The server supports multiple protocols.
Execution Outline:
1.1 File Protocol
2.2. Dict Protocol
3.3 The Gopher Protocol
4.4 The LDAP Protocol
## Gopher Protocol Attack
- ID: ssrf-gopher
- Difficulty: advanced
- Subcategory: Gopher attack
- Tags: ssrf, gopher, redis, mysql
- Original Extracted Source: original extracted web-security-wiki source/ssrf-gopher.md
Description:
Launching attacks on internal network services using the Gopher protocol
Prerequisites:
- An SSRF vulnerability is present.
- The server supports the Gopher protocol.
Execution Outline:
1.1 Gopher Basic Format
2.2. Attacking Redis
3.3. Attacking MySQL
4.4. Attacking FastCGI
## Dict Protocol Attack
- ID: ssrf-dict
- Difficulty: intermediate
- Subcategory: Dict protocol
- Tags: ssrf, dict, redis, memcached
- Original Extracted Source: original extracted web-security-wiki source/ssrf-dict.md
Description:
Using the Dict protocol to detect and attack internal network services
Prerequisites:
- An SSRF vulnerability is present.
- The server supports the Dict protocol.
Execution Outline:
1.1 Dict Protocol Format
2. 2. Redis Discovery
3.3. Detecting Memcached
4.4 Writing to a Redis file
## File Protocol Attacks
- ID: ssrf-file
- Difficulty: beginner
- Subcategory: File protocol
- Tags: ssrf, file, lfi, read
- Original Extracted Source: original extracted web-security-wiki source/ssrf-file.md
Description:
Reading local files using the File protocol
Prerequisites:
- An SSRF vulnerability is present.
- The server supports the File protocol.
Execution Outline:
1.1 Linux sensitive files
2.2 Windows sensitive files
3.3 Web Configuration Files
4.4 Cloud Environment Files
## SSRF Bypass Techniques
- ID: ssrf-bypass
- Difficulty: intermediate
- Subcategory: Bypass techniques
- Tags: ssrf, bypass, waf, filter
- Original Extracted Source: original extracted web-security-wiki source/ssrf-bypass.md
Description:
Various techniques for bypassing SSRF filtering mechanisms
Prerequisites:
- An SSRF vulnerability is present.
- A filtering mechanism is in place.
Execution Outline:
1. 1. Bypassing IP format restrictions
2.2 Differences in URL parsing
3.3. Redirect Bypassing
4.4 DNS Rebinding
## DNS Rebinding Attack
- ID: ssrf-dns-rebinding
- Difficulty: advanced
- Subcategory: DNS re-binding
- Tags: ssrf, dns, rebinding, bypass
- Original Extracted Source: original extracted web-security-wiki source/ssrf-dns-rebinding.md
Description:
Bypassing SSRF protections using DNS rebinding
Prerequisites:
- An SSRF vulnerability is present.
- DNS resolution verification is enabled.
Execution Outline:
1.1 The Principle of DNS Rebinding
2.2. Use of Public Services
3.3. Self-built DNS Server
4. 4. Attack Process
## SSRF Attack on Redis
- ID: ssrf-redis
- Difficulty: intermediate
- Subcategory: Redis attacks
- Tags: ssrf, redis, rce, webshell
- Original Extracted Source: original extracted web-security-wiki source/ssrf-redis.md
Description:
Exploiting SSRF attacks to target internal Redis services
Prerequisites:
- An SSRF vulnerability is present.
- Unauthorized Redis access exists on the internal network.
Execution Outline:
1.1 Redis Discovery
2.2. Writing the WebShell
3.3 Writing the SSH public key
4.4. Writing a Cron task
## SSRF Attack on MySQL
- ID: ssrf-mysql
- Difficulty: advanced
- Subcategory: MySQL attacks
- Tags: ssrf, mysql, gopher, database
- Original Extracted Source: original extracted web-security-wiki source/ssrf-mysql.md
Description:
Exploiting SSRF to attack an internal MySQL service
Prerequisites:
- An SSRF vulnerability is present.
- A MySQL service is present on the internal network.
- Know the MySQL username
Execution Outline:
1.1 Basics of the MySQL Protocol
2.2. Using Gopher to Attack MySQL
3.3. Use tools to generate payloads
4.4. Execute SQL commands

