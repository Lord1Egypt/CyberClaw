"""The OpenAI tool schema definition serves as the single source of truth for the static schemas of built-in tools.

History: In the S5 refactor, the schema was extracted from `builtin_tools.py` and moved into this module; however, at that time, `builtin_tools.py`
A complete copy of the same schema was still retained (with an `active_role` filter applied to it); the two copies gradually diverged.
The `build_openai_tools` function in this module also has no references and has thus become dead code.

Now, this module returns to its original design intent: it maintains a unique copy of the built-in tool schema in the form of an `append` callback, which is provided by
"builtin_tools.build_openai_tools" is responsible for applying role-based filtering and concatenating the intel/traffic/MCP tools.
The schema is separated from the execution logic and is no longer duplicated.
"""

from __future__ import annotations

from typing import Any, Callable


def append_builtin_tool_schemas(
    append_tool: Callable[[dict[str, Any]], None],
) -> None:
    """Register the OpenAI function schema for all built-in tools using "append_tool".

    The "append_tool" is provided by the caller and is responsible for role filtering and deduplication during collection. This function only declares a static schema.
    """
    append_tool(
        {
            "type": "function",
            "function": {
                "name": "load_skill_reference",
                "description": (
                    "Load an optional Skill reference document. Returned content is reference "
                    "material only, not a mandatory workflow, phase plan, or tool schedule; "
                    "the model decides whether it is useful for the current evidence."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "skill_name": {
                            "type": "string",
                            "description": "Skill names, such as client-reverse, web-security-advanced, ai-mcp-security, intranet-pentest-advanced, pentest-tools, rapid-checklist, crypto-toolkit, ctf-web, ctf-crypto, ctf-misc, osint-recon, secknowledge-skill",
                        },
                        "reference_name": {
                            "type": "string",
                            "description": "Refer to the document filenames, such as 02-client-api-reverse-and-burp.md, web-injection.md, and encoding-cheatsheet.md.",
                        },
                    },
                    "required": ["skill_name", "reference_name"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "evidence_list",
                "description": (
                    "List raw evidence records saved from prior tool calls. Use this when you need "
                    "to orient yourself or find an evidence id for a previous large output."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "limit": {
                            "type": "integer",
                            "description": "Maximum recent evidence records to list (default 20).",
                        }
                    },
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "evidence_view",
                "description": (
                    "View raw saved evidence by id. Use offset/limit only for missing chunks of "
                    "large output; do not reread the same id/range. Redundant ranges may be "
                    "suppressed to prevent evidence-reading loops."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "evidence_id": {
                            "type": "string",
                            "description": "Evidence id from evidence_list or a prior tool result, e.g. e001.",
                        },
                        "offset": {
                            "type": "integer",
                            "description": "Character offset for paging through raw output (default 0).",
                        },
                        "limit": {
                            "type": "integer",
                            "description": "Maximum characters to return, capped internally (default 12000).",
                        },
                    },
                    "required": ["evidence_id"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "evidence_search",
                "description": (
                    "Search raw saved evidence by substring or regex and return bounded snippets "
                    "with evidence ids and offsets. Use this before rereading a large body when "
                    "you need to find source/sink/parameter/token/flag text inside prior raw output."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "Substring or regex to search for, e.g. unserialize, flag, name=\"id\".",
                        },
                        "evidence_id": {
                            "type": "string",
                            "description": "Optional evidence id to search inside, e.g. e004.",
                        },
                        "regex": {
                            "type": "boolean",
                            "description": "Interpret query as a regex. Default false.",
                        },
                        "context_chars": {
                            "type": "integer",
                            "description": "Characters of raw context around each match. Default 180.",
                        },
                        "limit": {
                            "type": "integer",
                            "description": "Maximum matches to return. Default 12, capped internally.",
                        },
                    },
                    "required": ["query"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "source_extract",
                "description": (
                    "Normalize messy HTML/highlight_file/source evidence into readable text and "
                    "extract high-signal PHP/web surfaces such as forms, endpoints, unserialize, "
                    "magic methods, eval sinks, taint sources and filters. Use it when raw body "
                    "contains highlighted or noisy source code."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "evidence_id": {
                            "type": "string",
                            "description": "Evidence id to normalize, e.g. e004. Prefer this for saved fetch/http outputs.",
                        },
                        "text": {
                            "type": "string",
                            "description": "Inline raw HTML/source text to normalize when no evidence id exists.",
                        },
                    },
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "runtime_diff_probe",
                "description": (
                    "Run a compact local parser/filter differential table. Use when evidence shows "
                    "a regex/string filter before a runtime parser/interpreter and you need to find "
                    "inputs accepted by the parser but missed by the filter. Supports generic regex "
                    "checks and PHP serialize/unserialize checks; this is local verification only."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "mode": {
                            "type": "string",
                            "description": "regex or php_serialize. Default regex.",
                        },
                        "filter_regex": {
                            "type": "string",
                            "description": "Observed filter regex, e.g. /[oc]:\\d+:/i.",
                        },
                        "payload": {
                            "type": "string",
                            "description": "Canonical payload to mutate and compare against the filter/parser.",
                        },
                        "candidates": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "label": {"type": "string"},
                                    "payload": {"type": "string"},
                                },
                            },
                            "description": "Optional explicit candidate payloads to test.",
                        },
                        "mutations": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": (
                                "Optional mutation names. For php_serialize: signed_lengths, "
                                "leading_zero_lengths, lowercase_type, uppercase_string_type."
                            ),
                        },
                        "class_defs": {
                            "type": "string",
                            "description": (
                                "PHP class definitions for php_serialize mode, without <?php tags. "
                                "Use minimal local definitions needed to validate unserialize behavior."
                            ),
                        },
                        "target_runtime": {
                            "type": "string",
                            "description": (
                                "Optional target runtime/version observed from headers/source, e.g. "
                                "PHP/5.6.40. If omitted, CyberClaw tries to infer it from evidence."
                            ),
                        },
                        "timeout_ms": {
                            "type": "integer",
                            "description": "Local runtime timeout in milliseconds, default 10000.",
                        },
                        "max_output_chars": {
                            "type": "integer",
                            "description": (
                                "Optional command-level output cap before evidence storage; omitted "
                                "or 0 keeps raw output intact, while large active-context observations "
                                "may still be represented by a high-signal preview."
                            ),
                        },
                    },
                    "required": ["filter_regex"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "shell_command",
                "description": (
                    "Run a local shell command when local verification or exact request fidelity is "
                    "useful. Good uses include php -r serialization checks, curl requests with raw "
                    "cookies/headers, rg/Select-String over saved files, and small one-off scripts. "
                    "Set workdir when the command depends on files. Raw stdout/stderr are saved as "
                    "evidence; large active-context observations are bounded high-signal previews."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "command": {"type": "string", "description": "Shell command to run."},
                        "workdir": {
                            "type": "string",
                            "description": "Working directory. Defaults to the CyberClaw process cwd.",
                        },
                        "timeout_ms": {
                            "type": "integer",
                            "description": "Command timeout in milliseconds, default 10000, capped at 120000.",
                        },
                        "shell": {
                            "type": "string",
                            "description": "Windows: powershell (default), pwsh, or cmd. Other OSes use the default shell.",
                        },
                        "max_output_chars": {
                            "type": "integer",
                            "description": (
                                "Optional command-level output cap before evidence storage; omitted "
                                "or 0 keeps raw output intact, while large active-context observations "
                                "may still be represented by a high-signal preview."
                            ),
                        },
                        "risk_self_assessment": {
                            "type": "string",
                            "enum": ["safe", "review"],
                            "description": (
                                "Your own risk judgement for this command. 'review' requests "
                                "explicit operator approval before it runs (recommended for "
                                "anything touching credentials, host config, or destructive "
                                "operations); 'safe' or omitted leaves the decision to the "
                                "local whitelist. Self-assessment can only escalate to a human — "
                                "it can never make a blocked command run."
                            ),
                        },
                        "assessment_reason": {
                            "type": "string",
                            "maxLength": 300,
                            "description": "Shown to the approver alongside the command.",
                        },
                    },
                    "required": ["command"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "http_probe_batch",
                "description": (
                    "Batch HTTP probe tool for comparing many URL/parameter/header/body variants "
                    "in one call. Use it when repeated fetch/python_execute calls would only differ "
                    "by payload, query params, raw URL encoding, headers, or POST body. It returns "
                    "status/length/hash/title/body signals, the audited request surface, same-body "
                    "groups, and raw response bodies saved as evidence. Large active-context "
                    "observations are bounded high-signal previews."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "base_url": {
                            "type": "string",
                            "description": "Optional base URL used to resolve relative request urls.",
                        },
                        "requests": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "method": {
                                        "type": "string",
                                        "description": "GET/POST/PUT/PATCH/DELETE/HEAD/OPTIONS; default GET.",
                                    },
                                    "url": {
                                        "type": "string",
                                        "description": "Full or relative URL. Params are encoded via params.",
                                    },
                                    "raw_url": {
                                        "type": "string",
                                        "description": "Full or relative URL sent exactly as supplied; params is ignored.",
                                    },
                                    "params": {
                                        "type": "object",
                                        "description": "Query parameters for url mode.",
                                    },
                                    "headers": {
                                        "type": "object",
                                        "description": (
                                            "Per-request headers. For exact Cookie payloads or values "
                                            "containing semicolons/quotes/braces, prefer headers.Cookie "
                                            "with the already-encoded raw value."
                                        ),
                                    },
                                    "cookies": {
                                        "type": "object",
                                        "description": (
                                            "Simple per-request cookies. Use headers.Cookie instead "
                                            "when cookie serialization/encoding must be exact."
                                        ),
                                    },
                                    "data": {
                                        "description": "Form body or raw body for POST/OPTIONS probes."
                                    },
                                    "json": {"description": "JSON body for POST/OPTIONS probes."},
                                    "label": {"type": "string", "description": "Short label for the variant."},
                                },
                            },
                            "description": "Probe variants, max 30 per call.",
                        },
                        "timeout": {"type": "number", "description": "Per-request timeout seconds, 1-30."},
                        "follow_redirects": {
                            "type": "boolean",
                            "description": "Whether to follow redirects; default true.",
                        },
                        "verify_tls": {
                            "type": "boolean",
                            "description": "Verify TLS certificates; default false for CTF/lab compatibility.",
                        },
                        "max_body_chars": {
                            "type": "integer",
                            "description": "Optional max body chars per response; omitted or 0 returns full bodies.",
                        },
                    },
                    "required": ["requests"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "python_execute",
                "description": (
                    "Execute Python code snippets. Used for: constructing complex HTTP requests and parsing responses."
                    "Perform encoding conversions and data processing, conduct batch testing with different payloads, and compare the differences in responses."
                    "Perform mathematical calculations, etc. The code executes in a restricted environment and has a timeout of 30 seconds."
                    "Pre-installed libraries: requests, beautifulsoup4, pycryptodome, base64, json, re, etc."
                    "For ordinary HTTP/HTTPS requests, prioritize using `fetch` or `http_probe_batch`; avoid wasting context by manually writing requests in Python."
                    "Use this tool only when complex parsing is required, when generating payloads or batch processing logic is needed."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "code": {
                            "type": "string",
                            "description": "The Python code to be executed. It supports multiline input and allows importing the standard library as well as modules such as `requests` and `bs4`.",
                        },
                        "purpose": {
                            "type": "string",
                            "description": "Briefly describe the purpose of execution (for audit logs), e.g., Construct an HTTP request to test whether weak comparison bypasses can be exploited.",
                        },
                        "risk_self_assessment": {
                            "type": "string",
                            "enum": ["safe", "review"],
                            "description": (
                                "Your own assessment of the risks associated with this code segment. The 'review' step will request manual approval from the operator."
                                "Only execute (recommended for touch credentials, host configurations, or malicious code);"
                                "safe /omission does not change the default behavior of this tool, which always requires approval."
                                "Self-assessment can only be upgraded to manual review; it cannot allow a blocked command to proceed."
                            ),
                        },
                        "assessment_reason": {
                            "type": "string",
                            "maxLength": 300,
                            "description": "The rationale for the self-assessment to be presented to the reviewer.",
                        },
                    },
                    "required": ["code"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "crypto_decode",
                "description": (
                    "Encoding/decoding and encryption/decryption tools. Useful when dealing with strings encoded in base64/hex/URL/HTML/Unicode formats, etc."
                    "This tool should be invoked in scenarios that require computing hashes, decrypting AES/DES ciphertexts, parsing JWTs, and so on."
                    "Important: Do not attempt to infer the decoding results on your own; always use this tool to ensure accuracy."
                    "Supported operations: base64_encode/decode, base32_encode/decode, base58_encode/decode."
                    "hex_encode/decode, url_encode/decode, html_encode/decode, unicode_encode/decode, "
                    "rot13_encode/decode, caesar_encode/decode, morse_encode/decode, "
                    "md5_hash, sha1_hash, sha256_hash, sha512_hash, "
                    "aes_encrypt/decrypt, jwt_decode/encode, auto_decode"
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "operation": {"type": "string", "description": "Operation Name"},
                        "input": {
                            "type": "string",
                            "description": "The input string awaiting processing (the text to be encoded/decoded/hashed/encrypted)",
                        },
                        "key": {
                            "type": "string",
                            "description": "Encryption/decryption keys (required for AES/DES; 16/24/32 bytes)",
                        },
                        "iv": {"type": "string", "description": "AES initialization vector (16 bytes, optional)"},
                        "shift": {
                            "type": "integer",
                            "description": "Caesar cipher shift value (default: 3; if not specified during decoding, all possible shift values will be tried via brute force).",
                        },
                        "secret": {"type": "string", "description": "JWT signing key"},
                    },
                    "required": ["operation", "input"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "nmap_scan",
                "description": (
                    "The nmap network port-scanning tool is suitable for use when port configurations, service versions, or network exposure points may affect subsequent assessments."
                    "Usage example:\\n"
                    "Scan common ports: scan_type=top_ports, target=1.2.3.4\\n"
                    "SYN scan: scan_type=syn, target=1.2.3.4 (requires administrator privileges)\\n"
                    "Service version detection: scan_type=service, target=1.2.3.4\\n"
                    "Vulnerability scanning: scan_type=vuln, target=1.2.3.4\\n"
                    "Full scan: scan_type=full, target=1.2.3.4\\n"
                    "If you only need to verify a specific HTTP/Web behavior, you may choose other, lighter-weight tools."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "target": {
                            "type": "string",
                            "description": "Target IP address or domain name (required), such as 192.168.1.1 or scanme.nmap.org",
                        },
                        "scan_type": {
                            "type": "string",
                            "description": "Scan type: top_ports/syn/tcp/service/os/vuln/full",
                        },
                        "ports": {
                            "type": "string",
                            "description": "Specify a port or range (optional), such as 80,443,8080, or 1–1000.",
                        },
                        "timing": {
                            "type": "integer",
                            "description": "Scan speed template: 0–5 (default: 4). The higher the number, the faster the scan speed, but the more likely it is to be detected.",
                        },
                        "profile": {
                            "type": "string",
                            "description": "Optional network scanning profiles: adaptive/fast/thorough/stealth. The profile will dynamically adjust the ports scanned, the scanning speed, service detection, and security scripts.",
                        },
                    },
                    "required": ["target"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "brute_force_login",
                "description": (
                    "Perform password brute-forcing attacks on the login form. Automatically manage Session Cookies."
                    "Automatically extract and update the CSRF token, and determine whether login was successful or failed."
                    "All password attempts are completed within a single call, and the result for each password is returned."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "url": {
                            "type": "string",
                            "description": "Login page URL",
                        },
                        "username_field": {
                            "type": "string",
                            "description": "The field name for the username, such as 'username'",
                        },
                        "password_field": {
                            "type": "string",
                            "description": "The name of the password field, such as 'password'",
                        },
                        "csrf_field": {
                            "type": "string",
                            "description": "The CSRF token field name, such as 'user_token'.",
                        },
                        "username": {
                            "type": "string",
                            "description": "The username to be bombed",
                        },
                        "passwords": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "List of passwords to be tried (up to 20)",
                        },
                        "success_keyword": {
                            "type": "string",
                            "description": "The keywords that appear on the page after successful login, such as Welcome and Dashboard.",
                        },
                        "failure_keyword": {
                            "type": "string",
                            "description": "The characteristic phrases that appear on the page after a login failure, such as Login failed.",
                        },
                        "submit_action": {
                            "type": "string",
                            "description": "The target URL for form submission (optional; if not specified, it will be extracted from the form's `action` attribute)",
                        },
                        "extra_data": {
                            "type": "object",
                            "description": "Additional form fields, such as {Login: Login}",
                        },
                    },
                    "required": ["url", "password_field", "passwords"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "space_search",
                "description": (
                    "Space-based mapping asset search tools (FOFA/Hunter/Quake/Shodan/ZoomEye/0.zone Zero Zero Information Security)."
                    "This can be used when passive discovery of target assets, IP addresses, ports, subdomains, titles, or component fingerprints is required; it does not involve direct contact with the target."
                    "The system automatically constructs domain queries in accordance with the syntax of each search engine; alternatively, you can provide the complete query syntax."
                    "When `engine=all`, the system concurrently queries all engines configured for the specified keys."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "engine": {
                            "type": "string",
                            "description": "fofa/hunter/quake/shodan/zoomeye/zerozone/all; default: fofa",
                        },
                        "query": {
                            "type": "string",
                            "description": "Native engine query syntax, such as 'domain= x.com' and 'app= Struts2' (optional).",
                        },
                        "domain": {
                            "type": "string",
                            "description": "Target primary domain name: automatically generates domain queries for various search engines (used when the query is not provided).",
                        },
                        "size": {"type": "integer", "description": "Number of records to return; default is 100."},
                    },
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "subdomain_enum",
                "description": (
                    "Subdomain enumeration: First, use the configured space mapping engine for passive aggregation; then employ the built-in small dictionary to perform DNS resolution brute-force attacks."
                    "Return the deduplicated list of surviving subdomains; whether enumeration is required shall be determined by the model based on the current task."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "domain": {"type": "string", "description": "The primary domain name, such as nju.edu.cn"},
                        "brute": {
                            "type": "boolean",
                            "description": "Enable the built-in dictionary DNS brute-force attack (default: true)",
                        },
                    },
                    "required": ["domain"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "js_recon",
                "description": (
                    "JS information collection (refer to URLFinder): crawl the target page and all.js files referenced by it."
                    "Extract the API endpoints/paths, associated domain names, absolute URLs, and suspected hard-coded keys (such as AK/SK, tokens, JWTs, private keys, etc.)."
                    "The default setting is `auto_probe=true`: automatically performs unauthorized access probes one by one on each homologous interface collected (only secure GET requests; destructive interfaces are skipped)."
                    "This is suitable for on-demand invocation in page scripts where endpoints, paths, or hard-coded leads may be present."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "url": {"type": "string", "description": "Target page URL"},
                        "max_js": {
                            "type": "integer",
                            "description": "Maximum number of JS files to crawl (default: 30)",
                        },
                        "auto_probe": {
                            "type": "boolean",
                            "description": "Whether to automatically perform unauthorized probing on the collected interfaces (default: true)",
                        },
                        "auth_header": {
                            "type": "string",
                            "description": "An optional authentication header can be used for differential comparison, such as Authorization: Bearer xxx; it should also be checked whether data can still be accessed without a token.",
                        },
                    },
                    "required": ["url"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "unauth_test",
                "description": (
                    "Unauthorized access detection: Perform authenticated requests one by one to a set of interfaces (typically endpoints collected by js_recon)."
                    "Determined based on the status code/response body/content type: ⚠ Suspected unauthorized access (data returned) / ✓ Authentication interception occurred / ↪ Redirected to login page / -Not found."
                    "When the `auth_header` is provided, perform a differential comparison between scenarios with and without a token. If the same data can be obtained in the absence of a token, then determine that 🔴 unauthorized access has occurred."
                    "Strictly enforce read-write separation: only send secure GET requests; automatically bypass destructive interfaces such as DELETE, UPDATE, and SMS requests, and do not perform batch iteration over IDs."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "base_url": {"type": "string", "description": "Target base URL (to determine the same-origin scope)"},
                        "endpoints": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "List of test interface paths/URLs (from the interfaces/paths identified by js_recon)",
                        },
                        "auth_header": {
                            "type": "string",
                            "description": "An optional authentication header can be used for differential comparison, such as Authorization: Bearer xxx or Cookie: session=...",
                        },
                        "max_endpoints": {
                            "type": "integer",
                            "description": "Maximum number of interfaces to be detected (default: 60)",
                        },
                    },
                    "required": ["base_url", "endpoints"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "dir_enum",
                "description": (
                    "Directory/file enumeration (refer to dirsearch). Concurrent dictionary-based brute-forcing with built-in 404 baseline detection and global spoofed-response identification."
                    "(A random-path response with status code 200 is considered a camouflage attempt, and processing stops); filtering based on status codes and response lengths."
                    "Perform only safe GET probes; do not access destructive paths such as delete or update endpoints."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "url": {"type": "string", "description": "The target base URL, such as https://x.com/"},
                        "extensions": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "List of file extensions to expand, such as ['php', 'jsp', 'bak', 'zip'] (optional)",
                        },
                        "wordlist": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Additional custom paths (an heuristic dictionary based on naming conventions, optional)",
                        },
                    },
                    "required": ["url"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "vault_archive",
                "description": (
                    "Archive an older range of conversation messages into compact vault storage: "
                    "tier 1 (archive) replaces the range with a short pointer, tier 2 (distill) "
                    "with a structured summary, tier 3 (digest) folds it into the global digest. "
                    "The original text is persisted to disk and stays searchable/restorable. "
                    "Use the ‹v#NNNNN› refs visible in the transcript to specify start/end. "
                    "The recent protected tail and the last user message are excluded unless "
                    "force=true."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "start": {
                            "type": "string",
                            "description": "Start vault ref, e.g. ‹v#00001›.",
                        },
                        "end": {
                            "type": "string",
                            "description": "End vault ref, e.g. ‹v#00042›.",
                        },
                        "tier": {
                            "type": "integer",
                            "description": "1=archive (pointer), 2=distill (summary), 3=digest (fold into global digest). Default 2.",
                        },
                        "topic": {
                            "type": "string",
                            "description": "Short label describing the archived range, e.g. 'dir_enum on /admin'.",
                        },
                        "summary": {
                            "type": "string",
                            "description": "Optional distilled summary text for tier 2/3.",
                        },
                        "force": {
                            "type": "boolean",
                            "description": "Allow archiving into the protected recent tail (default false).",
                        },
                    },
                    "required": ["start", "end"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "vault_restore",
                "description": (
                    "Mark one or more vault blocks as restored so their messages become "
                    "archivable again. The original text is already persisted; this only "
                    "releases the block's hold on the range."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "start": {
                            "type": "string",
                            "description": "Start vault ref of the block to restore, e.g. ‹v#00010›.",
                        },
                        "end": {
                            "type": "string",
                            "description": "End vault ref of the block to restore, e.g. ‹v#00020›.",
                        },
                    },
                    "required": ["start", "end"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "vault_search",
                "description": (
                    "Search archived vault blocks (summaries/topics) for a keyword without "
                    "restoring them into context. Returns bounded hit records with block ids "
                    "and refs so you can decide whether to restore or cite the evidence."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "Keyword or phrase to search for in archived summaries.",
                        },
                        "limit": {
                            "type": "integer",
                            "description": "Maximum hits to return (default 8).",
                        },
                    },
                    "required": ["query"],
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "vault_status",
                "description": (
                    "Show vault stats: next ref id, active/restored blocks, archived message "
                    "count and approximate characters saved."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {},
                },
            },
        }
    )

    append_tool(
        {
            "type": "function",
            "function": {
                "name": "memory_search",
                "description": (
                    "Search conversation turns moved out of the short-term context into local "
                    "cold storage. Call this only when an older decision, tool result, or clue is "
                    "needed for the current subtask; archived history is not included automatically."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "Keyword or phrase expected in older conversation history.",
                        },
                        "limit": {
                            "type": "integer",
                            "description": "Maximum archived turns to return (default 5, maximum 20).",
                        },
                    },
                    "required": ["query"],
                },
            },
        }
    )

