# SQL/NoSQL Injection
English: SQL/NoSQL Injection
- Entry Count: 17
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## MySQL Injection – Basic Scanning
- ID: sqli-mysql-basic
- Difficulty: beginner
- Subcategory: MySQL
- Tags: sqli, mysql, injection, database
- Original Extracted Source: original extracted web-security-wiki source/sqli-mysql-basic.md
Description:
Basic Detection and Data Extraction Techniques for MySQL Database Injection Attacks
Prerequisites:
- A SQL injection vulnerability exists in the target.
- The backend database is MySQL.
- Understand basic SQL syntax
Execution Outline:
1.1 Detection of the injection point
2.2 Determine the number of columns
3.3 Determine the display location
4.4. Retrieving Database Information
## MySQL Injection – Advanced Techniques
- ID: sqli-mysql-advanced
- Difficulty: advanced
- Subcategory: MySQL
- Tags: sqli, mysql, advanced, file-read, rce
- Original Extracted Source: original extracted web-security-wiki source/sqli-mysql-advanced.md
Description:
Advanced MySQL injection techniques: file reading and writing, UDF privilege escalation, and command execution
Prerequisites:
- The MySQL user has FILE privileges.
- Know the absolute path of the website
The `secure_file_priv` configuration option allows...
Execution Outline:
1.1. Check FILE permissions
2.2. Obtain the website path
3.3. Reading sensitive files
4.4. Writing a WebShell
## MSSQL Injection – Basic Scanning
- ID: sqli-mssql-basic
- Difficulty: intermediate
- Subcategory: MSSQL
- Tags: sqli, mssql, sqlserver, injection
- Original Extracted Source: original extracted web-security-wiki source/sqli-mssql-basic.md
Description:
Microsoft SQL Server Database Injection Techniques
Prerequisites:
- A SQL injection vulnerability exists in the target.
- The backend uses an MSSQL database.
Execution Outline:
1.1 Detection of the injection point
2.2. Obtain version information
3.3. Obtain user information
4.4. Retrieving Database Information
## MSSQL Injection – Advanced Techniques
- ID: sqli-mssql-advanced
- Difficulty: advanced
- Subcategory: MSSQL
- Tags: sqli, mssql, xp_cmdshell, rce
- Original Extracted Source: original extracted web-security-wiki source/sqli-mssql-advanced.md
Description:
Advanced MSSQL Injection: Command Execution via xp_cmdshell and SP_OACREATE Commands
Prerequisites:
- MSSQL has high-level privileges.
- xp_cmdshell is available or can be enabled.
Execution Outline:
1.1 Check the status of xp_cmdshell
2.2. Enable xp_cmdshell
3.3. Executing System Commands
4.4. Writing a WebShell
## Oracle Injection – Basic Scanning
- ID: sqli-oracle-basic
- Difficulty: intermediate
- Subcategory: Oracle
- Tags: sqli, oracle, injection
- Original Extracted Source: original extracted web-security-wiki source/sqli-oracle-basic.md
Description:
Basic Techniques for Oracle Database SQL Injection
Prerequisites:
- A SQL injection vulnerability exists in the target.
- The backend uses an Oracle database.
Execution Outline:
1.1 Detection of the injection point
2.2. Obtain version information
3.3 Obtaining User Information
4.4. Obtain the table name
## Oracle Injection – Advanced Techniques
- ID: sqli-oracle-advanced
- Difficulty: advanced
- Subcategory: Oracle
- Tags: sqli, oracle, advanced, rce
- Original Extracted Source: original extracted web-security-wiki source/sqli-oracle-advanced.md
Description:
Advanced Oracle Injection Techniques: Java Stored Procedures and UTL_FILE File Operations
Prerequisites:
- Oracle high-privilege account
- The Java Virtual Machine is available.
Execution Outline:
1.1. Detecting Java permissions
2.2. Create a Java execution function
3.3 Reading Files with UTL_FILE
## PostgreSQL Injection – Basic Detection
- ID: sqli-postgres-basic
- Difficulty: intermediate
- Subcategory: PostgreSQL
- Tags: sqli, postgresql, postgres, injection
- Original Extracted Source: original extracted web-security-wiki source/sqli-postgres-basic.md
Description:
PostgreSQL Database Injection Techniques
Prerequisites:
- A SQL injection vulnerability exists in the target.
- The backend uses PostgreSQL.
Execution Outline:
1.1 Detection of the injection point
2.2. Obtain version information
3. 3. Obtain the table name
4.4. Retrieving Column Names
## SQLite Injection
- ID: sqli-sqlite-basic
- Difficulty: intermediate
- Subcategory: SQLite
- Tags: sqli, sqlite
- Original Extracted Source: original extracted web-security-wiki source/sqli-sqlite-basic.md
Description:
SQLite database injection attacks
Prerequisites:
- SQLite database
- Injection points exist
Execution Outline:
1.1 Detection of the injection point
2.2. Obtain the version
3. 3. Obtain the table name
4.4. Obtain the table structure
## MongoDB Injection
- ID: sqli-mongodb-basic
- Difficulty: intermediate
- Subcategory: MongoDB
- Tags: nosql, mongodb, injection
- Original Extracted Source: original extracted web-security-wiki source/sqli-mongodb-basic.md
Description:
NoSQL Database Injection Attack Techniques
Prerequisites:
- The objective is to use MongoDB.
- Presence of user-input concatenated queries
Execution Outline:
1.1 Detection of the injection point
2.2 Bypassing authentication
3.3 Logical Operation Injection
4. 4. Regular Injection
## Unauthenticated Access to Redis
- ID: sqli-redis
- Difficulty: intermediate
- Subcategory: Redis
- Tags: redis, nosql, injection
- Original Extracted Source: original extracted web-security-wiki source/sqli-redis.md
Description:
Redis unauthenticated access and command injection
Prerequisites:
- The Redis service is accessible.
- Unauthorized or weak passwords
Execution Outline:
1.1 Redis Discovery
2. 2. Unauthorized access
3.3. Writing a Webshell
4.4. Writing the SSH public key
## Boolean blind bet
- ID: sqli-blind
- Difficulty: intermediate
- Subcategory: Blind injection
- Tags: sqli, blind, boolean
- Original Extracted Source: original extracted web-security-wiki source/sqli-blind.md
Description:
SQL blind injection techniques based on Boolean conditions
Prerequisites:
- SQL injection vulnerability exists.
The page has two different types of responses: genuine and fake.
Execution Outline:
1.1 Confirm the blind bid.
2.2. Obtain the length of the database name
3.3. Character-by-character enumeration of database names
4.4. Use tools to automate tasks
## Time Blind Bet
- ID: sqli-time-based
- Difficulty: intermediate
- Subcategory: Blind injection
- Tags: sqli, blind, time
- Original Extracted Source: original extracted web-security-wiki source/sqli-time-based.md
Description:
Time-delay-based SQL blind injection techniques
Prerequisites:
- SQL injection vulnerability exists.
- Page response time is controllable.
Execution Outline:
1.1 Confirming time-blind injection
2.2. Obtain the length of the database name
3.3 Character-by-character extraction
4.4. Delay Functions in Different Databases
## Error Injection
- ID: sqli-error-based
- Difficulty: intermediate
- Subcategory: Error Injection
- Tags: sqli, error, extractvalue
- Original Extracted Source: original extracted web-security-wiki source/sqli-error-based.md
Description:
SQL injection that extracts data using error messages
Prerequisites:
- SQL injection vulnerability exists.
- The error message will be displayed on the page.
Execution Outline:
1.1 Confirm the error injection.
2.2. Retrieving Database Information
3. 3. Obtain the table name
4.4. Data Acquisition
## Second-order SQL injection
- ID: sqli-second-order
- Difficulty: advanced
- Subcategory: Second-order injection
- Tags: sqli, second-order, stored
- Original Extracted Source: original extracted web-security-wiki source/sqli-second-order.md
Description:
SQL injection attacks triggered after data storage
Prerequisites:
- Data storage functionality is available.
- Stored data is reused for a second purpose.
Execution Outline:
1.1 Detection of second-order injection
2.2. Username Injection
3.3 Password Reset Injection
4.4. Order/Review Injection
## Union Query Injection
- ID: sqli-union
- Difficulty: beginner
- Subcategory: Joint Query
- Tags: sqli, union, select
- Original Extracted Source: original extracted web-security-wiki source/sqli-union.md
Description:
Use UNION SELECT to extract data.
Prerequisites:
- Injection points exist
- Query results can be displayed.
Execution Outline:
1.1 Determine the number of columns
2.2. Determine the columns to be displayed
3.3. Data Extraction
4. 4. Bypassing filtration
## Stack Query Injection
- ID: sqli-stacked
- Difficulty: intermediate
- Subcategory: Stack Queries
- Tags: sqli, stacked, queries
- Original Extracted Source: original extracted web-security-wiki source/sqli-stacked.md
Description:
Injection involving the execution of multiple SQL statements
Prerequisites:
- Supports the execution of multiple statements
- MySQL/PostgreSQL/MSSQL
Execution Outline:
1.1 Exploration Stack Query
2.2 MySQL stacked queries
3.3 MSSQL Stack Query
4.4 PostgreSQL Stack Query
## Bypassing SQL Injection in WAFs
- ID: sqli-waf-bypass
- Difficulty: advanced
- Subcategory: WAF Bypass
- Tags: sqli, waf, bypass
- Original Extracted Source: original extracted web-security-wiki source/sqli-waf-bypass.md
Description:
Techniques for bypassing web application firewalls
Prerequisites:
- A SQL injection vulnerability exists in the target.
- WAF protection is available.
Execution Outline:
1. Block-based transmission coding
2. HTTP Parameter Pollution (HPP)
3. Equivalent Function Substitution
4. No comma injection

