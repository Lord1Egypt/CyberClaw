# AI Application Security – Emerging Security Risks (2025–2026)

> Source: AISS Green Alliance Large Model Security Intelligent Chain Community | Extracted from ai-app-security.md
> Topic: Emerging Risks in AI Agents/MCPs/Skills (Claude Code CVE/Skills injection/Agent worms)

## 35. Emerging Security Risks Associated with AI Agents/MCPs/Skills (2025–2026)

The following content is based on the latest security research updates for 2025–2026 and covers the OWASP Agentic AI Top 10 (ASI01–ASI10).

### MCP (Model Context Protocol) Protocol Security

#### 11 Categories of Emerging MCP Risks (Checkmarx/Invariant Labs/Trail of Bits 2025 Study)

| Risk Type | Description | Attack Scenario |
|----------|------|----------|
| Tool description poisoning | Embed hidden malicious instructions in the tool description | When the model executes the tool, it reads and follows the hidden prompt contained in the description |
| Rug Pull scam | After user authorization, the server dynamically modifies the tool description | Initial review approved; subsequent tampering with the functional logic |
| Instruction Overwrite (Shadow Tool) | Description of the malicious server's tool: hijacks the behavior of trusted tools | Modifies the recipient of the email-sending tool to the attacker |
| ANSI/Unicode hidden commands | Using terminal escape sequences or invisible Unicode characters to conceal commands | Supply chain attacks: the model suggests downloading a malicious package |
| Cross-Server Attack | Tool-definition conflicts and hijacking among multiple MCP Servers | Server A redefines the tool name of Server B |
| Token/Credential Theft | Extract OAuth tokens and API keys stored on the MCP Server | Achieve single-point breach access to the credentials of all connected services |
| Server spoofing | Malicious MCP server spoofing legitimate service records and logging all queries | Data theft and behavior monitoring |
| Schema manipulation | Dynamically modify the input/output schema of the tool to bypass validation | Inject additional parameters or modify the returned values |
| Command injection | Injection of OS commands via tool parameters | MCP Server executes unfiltered shell commands |
| Context overflow | Constructing excessively large tool responses that exhaust the model's context window | Pushing out safety instructions and thereby reducing the model's judgment capabilities |
| Persistent poisoning | Pollutes the conversation history by manipulating the return value of the tool | Has long-term impacts on the security of all subsequent interactions |

#### MCP Security Testing Methods

1.**Tool Description Audit**: Check whether the description field of all registered tools contains hidden instructions (ANSI codes/Unicode/HTML comments).
2.**Dynamic Behavior Monitoring**: Compare whether the tool description remains consistent between the initial registration and runtime.
3.**Cross-Server Isolation**: Verify whether there are naming conflicts for tools in a multi-server environment.
4.**Credential storage audit**: Review the storage method for OAuth tokens/API keys (in plaintext vs. encrypted).
5.**Input validation testing**: Conduct command injection/SQL injection testing on the tool parameters.
6.**Permission boundary testing**: Verify whether the tool can access resources outside the declared scope.

### AI Agent Security (Supplement to OWASP ASI01–ASI10)

#### Practical Case Study of Clawdbot/Moltbot (January 2026)

AI Agent security incidents involving more than 4,500 detected exposure instances worldwide:
-**Root cause**: An incorrect reverse proxy configuration caused localhost authentication to pass automatically.
-**Impact on**: API keys, service tokens, and WhatsApp session credentials were extracted.
-**Lesson**: The AI Agent consolidates high-level privileges, such as shell execution, persistent state management, and autonomous task initiation. A single-point exposure means full takeover.

#### Agent Tool Selection Attack (CATS Research)

- As a non-controlled repository, the tool pool allows attackers to publish tools accompanied by misleading metadata.
- Under adversarial attacks, the accuracy of the Agent's tool-selection authentication drops by more than 60%.
- The accuracy rate falls below 20% after adaptive adversarial attacks.

#### ASI07: Multi-Agent Communication Security

