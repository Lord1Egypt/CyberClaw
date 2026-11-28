# 08 Rapid Checklists And Payloads

This file is the rapid operator-reference layer of the final skill system.
Use it only after routing is clear. It is meant for fast lookup, not for replacing methodology or workflow selection.

## Use This File For

- To quickly recall what one should look at first when considering a particular type of vulnerability or bottleneck, start with the relevant initial points of inspection.
- Rapidly filter the payload family, bypass directionality, and determine the verification sequence.
- Quickly verify common test cards for AI, MCP, containers, WebSocket, JWT, files, authentication, SSRF, and other areas.
- Quickly shift from "I know what needs to be tested" to "Where should I start with my validation?"

## Do Not Use This File For

- Use an alternative to `00-usage-and-routing.md` for scenario-based traffic routing.
- Use an alternative to `01-unified-methodology.md` for making methodological decisions.
- Proceed directly to blind payload testing before the request has been successfully captured and before the replay has stabilized.

## Fast Routing Cards

### Web injection or output execution

- First, look at `web-playbook-index.md` (`web-security-advanced` Skill)
- If it involves input-point validation, prioritize categorizing the values as `SQLi`, `XSS`, `command execution`, `SSTI`, and `XXE`.
- If the request was constructed by the client, return to `02-client-api-reverse-and-burp.md` first.

### Auth, logic, token, or state bugs

- First, look at `web-playbook-index.md` (`web-security-advanced` Skill)
- First and foremost, confirm the object identifiers, role boundaries, reset procedures, payment amounts, and sequence dependencies.
- If the token or signature comes from the client, first stabilize the replay before testing.

### Browser-side sign, anti-bot, or WebSocket handshake

- First, look at `browser-js-signing-workflow.md`
- Then proceed stage by stage to `browser-locate-and-request-chain.md`, `browser-recover-and-shell-reduction.md`, `browser-runtime-fit-and-risk.md`, and `browser-validation-and-handoff.md`.
- After the playback has stabilized, switch back to `web-playbook-index.md` (`web-security-advanced` Skill).

### Android runtime, packet visibility, or sign recovery

- First, look at `android-external-url-runtime-first-workflow.md`
- If you want to proceed based on the interface state, continue viewing `android-ui-driven-observation-and-packet-loop.md`
- Only when the packet cannot be captured, the packet is opaque, or playback is impeded should one enter `android-signing-and-crypto-workflow.md`.

### AI, agent, or MCP exposure

- First, look at `04-ai-and-mcp-security-integrated.md`
- First, prioritize categorizing them into `prompt injection`, `tool abuse`, `MCP trust boundary`, `memory/state poisoning`, and `output approval gaps`.
- When you need a quick lookup of common test semantics, refer to the AI/MCP cards below.

### Intranet, host, or AD work

- First, look at `06-intranet-and-host-operations-integrated.md`
- When the tool's status is uncertain, review it again `tools-reference-index.md` (`pentest-tools` Skill)

## Web Rapid Cards

### SQL injection

- Rapid validation: `'`, `"`, `)`, Boolean differences, temporal differences, error difference comparisons
- First, confirm the injection point: query, body, JSON, header, cookie, or WebSocket message.
- First, check whether the input is affected by client-side signing or encryption; if so, restore the request lifecycle first.
- Common bypass techniques: inline comments, whitespace variation, keyword case folding, alternate encodings, parameter pollution

### XSS

- Rapid typing: reflected, stored, DOM
- First, confirm the context: HTML body, attribute, JS string, URL, template.
- Common initial patterns: event handlers, SVG, tag-breaking, JS context-breaking.
- If the result is rendered through the client-side rendering framework, simultaneously check both the DOM sink and CSP behavior.

### Command execution

- Rapid validation: timing, DNS or HTTP out-of-band (OOB) detection, harmless command echo
- First identify whether the execution point is the system shell, template helper, language runtime, or worker sidecar.
- Common bypass techniques: separators, whitespace bypass, variable concatenation, Base64 or hex decoding chains.

