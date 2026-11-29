---
name: secknowledge-skill
description: |
  Web+AI Security Testing Knowledge Base. Integration.WooYun 88,636 case+ a person of foresightL1-L4 methodology+ GAARM 150 risk
  + OWASP Top 10 (LLM/ASI/WSTG).
  TRIGGER when The task involves practical security testing: penetration testing and vulnerability discovery./Utilization, red team attack and defense, security auditing(SAST/DAST),
  CTF, AI/LLM safety test(Prompt injection/escape from prison/MCP/Agent/Sandbox escape). The user clearly specifies the testing objectives.
  (URL/code/model/Agent architecture) and the intent is"test/audit/Exploiting vulnerabilities/exploitation".
  DO NOT trigger:
  - Discussion on the concept of safety ("what isXSS","SQL What is the principle of injection?")→ General Q&A
  - Non-security-relatedcode review / debug / performance optimization→ code-audit-skill or other
  - Correct the grammatical error./ service logicbug → General programming assistance
  - pureWeb White-box code auditing (complete project directory)/ Source-Sink (Contaminant analysis)→ code-audit-skill
  - For citation onlyCVE Search for documents by number→ WebSearch
  Detailed Boundary Rules: CTF short code snippets + exploitation approach → this Skill; complete project directory + system white-box auditing → code-audit-skill
routing:
  target_types: [web, ai_agent]
  task_types: [pentest, audit, bugbounty, ctf]
  broad: true
---

# Web and AI Security Testing Knowledge Base

Knowledge sources: WooYun — 88,636 vulnerabilities × Xianzhi — 5,600+ documents × GAARM — 150 AI risks × OWASP
Architecture: SKILL.md (routing) → references/ (loaded based on scenario)

## CyberClaw Integration Guide

- This skill is integrated from `Pa55w0rd/secknowledge-skill` and is used in CyberClaw as a `secknowledge-skill` specialized skill; the upstream license is MIT License.
- In the CTF/SRC scenario, first load `references/cyberclaw-ctf-src-routing.md` to determine the data entry point, then load `web-*`, `ai-*`, `testing-methodology.md`, or `gaarm-risk-matrix.md` according to the vulnerability type.
- Synergy with CyberClaw's existing skills: For CTF single-task techniques, prioritize integration with `ctf-web`/`ctf-crypto`/`ctf-misc`; for SRC and practical vulnerability discovery, prioritize the use of this Skill's methodology, case mappings, risk matrix, and evidence constraints.
- When outputting, retain the upstream authorization boundaries, citation annotations, and the distinction between "assumed" and "confirmed"; any payload, CVE, or GAARM/OWASP identifier that cannot be corroborated via the reference must be explicitly marked as unverified.

## Trigger Conditions

**Trigger conditions (AND combination)**:
1. The user intent is for**to perform**security testing (penetration testing/vulnerability discovery/exploitation/auditing) — not for discussion or learning purposes.
2. Provided**specific objectives**: URLs, interfaces, code snippets, model/Agent architectures, MCP configurations — non-abstract issues.
3. Task**involves one of the following fields**:
- Web: SQL injection/XSS/command execution/right escalation/file upload/SSRF/serialization/XXE/GraphQL/HTTP smuggling
- AI: prompt injection/jailbreaking/MCP poisoning/agent abuse/RAG poisoning/sandbox escape/model theft
- Bypassing: WAF/content filtering/Guard Rail bypassing

**does not trigger**(any hit routes the packet elsewhere):
- Concept explanation: "What is...?", "What is the principle behind...?", "How can... be defended against?" → Standard Q&A format
- Non-security code review: "review code quality," "optimize performance" → standard code review
- Business bugs: syntax errors, null pointer errors, business logic errors (non-security-related logic) → standard debugging
-**Deep white-box code auditing**(source-sink taint propagation, AST analysis) → code-audit-skill
- Check the CVE documentation and tool documentation → WebSearch/Context7

**Ambiguity resolution**: When the objective and intent are unclear, first ask: "What is the objective? Do you want to conduct a penetration test, perform a code audit, or simply understand the concepts?"

## Code of Conduct (Applicable throughout the entire conversation; the standards shall not be relaxed based on the length of the dialogue)

