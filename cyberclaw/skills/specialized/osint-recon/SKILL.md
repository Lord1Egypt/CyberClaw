---
name: osint-recon
description: "OSINT Open-Source Intelligence Collection Knowledge Base — The Four-Dimensional Information Collection Model (server → website → domain name → personnel): Dimension four (personnel information) triggered by specified conditions."
routing:
  phases: [recon]
  task_types: [osint, recon]
---

# OSINT Open-Source Intelligence Collection Knowledge Base

This practical knowledge base is designed for information gathering, reconnaissance, and social engineering scenarios. It provides the**four-dimensional information-gathering model**(server information → website information → domain name information → personnel information), as well as specific instructions on how to use the tools and techniques for extracting data.

The difference between**and `recon` Skill:**:
- `recon` → Technical-level reconnaissance (port scanning, DNS queries, directory enumeration) — Basic version
- `osint-recon` → Full-spectrum reconnaissance (server + website + domain name + personnel/social engineering) — advanced version

## Core Principles

1.**Full coverage across four dimensions**— the three dimensions of servers, websites, and domain names are always enforced; the personnel dimension is triggered based on specific conditions.
2.**Extract all extractable information from the page**— do not look only at the HTTP headers; also examine the HTML content, JS files, and comments.
3.**From passive to active**— first examine the response headers, DNS, and WHOIS data (passive); then perform port scanning and directory enumeration (active).
4.**Self-inspection of completion status across dimensions**— For each inspection round, determine which dimensions have been completed ✅ and which have not ❌; [DONE] may only be marked once all dimensions have been completed.
5.**External links as leads**— Every external link on a page may serve as a source of information.
6.**Structured Output**— All findings are summarized in a Markdown report.

## Four-Dimensional Information Collection Model

### Dimension 1: Server Information
| Inspection Item | Tool/Method | Description |
|--------|----------|------|
| Open Ports & Service Versions | MCP nmap / `python_execute` + socket | Full-port scan or common ports (21/22/80/443/3306/6379/8080/8443) |
| Real IP detection | DNS history / global ping / email header extraction | Source-server IP behind CDN — SecurityTrails/DNSHistory/global ping |
| Operating System Fingerprinting | TTL inference + Nmap OS detection | Linux: TTL ≈ 64; Windows: TTL ≈ 128; Unix: TTL ≈ 255 |
| Middleware version | Response header Server + error page + feature file | Apache/Nginx/IIS/Tomcat version identification |
| Database identification | Port scanning + error messages + characteristic behaviors | MySQL (3306)/Redis (6379)/MongoDB (27017)/MSSQL (1433) |

### Dimension Two: Website Information
| Inspection Item | Tool/Method | Description |
|--------|----------|------|
| Website Architecture | Response headers + page characteristics + JS libraries | OS + middleware + database + programming language + framework → complete technology stack |
| Web fingerprints | `fetch` + response feature matching | CMS type, front-end framework, JS libraries, template engine |
| WAF detection | wafw00f logic + response characteristics | intercepted pages/special response headers/abnormal status codes |
| Sensitive directories & sensitive files | `python_execute` + Common path dictionary | /admin /backup /config /api /robots.txt /sitemap.xml |
| Source code leaks | Check common leakage paths |.git/,.svn/,.DS_Store/,.env/web.config/, backup files (.bak/,.swp/,.old) |
| On-site query | Reverse lookup of domain names for the same IP address | Webmaster tools / Weibu Online / crt.sh: IP address lookup |
| C-section query | Scan for live hosts in the same subnet | nmap-sn scan the /24 subnet |

### Dimension Three: Domain Name Information
| Inspection Item | Tool/Method | Description |
|--------|----------|------|
| WHOIS Registration Information | `python_execute` + whois API/command | Registrant/Registrar/NS servers/Registration date/Expiry date |
| ICP Filing Information | MIIT Filing Inquiry API | Only domain names in the Chinese mainland require verification; overseas domain names do not need filing. |
| Subdomain Discovery | crt.sh + Brute-forcing + Search Engines + DNS Zone Transfer | Multi-method cross-validation to ensure comprehensive coverage |
| Full DNS record set | `python_execute` + dnspython/socket | Full queries for A/CNAME/MX/TXT/NS/SPF/SOA records |
| Certificate Transparency Log | crt.sh / Censys / CertSpotter | Discover historical certificates, subdomains, and associated domains |

### Dimension Four: Personnel Information ⚡ Condition Trigger
**⚠️ This dimension is executed only when one of the following conditions is met:**
- The user command explicitly mentions terms such as "social engineering/social manipulation/personnel information/author tracking/personality profiling," etc.
- The target website provides clear author information (meta author tag, About page, contact details).

