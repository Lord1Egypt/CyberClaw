# CyberClaw MCP Tool Deployment Solution

##general view

CyberClaw retains five MCP services: two are locally implemented and ready to use out of the box, two require the deployment of external services, and one is a remotely hosted service.

| Service | Model | Status | Purpose |
|---|---|---|---|
| fetch | Local (httpx) | Out-of-the-box | HTTP/HTTPS requests, GET/POST/PUT methods, headers/params/cookies/body/json/form, API testing |
| Memory | Local (JSON) | Out-of-the-box | Cross-session memory persistence |
| chrome-devtools | stdio MCP | Requires deployment | Browser automation/JS execution/screenshot capture |
| burp | stdio MCP | Requires deployment | Packet capture/replay/HTTP interception (as an alternative to Yakit) |
| scanmalware | Remote streamable-http | Ready-to-use (disabled by default) | URL/domain threat intelligence, sandbox scanning results, CT/DNS and infrastructure correlations |

`fetch` is a built-in local tool; there is no need to start an external MCP service. The default behavior is to send the `GET` request directly and return the full response body. The model can specify `method`, `headers`, `params`, `cookies`, `body`, `data`, `form`, `json`, `timeout`, `follow_redirects`, `verify_tls`, and `max_body_chars` as needed. Omitting `max_body_chars` or setting it to `0` indicates that truncation should not occur; only positive integers limit the length of the response body. To accommodate self-signed HTTPS in CTF/challenge environments, `verify_tls` is disabled by default; when strict certificate validation is required, explicitly set it to `true`.

---

## 1. Chrome DevTools MCP

###storehouse

`github.com`

###precondition

- Node.js LTS (v20+)
- Chrome browser (Stable or Chrome for Testing)
- ffmpeg (required for screencast functionality; optional)

###install

Manual installation is not required: `npx -y chrome-devtools-mcp@latest` automatic retrieval has already been configured in the CyberClaw setup.

### Starting Chrome Remote Debugging

PowerShell:

```powershell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir=C:\tmp\chrome-debug
```

cmd:

```bat
"C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir=C:\tmp\chrome-debug
```

Linux/Mac:

```bash
google-chrome --remote-debugging-port=9222 --user-data-dir=/tmp/chrome-debug
```

### CyberClaw Configuration

Edit `~/.cyberclaw/config.yaml`; the default path in Windows is `C:\Users\<user name>\.cyberclaw\config.yaml`:

```yaml
mcp:
  servers:
    chrome-devtools:
      enabled: true
      transport:
        type: stdio
        command: npx
        args:
          - "-y"
          - "chrome-devtools-mcp@latest"
          - "--browser-url=http://127.0.0.1:9222"
```

Chrome DevTools MCP can be enabled via the CLI:

```bash
cyberclaw config set mcp.servers.chrome-devtools.enabled true
```

If you need to specify `--browser-url`, you must still edit the `config.yaml` above.

### Capabilities Provided (31+ Tools)

-**Automated Input**: clicking, dragging, form filling, and dialog box processing
-**Navigation**: Page management, URL redirects, element waiting
-**Performance Analysis**: Trace recording, Google CrUX integration
-**Network**: Request monitoring and network interception
-**Debugging**: screenshots, Console logs, Lighthouse audits
-**Memory**: Heap snapshot analysis
-**Simulation**: Device/viewport simulation

### Penetration Testing Scenarios

- Screenshots for forensic analysis of the target page visited
- Execute JS-based DOM XSS detection
- Monitor network requests to detect API endpoints
- Automated form interaction testing: CSRF/authentication bypass

---

## 2. Burp Suite MCP (an alternative to Yakit)

###storehouse

`github.com`

###precondition

- Java (available in the PATH;`java --version` verification)
- Burp Suite Professional (the Community Edition offers limited functionality)
- `jar` The command is available.

### Installation Steps

#### Step 1: Clone and build

```bash
git clone https://github.com/PortSwigger/mcp-server.git burp-mcp
cd burp-mcp
./gradlew embedProxyJar
# For Windows: gradlew.bat embedProxyJar
# Output: build/libs/burp-mcp-all.jar
```

#### Step 2: Load into Burp Suite

1. Open Burp Suite → select the Extensions tab.
2. Click Add-> Type and select Java.
3. Select `build/libs/burp-mcp-all.jar`
4. Click Next to complete the loading process.

#### Step 3: Enable the MCP Server

1. Find the MCP tab in Burp.
2. Check the "Enabled" box.
3. Default listening `http://127.0.0.1:9876`
4. Optional: Modify the Host/Port.

### CyberClaw Configuration

Edit `~/.cyberclaw/config.yaml`; the default path in Windows is `C:\Users\<user name>\.cyberclaw\config.yaml`:

