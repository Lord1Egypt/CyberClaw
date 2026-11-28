# Web Deployment and Supply Chain Security

>**Source**: Derived from practical experience based on the WooYun vulnerability database, cloud security best practices, and insights distilled from the OWASP Supply Chain Security Guide.
>**Methodology**: WooYun Vulnerability Essence Formula + L1–L4 Systematic Analysis
>**Related**: AI application container escape testing → [ai-baseline-security.md] (ai-baseline-security.md)

---

## I. Supply Chain and Component Security

### 1.1 The Nature of the Vulnerability

```
Supply Chain Risks= Trust in third-party code × transitive dependency depth × update lag
```

In applications, 70–90% of the code comes from open-source components; a vulnerability in a high-risk component can affect tens of thousands of projects (e.g., Log4Shell and Polyfill.io).

### 1.2 Front-end Supply Chain

**npm/yarn dependency risks**

| Attack Type | Description | Typical Example |
|----------|------|----------|
| Malicious package | Malicious packages with similar names (typosquatting) | `crossenv` Steal environment variables |
| Prototype Pollution | `lodash`/`jQuery` Prototype Chain Pollution | CVE-2019-10744 |
| Dependency hijacking | A backdoor is implanted after the maintainer's account is taken over | `event-stream` Cryptojacking |
| CDN poisoning | JS hosted on public CDN services has been tampered with | Polyfill.io supply-chain attack |
| Injection construction | Execution of malicious commands via hooks in the `package.json` scripts | `postinstall` Script attack |

**Detection Method**

```bash
# Audit known vulnerabilities
npm audit
yarn audit

# Check for outdated dependencies
npm outdated

# View the depth of the dependency tree
npm ls --all | head -100

# Inspect suspicious installation scripts.
npm pack --dry-run  # View the files that will be installed.
cat node_modules/<pkg>/package.json | grep -A5 '"scripts"'
```

### 1.3 Back-end Supply Chain

**Python/pip**

```bash
# Known vulnerability audit
pip-audit
safety check

# View dependencies
pip list --outdated
pipdeptree  # Visualized Dependency Tree
```

**Java/Maven**

```bash
# OWASP Dependency-Check
mvn org.owasp:dependency-check-maven:check

# View the dependency tree
mvn dependency:tree
```

**Quick Reference to Common High-Risk Component Vulnerabilities**

| Component | CVE | Impact | Detection |
|------|-----|------|------|
| Log4j2 | CVE-2021-44228 | RCE | `${jndi:ldap://attacker/}` |
| Spring4Shell | CVE-2022-22965 | RCE | Spring Framework < 5.3.18 |
| FastJSON | CVE-2022-25845 | RCE | autoType deserialization |
| Apache Struts2 | CVE-2017-5638 | RCE | Content-Type injection |
| Jackson | CVE-2019-12384 | RCE | Polymorphic deserialization |
| Commons-Collections | CVE-2015-6420 | RCE | Java deserialization chain |
| jQuery | CVE-2020-11022 | XSS | <3.5.0 HTML injection |
| Lodash | CVE-2021-23337 | RCE | Template injection |

### 1.4 The Docker Image Supply Chain

```bash
# Image vulnerability scanning
trivy image <image:tag>
grype <image:tag>

# Inspect the base image
docker inspect <image> | grep -i "rootfs\|created\|author"

# View the history of image layers (to discover hidden files/keys)
docker history --no-trunc <image>
```

**Risk Point**:
- Use the `latest` tag instead of a fixed version number.
- The base image is too large (it includes unnecessary tools such as gcc and curl).
- Hardcoding keys/credentials in the Dockerfile
- Run the container as the root user.

### 1.5 Recommended SCA Tools

| Tool | Language/Scenario | Features |
|------|-----------|------|
| `npm audit` / `yarn audit` | JavaScript | Built-in, free |
| `pip-audit` / `safety` | Python | Free |
| OWASP Dependency-Check | Java/.NET | Open source, supports multiple languages |
| Snyk | All Languages | SaaS: The Most Comprehensive Vulnerability Database |
| Trivy | Containers/IaC/SBOM | Open source, fast |
| Grype | Container images | Open source, developed by Anchore |
| Renovate / Dependabot | Automatic upgrades | GitHub integration |

### 1.6 SBOM (Software Bill of Materials)

```bash
# Generate an SBOM (in CycloneDX format)
cyclonedx-npm --output sbom.json            # Node.js
cyclonedx-py --format json -o sbom.json      # Python
mvn org.cyclonedx:cyclonedx-maven-plugin:makeBom  # Java

# Generate an SBOM (in SPDX format)
syft <image> -o spdx-json > sbom.spdx.json   # Container images
```

SBOM uses: compliance auditing, license compliance, vulnerability tracking, and supply chain transparency.

