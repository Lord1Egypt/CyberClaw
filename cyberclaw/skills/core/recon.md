---
name: recon
description: Information Collection Process — Passive + Active Reconnaissance
routing:
  phases: [recon]
  task_types: [recon]
---

# Information Gathering Skill

Conduct passive and active information gathering to build target profiles and attack surface maps.

##execution step

### 1. Passive Reconnaissance
- Access the target using the `fetch` tool and collect the HTTP response headers.
- Identify the server type, version, and WAF
- Analyze the technology stack indicators in the HTML source code.

### 2. Active Reconnaissance
- Scan common web ports
- List directories and paths
- Check sensitive files (robots.txt,.env,.git)
- Discover API endpoints

### 3. Technology Stack Identification
- Front-end frameworks (React/Vue/Angular/jQuery)
- Backend frameworks (Express/Django/Flask/Spring)
- CMS system (WordPress/Joomla/custom)
- type of database

###4. output
- Target profile (IP/domain name/port/service/technology stack)
- Attack surface map (accessible paths, APIs, administrative entry points)
