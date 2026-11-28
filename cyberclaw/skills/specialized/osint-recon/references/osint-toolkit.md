# OSINT Tool User's Manual

## 1. crt.sh — Certificate Transparency Subdomain Query

###use
```python
import requests

def query_crtsh(domain):
    """Query subdomains using crt.sh."""
    url = f"https://crt.sh/?q=%25.{domain}&output=json"
    try:
        r = requests.get(url, timeout=30)
        if r.status_code == 200:
            data = r.json()
            subdomains = set()
            for entry in data:
                name = entry.get('name_value', '')
                for n in name.split('\n'):
                    n = n.strip().lower()
                    if n and '*' not in n:
                        subdomains.add(n)
            return sorted(subdomains)
    except Exception as e:
        return [f"Query failed: {e}"]
    return []
```

###pay attention to
- crt.sh may be relatively slow; set the timeout to 30 seconds.
- The results include wildcard certificates (`*.example.com`) and need to be filtered.
- Return after deduplication

## 2. GitHub API — Code and User Search

### Search for code (to detect leaks)
```python
def search_github_code(query, max_results=10):
    """Search GitHub code (to detect key/configuration leaks)"""
    url = "https://api.github.com/search/code"
    params = {'q': query, 'per_page': max_results}
    headers = {'Accept': 'application/vnd.github.v3+json'}
    
    r = requests.get(url, params=params, headers=headers)
    if r.status_code == 200:
        items = r.json().get('items', [])
        return [{
            'repo': item['repository']['full_name'],
            'path': item['path'],
            'url': item['html_url'],
        } for item in items]
    return []
```

### Common Search Dorks
```
"domain.com" password
"domain.com" api_key
"domain.com" secret
"domain.com" .env
filename:.env domain.com
filename:config domain.com
org:company-name password
```

##3.DNS query

### Python Built-in DNS Queries
```python
import socket

def dns_lookup(domain):
    """Basic DNS Query"""
    results = {}
    try:
        # Atake notes
        results['A'] = socket.gethostbyname_ex(domain)[2]
    except:
        results['A'] = 'Analysis failed'
    
    return results
```

### Complete DNS Query (requires dnspython)
```python
# If the environment has dnspython
try:
    import dns.resolver
    
    def full_dns_lookup(domain):
        record_types = ['A', 'AAAA', 'CNAME', 'MX', 'TXT', 'NS']
        results = {}
        for rtype in record_types:
            try:
                answers = dns.resolver.resolve(domain, rtype)
                results[rtype] = [str(r) for r in answers]
            except:
                pass
        return results
except ImportError:
    pass
```

##4.WHOIS query

### online WHOISAPI
```python
def whois_lookup(domain):
    """Perform a WHOIS lookup via the online API."""
    # Use the free API at whoisjson.com.
    url = f"https://whoisjson.com/api/v1/whois?domain={domain}"
    try:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            data = r.json()
            return {
                'registrar': data.get('registrar'),
                'creation_date': data.get('creation_date'),
                'expiration_date': data.get('expiration_date'),
                'name_servers': data.get('name_servers'),
                'registrant': data.get('registrant'),
            }
    except:
        pass
    return {}
```

## 5. Google Dorking

### Common Search Syntax
| Grammar | Purpose | Example |
|------|------|------|
| `site:` | Restricted domain name | `site:github.com "unclec"` |
| `intitle:` | Title Keywords | `intitle:"index of" site:example.com` |
| `inurl:` | URL Keywords | `inurl:admin site:example.com` |
| `filetype:` | File type | `filetype:pdf site:example.com` |
| `"exact phrase"` | Exact Match | `"UncleCheng" security` |
| `related:` | Related Websites | `related:github.com` |

### Common search dorks for information gathering
```
site:github.com "Target username"
site:bilibili.com "Target username"
site:zhihu.com "Target username"
"Email: @domain.com"
"cell-phone number"
```

## 6. Shodan/Censys (requires an API key)

### Shodan Search
```python
def shodan_search(api_key, query):
    import shodan
    api = shodan.Shodan(api_key)
    try:
        results = api.search(query)
        return [{
            'ip': result['ip_str'],
            'port': result['port'],
            'org': result.get('org', ''),
            'data': result['data'][:200],
        } for result in results['matches'][:10]]
    except Exception as e:
        return [f"Shodan query failed: {e}"]
```

## 7. Wayback Machine

### Query Historical Snapshots
```python
def wayback_query(domain):
    """Search the Wayback Machine's historical snapshots"""
    url = f"http://archive.org/wayback/available?url={domain}"
    try:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            data = r.json()
            snapshots = data.get('archived_snapshots', {})
            if snapshots.get('closest'):
                return snapshots['closest']['url']
    except:
        pass
    return None
```

## 8. On-site lookup (reverse lookup of the domain name from the same IP address)

### Online Tools
| Tool | URL | Description |
|------|-----|------|
| Webmaster Tools | `stool.chinaz.com` | Most commonly used in China |
| Weibu Online | `x.threatbook.cn` | Threat Intelligence + Secondary Sites |
| crt.sh | `crt.sh` | Use an IP address to find the domain name associated with the certificate |
| Censys | `search.censys.io` | Global Asset Search |
| Search | `fofa.info` | Spatial search engine |