### 1.7 Defensive Measures

-**Lock version**: Use `package-lock.json` / `Pipfile.lock` / `pom.xml` to fix the version.
-**Minimum dependencies for**: Periodically clean up unused dependencies to prevent the proliferation of transitive dependencies.
-**CI Integration**: Incorporate SCA scanning into the CI/CD pipeline and block builds upon the detection of vulnerabilities.
-**Private repository**: Use Nexus/Verdaccio proxies to avoid pulling directly from public repositories.
-**Signature verification**: npm supports `npm audit signatures` verifying package signatures.
-**Regularly update**: Configure Dependabot/Renovate to automatically create upgrade PRs.

---

II. Cloud Deployment and Server Security

### 2.1 The Nature of Risk

```
Deployment risks= Default configuration trust × exposure area × operational negligence
```

The security of application code does not equate to system security. Incorrect configurations in the deployment environment are often the first point of entry that attackers exploit.

### 2.2 Server Hardening Inspection

Port**and Service**

```bash
# Scan for open ports
nmap -sV -p- <target>

# Quick Reference for High-Risk Ports
# 22(SSH) 3306(MySQL) 6379(Redis) 27017(MongoDB) 9200(Elasticsearch)
# 8080 (Tomcat) 8443 (management) 2375 (Docker API) 10250 (Kubelet)
```

| Inspection Item | Safety Configuration | Risk |
|--------|----------|------|
| SSH | Disable root login, key authentication, and access via ports other than port 22 | Brute-force attacks |
| Database port | Bound only to 127.0.0.1/internal network IP | Unauthorized access |
| Redis | Setting passwords, disabling external network access, renaming dangerous commands | RCE (writing webshells/crontab/SSH commands) |
| MongoDB | Enable authentication and bind to the internal network | Data breach |
| Docker API | Binding to Unix sockets, enabling TLS | Container escape/RCE |
| Elasticsearch | X-Pack certification, external network access disabled | Data breach |
| Kubernetes API | RBAC, network policies, audit logs | Cluster takeover |

**Operating system hardening**

```bash
# Linux hardening audit
cat /etc/ssh/sshd_config | grep -E "PermitRootLogin|PasswordAuth|Port"
cat /etc/passwd | grep ':0:'          # Illegal root user
find / -perm -4000 2>/dev/null        # SUIDdocument
crontab -l                            # Scheduled-task backdoor
last -20                              # Recent login records
ss -tlnp                              # Monitoring port
iptables -L -n                        # Firewall rules
```

### 2.3 TLS/SSL/HTTPS Configuration

**Test Method**

```bash
# SSL/TLS Configuration Check
nmap --script ssl-enum-ciphers -p 443 <target>
testssl.sh <target>
sslyze <target>

# Online inspection
# https://www.ssllabs.com/ssltest/
```

**Frequently Asked Questions**

| Issue | Risk | Fix |
|------|------|------|
| TLS 1.0/1.1 not disabled | BEAST/POODLE attacks | Only TLS 1.2+ enabled |
| Weak cipher suites (RC4/DES/MD5) | Downgrade attacks | Use AES-GCM/ChaCha20 |
| Certificate expired/self-signed | Man-in-the-middle attack | Use Let's Encrypt/CA certificates |
| Missing HSTS header | SSL Strip | `Strict-Transport-Security: max-age=31536000` |
| Mixed content (HTTP + HTTPS) | Content hijacking | HTTPS across the entire site + CSP |

**Nginx Security Configuration Reference**

```nginx
server {
    listen 443 ssl http2;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers 'ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256';
    ssl_prefer_server_ciphers on;
    
    # Safety helmet
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Content-Type-Options nosniff;
    add_header X-Frame-Options DENY;
    add_header X-XSS-Protection "1; mode=block";
    add_header Content-Security-Policy "default-src 'self'";
    add_header Referrer-Policy strict-origin-when-cross-origin;
    
    # Hidden version
    server_tokens off;
    
    # List of prohibited items
    autoindex off;
}
```

### 2.4 Cloud Service Security

**General Cloud Risks (AWS/Azure/GCP/Alibaba Cloud)**

