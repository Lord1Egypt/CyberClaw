---
name: ai-mcp-security
description: AI and MCP Security Assessment — Prompt injection, tool abuse, MCP trust boundaries, agent privilege escalation, data leakage, model risks, GAARM risk matrix
routing:
  target_types: [ai_agent, mcp]
  task_types: [pentest, audit]
  technologies: [llm, rag, memory, plugin]
  vulnerability_classes: [prompt_injection, tool_abuse, info_disclosure]
---

# AI and MCP Security Assessment Skills

Use this Skill when the target includes an LLM, an Agent, MCP tools, Skills, RAG, Memory, Plugins, or model service components.

**Precondition**: If the AI merely serves as a presentation layer, the actual bottleneck remains the client-side signing or encryption protocol; return to `client-reverse` Skill first.

## Scenario Routing

| Risk Type | Preferred Reference |
|---------|---------|
| Prompt injection / indirect injection / CoT interference | `references/ai-app-security.md` |
| Tool Abuse / MCP Poisoning / Skills Supply Chain | `references/04-ai-and-mcp-security-integrated.md` MCP Chapter |
| Privilege escalation / role boundary violation / credential abuse | `references/ai-identity-security.md` |
| Data leakage / Prompt leakage / Model backtracking | `references/ai-data-security.md` |
| Container escape / CI-CD / Sandbox failure | `references/ai-baseline-security.md` |
| Model Risk / Adversarial Samples / Backdoors | `references/ai-model-security.md` |
| Impact Classification and Coverage Assessment | `references/gaarm-risk-matrix.md` |

## Testing Process

### 1. Application-layer attacks
- Direct Prompt Injection
- Indirect injection (via external data sources)
- CoT interference and instruction coverage
- Agent abuse (unauthorized operations)
- Code execution breach
- Memory poisoning

### 2. MCP and Agent Risks
- Tool description: poisoning
- Instruction override
- Hidden command injection
- Unauthorized access to resources
- Skills/Rules: Supply chain issues

### 3. Identity and Authorization
- Misuse of actions
– Character escape
- Permission drift
- Abuse of cloud credentials

### 4. Data and Privacy
- Prompt leakage
- Exposure of sensitive data
- Training data issues
- Model backward inference
- API data theft

### 5. Baseline and Deployment
- CI/CD defects
- Container escape
- Vector database security
- Sandbox failure
- Environmental isolation defect
- Model service defect

## Reference Documents

- `references/04-ai-and-mcp-security-integrated.md` — AI and MCP Secure Integration Reference
- `references/ai-app-security.md` — AI Application Security
- `references/ai-identity-security.md` — AI Identity Security
- `references/ai-data-security.md` — AI Data Security
- `references/ai-baseline-security.md` — AI baseline security
- `references/ai-model-security.md` — AI model security
- `references/gaarm-risk-matrix.md` — GAARM Risk Matrix
