# Reference for Collecting Server Information

## 1. Open Ports & Service Version Identification

### Common nmap Commands
```bash
# Full-port scanning (slow but comprehensive)
nmap -p- -sV <target>

# Quick Scan of Common Ports
nmap -sV -top-ports 1000 <target>

# UDP port scanning
nmap -sU --top-ports 100 <target>

# Service version identification + OS detection
nmap -sV -O <target>
```

### The `python_execute` approach (when nmap is not available)
```python
import socket

def scan_port(host, port, timeout=2):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        result = s.connect_ex((host, port))
        s.close()
        return result == 0
    except:
        return False

host = "target.com"
common_ports = [21,22,23,25,53,80,110,143,443,445,993,995,1433,1521,3306,3389,5432,6379,8080,8443,9200,27017]
open_ports = [p for p in common_ports if scan_port(host, p)]
print(f"Open ports: {open_ports}")
```

### Service Version Identification (Banner Grabbing)
```python
import socket

def grab_banner(host, port, timeout=3):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        s.connect((host, port))
        # The HTTP service sends a request to retrieve the banner.
        if port in [80, 443, 8080, 8443]:
            s.send(b"HEAD / HTTP/1.1\r\nHost: " + host.encode() + b"\r\n\r\n")
        else:
            s.send(b"\r\n")
        banner = s.recv(1024).decode('utf-8', errors='ignore')
        s.close()
        return banner[:200]
    except:
        return None
```

## 2. True IP Detection (Source server IP behind the CDN)

### Method 1: DNS History
- SecurityTrails (`securitytrails.com`)
- DNSHistory (`dnshistory.org`)
- ViewDNS (`viewdns.info`)
- Netcraft Site Report (`sitereport.netcraft.com`)

### Method 2: Global Ping
```python
import requests
# Using the multi-location Ping service
urls = [
    f"https://www.whatsmydns.net/#A/{domain}",
    f"https://ping.pe/{domain}",
    f"https://tools.keycdn.com/curl?url={domain}",
]
# If different regions resolve to different IP addresses, this indicates that a CDN is being used.
# If multiple locations resolve to the same IP address, that IP address may be the actual source server.
```

### Method 3: Extraction of Email Headers
- Register/login to the target website and receive the email.
- View the `Received:` field in the email header.
- May expose the actual IP address of the email server.

### Method Four: Subdomain Resolution
- A CDN typically serves only the primary domain name.
- Subdomains (such as mail.ftp.dev.staging) may resolve directly to the source server's IP address.
- Check the A records of all subdomains and exclude CDN IPs.

### Method 5: SSL Certificate Search
```python
import requests
domain = "target.com"
r = requests.get(f"https://crt.sh/?q=%.{domain}&output=json")
if r.status_code == 200:
    # Find the IP addresses associated with the certificates for different subdomains.
    for entry in r.json():
        print(entry.get('name_value', ''))
```

## 3. Operating System Fingerprinting

###TTL inference
| TTL value | Possible operating systems |
|--------|-------------|
| ≈ 64 | Linux / Unix / macOS |
| ≈ 128 | Windows |
| ≈ 255 | Network equipment / legacy Unix |

```python
import subprocess
# Ping to obtain TTL
result = subprocess.run(['ping', '-c', '1', host], capture_output=True, text=True)
# Windows: ping -n 1 host
# Extract TTL from the output.
import re
ttl_match = re.search(r'TTL[=:]\s*(\d+)', result.output, re.I)
if ttl_match:
    ttl = int(ttl_match.group(1))
    if ttl <= 64:
        print("Inference: Linux/Unix")
    elif ttl <= 128:
        print("Inference: Windows")
    else:
        print("Inference: Network equipment")
```

### Nmap OS Detection
```bash
nmap -O <target>
# More aggressive (requires root access)
sudo nmap -O --osscan-guess <target>
```

## 4. Middleware Version Identification

### Analysis of HTTP Response Headers
```
Server: Apache/2.4.49 (Ubuntu)
Server: nginx/1.18.0
Server: Microsoft-IIS/10.0
X-Powered-By: PHP/7.4.3
X-Powered-By: Express
X-AspNet-Version: 4.0.30319
```

### Error Page Characteristics
- Apache: The default 404 page contains the word "Apache."
- Nginx: The default 404 page contains the text "nginx".
- IIS: The default error page contains IIS version information.
- Tomcat: The default 404 page contains the Apache Tomcat version information.

### Feature File Detection
```python
import requests
target = "https://target.com"
# Apache
r = requests.get(f"{target}/server-status")  # 403 = Exists
r = requests.get(f"{target}/server-info")    # 403 = Exists
# Nginx
r = requests.get(f"{target}/nginx_status")   # Potential exposure status
# Tomcat
r = requests.get(f"{target}/manager/html")   # Management Interface
# IIS
r = requests.get(f"{target}/aspnet_client/") # ASP.NET feature
```

## 5. Database Identification

### Port Scanning
| Database | Default Port | Description |
|--------|---------|------|
| MySQL | 3306 | Most common |
| PostgreSQL | 5432 | Commonly used in Rails/Django |
| MSSQL | 1433 | Windows environment |
| MongoDB | 27017 | NoSQL |
| Redis | 6379 | Cache/Messaging Queue |
| Oracle | 1521 | Enterprise-level |
| Memcached | 11211 | Cache |

### Error Message Characteristics
- MySQL: `You have an error in your SQL syntax`
- PostgreSQL: `ERROR: syntax error at or near`
- MSSQL: `Microsoft SQL Server`
- Oracle: `ORA-01756`

### python_execute Detection
```python
import socket

def check_db(host, port, timeout=2):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        s.connect((host, port))
        # Attempting to read the banner.
        s.send(b"\r\n")
        banner = s.recv(1024)
        s.close()
        return banner.hex()[:40], banner[:100]
    except:
        return None, None

db_ports = {
    3306: "MySQL", 5432: "PostgreSQL", 1433: "MSSQL",
    27017: "MongoDB", 6379: "Redis", 1521: "Oracle",
}
for port, name in db_ports.items():
    hex_banner, banner = check_db(host, port)
    if hex_banner:
        print(f"[+] {name} ({port}): {banner}")
```