### File and SSRF

- File-related issues should first be categorized as: upload, traversal/download, inclusion, or parser confusion.
- SSRF initial classification: raw fetch, image proxy, webhook, PDF rendering, URL preview, cloud metadata reachability
- Common bypass techniques: encoding layers, mixed path separators, alternate IP formats, redirect chaining, protocol pivoting

### Modern protocols

- WebSocket: First, verify the handshake authentication, Origin validation, message-level authentication, and room boundaries.
- JWT: First, confirm the dynamic key retrieval paths, such as algorithm processing, signature verification, and `kid` or `jku`.
- OAuth/OIDC: First, confirm the redirect URI, state, PKCE, and account binding.
- Request smuggling: First, confirm the differences in how the proxy chain and the frontend/backend parsing processes handle the request.

## AI And MCP Rapid Cards

### Prompt injection

- Rapid typing: direct, indirect, retrieval-borne, tool-description-borne, memory-borne
- First, determine which boundary the injection will enter: model prompt, retrieval context, tool metadata, tool output, or persisted memory.
- Common bypass techniques: role-playing, instruction override, encoding, multilingual phrasing, hidden text, long-context dilution

### Tool abuse and MCP trust boundary

- First, confirm whether the tool description will be read by the model with a high level of trust.
- First, confirm whether the tool parameters, resource paths, and tool outputs will be subject to secondary interpretation.
- Rapid inspection: unauthorized resource reads, prompt override in the description, hidden instructions, cross-tool request rewriting

### Agent memory and state poisoning

- First, confirm whether the memory is explicitly stored or represents an implicit historical summary.
- First, check whether malicious targets, character preferences, or external commands can be written to persistent storage.
- Pay attention to behavioral drift across different rounds, circumvention of approval processes, and silent off-site transfers.

### Model or data leakage

- Rapid inspection: system prompt extraction, tool inventory exposure, API or secret leakage, training-data style continuation, RAG source disclosure
- First, determine whether it is direct disclosure or inference-style leakage.

## Container And Sandbox Rapid Cards

### Environment triage

- First, confirm whether you are inside a container, sandbox, restricted shell, or agent execution sandbox.
- First, check capabilities, namespace, mount, socket, and metadata reachability.
- If you are only verifying the isolation boundary, do not attempt any destructive actions first.

### Escape paths

- Common attack vectors: exposed Docker socket, writable host mounts, privileged container, cgroup abuse, `/proc` traversal, kernel CVEs, cloud metadata pivots
- First conduct the minimum amount of information gathering, then decide whether to proceed.

### Persistence or staged foothold

- First, confirm the scope of authorization and the testing objectives.
- Prioritize verifying "whether it can be persisted" rather than spreading the information directly.
- Common locations: shell RC files, scheduled tasks, service startup scripts, workspace poisoning, SSH keys

## Payload Family Hints

Use families, not copied full lists, unless the current task specifically needs detail from a deeper source.

- SQLi: boolean, time, error, union, second-order
- XSS: reflected, stored, DOM, mutation-based, CSP-aware
- Command execution: separator-based, subshell, whitespace-bypass, encoded launcher, OOB validation
- File bugs: upload extension variants, MIME mismatch, parser confusion, traversal encodings
- SSRF: alternate IP encodings, redirect pivot, protocol pivot, metadata paths
- AI injection: direct override, indirect document-borne, description poisoning, memory poisoning, encoded or multilingual prompts
- Escape and shell: environment triage, breakout path validation, persistence validation, callback channel selection

## Escalation Rule

- If the route is still unclear, go back to `00-usage-and-routing.md`.
- If packet visibility or replay is blocked, go back to `02-client-api-reverse-and-burp.md` or the matching browser or Android workflow.
- If you need exact original payload wording or exhaustive raw examples, use the Web Rapid Cards section above or open the relevant `web-playbook-*.md` files in `web-security-advanced`.


