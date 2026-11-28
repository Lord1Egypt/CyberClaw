# RCE Remote Code Execution
English: RCE Remote Code Execution
- Entry Count: 12
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Command Injection
- ID: rce-command-injection
- Difficulty: intermediate
- Subcategory: Command Injection
- Tags: rce, command, injection, os
- Original Extracted Source: original extracted web-security-wiki source/rce-command-injection.md
Description:
Operating System Command Injection Attack Techniques
Prerequisites:
- The system has a command-execution feature.
- User input is unfiltered.
Execution Outline:
1.1 Detection of Command Injection
2.2. Linux Command Injection
3.3. Windows Command Injection
4.4. Blind Command Injection
## PHP Code Execution
- ID: rce-php
- Difficulty: intermediate
- Subcategory: PHP code execution
- Tags: rce, php, code, execution
- Original Extracted Source: original extracted web-security-wiki source/rce-php.md
Description:
PHP code execution vulnerability exploitation techniques
Prerequisites:
- There is a PHP code execution point.
- User input can control the code.
Execution Outline:
1.1 Common Hazard Functions
2. 2. Command Execution
3. 3. One-line Trojan horse
4.4. A one-sentence phrase to avoid detection by antivirus software
## PHP Filter Chain RCE
- ID: rce-php-filter
- Difficulty: advanced
- Subcategory: PHP Filter Chain
- Tags: rce, php, filter, chain
- Original Extracted Source: original extracted web-security-wiki source/rce-php-filter.md
Description:
Constructing RCE using a PHP Filter chain
Prerequisites:
- A file inclusion vulnerability exists.
- The PHP version supports filter chains.
Execution Outline:
1.1 The Principle of the Filter Chain
2.2 Constructing the Filter Chain
3.3 Generation using tools
4.4. Complete Usage Example
## Blind Command Injection
- ID: rce-cmd-blind
- Difficulty: intermediate
- Subcategory: Blind Command Injection
- Tags: rce, blind, command, injection
- Original Extracted Source: original extracted web-security-wiki source/rce-cmd-blind.md
Description:
Non-echo command injection exploitation techniques
Prerequisites:
- A command injection vulnerability exists.
- No direct echo
Execution Outline:
1.1 Time-blind bidding
2.2 DNS offloading
3.3. HTTP Out-of-Band Communication
4. 4. ICMP offload
## Deserialization Vulnerability
- ID: rce-deserialize
- Difficulty: advanced
- Subcategory: Deserialization
- Tags: rce, deserialize, java, php
- Original Extracted Source: original extracted web-security-wiki source/rce-deserialize.md
Description:
Achieving RCE by exploiting deserialization vulnerabilities
Prerequisites:
- A deserialization vulnerability exists.
- A usable Gadget chain is available.
Execution Outline:
1.1 Java Deserialization
2.2 PHP Deserialization
3.3 Python Deserialization
4. 4..NET Deserialization
## PHP Deserialization
- ID: rce-deserialize-php
- Difficulty: advanced
- Subcategory: PHP deserialization
- Tags: rce, php, deserialize, unserialize
- Original Extracted Source: original extracted web-security-wiki source/rce-deserialize-php.md
Description:
PHP Deserialization Vulnerability Exploitation Techniques
Prerequisites:
- There is an unserialize call.
- There are available classes.
Execution Outline:
1. 1. Magic Methods
2.2 Construct the POP chain
3.3 Phar Deserialization
4. 4. Session Deserialization
## Java Deserialization
- ID: rce-deserialize-java
- Difficulty: advanced
- Subcategory: Java deserialization
- Tags: rce, java, deserialize, ysoserial
- Original Extracted Source: original extracted web-security-wiki source/rce-deserialize-java.md
Description:
Java Deserialization Vulnerability Exploitation Techniques
Prerequisites:
- A Java deserialization vulnerability exists.
- A Gadget chain exists.
Execution Outline:
1.1 Common Gadget Chains
2. 2. Using ysoserial
3.3 JRMP Attacks
4.4. Memory Horse Injection
## File Upload Vulnerability
- ID: rce-file-upload
- Difficulty: intermediate
- Subcategory: File Upload
- Tags: rce, upload, webshell, file
- Original Extracted Source: original extracted web-security-wiki source/rce-file-upload.md
Description:
Exploiting a file-upload vulnerability to achieve RCE
Prerequisites:
- A file upload function is available.
- Executable files can be uploaded.
Execution Outline:
1.1 Basic Upload
2.2 Front-end bypassing
3.3 Backend Bypassing
4.4. Image Horse
## The file contains RCE vulnerabilities.
- ID: rce-include
- Difficulty: intermediate
- Subcategory: File Contains
- Tags: rce, include, lfi, rfi
- Original Extracted Source: original extracted web-security-wiki source/rce-include.md
Description:
Exploiting the file inclusion vulnerability to achieve RCE
Prerequisites:
- A file inclusion vulnerability exists.
- May contain malicious files
Execution Outline:
1.1 Log poisoning
2.2 The Session file contains
3. 3. /proc/self/environ
4.4. PHP Pseudo-Protocols
## Log Poisoning RCE
- ID: rce-log-poison
- Difficulty: intermediate
- Subcategory: Log poisoning
- Tags: rce, log, poison, lfi
- Original Extracted Source: original extracted web-security-wiki source/rce-log-poison.md
Description:
Achieving RCE through log poisoning
Prerequisites:
- A file inclusion vulnerability exists.
- Can read log files
Execution Outline:
1.1 Apache Log Poisoning
2.2 Nginx log poisoning
## Image: Ma RCE
- ID: rce-image
- Difficulty: intermediate
- Subcategory: Image Horse
- Tags: rce, image, webshell, upload
- Original Extracted Source: original extracted web-security-wiki source/rce-image.md
Description:
Exploiting ImageMagick to carry out RCE
Prerequisites:
- File upload functionality is available.
- File inclusion vulnerability present
Execution Outline:
1.1 Creating an image horse
2.2. Image-based content
3.3. Execution via file inclusion
4.4. Coordination. htaccess
##.htaccess exploitation
- ID: rce-htaccess
- Difficulty: intermediate
- Subcategory: .htaccess
- Tags: rce, htaccess, apache, upload
- Original Extracted Source: original extracted web-security-wiki source/rce-htaccess.md
Description:
Exploiting the.htaccess file to achieve RCE
Prerequisites:
- Apache server
- The.htaccess file can be uploaded.
Execution Outline:
1.1. Analyzing Other File Extensions
2. 2. Automatic inclusion
3.3 Pseudo-static RCE
4.4. The error page contains