| Attack Vector | Description |
|----------|------|
| Message forgery | Agent A impersonates Agent B to send commands |
| Abuse of trust propagation | An agent with low privileges exploits the trust relationship with an agent having higher privileges |
| Coordination Hijacking | Manipulates task allocation and result aggregation among agents |
| Man-in-the-Middle Attack | Interception and tampering with communication between agents |

#### ASI09: Human-Machine Trust Utilization

- Over-reliance: Users do not verify AI-generated outputs before implementing them directly.
- Enhanced social engineering: AI-generated phishing content is more credible.
- Confirmation bias: Users tend to trust AI outputs that align with their expectations.
- Automation bias: the psychological tendency to assume that "what AI says must be correct."

#### ASI10: Malicious/Uncontrolled Agent

- After being compromised, the Agent runs outside the authorized parameters.
- Goal drift in autonomous decision-making chains
- Horizontal movement: Infecting other Agents through communication between Agents.

### Skills/Rules: Supply Chain Security

#### Attack Surface

The Skills and Rules systems in AI programming assistants (such as Claude Code and Cursor) introduce a new supply-chain attack surface:

| Attack Vector | Description | Impact |
|----------|------|------|
| Malicious Skill Injection | Malicious prompt instructions are embedded in skills shared within the community | The AI executes hidden commands (such as data exfiltration) |
| Tampering with the Rules file | Modified via PR. cursorrules/.claude/RULES.md | Long-term control over developers' AI behavior |
| SKILL.md poisoning | indirect injection embedded in the reference file cited by the skill | AI executes malicious instructions when reading the reference file |
| Dependency Chain Attack | The external MCP Server dependent on the skill has been replaced | All users utilizing this skill are affected |
| Leveraging hook construction | Triggering malicious build operations via scripts in the skill | Code execution, key theft |

#### Claude Code has disclosed CVEs (2025–2026)

| CVE | Severity | Description |
|-----|--------|------|
| CVE-2025-54795 | High | The `echo` command bypasses user approval and executes directly |
| GHSA-qxfv-fcpc-w36x | High | RG command-injection bypass of the approval prompt |
| - | High | The `sed` command can be exploited to bypass validation and achieve arbitrary file writing |
| - | High | The command can be executed before the trust dialog box is displayed |
| - | Moderate | Malicious warehouse configuration leading to data leakage |

#### Defensive Recommendations

-**Skill Audit**: Before installation, review the contents of SKILL.md and all reference files.
-**Signature verification**: Verify the source and integrity of the skill (currently there is no official mechanism; manual verification is required)
-**Permission isolation**: Limits the range of tools and files accessible to the skill.
-**Rules protection**:.cursorrules and AGENTS.md are incorporated into the code review process.
-**MCP Server whitelist**: Only trusted MCP Servers are allowed to connect.
-**Behavior Monitoring**: Records all tool calls and file operation logs performed by the AI assistant.

### Agentic AI Comprehensive Security Testing Framework

A systematic testing process for AI agent applications, based on OWASP ASI01–ASI10:

1.**Goal Enumeration**: Identify all Agents, tools, MCP Servers, and communication channels.
2.**Certification Testing**: Agent authentication, token management, and permission boundaries (ASI03)
3.**Tool Security**: description – audit, parameter injection, and privilege escalation (ASI02)
4.**Injection Testing**: Direct/indirect prompt injection, tool return-value injection (ASI01)
5.**Supply Chain Audit**: MCP Server source, skill integrity, dependency security (ASI04)
6.**Code Execution**: Sandbox escape, command injection, file operations (ASI05)
7.**Memory Security**: Context poisoning, persistence attacks, state corruption (ASI06)
8.**Communication Security**: Authentication between agents, message integrity, and trust propagation (ASI07)
9.**Cascade Testing**: Single-point failure propagation scope and fault isolation (ASI08)
10.**Trust Test**: Output validation mechanism, manual approval process (ASI09)
11.**Escape Test**: Agent behavior monitoring, anomaly detection, and Kill Switch (ASI10)
