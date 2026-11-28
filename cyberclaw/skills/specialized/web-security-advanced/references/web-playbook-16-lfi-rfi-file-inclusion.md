# LFI/RFI files contain
English: LFI/RFI File Inclusion
- Entry Count: 12
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Local File Inclusion
- ID: lfi-basic
- Difficulty: intermediate
- Subcategory: Locally included
- Tags: lfi, local, file, inclusion
- Original Extracted Source: original extracted web-security-wiki source/lfi-basic.md
Description:
The local file contains exploit techniques.
Prerequisites:
- File inclusion functionality is present.
- Users can control the inclusion of paths.
Execution Outline:
1.1 LFI Detection
2.2. Reading sensitive files
3.3. PHP Pseudo-Protocols
4.4. Log Poisoning
## Remote File Inclusion
- ID: rfi-basic
- Difficulty: intermediate
- Subcategory: Remote inclusion
- Tags: rfi, remote, file, inclusion
- Original Extracted Source: original extracted web-security-wiki source/rfi-basic.md
Description:
Remote file inclusion vulnerabilities involve exploitation techniques.
Prerequisites:
- File inclusion functionality is present.
- allow_url_include=On
- Users can control the inclusion of paths.
Execution Outline:
1.1 RFI detection
2.2 Hosting malicious files
3.3. Reverse Shell
4.4. Use the Data protocol
## Log File Inclusion (LFI) Poisoning
- ID: lfi-log-poison
- Difficulty: intermediate
- Subcategory: Log poisoning
- Tags: lfi, log, poison, rce
- Original Extracted Source: original extracted web-security-wiki source/lfi-log-poison.md
Description:
Achieving LFI-to-RCE exploitation via log poisoning
Prerequisites:
- An LFI vulnerability exists.
- May include log files.
- The log file is writable.
Execution Outline:
1.1 Location of the detection log file
2.2 Poisoning the User-Agent
3.3 Poisoning Request Path
4. 4. Execute the command
## Exploitation of PHP Pseudo-Protocols
- ID: lfi-wrapper
- Difficulty: intermediate
- Subcategory: Pseudo-protocol
- Tags: lfi, wrapper, php, protocol
- Original Extracted Source: original extracted web-security-wiki source/lfi-wrapper.md
Description:
Conducting LFI attacks using PHP pseudo-protocols
Prerequisites:
- An LFI vulnerability exists.
- PHPenvironment
- The pseudo-protocol is not disabled.
Execution Outline:
1. 1. php://filter
2. 2. php://input
3. 3. data: //protocol
4. 4. phar: //protocol
## Directory Traversal Techniques
- ID: lfi-traversal
- Difficulty: beginner
- Subcategory: Directory traversal
- Tags: lfi, traversal, bypass, path
- Original Extracted Source: original extracted web-security-wiki source/lfi-traversal.md
Description:
LFI directory traversal bypass techniques
Prerequisites:
- An LFI vulnerability exists.
- Path existence filtering
Execution Outline:
1.1 Basic Traversal
2. 2. Bypass the deletion of../
3.3. URL encoding bypassing
4.4. Bypassing Unicode Encoding
## PHP Filter Chain Attack
- ID: lfi-php-filter
- Difficulty: intermediate
- Subcategory: PHP Filter
- Tags: lfi, php, filter, chain
- Original Extracted Source: original extracted web-security-wiki source/lfi-php-filter.md
Description:
Conducting an LFI attack using a PHP filter chain
Prerequisites:
- An LFI vulnerability exists.
- PHPenvironment
- The filter pseudo-protocol is available.
Execution Outline:
1.1. Reading the source code
2.2. Multiple Filters
3.3 Filter-chain RCE
4.4. Reading the configuration file
## PHP Input Execution
- ID: lfi-php-input
- Difficulty: intermediate
- Subcategory: PHP Input
- Tags: lfi, php, input, rce
- Original Extracted Source: original extracted web-security-wiki source/lfi-php-input.md
Description:
Execute PHP code using `php://input`.
Prerequisites:
- An LFI vulnerability exists.
- allow_url_include=On
- The POST method is available.
Execution Outline:
1.1 Basic Execution
2. 2. Command Execution
3.3. File Operations
4.4. Reverse Shell
## PHP Data Protocol Attack
- ID: lfi-php-data
- Difficulty: intermediate
- Subcategory: PHP Data
- Tags: lfi, php, data, protocol
- Original Extracted Source: original extracted web-security-wiki source/lfi-php-data.md
Description:
Use data:// protocol to execute PHP code.
Prerequisites:
- An LFI vulnerability exists.
- allow_url_include=On
- The data protocol is available.
Execution Outline:
1.1 Basic Execution
2.2.Base64 encoding
3.3. Command Execution
4.4. Reverse Shell
## PHP ZIP Protocol Attacks
- ID: lfi-php-zip
- Difficulty: intermediate
- Subcategory: PHP Zip
- Tags: lfi, php, zip, archive
- Original Extracted Source: original extracted web-security-wiki source/lfi-php-zip.md
Description:
Carrying out an LFI attack using the zip:// protocol
Prerequisites:
- An LFI vulnerability exists.
- ZIP files can be uploaded.
- The ZIP protocol is available.
Execution Outline:
1.1 Create a malicious ZIP file
2.2. Upload the ZIP file
3.3. Includes a ZIP file
4.4. Image Horse
## Phar Deserialization Attack
- ID: lfi-phar
- Difficulty: advanced
- Subcategory: Phar deserialization
- Tags: lfi, phar, deserialization, rce
- Original Extracted Source: original extracted web-security-wiki source/lfi-phar.md
Description:
Exploiting Phar deserialization for RCE
Prerequisites:
- An LFI vulnerability exists.
- PHPenvironment
- The Phar extension is available.
Execution Outline:
1.1 Create a Phar file
2.2. Triggering Deserialization
3. 3. Image Phar
4.4 Common Gadget Chains
## Session file contents
- ID: lfi-session
- Difficulty: intermediate
- Subcategory: Session includes
- Tags: lfi, session, file, inclusion
- Original Extracted Source: original extracted web-security-wiki source/lfi-session.md
Description:
Conducting an LFI attack using session files
Prerequisites:
- An LFI vulnerability exists.
- The content of the session can be controlled.
- Know the Session path
Execution Outline:
1.1 Exploring the Session Path
2.2. Control Session Content
3.3. Includes Session files
4.4. Competitive Conditions for Session 4
## Exploitation of the Proc File System
- ID: lfi-proc
- Difficulty: intermediate
- Subcategory: Proc file system
- Tags: lfi, proc, linux, environ
- Original Extracted Source: original extracted web-security-wiki source/lfi-proc.md
Description:
Conducting LFI attacks using the /proc file system
Prerequisites:
- An LFI vulnerability exists.
- Linux system
- /proc is accessible.
Execution Outline:
1.1 Read process information
2. 2. Reading environment variables
3.3 Reading logs via fd
4. 4. Reading data from other processes