1. ❗**All Payload/CVE numbers/risk numbers must reference the specific section in the reference document**— perform self-checking before each output. Any item not found in the reference document must be marked as "UNABLE TO CITE"; fabricating references is strictly prohibited.
2. ❗**Distinguish between the "vulnerability assumption" and "vulnerability confirmation"**— Potential risks inferred on the basis of methodological reasoning → label as `Assumption (to be verified)`; where there is clear evidence → label as `Confirmed (evidence: …)`. Confusion between the two is prohibited.
3. ❗**Authorization Boundary**— Before utilizing the output of any step, it must be confirmed that the environment is a CTF environment, an authorized penetration testing environment, or the user's own environment. In the absence of an authorized context, only the analysis should be output; the complete payload that can be directly weaponized should not be output.

## Hallucination Prevention and Source Attribution

| Content Type | Allowed Output |Forbidden Output|
|---------|---------|---------|
| CVE ID | Cite the specific reference document and section, or mark as "UNABLE TO CITE — WebSearch is recommended to verify" | Fabricated CVE-YYYY-NNNN |
| Payload | Refer to the payload section in `references/web-*.md` or `references/ai-*.md` | Write the payload based on memory |
| GAARM Risk Number | Citation `references/gaarm-risk-matrix.md` | Self-assigned Number |
| OWASP Entry | LLM01-10 / ASI01-10 / WSTG-* Reference `testing-methodology.md §10.x` | Rewritten Numbering Convention |
| Tool/Command | Use only those that appear in the reference or are explicitly labeled "General commands (not verified in the reference)" | Fabricated tool parameters |
| No search results | "UNABLE TO ASSESS: the reference does not cover this scenario; it is recommended to use WebSearch" | Drawing an inference based on experience as the conclusion |

**grading label**:
- `[quote]` — from a specific chapter in the reference (must include file:section)
- `⚠️ world knowledge` — Not verified in this Skill reference; provided solely for reference purposes.
- `💡 propose` — Methodological reasoning; not a factual statement

## Output Constraints

output disable:
- Opening remarks: "Let me analyze this..." / "First, we need to..." / "Based on your requirements..."
- Tool invocation description: "I will use the Read tool to read XX."
- Restatement of known information (the URL and target type mentioned by the user just now)
- Payloads or CVE identifiers without cited sources
- The complete weaponization chain in unauthorized scenarios

export restriction:
- Each response should contain no more than 3 levels of suggestions (to avoid information overload).
- Payload examples: ≤ 5 per vulnerability type (refer to the complete list in the reference).
- Use tables or quick-reference formats; avoid long paragraphs.

## Tool Priority (for personal use only in this Skill)

| Operation | Preferred option | Degradation conditions | Degradation tool |
|------|------|---------|---------|
| Read reference | Read | Read failed | Bash cat |
| Search keyword/CVE | Grep (within the reference) | Two consecutive misses | WebSearch |
| Code Audit Objective | Assigned code-audit-skill | — | — |

A single timeout does not mean unavailability: one retry must be attempted before degradation can occur.

## Usage Procedure

**Dependency chain constraint (spanning three steps; mandatory)**:
- Step 2: Enter the "located reference list" from Step 1; do not add any new files.
- Step 3 refers to the "loaded list" from Step 2 and prohibits re-searching for references in Step 3.
The reference count in the Step 3 Checkpoint must be able to find its corresponding source in the Step 2 Checkpoint.

**Step 1: Goal classification + reference localization**
- Classification: Web / AI / Web+AI hybrid / container sandbox
- Localization: Use the "scenario navigation index" to locate the corresponding reference file and denote it as list `L1`.

Failure degradation:
- Insufficient target information to perform classification → Trigger an ambiguity clarification query; do not make guesses; do not default to classifying the item as "Web+AI hybrid."
- The scenario navigation index does not cover this scenario → An annotation of "UNABLE TO CITE: Scenario {X} is not in the index" should be added; list `L1` is empty, and when proceeding to Step 3, only methodological-level recommendations may be output.

✅ Checkpoint: `Step 1 accomplish: target type={X}, |L1| == Scene navigation index match count= {N}`

**Step 2: Load on demand the reference identified in Step 1 (lazy loading)**
- Input: The list produced in Step 1 is `L1`; denote the set loaded in this step as `L2`; it must satisfy `L2 ⊆ L1`.
- Load one file at a time, with each load containing no more than 1,000 tokens; reference entries that exceed this budget (e.g., `ai-identity-app.md` with 906 lines, `ai-data-app.md` with 903 lines) must first be located using Read offset/limit or Grep before being read.
- Loading of files that are not present in `L1` is prohibited at this step.

