# CTF Web Quick Reference

## Common Flag Locations

### Linux
```
/flag
/flag.txt
/flag.php
/var/www/html/flag.php
/home/ctf/flag
/root/flag
/tmp/flag
/opt/flag
/srv/flag
```

### Docker/Environment Variables
```
/proc/self/environ
/environment
/.env
```

### PHP-Specific
```php
// The flag in phpinfo()
// View the environment variables section
// View custom segments

// Common flag file names
flag.php
flag.txt
f1ag.php
fl4g.php
fl@g.php
th1s_1s_flag.php
```

## First-Pass Workflow

```
1. Access the target URL
   → View the page source code (Ctrl+U)
   → Check the HTTP headers (Server, X-Powered-By, Set-Cookie)
   → Verify the Cookie value (base64/JWT/serialized)

2. Check hidden information
   → robots.txt
   → .git/HEAD
   → .svn/
   → Backup files: index.php.bak, www.zip,.index.php.swp, index.php~
   → DS_Store: .DS_Store

3. Table of Contents Scan
   → /flag, /admin, /login, /upload, /api, /debug
   → /phpinfo.php, /info.php, /test.php
   → /console (Flask Debug), /actuator (Spring Boot)

4. If source code is available → conduct a code audit
   → Refer to php-code-audit-checklist.md

5. If source code is unavailable → proactive probing
   → SQL injection testing
   →XSStest
   → File Upload
   → SSTI testing
   → LFI/RFI
```

## Quick Test Command

```bash
# Check the basic information
curl -I http://target/              # HTTP headers
curl http://target/robots.txt        # robots
curl http://target/.git/HEAD         # gitlet out

# Common injection testing methods
' OR 1=1 --                          # SQLi
{{7*7}}                              # SSTI
<script>alert(1)</script>            # XSS
../../../etc/passwd                  # LFI
```

## Common Response Headers: Hint

| Response header | Meaning | Next step |
|--------|------|--------|
| `X-Forwarded-For: 127.0.0.1` | Local access required | Add the X-Forwarded-For header |
| `Server: nginx/1.x` | Server Type | Search for Known CVEs |
| `X-Powered-By: PHP/7.x` | PHP version | PHP-specific vulnerabilities |
| `Set-Cookie: role=guest` | Permission Control | Modify Cookie |
| `Hint: xxx` | Direct instruction | Follow the instructions |
| `Flag: xxx` | Sometimes directly in the headers | Check all response headers |

## Common Chain Shapes

### Simple Linked List in PHP
```
URL → source code → discovery of filtering → bypassing filtering → RCE → reading the flag
```

### PHP Multi-Step Chain
```
Entry page → Discover hint → Follow the redirect → Discover new page → Obtain source code → Analyze and exploit → RCE
```

### File Inclusion Chain
```
LFI → Read the source code (PHP: //filter) → Discover the inclusion point → Log poisoning/session inclusion → RCE
```

### SQL Injection Chain
```
Login box → SQLi → Read data → Discover the administrator password → Log in to the backend → Upload a webshell → RCE
```

### Deserialization Chain
```
Controllable serialized data → Analyze available gadgets → Construct an exploitation chain → RCE/SSRF/file reading vulnerabilities
```

## Common Clues in Coding/Encryption

| Feature | Possible encoding | Decoding method |
|------|---------|---------|
| At the end there is `=` | Base64 | `crypto_decode base64_decode` |
| `0-9a-f` Even length | Hex | `crypto_decode hex_decode` |
| `%XX` | URL encoding | `crypto_decode url_decode` |
| `&#xNN;` | HTML Entities | `crypto_decode html_decode` |
| `\uXXXX` | Unicode escape sequences | `crypto_decode unicode_decode` |
| Three segments `.` separated | JWT | `crypto_decode jwt_decode` |
| Dot-and-dash line | Morse | `crypto_decode morse_decode` |
| Hard to decipher but resembles letters | ROT13/Caesar | `crypto_decode rot13_decode` |
