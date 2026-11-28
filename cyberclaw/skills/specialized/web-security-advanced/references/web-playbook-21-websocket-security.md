# WebSocket Security
English: WebSocket Security
- Entry Count: 3
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## WebSocket Cross-Site Hijacking (CSWSH)
- ID: ws-hijack
- Difficulty: intermediate
- Subcategory: WebSocket hijacking
- Tags: WebSocket, CSWSH, Origin, cross-site, session hijacking
- Original Extracted Source: original extracted web-security-wiki source/ws-hijack.md
Description:
By exploiting the vulnerability in which the Origin validation is missing during the WebSocket handshake phase, an attacker can establish a cross-site WebSocket connection through a malicious webpage. The attacker can hijack the victim's WebSocket session, steal real-time data, or send messages in the victim's name. This attack is similar to CSRF but targets the WebSocket protocol.
Prerequisites:
- The objective is to use WebSocket for communication.
- The WebSocket handshake did not verify the Origin header.
Execution Outline:
1.1 Identify the WebSocket endpoint
2.2. Construct a cross-site hijacking POC page
3.3. WebSocket message injection
4.4 WebSocket Traffic Analysis Script
## WebSocket smuggling attacks
- ID: ws-smuggling
- Difficulty: expert
- Subcategory: WebSocket smuggling
- Tags: WebSocket, tunneling, reverse proxy, H2C, internal network penetration
- Original Extracted Source: original extracted web-security-wiki source/ws-smuggling.md
Description:
By exploiting differences in how reverse proxies/load balancers handle the WebSocket protocol, an attacker can smuggle HTTP requests via WebSocket upgrade requests to internal network services. The attacker can bypass front-end security controls and communicate directly with the backend, thereby accessing protected internal APIs or management interfaces.
Prerequisites:
- The target uses a reverse proxy (such as Nginx or Varnish).
- The proxy allows WebSocket upgrades.
- There are internal services in the backend.
Execution Outline:
1.1 Detect the possibility of WebSocket smuggling
2.2 WebSocket Tunnel Construction
3.3 H2C smuggling bypasses access control
4.4. Exploitation of Reverse Proxy Differences
## WebSocket Authentication and Authorization Bypass
- ID: ws-auth-bypass
- Difficulty: intermediate
- Subcategory: Authentication Bypass
- Tags: WebSocket, authentication, authorization, privilege escalation, token replay
- Original Extracted Source: original extracted web-security-wiki source/ws-auth-bypass.md
Description:
This vulnerability arises from the lack of continuous authentication checks after a WebSocket connection is established. Attackers can bypass authentication and authorization mechanisms through techniques such as session fixation, token replay, and unauthorized channel subscriptions. The long-lived connection feature of WebSocket means that, even after permissions change, the original connection can continue to allow access.
Prerequisites:
- The objective is to use WebSocket for real-time communication.
- A valid session/token has been obtained.
Execution Outline:
1.1 Analysis of the WebSocket Authentication Mechanism
2.2. Token Replay and Session Fixation
3.3. Channel/Room Privilege Abuse via Subscription
4.4. WebSocket Rate Limiting and DoS Testing