```yaml
mcp:
  servers:
    burp:
      enabled: true
      transport:
        type: sse
        url: "http://127.0.0.1:9876"
```

CyberClaw connects directly to the SSE service exposed by the Burp extension and no longer starts the Burp MCP via the `java -jar` proxy.

### Capabilities Provided

-**Packet capture**: View the requests/responses in Proxy History
-**Replay**: Construct and send a custom HTTP request
-**Intercept**: Real-time modification of requests/responses
-**Scan**: Invoke Burp Scanner (Pro edition)
-**Intruder**: Parametric attack

### The Control Group Alternative to Yakit

| Feature | Yakit | Burp MCP |
|---|---|---|
| MITM packet capture | MITM hijacking | Proxy History |
| Request Replay | Web Fuzzer | send_http1_request |
| Traffic Analysis | Traffic Analysis | get_proxy_history |
| Vulnerability Scanning | Plugin Scanning | Burp Scanner |
| MCP Integration | Not Implemented (Issue #2703) | Officially supported in v1.3.0 |

---

## 3. ScanMalware MCP (Remote Hosted, URL/Domain Name Threat Intelligence)

###storehouse

- MCP server endpoint: `mcp.scanmalware.com`
- Open-source implementation: `github.com`
- API Documentation: `scanmalware.com`

###precondition

No installation required, no local processes need to be started, and no API key is needed. This is a remote service hosted by a third party (Triop AB).
CyberClaw connects directly via streamable-http.

> ⚠️**Privacy Notice**: Once enabled, the domain names and URLs you query will be sent to scanmalware.com.
Therefore, this service is disabled by default in `BUILTIN_MCP_SERVERS` and must be explicitly enabled.

### CyberClaw Configuration

It is pre-installed by default; simply enable it:

```bash
cyberclaw config set mcp.servers.scanmalware.enabled true
```

or edit `~/.cyberclaw/config.yaml`:

```yaml
mcp:
  servers:
    scanmalware:
      enabled: true
      transport:
        type: streamable-http
        url: https://mcp.scanmalware.com/mcp
```

The rate limit for anonymous calls is 600 calls per minute. If you require a higher quota, you can add an HTTP header in `transport.env`.
(In `streamable-http`, `env` refers to the request header).

### Available capabilities (128 tools)

-**Scan**: The submitted URL is rendered in the sandbox browser to obtain the conclusion, screenshots, and network requests.
-**Threat Assessment**: `security_verdict` (risk_level / confidence / risk_factors), YARA match, IDS alert
-**Infrastructure Associations**: Domain names ↔ IP addresses ↔ ASN, JARM, TLS/RDAP, and Certificate Transparency (CT) records, as well as similar domain names
-**Fingerprint correlation**: favicon mmh3, screenshot hash, TLSH/ssdeep fuzzy hashes, and JavaScript fingerprints
-**Content Retrieval**: OCR text, page technology stack, and clipboard hijacking (pastejacking) events
-**SMQL**: Scan-based archival retrieval with 120+ filtering conditions

### Penetration Testing Scenarios

- Determine whether the target domain name has already been scanned by others and review the historical findings.
- Discover other infrastructure belonging to the same attacker through favicon/JARM/screenshot hashes.
- Use CT to record enumerated subdomains and similar phishing domains.
- View the actual redirect chain and JS behavior after the page has been rendered during phishing analysis.

---

## Quick Verification

### Verify the Chrome DevTools MCP

```bash
# 1. Enable Chrome Developer Mode
# 2. Launch CyberClaw
cyberclaw chat

# 3. Enter the test command
> Open http://example.com and take a screenshot.
```

### Verify Burp MCP

```bash
# 1. Launch Burp Suite and enable the MCP extension.
# 2. Launch CyberClaw
cyberclaw chat

# 3. Enter the test command
> View the Burp packet capture history
```

### Verify ScanMalware MCP

```bash
# 1. Enable (no service deployment is required)
cyberclaw config set mcp.servers.scanmalware.enabled true

# 2. Launch CyberClaw
cyberclaw chat

# 3. Enter the test command
> Check the scanning results for example.com on ScanMalware.
```

---

##troubleshooting

### Unable to connect to Chrome DevTools

1. Confirm that Chrome has started remote debugging: `curl http://127.0.0.1:9222/json`
2. Confirm that Node.js is installed: `node --version`
3. Try running it manually: `npx -y chrome-devtools-mcp@latest --browser-url=http://127.0.0.1:9222`
4. If it is necessary to connect to the fixed debugging port, ensure that `config.yaml` contains `--browser-url=http://127.0.0.1:9222`.

### Unable to connect to Burp MCP

1. Confirm that the MCP tab in Burp displays "Enabled".
2. Confirm that the port is accessible: `curl http://127.0.0.1:9876`
3. Confirm the Java version: `java --version` (Java 11+ is required).
4. Verify that the JAR path is correct.