### Python_execute side-site query
```python
import requests

def reverse_ip_lookup(ip):
    """Reverse lookup the domain names associated with the same IP address using crt.sh."""
    domains = set()
    try:
        r = requests.get(f"https://crt.sh/?q={ip}&output=json", timeout=30)
        if r.status_code == 200:
            for entry in r.json():
                for name in entry.get('name_value', '').split('\n'):
                    name = name.strip()
                    if name and '*' not in name:
                        domains.add(name)
    except Exception as e:
        print(f"crt.sh query failed: {e}")
    return sorted(domains)

# make use of
ip = "1.2.3.4"
result = reverse_ip_lookup(ip)
print(f"[+] Same IP domain name ({len(result)}):")
for d in result:
    print(f"  - {d}")
```

## 9. Segment C query (live hosts within the same subnet)

### Online Tools
| Tool | URL | Description |
|------|-----|------|
| Fofa | `fofa.info` | `ip="1.2.3.0/24"` |
| Shodan | `shodan.io` | `net:1.2.3.0/24` |
| Censys | `search.censys.io` | `ip:/1.2.3.0-1.2.3.255/` |

### Python_execute C-section scanning
```python
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

def scan_c_segment(ip, timeout=1, max_workers=100):
    """Scan for surviving hosts in Segment C"""
    prefix = ".".join(ip.split(".")[:3])
    alive = []

    def check(host_ip):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(timeout)
            result = s.connect_ex((host_ip, 80))
            s.close()
            if result == 0:
                return host_ip
        except:
            pass
        return None

    targets = [f"{prefix}.{i}" for i in range(1, 255)]
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(check, t): t for t in targets}
        for future in as_completed(futures):
            result = future.result()
            if result:
                alive.append(result)

    return sorted(alive, key=lambda x: int(x.split(".")[-1]))

# make use of
ip = "1.2.3.4"
hosts = scan_c_segment(ip)
print(f"[+] Surviving hosts in Section C ({len(hosts)}):")
for h in hosts:
    print(f"  - {h}")
```

## 10. ICP Filing Inquiry

### Online Tools
| Tool | URL | Description |
|------|-----|------|
| MIIT Record Filing Inquiry | `beian.miit.gov.cn` | Official and Authoritative |
| Website Administrator Tool: Record Filing Inquiry | `icp.chinaz.com` | Convenient Inquiry |
| Tianyancha | `tianyancha.com` | Enterprises + registered associations |
| Aizhan Website Registration Inquiry | `aizhan.com` | Batch Inquiry |

### python_execute ICP Record Filing Inquiry
```python
import requests

def icp_lookup(domain):
    """Query ICP filing information (using the public API)"""
    # Method 1: Use the chinaz API (an API key is required).
    # Method 2: Use the public query interface
    try:
        # Use a whois query to look up information about China domain names.
        url = f"https://whois.chinaz.com/{domain}"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        r = requests.get(url, headers=headers, timeout=10)
        # Analyze the filing information
        import re
        icp_match = re.search(r'Filing Number [::]\s*([^<\s]+)', r.text)
        if icp_match:
            return icp_match.group(1)
    except:
        pass

    # For overseas domain names, ICP filing is generally not required.
    return "No registration record found (the domain may be located overseas)."
```

## 11. Subdomain Discovery (Multiple Methods)

### Method Combination Strategy
1.**crt.sh**— Certificate Transparency (fastest)
2.**Search engine dork**— Google/Bing site: Search
3.**DNS brute-force attacks**— Common prefix dictionaries
4.**DNS zone transfer**— attempting AXFR
5.**JS File Analysis**— Extracting subdomains from page JavaScript code

### Python-based subdomain brute-forcing attack
```python
import socket
from concurrent.futures import ThreadPoolExecutor

def subdomain_brute(domain, wordlist=None, max_workers=20):
    """Subdomain brute-forcing"""
    if wordlist is None:
        wordlist = [
            'www', 'mail', 'ftp', 'admin', 'blog', 'dev', 'staging',
            'api', 'test', 'portal', 'cdn', 'ns1', 'ns2', 'mx',
            'app', 'web', 'git', 'ci', 'jenkins', 'jira',
            'vpn', 'remote', 'shop', 'store', 'news',
        ]

    found = []
    def check(sub):
        fqdn = f"{sub}.{domain}"
        try:
            ip = socket.gethostbyname(fqdn)
            return (fqdn, ip)
        except:
            return None

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = executor.map(check, wordlist)
        found = [r for r in results if r]

    return sorted(found, key=lambda x: x[0])

# make use of
domain = "example.com"
subs = subdomain_brute(domain)
print(f"[+] Subdomain discovery ({len(subs)}):")
for sub, ip in subs:
    print(f"  - {sub} → {ip}")
```

### DNS Zone Transfer Attempt
```python
import socket

def try_zone_transfer(domain):
    """Attempting DNS zone transfer"""
    # Retrieve NS records
    try:
        ns_servers = socket.getaddrinfo(domain, None)
    except:
        return []

    # Attempt to perform zone transfers for each NS server.
    # Note: This feature is typically disabled on modern DNS servers.
    import subprocess
    results = []
    try:
        result = subprocess.run(
            ['dig', 'axfr', domain, '@' + domain],
            capture_output=True, text=True, timeout=10
        )
        if 'XFR size' in result.stdout:
            results.append(result.stdout)
    except:
        pass

    return results
```
