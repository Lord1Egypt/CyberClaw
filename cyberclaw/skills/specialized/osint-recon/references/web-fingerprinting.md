# Web Fingerprinting

## Checklist of Inspection Items

### HTTP Response Header Fingerprinting
| Response Header | Inferred Information | Example |
|--------|---------|------|
| `Server` | Web server | `nginx/1.18.0`, `Apache/2.4.41`, `GitHub.com` |
| `X-Powered-By` | Backend language/framework | `PHP/7.4.3`, `Express`, `Next.js` |
| `X-AspNet-Version` |.NET Version | `4.0.30319` |
| `Set-Cookie` | Framework features | `PHPSESSID`→PHP, `JSESSIONID`→Java, `csrf_token`→Django |
| `X-Generator` | CMS | `Hugo`,`WordPress`,`Ghost` |
| `X-DRupal-Cache` | CMS | Drupal |
| `Via` | Proxy/CDN | `1.1 varnish`→Varnish CDN |

### HTML Source Code Fingerprint
```python
import re

# WordPress
wp_signs = ['wp-content', 'wp-includes', 'wordpress']
# Hexo
hexo_signs = ['hexo', 'hexo-theme']
# Hugo
hugo_signs = ['hugo', 'gohugo']
# Jekyll
jekyll_signs = ['jekyll']
# Next.js
next_signs = ['__NEXT_DATA__', '_next/']
# Vue
vue_signs = ['data-v-', '__vue__']
# React
react_signs = ['data-reactroot', '__react']

def detect_framework(html):
    html_lower = html.lower()
    frameworks = []
    checks = {
        'WordPress': wp_signs,
        'Hexo': hexo_signs,
        'Hugo': hugo_signs,
        'Jekyll': jekyll_signs,
        'Next.js': next_signs,
        'Vue': vue_signs,
        'React': react_signs,
    }
    for name, signs in checks.items():
        if any(s in html_lower for s in signs):
            frameworks.append(name)
    return frameworks
```

### JavaScript File Fingerprint
- Framework-specific JS file path: `/wp-includes/js/` → WordPress
- Vue/React DevTools detection: `__VUE_DEVTOOLS_GLOBAL_HOOK__`, `__REACT_DEVTOOLS_GLOBAL_HOOK__`
- The framework version is typically specified in JS comments or in variables.

### CSS Fingerprint
- `/wp-content/themes/` → WordPress
- Class name of the Hexo theme's feature class
- Bootstrap/Tailwind class features

### Feature Files
| File Path | Inferred Information |
|---------|---------|
| `/robots.txt` | CMS Information, Hidden Paths |
| `/sitemap.xml` | Site Structure |
| `/favicon.ico` | Framework default icon |
| `/.well-known/security.txt` | Safety Contact Information |
| `/humans.txt` | Developer Information |
| `/.git/HEAD` | Git repository leak |
| `/.env` | Environment variable leakage |

## GitHub Pages Features
- Response header `Server: GitHub.com`
- `X-GitHub-Request-Id` exists
- `X-Cache: HIT` + `X-Fastly-Request-ID` → Fastly CDN
- `Via: 1.1 varnish` → Varnish cache
- Common frameworks: Jekyll, Hexo, Hugo

---

## WAF Detection

### Common WAF Detection Features
| WAF | Response headers/page characteristics | Intercepted status codes |
|-----|----------------|-----------|
| Cloudflare | `Server: cloudflare`, `CF-Ray` | 403 |
| AWS WAF | `x-amz-request-id`, `x-amz-cf-id` | 403 |
| Alibaba Cloud WAF | Cookie contains `acw_tc` | 405/403 |
| Tencent Cloud WAF | Specific JSON interception page | 403 |
| Baota WAF | Intercepting pages containing the word "Baota" | 403 |
| Safedog | The intercepted page contains "safedog" | 403/404 |
| ModSecurity | Specific 403 + Server header | 403 |
| Nginx WAF | `HTTP/1.1 444` or special 403 | 444/403 |

### WAF Detection Methods
1.**Comparison of normal requests versus attack requests**— Send requests containing attack characteristics and observe the differences in the responses.
2.**Response header inspection**— Some WAFs add specific response headers.
3.**Cookie Check**— Some WAF configurations track cookies.
4.**Abnormal status code**— The attack request returns an abnormal status code (403/406/429/444)

### Common WAF bypass payloads that trigger alerts
```
/?id=1' OR 1=1--
/?search=<script>alert(1)</script>
/../../../etc/passwd
/?file=php://filter/convert.base64-encode/resource=index
```

---

## Source Code Leak Detection

### Common Types of Source Code Leaks and Their Detection
| Type | Path | Detection Method | Hazard Level |
|------|------|---------|---------|
| Git repository | `/.git/config`, `/.git/HEAD` | 200 and contains Git content | 🔴 Critical |
| SVN Repository | `/.svn/entries` | 200 and contains SVN content | 🔴 Critical |
|.DS_Store | `/.DS_Store` | Parse the directory structure after downloading | 🟡 Medium |
|.env file | `/.env` | Contains DB_PASSWORD and other sensitive information | 🔴 Critical |
| web.config | `/web.config` | IIS configuration leakage | 🟡 Medium |
| Backup files | `/.bak`, `/.swp`, `/.old`, `/.tar.gz` | Download directly | 🟡 Medium |
| Docker | `/Dockerfile`, `/docker-compose.yml` | Container configuration | 🟡 Medium |
| package.json | `/package.json` | Node.js dependencies | 🟢 Low |
| composer.json | `/composer.json` | PHP dependencies | 🟢 Low |
| webpack | `/webpack.json`, `/map Files` | source mapping | 🟡 Medium |

### Git Leak Exploitation Process
1. Access `/.git/HEAD` → Obtain the ref path.
2. Access `/.git/config` → Obtain remote repository information
3. Access `/.git/objects/` → Iterate through Git objects
4. Use the GitHack/scrabble tool to automatically restore the source code.

### List of Scan Paths for Sensitive Files
```
/.git/config
/.git/HEAD
/.svn/entries
/.DS_Store
/.env
/.env.bak
/.env.local
/web.config
/config.php
/config.yml
/backup.sql
/database.sql
/db.sql
/phpinfo.php
/test/
/debug/
/console/
/admin/
/wp-config.php
/robots.txt
/sitemap.xml
/.well-known/security.txt
```