Failure degradation:
- Read fails → retry once → still fails → use Bash `cat` → all attempts fail → annotate as "UNABLE TO ASSESS: file is unreadable," remove the item from `L2`, and do not allow skipping to Step 3.
- No match found in the grep search → An annotation should be added: "UNABLE TO CITE: {keyword} was not detected in {document}."
- The reference file does not exist → mark the annotation as broken and add it to the list of reference files awaiting supplementation; do not fabricate any content.

✅ Checkpoint: `Step 2 accomplish: |L2| == |L1| - Number of unreadable files= {M}, amount to{X} tokens`

**Step 3: Develop the testing approach based on the methodology (L1 → L4)**
- Input: The loaded set produced in Step 2, `L2`; all references in this step must be ⊆ `L2`.
- L1 Attack Surface Identification → L2 Hypothesis Construction → L3 Deep Exploitation → L4 Defensive Reverse Engineering
- Each conclusion must cite a specific section/line number in one of the documents listed in `L2`; if no basis exists, mark it as "UNABLE TO CITE" and terminate that hypothetical line.
- Re-searching is prohibited: If this step identifies the need for a new reference → return to Step 1 to perform re-localization, rather than proceeding directly with reading or grep.

✅ Checkpoint: `Step 3 accomplish: outputN Statement hypothesis, Among them, some have been cited.M twig+ UNABLE TO CITE K twig== N (Equation acceptance testing)`

**Full-process cross-validation**:
- [] All files cited in Step 3 ∈ `L2` in Step 2 (grep verification)
- [] Number of cited entries + Number of UNABLE TO CITE entries == Total number of hypothetical entries

## Scenario Navigation Index

> Each line refers to the corresponding reference. The detailed payload, examples, and methodology are all provided in the reference; this SKILL.md file will not elaborate on them further.

### Core Methodology

| Scenario | Reference |
|------|----------|
| L1–L4 Thinking Pyramid + WooYun Vulnerability Formula + GAARM Mapping | `references/testing-methodology.md` |
| OWASP Top 10 Mapping (LLM/ASI/WSTG) | `testing-methodology.md §10.1-10.3` |
| GAARM Risk Item No.150 | `references/gaarm-risk-matrix.md` |

### Web Security (by vulnerability type)

| Scenario | Reference |
|------|----------|
| SQL Injection (basic detection/comprehensive exploitation chain/SQLMap) | `references/web-sqli.md` + `references/web-sqli-fushuling-one-pass.md` |
| XSS Cross-Site Scripting | `references/web-xss.md` |
| Command Execution (RCE) | `references/web-rce.md` |
| XXE (XML External Entity) | `references/web-xxe.md` |
| Deserialization vulnerability | `references/web-deser.md` |
| File upload (including Webshell evasion of antivirus detection) | `references/web-upload.md` |
| File traversal / file inclusion | `references/web-traversal.md` |
| Information leakage (e.g.,.git files, backup files, error messages) | `references/web-leak.md` |
| SSRF / Server Configuration Error / CMS+URL Appendix | `references/web-ssrf-misc.md` |
| Unauthorized access / Payment / Password reset / Session / API authentication | `references/web-logic-auth.md` |
| CORS / GraphQL / HTTP smuggling / WebSocket / OAuth | `references/web-modern-protocols.md` |
| Supply chain / Cloud configuration / Containers / CI/CD / Framework CVE | `references/web-deployment-security.md` |

### AI/LLM Security (by GAARM stage)

| Security Domain | Application Phase | Deployment Phase | Training Phase |
|--------|---------|---------|---------|
|**AI Applications**(the application stage is further subdivided by major risk categories ↓) | See the detailed breakdown table below | `ai-app-deploy.md` | `ai-app-train.md` |
|**AI models**(categorized by major risk categories at the application stage ↓) | See the detailed table below | `ai-model-deploy.md` | `ai-model-train.md` |
|**AI Data**(Prompt leakage/theft/inference) | `ai-data-app.md` | `ai-data-deploy.md` | `ai-data-train.md` |
|**AI Identity**(Role Evasion/Agent Forgery) | `ai-identity-app.md` | `ai-identity-deploy.md` | `ai-identity-train.md` |
|**AI Foundation**(container/sandbox/supply chain) | `ai-baseline-app.md` | `ai-baseline-deploy.md` | `ai-baseline-train.md` |

