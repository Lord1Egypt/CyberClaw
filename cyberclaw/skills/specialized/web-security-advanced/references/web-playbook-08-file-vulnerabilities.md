# File Vulnerability
English: File Vulnerabilities
- Entry Count: 7
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Bypassing File Upload Restrictions
- ID: file-upload-bypass
- Difficulty: intermediate
- Subcategory: File Upload
- Tags: upload, bypass, webshell
- Original Extracted Source: original extracted web-security-wiki source/file-upload-bypass.md
Description:
Techniques for bypassing file-upload restrictions
Prerequisites:
- The target has a file-upload feature.
- Upload restrictions apply.
Execution Outline:
1. Bypassing file extensions
2. Content-Type
3. Picture Horse
4. Bypassing spaces
## Arbitrary File Download
- ID: file-download
- Difficulty: beginner
- Subcategory: Download
- Tags: file-download, lfi, leak
- Original Extracted Source: original extracted web-security-wiki source/file-download.md
Description:
Exploit the path traversal vulnerability in the file download functionality to download any sensitive file from the server.
Prerequisites:
- The target includes a file download function.
- The file path parameter is controllable.
- The server did not strictly filter the paths.
Execution Outline:
1. Identify the file download API endpoint
2. Path traversal to download sensitive files
3. Download the source code and database configuration files
4. Automated batch detection of sensitive files
## Conditional Competition
- ID: file-competition
- Difficulty: advanced
- Subcategory: Race Condition
- Tags: race-condition, file-upload
- Original Extracted Source: original extracted web-security-wiki source/file-competition.md
Description:
Exploit the race condition during the file upload/processing process to carry out malicious operations within the time window between the security check and the actual use of the file.
Prerequisites:
- The target has a file-upload feature.
- The processing workflow where the server uploads the data first and then performs the verification check.
- Uploaded files can support high-concurrency access.
- Understand the temporary file storage path.
Execution Outline:
1. Identify the race condition window
2. Race condition exploitation – concurrent uploading and access
3. Python Concurrency Race Condition Exploitation Script
4..htaccess race condition during write operations
## Path Traversal
- ID: file-traversal
- Difficulty: beginner
- Subcategory: Traversal
- Tags: traversal, file
- Original Extracted Source: original extracted web-security-wiki source/file-traversal.md
Description:
Use path traversal (../) sequences to bypass directory restrictions on file access and read from or write to any file outside the web root directory.
Prerequisites:
- The target has file reading/inclusion functionality.
- The file path parameter is controllable.
- The server-side path filtering is not stringent enough.
Execution Outline:
1. Basic path traversal testing
2. Encoding to bypass path filtering
3. Windows-specific path traversal vulnerabilities
4. LFI to RCE upgrade
## Zip Slip
- ID: file-zip-slip
- Difficulty: intermediate
- Subcategory: Zip
- Tags: zip-slip, file, rce
- Original Extracted Source: original extracted web-security-wiki source/file-zip-slip.md
Description:
By exploiting path traversal vulnerabilities in maliciously crafted compressed files (ZIP/TAR), arbitrary file writes can be achieved, allowing critical files on the server to be overwritten or Webshells to be written to the server.
Prerequisites:
- The target supports the uploading of ZIP/TAR files and automatic decompression of these files.
- The decompression library does not filter for path traversal vulnerabilities in file names.
- Understand the paths to the web root directory or other critical directories.
Execution Outline:
1. Testing the ZIP upload and extraction functions
2. Construct a malicious ZIP slip-compressed archive
3. Upload and verify the Zip Slip
4. TAR package Zip Slip variant
## MIME Type Bypass
- ID: file-mime
- Difficulty: beginner
- Subcategory: MIME
- Tags: mime, bypass
- Original Extracted Source: original extracted web-security-wiki source/file-mime.md
Description:
Bypass the file-upload type check by forging the MIME type (Content-Type) and upload a malicious executable file.
Prerequisites:
- The target has a file-upload feature.
- The server determines the file type solely based on the Content-Type header.
- Understand the MIME types allowed by the target.
Execution Outline:
1. Detection file-type inspection mechanism
2. Upload of a webshell via MIME type forgery
3. Magic Bytes spoofing
4. Verify the upload results
## Null-byte truncation
- ID: file-null-byte
- Difficulty: intermediate
- Subcategory: Null Byte
- Tags: null-byte, bypass
- Original Extracted Source: original extracted web-security-wiki source/file-null-byte.md
Description:
Exploit null bytes (%00/\x00) to truncate the validation of the file name extension and bypass the whitelist restrictions on file uploads.
Prerequisites:
- The objective is to use a whitelist to validate file extensions.
- The backend language or library is affected by null-byte truncation (PHP <5.3.4, older versions of Java).
- There is a truncation point in the server-side path concatenation process.
Execution Outline:
1. The Principle of Null Byte Truncation and Environmental Detection
2. Null-byte truncation during file uploads
3. The file contains null-byte truncation.
4. Modern alternative (PHP>= 5.3.4)

