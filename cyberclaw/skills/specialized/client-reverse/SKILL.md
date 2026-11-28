---
name: client-reverse
description: Client-side reverse engineering and Burp replay — complex client-side signature recovery, decryption restoration, request-chain tracking, and stable replay. Suitable for penetration testing of authorized Android apps, browser JS signature analysis, and desktop client reverse engineering.
routing:
  target_types: [client, android, mobile]
  task_types: [reverse]
  tooling: [frida, jadx, burp, scrcpy]
---

# Client-side Reverse Engineering and Burp Replay Skills

Use this Skill when the request is constructed by a client (Android app, browser JS, or desktop client) and Burp cannot directly replay it due to signing, encryption, token status checks, device binding, or anti-automation logic.

## Core Principles

**Packet-First**: First capture and analyze actual HTTP/HTTPS requests or WebSocket traffic to verify its availability, then implement reverse blocking points as needed. Reverse blocking is a step in the blocking resolution process; it is not the default entry point.

## Scenario Routing

### Authorized Android App Penetration Testing

**Do not analyze the APK**first using jadx or IDA Pro MCP; instead, follow the steps in the following order:

1. Confirm that the target app is installed on the connected device.
2. Prepare Burp or Charles for packet interception.
3. Use scrcpy_vision to open the app and drive the actual business process.
4. After each key action, check whether Burp/Charles displays HTTP/HTTPS or WebSocket packets.
5. If the packet is visible and replayable → immediately proceed to `web-security-advanced` to perform Web/API security testing.
6. Repeat the "Interface Actions → Packet Capture → Web Security Analysis" loop.
7. Only when the packet cannot be captured, the packet is encrypted, or replaying is impossible → upgrade to jadx → frida_mcp → ida_pro_mcp

**MCP toolchain**: scrcpy_vision → burp/charles → adb_mcp → jadx → frida_mcp → ida_pro_mcp

### Browser JS signatures, anti-crawling mechanisms, and WebSocket handshake

1. Use `chrome_devtools` to view the page state and the request chain.
2. js_reverse positioning token/sign generation logic
3. Perform burp validation and replay testing to identify variable fields.

**Phase Model**: locate → recover → runtime → validation → replay

**MCP toolchain**: chrome_devtools → js_reverse → Burp

### Desktop client / Local signer

1. Use `everything_search` to locate relevant files.
2. ida_pro_mcp static analysis signature function
3. frida_mcp: Obtain runtime parameters
4. Burp validation of stable replay

**MCP toolchain**: everything_search → ida_pro_mcp → frida_mcp → burp

## Playback Readiness Checklist

Before proceeding to Payload testing, it must be possible to answer the following question:

- How is the request body constructed?
- Where does the signature/encryption input come from?
- Which cookies, headers, tokens, device identifiers, timestamps, and nonces are mandatory?
- Does the request depend on sequence or session state?
- Which fields, if modified, will not compromise replayability?

## Preservation of Evidence

- Location of the builder/signer/crypto code
- Key hook points and runtime observation values
- Available replay request samples
- Prerequisites, failure modes, and descriptions of anti-automation behaviors

## Reference Documents

- `references/02-client-api-reverse-and-burp.md` — The overall workflow for reversing the client-side code and replaying it in Burp
- `references/android-authorized-app-pentest-sop.md` — Android App Penetration SOP
- `references/browser-js-signing-workflow.md` — Browser JS Signing Workflow
- `references/android-signing-and-crypto-workflow.md` — Android signing and encryption workflow
- `references/android-ui-driven-observation-and-packet-loop.md` — Android UI driver observation loop
- `references/android-external-url-runtime-first-workflow.md` — Android external URL test
- `references/android-network-layer-testing-quick-reference.md` — Quick Reference for Android Network Layer Testing
- `references/MCP.md` — Comprehensive MCP Capability Documentation
- `references/tool-selection-map.md` — Tool Selection Map
