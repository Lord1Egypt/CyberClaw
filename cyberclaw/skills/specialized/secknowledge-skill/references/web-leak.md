# Web Security – Information Leakage

> Source: WooYun Vulnerability Database | extracted from web-file-infra.md

## III. Information Leakage

### 3.1 The Nature of the Vulnerability

```
The essence of information leakage: Attack surface exposure → breach in the trust chain → deep-penetration exploitation
A single leak can cause the entire chain of trust to collapse.
      sound code-> Configuration → Database → Internal Network → Everything is compromised
```

### 3.2 Dictionary of Sensitive File Path Names

Version control leakage:

```bash
# Git leak (highest detection priority)
/.git/config          # Includes the remote repository address
/.git/HEAD            # Current branch
/.git/index           # Temporary Storage Area Index
/.git/logs/HEAD       # Operational Logs

# SVNlet out
/.svn/entries         # SVN 1.6 and below
/.svn/wc.db           # SVN 1.7+ SQLite database

# Tools used: dvcs-ripper, GitHack, svn-extractor
```

Backup file leakage:

```bash
# Compressed archive backup (530 matches found)
/wwwroot.rar | /www.zip | /web.rar | /backup.zip | /site.tar.gz
/{domain}.zip | /{domain}.rar

# SQL Backup (136 matches found)
/backup.sql | /database.sql | /db.sql | /dump.sql

# Configuration backup (101 matches found)
/config.php.bak | /web.config.bak | /.env.bak
/config_global.php.bak
```

Configuration file leak:

```bash
# be in common use
/.env | /.env.local | /.env.production
/config.yml | /config.json | /appsettings.json

# PHP
/config.php | /include/config.php | /data/config.php

# Java/Spring
/WEB-INF/web.xml | /WEB-INF/classes/application.properties
/WEB-INF/classes/jdbc.properties

# .NET
/web.config | /connectionStrings.config
```

Probe/debugging/log files:

```bash
# Probe file
/phpinfo.php | /info.php | /test.php | /probe.php

# log file
/ctp.log | /logs/ctp.log | /debug.log | /storage/logs/

# Management Interface
/phpmyadmin/ | /pma/ | /adminer.php
/swagger-ui.html | /api-docs
/actuator/env                    # Spring Boot
```

### 3.3 Detection Methodology

```
Phase 1 Passive collection: Response headers (Server/X-Powered-By) → error pages → robots.txt → source-code comments/JS
Phase 2 Targeted detection: Version control (`.git/`.svn) → backup files (domain name/date) → sensitive paths
Phase 3: Search Engines – Google Hacking Syntax
```

Quick Guide to Google Hacking:

```
site:target.com filetype:sql | filetype:bak | filetype:zip
site:target.com filetype:env | filetype:log
site:target.com inurl:.git | inurl:.svn
site:target.com inurl:phpinfo | intitle:phpinfo
site:target.com "db_password" | "mysql_connect"
```

### 3.4 Information Utilization Chain

```
Source code leak-> Configuration File → Database Credentials → Database Takeover → Server Privilege Escalation
version control-> Source-code auditing → SQL injection, etc. → administrative privileges → file upload leading to shell access
Configuration leakage-> DBcatenation string-> Database → User Data → Business Takeover
Log leak-> Session  -> Identity hijacking → business data → lateral movement
APIInterface-> Credential/password → decryption → batch control → comprehensive penetration
Third-party credential-> SMS/OSS → verification code → account takeover → data breach
```

### 3.5 Defensive Measures

Nginx Secure Configuration:

```nginx
location ~ /\.(git|svn|env|htaccess|htpasswd) { deny all; return 404; }
location ~ \.(bak|sql|log|config|ini|yml)$ { deny all; return 404; }
location ~* /(backup|bak|old|temp|test|dev)/ { deny all; return 404; }
autoindex off;
server_tokens off;
```

Apache Security Configuration:

```apache
<FilesMatch "\.(git|svn|env|bak|sql|log|config)">
    Order Allow,Deny
    Deny from all
</FilesMatch>
Options -Indexes
ServerSignature Off
```

CI/CD integration: Scan sensitive files before deployment-> Disable. git/ and.svn deployment-> Encrypt configuration files.

---