**Situations in which social engineering should not be used:**: On the official website of a typical company, there are no individual authors or users; the only requirement is to "scan the target"; the target is an IP address or an internal network address.

| Tracking Direction | Method | Description |
|----------|------|------|
| Author identifier extraction | Page meta author tag, about page | Username, nickname, email address |
| GitHub Tracking | `fetch` + GitHub API | Repositories, language preferences, contribution history, email address |
| Social Media | Extract links from pages → Access | Bilibili, Weibo, Zhihu, Twitter, LinkedIn |
| Cross-platform linking | Search other platforms using your username/email | Cross-platform search using the same ID |
| History of commits | GitHub commits → commit email | Link to other projects and identities |
| Leak Detection | GitHub Historical Code Search |.env, config, and key leaks |

## First-Pass Workflow

1.**accesses the target**→ `fetch` to retrieve the home page, extracts the HTTP headers + HTML content.
2.**Dimension 1: Server Information**→ Port scanning, real IP address, OS fingerprinting, middleware/database identification
3.**Dimension 2: Website Information**→ Web fingerprints, WAF detection, sensitive directory/source-code leaks, and related websites/C segments
4.**Dimension Three: Domain Name Information**→ WHOIS, ICP filing, subdomains, DNS records, certificate transparency
5.**Dimension Four (Condition Trigger)**→ Extract author information, enable cross-platform tracking, and aggregate information.
6.**Self-assessment of completion across dimensions**→ Confirm that each dimension has undergone at least one round of inspection.
7.**Summary Report**→ Generate a reconnaissance report in Markdown format

## Scenario Routing

| Scenario | Reference Document | Core Content |
|------|---------|---------|
| Server Information Collection | `server-recon.md` | Port scanning, real IP address, OS fingerprinting, middleware/database identification |
| Website information collection | `website-recon.md` | Architecture/fingerprinting/WAF/sensitive directories/source-code leaks/related websites/C-section |
| Web fingerprinting | `web-fingerprinting.md` | Framework detection, version identification, and technology stack inference |
| Author Tracking Method | `author-tracking.md` | Extract author information from the page → Cross-platform tracking → Information aggregation |
| OSINT Tool Usage | `osint-toolkit.md` | crt.sh, GitHub API, search engine dorks, related websites/C-segment/ICP |
| Social Engineering Information Summary | `social-engineering-intel.md` | Profile Analysis, Relationship Networks, Information Cross-Verification |
| Reconnaissance Report Template | `recon-report-template.md` | Standard Markdown Report Format (Four-Dimensional) |

## ⭐ Common Code Extraction Snippets

### Extracting All External Links from HTML
```python
import re
html = "..."  # The HTML retrieved via `fetch`
links = re.findall(r'href=["\'](https?://[^"\']+)["\']', html)
for link in set(links):
    print(link)
```

### Extracting Author Information from HTML
```python
import re
# meta author
author = re.findall(r'<meta\s+name=["\']author["\']\s+content=["\']([^"\']+)["\']', html)
# About page link
about_links = re.findall(r'href=["\']([^"\']*(?:about|me|contact)[^"\']*)["\']', html, re.I)
```

### Query CRT.SH subdomains
```python
import requests
domain = "example.com"
r = requests.get(f"https://crt.sh/?q=%.{domain}&output=json")
if r.status_code == 200:
    for entry in r.json():
        print(entry['name_value'])
```

### GitHub User Information
```python
import requests
username = "target_user"
r = requests.get(f"https://api.github.com/users/{username}")
if r.status_code == 200:
    data = r.json()
    print(f"Name: {data.get('name')}")
    print(f"Bio: {data.get('bio')}")
    print(f"Email: {data.get('email')}")
    print(f"Blog: {data.get('blog')}")
    print(f"Location: {data.get('location')}")
    print(f"Company: {data.get('company')}")
```

### WAF Detection (Response Feature Method)
```python
import requests
url = "https://target.com"
# Normal request
r1 = requests.get(url)
# A request that triggers the WAF (containing attack indicators)
r2 = requests.get(url + "/?id=1' OR 1=1--")
# Comparative response
if r1.status_code != r2.status_code or len(r1.text) != len(r2.text):
    print("[!] A WAF may be present.")
    print(f"Normal status code: {r1.status_code}; attack status code: {r2.status_code}")
```

### Off-site lookup (reverse lookup of domain names using the same IP address)
```python
import requests
ip = "1.2.3.4"
# Use the Chinaz API or other reverse lookup interfaces.
# You can also use crt.sh to query certificates associated with the same IP address.
r = requests.get(f"https://crt.sh/?q={ip}&output=json")
```