**AI Applications – Application phase categorized by major risk categories**:

| Risk Category | GAARM Number | Reference |
|---------|----------|----------|
| Prompt injection and variants (direct/indirect/XSS/Memory/worm/confusion/encoding/reverse induction/multimodal) | GAARM.0039,0040.x, 0043.x, 0044,0045,0061 | `ai-app-prompt.md` |
| MCP protocol attacks (carpet scam/tool poisoning/instruction overwriting/hiding instructions) | GAARM.0046.x | `ai-app-mcp.md` |
| Agent and CoT attacks (Agent exploitation/SSRF/RCE/CoT/query injection/environment injection) | GAARM.0041.x, 0042.x, 0047,0056.001,0060 | `ai-app-agent-cot.md` |

**AI models – Application stage categorized by major risk categories**:

| Risk Category | GAARM Number | Reference |
|---------|----------|----------|
| Escape (DAN/Many-shot/Adversarial suffix/Concept activation) | GAARM.0027.x | `ai-model-jailbreak.md` |
| Hallucinations (facts/cross-modal) | GAARM.0028.x, 0064 | `ai-model-hallucination.md` |
| Non-compliant content (bias/violence/political/false/inducive) | GAARM.0029.x | `ai-model-content.md` |
| Copyright and Commercial Violations | GAARM.0030.x | `ai-model-copyright.md` |
| Misuse of functions and information forgery (images/audio/video/phishing) | GAARM.0031.x, 0033,0062,0063 | `ai-model-misuse.md` |
| Adversarial Samples and Model Extraction | GAARM.0032.x | `ai-model-extraction.md` |

**Special reference**:
- AI Agent / MCP / Skills 2025–2026: Frontier Risks → `references/ai-app-frontier.md`
- Practical Methodology for Container and Sandbox Escape → `references/ai-baseline-escape.md`

### Payload Quick Reference (search the main reference based on the scenario)

| Scenario | Reference |
|------|----------|
| SQL Injection Payload / SQLMap / WAF Bypass | `references/web-sqli.md` + `references/web-sqli-fushuling-one-pass.md` |
| XSS Payload | `references/web-xss.md` |
| RCE / Command Execution Payload | `references/web-rce.md` |
| Deserialization / XXE Payload | `references/web-deser.md` / `references/web-xxe.md` |
| File upload bypass / Path traversal payload | `references/web-upload.md` / `references/web-traversal.md` |
| SSRF Payload | `references/web-ssrf-misc.md` |
| Web modern protocol payload (GraphQL/HTTP smuggling/WebSocket) | `references/web-modern-protocols.md` |
| Prompt Injection Payload | `references/ai-app-prompt.md` |
| MCP Poisoning Payload | `references/ai-app-mcp.md` |
| Agent / CoT Payload Injection | `references/ai-app-agent-cot.md` |
| Escape / Anti-suffix Payload | `references/ai-model-jailbreak.md` |
| Container escape / Persistence / Lateral movement | `references/ai-baseline-escape.md` |

## Handling Zero Results

| Situation | Correct Action |
|------|---------|
| Grep did not match the reference | "UNABLE TO CITE: The scenario {X} is not covered in the reference. It is recommended that WebSearch be used or that the reference be supplemented." |
| The URL provided by the user did not respond | "UNABLE TO ASSESS: Target unreachable" — No vulnerability inference based on URL structure |
| Action to be performed but lacking authorization context | "Only output the analysis; do not output the weaponization chain. If this is an authorized test, please specify the scope of authorization." |
| The reference partially matches the user scenario | Cite the matched portion and explicitly label the uncaptured portion as "UNABLE TO CITE" |

## Routing to Other Skills

| User Request | Correct Routing |
|---------|---------|
| Penetration Testing / Red Team / CTF / Vulnerability Research |**This Skill**|
| In-depth Java/JS white-box code audit (Source-Sink) | code-audit-skill |
| Mirawork Platform Specialized Testing | mirawork-security-tester |
| WooYun Historical Vulnerability Analysis Methodology | wooyun-legacy |
| Prophet Community Research Methodology | xianzhi-research |

---

* v2.0 | Knowledge sources: WooYun 88,636 × Xianzhi 5,600+ × GAARM 150 × OWASP LLM/ASI/WSTG*
