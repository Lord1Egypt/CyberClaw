---
name: reporting
description: Report Generation Process — Generating Structured Penetration Testing Reports and PoCs
routing:
  phases: [reporting]
  task_types: [report]
---

# Report Generation Skill

Compile the penetration testing results into a structured report that includes detailed findings, PoC scripts, and remediation recommendations.

## Report Structure

### 1. Project Overview
- test object
- testing time
- test specification
- test method

### 2. Executive Summary
- High-Risk Findings Overview
- Risk Level Distribution
- Key Recommendations

### 3. Detailed Findings
For each vulnerability:
- Vulnerability name and severity level
- Vulnerability type
- Scope of impact
- Verification Steps
- Key evidence (requests/responses/screenshots)
- PoCscript
- Repair Recommendations

### 4. Attack Path
- Complete attack chain diagram
- The path from the initial visit to the final goal

### 5. Annexes
- PoCscript
- Traffic packet capture
- Screenshot evidence