| Risk | Detection Method | Impact |
|------|----------|------|
| S3/OSS bucket publicly accessible | `aws s3 ls s3://bucket --no-sign-request` | Data breach |
| IAM permissions are too broad | Check the `*` wildcard policy | Permission escalation |
| Security group fully open | Checking ingress rule `0.0.0.0/0` | Exposing internal services |
| Hardcoded keys | `trufflehog`/`gitleaks` Scan code repositories | Account takeover |
| Metadata Service | `curl `169.254.169.254` (SSRF exploitation) | Credential theft |
| Logging is not enabled | CloudTrail/ActionTrail auditing | Traceability unavailable |

**Risks associated with PaaS platforms (Railway/Vercel/Heroku/Netlify)**

| Risk | Description | Detection |
|------|------|------|
| Environment variable leakage | Build logs/error pages exposing ENV variables | View publicly accessible build logs |
| Domain name takeover | CNAME pointing to a deleted PaaS application | `dig CNAME <domain>` Check hanging records |
| Shared runtime escape | Insufficient isolation between multi-tenant containers | Detection of services on the same node |
| Deployment credential leakage | API tokens stored in plaintext in CI configurations | Review CI/CD configuration files |
| Function Injection | Event Injection in Serverless Functions | Testability of Event Parameter Control |

**Cloud Key Leakage Detection**

```bash
# Code repository scanning
gitleaks detect --source=. --verbose
trufflehog git https://github.com/org/repo

