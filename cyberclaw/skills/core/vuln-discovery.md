---
name: vuln-discovery
description: Vulnerability Discovery Process — Scanning for vulnerabilities based on the results of information gathering
---

# Vulnerability Discovery Skill

Based on the results of information collection, systematically identify the security vulnerabilities present in the target.

##execution step

### 1. Known CVE Matches
- Search for the corresponding CVE based on the identified service version.
- Give priority attention to Critical/High severity levels.
- Record the CVE ID, affected versions, and exploitation conditions.

### 2. Web Vulnerability Scanning
- SQL injection detection
- XSS detection (reflected/storage/DOM-based)
- SSRF detection
- LFI/RFI detection
- Command Injection Detection
- File Upload Vulnerability Detection

### 3. Configuration Defect Detection
- Default credential testing
- Information leakage detection
- Unauthorized access detection
- CORS configuration detection
- HTTPS configuration detection

###4. output
- Vulnerability list (type, severity level, URL, parameters, verification method)