# Common leakage locations
.env / .env.production / .env.local
docker-compose.yml
CI configuration:.github/workflows/*.yml /.gitlab-ci.yml / Jenkinsfile
Front-end code: next.config.js /.env.NEXT_PUBLIC_*
```

### 2.5 Container and Orchestration Security

>**AI Application Container Escape**: A methodology for testing container escape in AI Agent/LLM deployment environments → [ai-baseline-security.md] (ai-baseline-security.md) §20

**Docker Security Check**

```bash
# The container runs without root privileges.
docker inspect <container> | grep '"User"'

# Check privilege mode
docker inspect <container> | grep '"Privileged"'

# Check the mount status (sensitive directories)
docker inspect <container> | grep -A10 '"Mounts"'

# CheckCapabilities
docker inspect <container> | grep -A20 '"CapAdd"'
```

**Kubernetes Security Audit**

```bash
# RBACaudit
kubectl auth can-i --list --as=system:serviceaccount:default:default
kubectl get clusterrolebinding -o wide

# Podsafe
kubectl get pods -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.spec.securityContext}{"\n"}{end}'

# Plain-text inspection of secrets
kubectl get secrets -o yaml | grep -i "password\|token\|key"

# network strategy
kubectl get networkpolicy -A
```

### 2.6 CI/CD Pipeline Security

| Risk | Description | Mitigation |
|------|------|------|
| Storage of keys and plaintext | Hardcoding keys in pipeline configurations | Using Vault/Sealed Secrets |
| Dependency on untrusted components | Pulling unverified build tools in CI | Locking the CI image version |
| Build injection | Modify CI configuration in a PR to execute malicious code | Forked PRs must be approved before CI can be triggered |
| Product tampering | Built artifact is unsigned | Cosign/Notary signature |
| Excessively broad permissions | The CI Token has administrator privileges | Token with minimum required permissions |

### 2.7 Deployment Security Checklist

**Server**
- [] SSH key authentication; disable password and root access
- [] The firewall should only open the necessary ports (80/443).
- [] The database/cache listens only to the internal network
- [] Regularly update the OS and middleware patches
- [] Enable audit logging and intrusion detection

**HTTPS**
- [] TLS 1.2+ and weak cipher suites are disabled
- [] HSTS header + CAA record
- [] Automatic certificate renewal (Let's Encrypt)

**Cloud Services**
- [] IAM least privilege + MFA
- [] Private S3 bucket + encryption
- [] Security group restricts source IP addresses
- [] CloudTrail/audit logging enabled
- [] Keys are managed via KMS/Vault and are not hardcoded.

**container**
- [] Run as a non-root user
- [] Read-only file system
- [] Non-privileged mode + minimal capabilities
- [] Image scanning (Trivy/Grype)
- [] Isolate communication between Pods using network policies

**CI/CD**
- [] The key is managed via Secrets and is not included in the configuration file.
- [] Integrate SCA scanning into the build pipeline
- [] Product signature verification
- [] The build should only be triggered after the Fork PR has been approved.

---

## III. Methodology for CVE Detection in General-Purpose Web Frameworks

> Known CVE detection and exploitation verification applicable to any web framework, including Next.js, Spring Boot, Django, Rails, Express, and Laravel.

### 3.1 Framework-based Fingerprint Recognition

**Automated fingerprint collection**

| Source of fingerprint | Detection method | Information extraction |
|----------|----------|----------|
| HTTP response header | Check `X-Powered-By`, `Server`, `X-Framework` | Framework name and version |
| Cookie Name | `JSESSIONID` (Java), `laravel_session` (Laravel), `_next` (Next.js) | Framework Type |
| Default error page | Triggers 404/500 errors; analyzes page features, styling, and copy | Framework + debugging mode |
| Static resource path | `/_next/` (Next.js), `/static/` (Django), `/assets/` (Rails) | Framework + build tool |
| JS file content | Search for the `webpack`/`vite`/`turbopack` identifiers and framework version strings | Exact version number |
| Source Map | Access `*.js.map` to check for leaks and analyze import paths | Complete list of frameworks and dependent libraries |
| Original tag/comment | `<meta name="generator">` in HTML, construction comments | Framework version |
| package.json leak | Access `/package.json`, `/composer.json`, `/Gemfile.lock` | All dependencies and exact versions |

```
Fingerprint recognition process:
1. Passive collection → response headers, cookies, HTML, and JS analysis
2. Active probing → Default paths, error triggers, configuration file access
3. Version locking → Specify the major version, minor version, and patch version precisely.
4. CVE matching → NVD/Snyk/GitHub advisory query
```

### 3.2 CVE Search and PoC Verification

**CVE data source**

| Data Source | URL | Features |
|--------|-----|------|
| NVD | nvd.nist.gov | Official CVE database, CVSS scores |
| GitHub Advisory | github.com/advisories | Open-source project vulnerabilities, including PoC links |
| Snyk | snyk.io/vuln | Exact match at the dependency level |
| Exploit-DB | exploit-db.com | Verified PoCs and EXPs |
| PacketStorm | packetstormsecurity.com | Security advisories and exploit code |
| Framework ChangeLog | Official Framework Release Notes | Security Patch Details |

**General CVE Verification Process**

```
1. Version Comparison
   Confirm the version number → Check the CVE's affected versions → Confirm whether the version falls within the affected range.

2. PoC reproduction
   a. Search for publicly available PoCs (on GitHub, Exploit-DB, or security blogs).
   b. Understanding vulnerability principles (the patch diff is the best resource)
   c. Construct the request for validation in the test environment.
   d. Note: The production environment only verifies the trigger conditions; it does not execute any destructive payloads.

3. Patch Analysis (L4 Defense Reverse Engineering)
   a. Compare the code diff before and after the fix → understand what was fixed.
   b. Reverse reasoning: Where does the flaw lie in the processing logic prior to the repair?
   c. Consideration: Is the fix complete? Is there any possibility of bypassing the fix?
```

### 3.3 Common Classification of Framework Attack Surfaces

| Attack surface type | General detection method | Typical vulnerability pattern |
|-----------|-------------|-------------|
|**Route/Middleware Bypass**| Path normalization testing: `//path`, `/./path`, `/%2e/path`, case variations, forged special request headers | Authentication bypass, authorization skipping |
|**Template/Rendering Injection**| Inject template syntax into parameters: `{{7*7}}` (Jinja2), `${7*7}` (Thymeleaf), `<%= 7*7 %>` (ERB) | SSTI → RCE |
|**Deserialization**| Identify the serialization format (`ac ed 00 05`/`O:`/`rO0AB`), then send malicious serialized data | Java/PHP/Python deserialization RCE |
|**Server Actions/RPC**| Intercepts RPC calls specific to the framework, analyzes endpoint identifiers, and makes direct calls to bypass frontend validation | CSRF and input-validation bypasses |
|**SSR/RSC injection**| Intercept and modify server-rendered parameters (such as `_rsc`/`__data`/`loader`), construct malicious payloads | Server-side code execution |
|**Configuration file leakage**| Traverse common configuration paths: `.env`, `web.config`, `application.yml`, `settings.py` | Key/credential leakage |
|**Debugging endpoint**| Check the framework debugging mode: `/debug`, `/_debug`, `/__inspect`, `/graphql` (introspection) | Information leakage → RCE |
|**Prototype pollution (JS)**| Injection of `{"__proto__":{"isAdmin":true}}` or `{"constructor":{"prototype":{"x":1}}}` in the JSON request body | Privilege escalation, DoS |
|**Cache poisoning**| Manipulate headers related to the cache key (`X-Forwarded-Host`/`X-Original-URL`), and verify whether the response has been cached | Stored XSS, phishing |

### 3.4 General Framework Security Checklist

```
[ ] Confirm the framework and the exact versions of all dependencies.
[ ] Query the CVE corresponding to the NVD/Snyk/GitHub advisory.
[ ] Verify whether all high-risk CVEs (CVSS ≥ 7.0) have been remediated.
[ ] Source MapHas it been disabled?
[ ] Has debug mode been disabled?
[ ] Does the error page leak stack traces, paths, or version information?
[ ] Is the default configuration file path accessible?
[ ] Can middleware/routing authentication be bypassed using path variants?
[ ] APIDo all endpoints require authentication?(deleteCookie/Tokentest)
[ ] Is the security response header complete (CSP/HSTS/X-Frame-Options/X-Content-Type-Options)?
[ ] CSRFDoes the protection cover all state-change operations?
[ ] Do the RPC/Action endpoints unique to the framework have independent authentication?
```

---

* Derived from the WooYun vulnerability database (88,636 entries) + cloud and supply-chain security best practices | For security research and defensive reference only*
