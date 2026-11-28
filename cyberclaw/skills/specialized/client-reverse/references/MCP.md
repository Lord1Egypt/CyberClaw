# MCP Capability Master Document

## 1. Purpose of the Document

This document compiles the MCP capabilities that I can call directly in the current conversation. Its purpose is not merely to create a "tool list," but to provide a reference draft suitable for subsequent work on `skills`.
The following content should be given particular attention:

- The placement of each MCP server/namespace
- How each method is called
- The meaning of the key parameters
- What roughly would the returned results include?
- Typical use cases
- Common workflows when used in combination with other MCPs

This document assumes that the focus is on orchestrating tools of the Codex/Agent type; it is not a general SDK documentation. Accordingly, it places greater emphasis on questions such as "when should this tool be used?" and "how should the invocation strategy be described when writing a skill?"

---

## 2. General Calling Convention

### 2.1 Tool Naming Convention

In the current environment, most MCP tool names follow the following format:

```text
mcp__<server_name>__<tool_name>
```

for instance:

- `mcp__adb_mcp__list_devices`
- `mcp__chrome_devtools__navigate_page`
- `mcp__ida_pro_mcp__decompile`

A small number of functions related to MCP resource access do not have the `mcp__` prefix; however, they are essentially part of the MCP ecosystem capabilities:

- `list_mcp_resources`
- `list_mcp_resource_templates`
- `read_mcp_resource`

### 2.2 Invocation Parameter Format

All MCP tools use JSON-style parameter objects. The typical format is as follows:

```json
{
  "device_id": "emulator-5554",
  "lines": 200
}
```

Points to note:

- Only transmit the fields that are needed; do not unnecessarily include empty arrays or `null`.
- `optional` The parameter can generally be omitted.
- Certain tools require absolute paths, particularly for screenshot capture, saving source code, pulling files, and specifying output paths for screen recording.
- Some tools use pagination parameters, such as `offset`, `count`, `pageIdx`, and `pageSize`.

### 2.3 Key points recommended for description when writing a skill section

If you intend to list these capabilities as skills, it is recommended that each skill be clearly defined as follows:

1. Trigger conditions
2. Preferred MCPs for use
3. The sequence of the tools
4. Which parameters must be completed?
5. Under what circumstances should one switch to another MCP?
6. If the output is empty or the operation fails, what remedial steps should be taken next?

### 2.4 MCP Selection Quick Reference

| Task Type | Priority MCP |
| --- | --- |
| Android device management, APK installation, tapping and swiping, dragging files | `adb_mcp` |
| Android visual control, UI tree navigation, wireless ADB, real-time video feed | `scrcpy_vision` |
| Capturing HTTP/HTTPS traffic on Android, Charles session analysis | `charles` |
| Burp History, Repeater, Collaborator, Intruder | `burp` |
| Web automation, screenshot capture, forms, network requests, console | `chrome_devtools` |
| JS breakpoints, source-code search, XHR invocation chain, function tracing | `js_reverse` |
| Official documentation search, code example lookup | `context7` |
| General web page crawling / extracting web page content | `fetch` |
| Fast local file search | `everything_search` |
| Android dynamic injection, Frida attach/spawn | `frida_mcp` |
| Binary static analysis, IDA batch renaming/decompilation/type fixing | `ida_pro_mcp` |
| APK decompilation, Manifest, class/method/xref queries | `jadx` |
| Memory graph, long-term structured memory | `memory` |
| Think through complex problems step by step | `sequential_thinking` |

### 2.5 Common Composite Workflows

#### Android App Analysis

- Static: `jadx`
- Dynamic status: `frida_mcp`
- Packet capture: `charles`
- Equipment control: `adb_mcp`
- Visual/UI automation: `scrcpy_vision`

#### Web Front-End Reverse Engineering

- Page operations: `chrome_devtools`
- JS breakpoints and source-code search: `js_reverse`
- HTTP Replay and Security Testing: `burp`

#### Native / APK Reverse Engineering

- IDA Static Analysis: `ida_pro_mcp`
- Runtime hook: `frida_mcp`
- Device-side assistance: `adb_mcp` / `scrcpy_vision`

---

## 3. General Interfaces for MCP Resource Types

These three types of functions are not specific business servers; rather, they represent a general capability for "accessing the resources exposed by the MCP server."

### 3.1 `list_mcp_resources`

- Function: Lists the resources made available by a specific MCP server or by all servers.
- Typical use cases: locating files, contexts, database schemas, and configuration snippets that can be read directly.
- parameter:
- `server`: Optional; specifies the server name
- `cursor`: Optional; pagination cursor
- Suitable description for the skill: First enumerate the resources, then decide whether to invoke `read_mcp_resource`.

instance:

```json
{
  "server": "some_server"
}
```

### 3.2 `list_mcp_resource_templates`

- Function: List parametric resource templates.
- Typical use case: identifying resources that support "parameterized queries," such as resources queried based on table names, primary keys, or paths.
- parameter:
  - `server`
  - `cursor`
- Suitable description for the skill: When the resource is not a fixed URI but a "template URI," search for it first.

### 3.3 `read_mcp_resource`

- Function: Reads the content of a specific resource.
- parameter:
- `server`: Server name
- `uri`: Resource URI
- Suitable scenarios:
- Read the configuration
- Read schema
- Read the service context
- Read shared state

instance:

```json
{
  "server": "some_server",
  "uri": "resource://example/path"
}
```

---

## 4. `adb_mcp`: Android Device Control and File Interaction

### 4.1 Positioning

`adb_mcp` is the most fundamental Android device interaction layer and is suitable for:

- Equipment List and Status Verification
- Install/uninstall APKs
- Screenshots and screen recordings
- Enter text, tap, swipe, or press buttons
- Pull/push files
- Read logcat, battery, memory, and storage information

If your skill requires "control of the device itself," give it priority.

### 4.2 Common Workflows

1. `list_devices` Confirm the equipment
2. `get_device_info` / `get_battery_info` Determine the environment
3. `install_app` or `list_packages`
4. `send_tap` / `send_swipe` / `send_text` Driver Interaction
5. `take_screenshot` / `record_screen` Preserve evidence
6. `get_logcat` Troubleshooting

### 4.3 Method Checklist

| Tool | Key Parameters | Function | Typical Applications |
| --- | --- | --- | --- |
| `mcp__adb_mcp__list_devices` | None | List connected Android devices | Task entry point: first verify whether the device is online |
| `mcp__adb_mcp__get_device_info` | `device_id?` | Read device details | View the model, system version, and serial number |
| `mcp__adb_mcp__get_battery_info` | `device_id?` | Read battery status | Confirm battery charge level before the extended-duration test |
| `mcp__adb_mcp__get_memory_info` | `device_id?` | Read memory information | Performance/stability troubleshooting |
| `mcp__adb_mcp__get_storage_info` | `device_id?` | Read stored information | Check whether there is sufficient storage space to install the app or record the screen |
| `mcp__adb_mcp__clear_logcat` | `device_id?` | Clear the logcat | Perform a clean log capture |
| `mcp__adb_mcp__get_logcat` | `device_id?`, `filter_tag?`, `lines?` | Read logs | Crashes, network issues, SSL, debugging and troubleshooting |
| `mcp__adb_mcp__install_app` | `apk_path`, `device_id?` | Install APK | Deploy test package |
| `mcp__adb_mcp__uninstall_app` | `package_name`, `device_id?` | Uninstall the app | Clean up the environment |
| `mcp__adb_mcp__list_packages` | `device_id?`, `system_apps?` | List installed package names | Find the target package name |
| `mcp__adb_mcp__list_files` | `remote_path`, `device_id?` | View device directory | Locate cache, configuration, and export files |
| `mcp__adb_mcp__pull_file` | `remote_path`, `local_path`, `device_id?` | Download files from the device to the local machine | Export the database, logs, and cache |
| `mcp__adb_mcp__push_file` | `local_path`, `remote_path`, `device_id?` | Push files to the device | Push certificates, scripts, and patches |
| `mcp__adb_mcp__send_keyevent` | `keycode`, `device_id?` | Send button event | Return, Home, Menu buttons |
| `mcp__adb_mcp__send_tap` | `x`, `y`, `device_id?` | Click coordinates | Automated operations |
| `mcp__adb_mcp__send_swipe` | `x1`, `y1`, `x2`, `y2`, `duration?`, `device_id?` | Swipe | Scroll list, unlock, page-turn |
| `mcp__adb_mcp__send_text` | `text`, `device_id?` | Input text | Search, login, form input |
| `mcp__adb_mcp__take_screenshot` | `save_path`, `device_id?` | Take screenshot locally | Evidence preservation, UI state confirmation |
| `mcp__adb_mcp__record_screen` | `duration?`, `save_path?`, `device_id?` | Screen recording | Document the reproduction process |

### 4.4 Typical Invocation Example

List of equipment:

```json
{}
```

screenshot:

```json
{
  "device_id": "emulator-5554",
  "save_path": "C:\\Users\\28484\\Desktop\\screen.png"
}
```

Read the most recent 200 log lines:

```json
{
  "device_id": "emulator-5554",
  "lines": 200
}
```

### 4.5 Points to Note When Writing a Skill Description

- Almost every Android task should first run `list_devices`.
- `take_screenshot` Explicitly require local absolute paths.
- `get_logcat` In complex scenarios, it is recommended to first `clear_logcat`
- `send_tap` / `send_swipe`: Completely dependent on coordinates; suitable for fixed interfaces but not suitable for highly dynamic layouts.
- `push_file` and `pull_file` are frequently used tools for certificate installation, log export, and data retention for audit purposes.

---

## 5. `charles`: Charles Packet Capture and Session Analysis

### 5.1 Positioning

`charles` Is responsible for reading and analyzing the traffic captured by Charles Proxy; the focus is not on "directly controlling the Android proxy," but rather on:

- Check whether Charles is online and whether there are any active packet-capture sessions.
- Start or take over the live capture and obtain `capture_id`.
- Structured screening of live traffic or saved recordings
- Dive into individual requests to view the headers, status codes, and previews of the request/response bodies.
- Perform grouped analysis of traffic by host, path, status, and resource class.
- Stop packet capture and persist the snapshot for easy review later.

### 5.2 Suitable Skill Types

- Android API reverse engineering
- HTTPS packet capture
- Analysis of App Interface Behavior
- Comparison of parameter signatures before and after
- Locate tokens, sessions, and encrypted fields
- Session recording, filtering, and evidence preservation

### 5.3 Method Checklist

| Tool | Key Parameters | Function | Typical Applications |
| --- | --- | --- | --- |
| `mcp__charles__charles_status` | None | Check Charles connectivity and the live capture status | Confirm whether the environment is ready |
| `mcp__charles__reset_environment` | None | Reset the Charles environment and restore the saved configuration | Start a clean experiment |
| `mcp__charles__start_live_capture` | `adopt_existing?`, `include_existing?`, `reset_session?` | Start or take over live capture | Obtain the `capture_id` needed for subsequent analysis |
| `mcp__charles__query_live_capture_entries` | `capture_id`, `cursor?`, `preset?`, `host_contains?`, `path_contains?`, `method_in?`, `status_in?`, `request_body_contains?`, `response_body_contains?`, `max_items?` | Structured filtering of live traffic | Recommended real-time search entry points |
| `mcp__charles__peek_live_capture` | `capture_id`, `cursor?`, `limit?` | Preview new entries in the current live capture | Quickly view recent requests |
| `mcp__charles__read_live_capture` | `capture_id`, `cursor?`, `limit?` | Incrementally reads and advances the live cursor | To be used when streaming reads of new traffic are required |
| `mcp__charles__get_traffic_entry_detail` | `source`, `entry_id`, `capture_id?`, `recording_path?`, `include_full_body?`, `max_body_chars?` | Expand to view details of individual traffic entries | Preview the request header and body, and view request-response details |
| `mcp__charles__group_capture_analysis` | `source`, `capture_id?`, `recording_path?`, `group_by`, `preset?`, `host_contains?`, `path_contains?`, `status_in?` | Grouped by host/path/status/resource class | Quickly identify hot endpoints |
| `mcp__charles__get_capture_analysis_stats` | `source`, `capture_id?`, `recording_path?`, `preset?` | Return to coarse-grained statistics | View the global distribution of packet captures |
| `mcp__charles__stop_live_capture` | `capture_id`, `persist?` | Stop live capture and enable persistence | End the experiment and save the snapshot |
| `mcp__charles__list_recordings` | None | List saved recording files | Select historical traffic packets |
| `mcp__charles__list_sessions` | None | List historical sessions in compatibility mode | Compatible with the old naming scheme |
| `mcp__charles__get_recording_snapshot` | `path?` | Read the metadata of the saved recorded snapshot | Perform an offline check of the recording |
| `mcp__charles__analyze_recorded_traffic` | `recording_path?`, `preset?`, `host_contains?`, `path_contains?`, `method_in?`, `status_in?`, `request_body_contains?`, `response_body_contains?`, `max_items?` | Analyze historical recordings | Watch and review recordings offline |
| `mcp__charles__query_recorded_traffic` | `host_contains?`, `http_method?`, `keyword_regex?`, `keep_request?`, `keep_response?` | Query the most recently saved recording | Quickly filter historical traffic |
| `mcp__charles__proxy_by_time` | `record_seconds` | Fetch or read the latest historical packets at fixed intervals | Rapid time-window analysis |
| `mcp__charles__filter_func` | `capture_seconds`, `host_contains?`, `http_method?`, `keyword_regex?`, `keep_request?`, `keep_response?` | Filter traffic by time window and conditions | Quickly narrow the scope |
| `mcp__charles__throttling` | `preset` | Configure Charles's weak-network/throttling presets | Reproducing weak-network conditions and behavior validation |

### 5.4 Recommended Workflow

1. `charles_status`  
2. Confirm that Charles has been enabled for monitoring, that the Android proxy is configured to point to the packet-capturing device, and that the Charles certificate has been installed where HTTPS monitoring is required.
3. `reset_environment` (optional; to conduct a clean experiment)
4. `start_live_capture`  
5. App Operations
6. `query_live_capture_entries`  
7. `get_traffic_entry_detail`  
8. `group_capture_analysis` / `get_capture_analysis_stats`  
9. `stop_live_capture`; set `persist: true` when necessary.
10. `analyze_recorded_traffic` / `query_recorded_traffic`

### 5.5 Call Example

Start real-time packet capture:

```json
{
  "reset_session": true,
  "include_existing": false
}
```

Filter real-time interface traffic:

```json
{
  "capture_id": "capture-id-from-start",
  "preset": "api_focus",
  "host_contains": "api.example.com",
  "max_items": 10
}
```

### 5.6 Points to Note

- `charles` MCP will not configure the Android system proxy for you; you must first complete the Charles interception setup, device proxy configuration, and certificate preparation.
- For real-time searches, prioritize `query_live_capture_entries`; do not use the default `read_live_capture`, which advances the cursor.
- `get_traffic_entry_detail` By default, only the preview is displayed, which provides less contextual information; the full text is opened only when it is genuinely needed. `include_full_body`
- If you want to review the packet-capture results, it is recommended that you set `persist: true` when ending the live capture.
- If Charles is already running and you do not want to clear the current session, use `adopt_existing: true`.

---

## 6. `burp`: Collaborative Use of Burp Suite

### 6.1 Positioning

`burp` MCP is a control and data access layer designed for Burp Suite, suitable for:

- Read proxy history
- Send the request to Repeater / Intruder.
- Send HTTP/1.1 and HTTP/2 requests
- Generate a Collaborator payload
- Check the scanner issue.
- Read and write the content of the currently active editor
- Adjust agent interception and task execution status
- Read/write Burp configuration

### 6.2 Method Checklist

| Tool | Key Parameters | Function | Typical Applications |
| --- | --- | --- | --- |
| `mcp__burp__base64_encode` | `content` | Base64 encoding | Constructing the payload |
| `mcp__burp__base64_decode` | `content` | Base64 decode | View encoded data |
| `mcp__burp__url_encode` | `content` | URL encoding | Construct parameters |
| `mcp__burp__url_decode` | `content` | URL decode | Restore parameters |
| `mcp__burp__generate_random_string` | `length`, `characterSet` | Generate random strings | tokens, boundary values, probe strings |
| `mcp__burp__get_active_editor_contents` | None | Get the current editor content | Read the manual editing request |
| `mcp__burp__set_active_editor_contents` | `text` | Set the current editor content | Automatically fill in the request template |
| `mcp__burp__create_repeater_tab` | `content`, `targetHostname`, `targetPort`, `usesHttps`, `tabName?` | Create a new Repeater tab | Send the request to the Repeater |
| `mcp__burp__send_to_intruder` | `content`, `targetHostname`, `targetPort`, `usesHttps`, `tabName?` | Send to Intruder | Burst/Batch Testing |
| `mcp__burp__send_http1_request` | `content`, `targetHostname`, `targetPort`, `usesHttps` | Send an HTTP/1.1 request | Exact replay |
| `mcp__burp__send_http2_request` | `pseudoHeaders`, `headers`, `requestBody`, `targetHostname`, `targetPort`, `usesHttps` | Send an HTTP/2 request | H2-specific scenarios |
| `mcp__burp__generate_collaborator_payload` | `customData?` | Generate OOB domain names | SSRF / RCE / Blind XXE testing |
| `mcp__burp__get_collaborator_interactions` | `payloadId?` | Polling OOB interaction | Check whether data is being sent out |
| `mcp__burp__get_proxy_http_history` | `count`, `offset` | Read proxy HTTP history | Replay request |
| `mcp__burp__get_proxy_http_history_regex` | `count`, `offset`, `regex` | Filter HTTP history using regular expressions | Exact filtering |
| `mcp__burp__get_proxy_websocket_history` | `count`, `offset` | Read WS history | Analyze WebSocket |
| `mcp__burp__get_proxy_websocket_history_regex` | `count`, `offset`, `regex` | Regular-expression filtering of WS history | Check the token and command fields |
| `mcp__burp__get_scanner_issues` | `count`, `offset` | List scanner findings | Vulnerability inspection |
| `mcp__burp__output_project_options` | None | Export project-level configuration | View configuration schema |
| `mcp__burp__output_user_options` | None | Export user-level configuration | View configuration schema |
| `mcp__burp__set_project_options` | `json` | Set project-level configurations | Automated tuning |
| `mcp__burp__set_user_options` | `json` | Set user-level configurations | User global configurations |
| `mcp__burp__set_proxy_intercept_state` | `intercepting` | Switch agent interception | On/Off Intercept |
| `mcp__burp__set_task_execution_engine_state` | `running` | Switch Task Execution Engine | Pause/Resume Scan Tasks |

### 6.3 Typical Invocation Example

Create a Repeater:

```json
{
  "content": "GET / HTTP/1.1\r\nHost: example.com\r\n\r\n",
  "targetHostname": "example.com",
  "targetPort": 443,
  "usesHttps": true,
  "tabName": "home"
}
```

Generated by Collaborator:

```json
{
  "customData": "ssrf-test"
}
```

### 6.4 Points to Note

- The request body and headers for `send_http2_request` are separated; do not include the headers in the body.
- Before modifying the configuration, it is recommended to first `output_project_options` / `output_user_options`
- OOB detection generally follows this sequence: `generate_collaborator_payload` -> inject at the business point-> `get_collaborator_interactions`
- `get_proxy_http_history_regex` This is very suitable for implementing "automatic filtering of related historical requests" when writing skills.

---

## 7. `chrome_devtools`: Browser Automation, Page Diagnostics, and Performance Analysis

### 7.1 Positioning

`chrome_devtools` Responsible for the automated control of browser pages and observation at the DevTools level. Core capabilities include:

- Open/close/select page
- Navigation, refresh, simulated equipment
- DOM snapshots and screenshots
- Click, enter text, or upload files
- List network requests and console information
- Execute page script
- Lighthouse Audit
- Performance trace
- Heap snapshot

If you want to "interact with the page in the browser as if you were a human user," this is the preferred choice.

### 7.2 Page and Context Control

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__chrome_devtools__list_pages` | None | List the currently open pages |
| `mcp__chrome_devtools__new_page` | `url`, `background?`, `isolatedContext?`, `timeout?` | Create a new tab and navigate to the URL |
| `mcp__chrome_devtools__select_page` | `pageId`, `bringToFront?` | Switch to the current operation page |
| `mcp__chrome_devtools__close_page` | `pageId` | Close page |
| `mcp__chrome_devtools__navigate_page` | `type`, `url?`, `timeout?`, `ignoreCache?`, `handleBeforeUnload?`, `initScript?` | URL navigation: forward, backward, refresh |
| `mcp__chrome_devtools__resize_page` | `width`, `height` | Adjust browser size |
| `mcp__chrome_devtools__emulate` | `viewport?`, `colorScheme?`, `geolocation?`, `networkConditions?`, `userAgent?`, `cpuThrottlingRate?` | Device/Network/UA emulation |

### 7.3 Page Structure and Screenshots

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__chrome_devtools__take_snapshot` | `filePath?`, `verbose?` | Obtain a snapshot of the page's a11y tree and return the element `uid` |
| `mcp__chrome_devtools__take_screenshot` | `filePath?`, `format?`, `fullPage?`, `quality?`, `uid?` | Screenshot of the page or element |
| `mcp__chrome_devtools__wait_for` | `text`, `timeout?` | Wait for certain text to appear |

explain:

- First, use `take_snapshot`; then use the `uid` inside it to perform click/fill/hover actions. This approach is generally the most reliable.
- `uid` is an element identifier in the current snapshot context; it may change after the snapshot is updated.

### 7.4 Page Interactions

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__chrome_devtools__click` | `uid`, `dblClick?`, `includeSnapshot?` | Click on the element |
| `mcp__chrome_devtools__hover` | `uid`, `includeSnapshot?` | Hover element |
| `mcp__chrome_devtools__drag` | `from_uid`, `to_uid`, `includeSnapshot?` | Drag and drop |
| `mcp__chrome_devtools__fill` | `uid`, `value`, `includeSnapshot?` | Fill in a single input field |
| `mcp__chrome_devtools__fill_form` | `elements`, `includeSnapshot?` | Bulk Form Filling |
| `mcp__chrome_devtools__type_text` | `text`, `submitKey?` | Enter text into the current focus area |
| `mcp__chrome_devtools__press_key` | `key`, `includeSnapshot?` | Keyboard shortcuts and special keys |
| `mcp__chrome_devtools__upload_file` | `uid`, `filePath`, `includeSnapshot?` | Upload file |
| `mcp__chrome_devtools__handle_dialog` | `action`, `promptText?` | Handle alert/confirm/prompt |

### 7.5 Page Scripts and Debugging Information

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__chrome_devtools__evaluate_script` | `function`, `args?` | Execute JS within the page |
| `mcp__chrome_devtools__list_console_messages` | `includePreservedMessages?`, `pageIdx?`, `pageSize?`, `types?` | View console logs |
| `mcp__chrome_devtools__get_console_message` | `msgid` | Retrieve details of a single console message |
| `mcp__chrome_devtools__list_network_requests` | `includePreservedRequests?`, `pageIdx?`, `pageSize?`, `resourceTypes?` | View network request list |
| `mcp__chrome_devtools__get_network_request` | `reqid?`, `requestFilePath?`, `responseFilePath?` | View or export request details/body |

### 7.6 Auditing and Performance

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__chrome_devtools__lighthouse_audit` | `device?`, `mode?`, `outputDirPath?` | Run Lighthouse (excluding the performance score) |
| `mcp__chrome_devtools__performance_start_trace` | `autoStop?`, `filePath?`, `reload?` | Startup performance trace |
| `mcp__chrome_devtools__performance_stop_trace` | `filePath?` | Stop performance trace |
| `mcp__chrome_devtools__performance_analyze_insight` | `insightName`, `insightSetId` | Analyze a particular performance insight |
| `mcp__chrome_devtools__take_memory_snapshot` | `filePath` | Export JS heap snapshot |

### 7.7 Recommended Workflow

#### Page Automation

1. `new_page`
2. `take_snapshot`
3. `click` / `fill` / `press_key`
4. `wait_for`
5. `take_screenshot`

#### Capture page requests

1. `new_page`
2. Page Interaction
3. `list_network_requests`
4. `get_network_request`

#### Performance Troubleshooting

1. `navigate_page`
2. `performance_start_trace`
3. Page interaction or reload
4. `performance_stop_trace`
5. `performance_analyze_insight`

### 7.8 Points to Note

- Prioritize `take_snapshot` before performing DOM interactions.
- After the page is refreshed, the old `uid` may no longer be usable.
- When retrieving the request body or response body, use `requestFilePath` / `responseFilePath` to save them to a file when necessary.
- If you are interested in "JS call chains and breakpoints," `js_reverse` is often more suitable than this resource.

---

## 8. `context7`: Real-time Document and Example Retrieval

### 8.1 Positioning

`context7` It is suitable for querying third-party libraries, frameworks, official documentation, and code examples; it is particularly well suited to scenarios in skill writing where "the latest official usage should be cited."

### 8.2 Methods

#### `mcp__context7__resolve_library_id`

- Function: First parse the "database name" into a document ID recognizable by Context7.
- parameter:
  - `libraryName`
  - `query`
- Key points to review:
  - `libraryId`
- library name
- description
- Number of snippets
  - source reputation
  - benchmark score

#### `mcp__context7__query_docs`

- Function: Based on the already parsed `libraryId` retrieval documents and examples.
- parameter:
  - `libraryId`
  - `query`

### 8.3 Recommended Workflow

1. `resolve_library_id`
2. Select the most appropriate `libraryId`
3. `query_docs`

###8.4 instance

First, let's analyze:

```json
{
  "libraryName": "Next.js",
  "query": "App Router middleware authentication examples"
}
```

Query again:

```json
{
  "libraryId": "/vercel/next.js",
  "query": "How to protect routes in App Router middleware?"
}
```

### 8.5 Points to Note When Writing Skills

- If the user provides an ambiguous database name, first `resolve_library_id`
- This is the "Document Q&A MCP"; it does not simply search web pages over the internet at random.
- For technical questions, prioritize treating the query as if it were being searched in "official documentation."

---

## 9. `everything_search`: Fast local file search

### 9.1 Positioning

This is the Windows local file search MCP, suitable for quickly locating files in large directories, across entire drives, or under fuzzy search conditions.

### 9.2 Methods

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__everything_search__search` | `query`, `maxResults?`, `parentPath?`, `filesOnly?`, `foldersOnly?`, `matchPath?`, `regex?`, `caseSensitive?`, `wholeWord?`, `sortBy?`, `sortDescending?`, `showSize?`, `showDateModified?` | Search for files or directories |
| `mcp__everything_search__get_file_info` | `filename` | Obtain detailed information about a specific file |

###9.3 instance

Search for all `.apk` in the specified directory:

```json
{
  "query": "*.apk",
  "parentPath": "C:\\Users\\28484",
  "filesOnly": true,
  "maxResults": 50
}
```

### 9.4 Applicable Scenarios

- Find APK / SO / log / export files
- Find the target file for reverse-engineering skills.
- Locate configurations, scripts, databases, and certificates in the large directory.

---

## 10. `fetch`: General Web Page Scraping

### 10.1 Positioning

`fetch` is a general-purpose tool for "extracting web page/URL content" and is suitable for:

- Fetch web page content
- Capture document page
- Read HTML
- Perform simple web page content extraction

### 10.2 Methods

#### `mcp__fetch__fetch`

- parameter:
  - `url`
  - `max_length?`
  - `raw?`
  - `start_index?`
- act on:
- Retrieve web page content
- It can return simplified Markdown-formatted content.
- An offset can be specified to continue reading a long page.

###10.3 instance

```json
{
  "url": "https://example.com",
  "max_length": 6000
}
```

### 10.4 Points to Note

- It is more suitable for "content crawling from known URLs" rather than for search engines.
- If the page is too long, it can be read in chunks using `start_index`.
- In technical documentation contexts, if `context7` appears, `context7` is generally given priority.

---

## 11. `frida_mcp`: Android Dynamic Injection and Runtime Hooks

### 11.1 Positioning

`frida_mcp` is the Android dynamic analysis layer; its primary purpose is:

- Check/Start/Stop `frida-server`
- Enumeration applications
- Get the currently foreground application
- `spawn` or `attach` to the target process
- Inject a Frida JS script
- Retrieve the script output logs

Suitable scenarios:

- Bypassing SSL pinning
- Print method parameters/return values
- Dynamically capture signatures, tokens, and headers
- Native/Java-layer runtime observation

### 11.2 Method Checklist

| Tool | Key Parameters | Function | Typical Applications |
| --- | --- | --- | --- |
| `mcp__frida_mcp__check_frida_status` | None | Check whether frida-server is running | Preliminary check |
| `mcp__frida_mcp__start_frida_server` | None | Start frida-server | Dynamic analysis preparation |
| `mcp__frida_mcp__stop_frida_server` | None | Stop frida-server | Clean up the environment |
| `mcp__frida_mcp__list_applications` | None | List device applications | Find the package name and check whether the app is running |
| `mcp__frida_mcp__get_frontmost_application` | None | Get the current foreground app | Confirm the package name of the current interface |
| `mcp__frida_mcp__spawn` | `package_name`, `initial_script?`, `script_file_path?`, `output_file?` | Suspend, start, and attach to the target application | Early-stage hook |
| `mcp__frida_mcp__attach` | `target`, `initial_script?`, `script_file_path?`, `output_file?` | Attached to the PID or package name | Injected into the running application |
| `mcp__frida_mcp__get_messages` | `max_messages?` | Obtain the hook/log output buffer | View the script's print output |

### 11.3 The Difference Between `attach` and `spawn`

- `attach`
- Used when the target is already running.
- It can be appended using the PID or package name.
– Suitable for temporary observation or late-stage hook placement.

- `spawn`
- Used to inject a script before application recovery
- Suitable for early-stage class loading, startup processes, signature initialization, and early-stage bypassing of SSL pinning.

###11.4 instance

check mode:

```json
{}
```

Launch according to the package name and inject the script file:

```json
{
  "package_name": "com.example.app",
  "script_file_path": "C:\\Users\\28484\\Desktop\\hook.js",
  "output_file": "C:\\Users\\28484\\Desktop\\frida.log"
}
```

Attach the already running application and write the inline script directly:

```json
{
  "target": "com.example.app",
  "initial_script": "Java.perform(function(){ console.log('hook loaded'); });"
}
```

### 11.5 Recommended Workflow

1. `check_frida_status`
2. If not in operation, then `start_frida_server`
3. `list_applications` or `get_frontmost_application`
4. `spawn` or `attach`
5. `get_messages`

### 11.6 Points to Note

- The equipment environment must be correctly deployed `frida-server`
- `script_file_path` has a higher priority than `initial_script`
- Most signature/encryption-based localization tasks typically involve: `jadx` static localization → `frida_mcp` dynamic verification

---

## 12. `ida_pro_mcp`: IDA Pro Static Analysis and Batch Processing Refactoring

### 12.1 Positioning

`ida_pro_mcp` is the most heavyweight static analysis MCP among the current capabilities. It does not simply "look at decompilation"; rather, it encompasses:

- Open/switch IDA instances
- Quick binary survey
- Column functions, global, import, type
- Check xref / callgraph / basic block
- De-compilation, deassembly, and extraction of function information
- Modify comments, rename items, declare types, and create stack variables
- Read memory, patch bytes, patch assembly code
- Execute Python scripts in the IDA context.

If the skill focuses on native reverse engineering, malicious-code analysis, patching, and batch renaming, it is essentially at the core.

### 12.2 Strongly Recommended Entry Tools

#### `mcp__ida_pro_mcp__survey_binary`

This is the most suitable tool for the first step of triage. It can provide the following in a single assessment:

- File metadata
- Paragraph layout
- entrance point
- statistical information
- High-frequency strings
- High-value function
- Imports category
- Call Graph Overview

When describing a skill, you can explicitly state:
"After beginning the analysis of IDB, first call `survey_binary`; do not blindly proceed with `list_funcs`."

### 12.3 Instance and Session Management

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__ida_pro_mcp__list_instances` | None | List the currently available IDA instances that can be connected to |
| `mcp__ida_pro_mcp__select_instance` | `port`, `host?` | Switch the IDA instance currently pointed to by the MCP |
| `mcp__ida_pro_mcp__open_file` | `file_path`, `autonomous?`, `new_database?`, `switch?`, `timeout?` | Open the file in a new IDA instance |
| `mcp__ida_pro_mcp__server_health` | None | View the current IDB/service health status |
| `mcp__ida_pro_mcp__server_warmup` | `build_caches?`, `init_hexrays?`, `wait_auto_analysis?` | Preheating analysis environment |
| `mcp__ida_pro_mcp__idb_save` | `path?` | Save current IDB |

### 12.4 Overview and Discoveries in Binary Systems

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__ida_pro_mcp__survey_binary` | `detail_level?` | Binary Overview |
| `mcp__ida_pro_mcp__entity_query` | Complex query object | Query functions/globals/imports/strings/names |
| `mcp__ida_pro_mcp__find_regex` | `pattern`, `limit?`, `offset?` | Search for in a string using regular expressions |
| `mcp__ida_pro_mcp__find` | `targets`, `type`, `limit?`, `offset?` | Search for strings, immediate values, and data/code references |
| `mcp__ida_pro_mcp__find_bytes` | `patterns`, `limit?`, `offset?` | Byte-pattern search |

### 12.5 Function and Graph Analysis

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__ida_pro_mcp__list_funcs` | `queries` | Column functions |
| `mcp__ida_pro_mcp__func_query` | Set of filtering criteria | Filter by size/name/whether a type filtering function is available |
| `mcp__ida_pro_mcp__func_profile` | Query Set | Provide an overview profile of the function |
| `mcp__ida_pro_mcp__lookup_funcs` | `queries` | Search function by address or name |
| `mcp__ida_pro_mcp__callees` | `addrs`, `limit?` | View the called function |
| `mcp__ida_pro_mcp__callgraph` | `roots`, `max_depth?`, `max_nodes?`, `max_edges?`, `max_edges_per_func?` | Build call graph |
| `mcp__ida_pro_mcp__basic_blocks` | `addrs`, `offset?`, `max_blocks?` | Obtain the CFG basic blocks |
| `mcp__ida_pro_mcp__analyze_function` | `addr`, `include_asm?` | Analysis of compact single-variable functions |
| `mcp__ida_pro_mcp__analyze_batch` | `queries` | Batch multi-function comprehensive analysis |
| `mcp__ida_pro_mcp__analyze_component` | `addrs` | Perform component analysis on a set of related functions |

### 12.6 Decompilation, Disassembly, and Exporting

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__ida_pro_mcp__decompile` | `addr` | Decompiled function |
| `mcp__ida_pro_mcp__disasm` | `addr`, `offset?`, `max_instructions?`, `include_total?` | Disassembled function |
| `mcp__ida_pro_mcp__export_funcs` | `addrs`, `format?` | Export the function as JSON / C header / prototype |

### 12.7 Cross-References and Data Flow

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__ida_pro_mcp__xrefs_to` | `addrs`, `limit?` | Get xrefs to |
| `mcp__ida_pro_mcp__xref_query` | Query set | Batch query xref by direction/type |
| `mcp__ida_pro_mcp__trace_data_flow` | `addr`, `direction?`, `max_depth?` | Trace multi-hop data flows |
| `mcp__ida_pro_mcp__xrefs_to_field` | `queries` | Check references to structure-field members |

### 12.8 Type Systems and Structural Recovery

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__ida_pro_mcp__type_query` | Query set | Check local type |
| `mcp__ida_pro_mcp__type_inspect` | `queries` | View type declarations and members |
| `mcp__ida_pro_mcp__declare_type` | `decls` | Inject C-type declaration |
| `mcp__ida_pro_mcp__set_type` | `edits` | Set the type of functions/variables/local variables |
| `mcp__ida_pro_mcp__type_apply_batch` | `batch` | Batch Application Type |
| `mcp__ida_pro_mcp__infer_types` | `addrs` | Inferred type |
| `mcp__ida_pro_mcp__enum_upsert` | `queries` | Create/Supplement Enumerations |
| `mcp__ida_pro_mcp__search_structs` | `filter` | Search for structures/ unions |
| `mcp__ida_pro_mcp__read_struct` | `queries` | Read the value of a structure field at a given address |

### 12.9 Stack Frames and Local Variables

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__ida_pro_mcp__stack_frame` | `addrs` | Obtain the function stack frame |
| `mcp__ida_pro_mcp__declare_stack` | `items` | Declare stack variables |
| `mcp__ida_pro_mcp__delete_stack` | `items` | Delete stack variable |

### 12.10 Renaming, Annotation, and Difference Verification

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__ida_pro_mcp__rename` | `batch` | Batch renaming function/data/local/stack variables |
| `mcp__ida_pro_mcp__set_comments` | `items` | Set annotation |
| `mcp__ida_pro_mcp__append_comments` | `items` | Additional annotations |
| `mcp__ida_pro_mcp__diff_before_after` | `addr`, `action`, `action_args` | After applying rename/type/comment, compare the decompiled output before and after. |

### 12.11 Raw Memory Reads and Patches

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__ida_pro_mcp__get_bytes` | `regions` | Read byte |
| `mcp__ida_pro_mcp__get_int` | `queries` | Read integer |
| `mcp__ida_pro_mcp__get_string` | `addrs` | Read string |
| `mcp__ida_pro_mcp__get_global_value` | `queries` | Read the value of the global variable |
| `mcp__ida_pro_mcp__put_int` | `items` | Write an integer |
| `mcp__ida_pro_mcp__patch` | `patches` | Patch byte |
| `mcp__ida_pro_mcp__patch_asm` | `items` | Patch Compilation |
| `mcp__ida_pro_mcp__undefine` | `items` | Cancel the definition of the original byte |
| `mcp__ida_pro_mcp__define_code` | `items` | Define the byte as code |
| `mcp__ida_pro_mcp__define_func` | `items` | Define function |

### 12.12 Imports, Globals, Instructions, and Entity Queries

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__ida_pro_mcp__imports` | `count`, `offset` | Column import |
| `mcp__ida_pro_mcp__imports_query` | `queries` | Filter imports by module/name |
| `mcp__ida_pro_mcp__list_globals` | `queries` | List global variables |
| `mcp__ida_pro_mcp__insn_query` | `queries` | Query instruction pattern |
| `mcp__ida_pro_mcp__int_convert` | `inputs` | Number Format Conversion |

### 12.13 Python Extensions

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__ida_pro_mcp__py_eval` | `code` | Execute a Python snippet in the IDA environment |
| `mcp__ida_pro_mcp__py_exec_file` | `file_path` | Execute the entire Python script file |

### 12.14 Recommended Workflow

#### Initial triage

1. `server_health`
2. `server_warmup`
3. `survey_binary`
4. `find_regex` / `imports_query`
5. `analyze_function` / `decompile`

#### Recovery Semantics

1. `decompile`
2. `stack_frame`
3. `type_query` / `type_inspect`
4. `set_type` / `declare_type`
5. `rename`
6. `diff_before_after`

#### Tracking sensitive strings

1. `find_regex`
2. `xrefs_to`
3. `trace_data_flow`
4. `analyze_component`

### 12.15 Skill Writing Recommendations

- Starting with a hardcoded "first `survey_binary`" is usually a good strategy.
- If you need to perform batch renaming, it is best to treat `diff_before_after` as a verification step.
- To analyze the JNI/crypto/dispatch tables, `trace_data_flow` is very valuable.
- `type_apply_batch` Suitable for use as an "automatic repair-type" skill.
- `py_eval` / `py_exec_file` Suitable for advanced automation, but the script boundaries should be defined with caution.

---

## 13. `jadx`: Static APK Decompilation and Android Code Navigation

### 13.1 Positioning

`jadx` MCP is the entry point for Android static analysis and is suitable for:

- Read `AndroidManifest.xml`
- Find the parent Activity, components, and exported components
- Search by type/method/field
- Obtain the class source code, method source code, and SMALI files.
- Check citation relationships
- Rename classes/methods/fields/variables/packages

The difference between it and `ida_pro_mcp` lies in:

- `jadx` APK more focused on the Java/Kotlin layer
- `ida_pro_mcp` More inclined toward native binaries / SO / ELF / PE formats

### 13.2 Entrance Information and Manifest

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__jadx__get_android_manifest` | None | Get the full Manifest |
| `mcp__jadx__get_main_activity_class` | None | Get the main Activity |
| `mcp__jadx__get_main_application_classes_names` | None | Obtain the main class name under the main application package |
| `mcp__jadx__get_main_application_classes_code` | `count?`, `offset?` | Obtain the source code of the main class |
| `mcp__jadx__get_manifest_component` | `component_type`, `only_exported?` | Retrieve information about activity/service/provider/receiver components |

### 13.3 Classes and Source Code Reading

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__jadx__get_all_classes` | `count?`, `offset?` | Get all class names |
| `mcp__jadx__fetch_current_class` | None | Retrieve the source code of the currently selected class in the GUI |
| `mcp__jadx__get_class_source` | `class_name` | Obtain a specific type of Java source code |
| `mcp__jadx__get_smali_of_class` | `class_name` | Obtain a certain type of SMALI |
| `mcp__jadx__get_methods_of_class` | `class_name` | Column methods |
| `mcp__jadx__get_fields_of_class` | `class_name` | Column field |
| `mcp__jadx__get_method_by_name` | `class_name`, `method_name` | Retrieve the source code of a particular method |
| `mcp__jadx__get_selected_text` | None | Get the currently selected text |

### 13.4 Resources and Strings

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__jadx__get_all_resource_file_names` | `count?`, `offset?` | List resource files |
| `mcp__jadx__get_resource_file` | `resource_name` | Read the content of the resource file |
| `mcp__jadx__get_strings` | `count?`, `offset?` | Retrieve the content of strings.xml |

### 13.5 Searching and Citation

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__jadx__search_classes_by_keyword` | `search_term`, `package?`, `search_in?`, `offset?`, `count?` | Cross-code search: classes/methods/fields/code content |
| `mcp__jadx__search_method_by_name` | `method_name` | Search method name |
| `mcp__jadx__get_xrefs_to_class` | `class_name`, `count?`, `offset?` | Check class references |
| `mcp__jadx__get_xrefs_to_field` | `class_name`, `field_name`, `count?`, `offset?` | Check field references |
| `mcp__jadx__get_xrefs_to_method` | `class_name`, `method_name`, `count?`, `offset?` | Check method reference |

### 13.6 Renaming

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__jadx__rename_class` | `class_name`, `new_name` | Rename Class |
| `mcp__jadx__rename_field` | `class_name`, `field_name`, `new_name` | Rename field |
| `mcp__jadx__rename_method` | `method_name`, `new_name` | Rename method |
| `mcp__jadx__rename_variable` | `class_name`, `method_name`, `variable_name`, `new_name`, `reg?`, `ssa?` | Rename variables |
| `mcp__jadx__rename_package` | `old_package_name`, `new_package_name` | Rename Package |

### 13.7 Debugging-Related Matters

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__jadx__debug_get_threads` | None | View debugging threads |
| `mcp__jadx__debug_get_stack_frames` | None | View current call stack |
| `mcp__jadx__debug_get_variables` | None | View current variable |

### 13.8 Recommended Workflow

#### Preliminary Analysis of the APK

1. `get_android_manifest`
2. `get_main_activity_class`
3. `get_manifest_component`
4. `search_classes_by_keyword`
5. `get_class_source`

#### Signature/Interface Positioning

1. `search_classes_by_keyword` Search for `okhttp`, `retrofit`, `sign`, `token`, `encrypt`
2. `get_xrefs_to_method`
3. `get_method_by_name`
4. When necessary, switch to `frida_mcp` dynamic verification.

### 13.9 Points to Note

- `search_classes_by_keyword` is a highly valuable entry-point tool within `jadx`.
- `search_in` can specify `class,method,field,code,comment`
- For JNI scenarios, typically `jadx` locate the native registration point, then `ida_pro_mcp` delve deeper into the SO file.

---

## 14. `js_reverse`: Web Front-end JavaScript Reverse Engineering and Breakpoint Debugging

### 14.1 Positioning

`js_reverse` is a specialized MCP designed for reverse engineering of web front-end applications. The difference between it and `chrome_devtools` is as follows:

- `chrome_devtools` More focused on page operations, networking, snapshots, and performance
- `js_reverse` Focuses more on JS source code, breakpoints, call chains, XHR initiators, function tracing, and source code preservation.

applicable scene:

- Analysis of the signature function
- Trace the XHR/Fetch initiation chain
- Positioning confusion function
- Search for keywords in the JS source code
- Retrieve a variable in the execution context
- Analyze the WebSocket message pattern

### 14.2 Pages and Context

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__js_reverse__new_page` | `url`, `timeout?` | Create New Page |
| `mcp__js_reverse__select_page` | `pageIdx?` | List or switch pages |
| `mcp__js_reverse__navigate_page` | `type`, `url?`, `timeout?`, `ignoreCache?` | Navigate/Refresh |
| `mcp__js_reverse__select_frame` | `frameIdx?` | List or switch between frames/iframes |

### 14.3 Script Enumeration and Source Code Reading

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__js_reverse__list_scripts` | `filter?` | List the scripts on the current page |
| `mcp__js_reverse__search_in_sources` | `query`, `isRegex?`, `caseSensitive?`, `excludeMinified?`, `urlFilter?`, `maxResults?`, `maxLineLength?` | Search across all scripts |
| `mcp__js_reverse__get_script_source` | `url?`, `scriptId?`, `startLine?`, `endLine?`, `offset?`, `length?` | Reading small snippet of source code |
| `mcp__js_reverse__save_script_source` | `filePath`, `url?`, `scriptId?` | Save the complete script locally |

explain:

- `get_script_source` Designed to "focus on local details" rather than to pull in the entire file.
- The main script should use `save_script_source`

### 14.4 Breakpoints, Tracing, and Execution Control

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__js_reverse__set_breakpoint_on_text` | `text`, `urlFilter?`, `occurrence?`, `condition?` | Automatically set breakpoints based on the code text |
| `mcp__js_reverse__list_breakpoints` | None | Set breakpoint in column |
| `mcp__js_reverse__remove_breakpoint` | `breakpointId?`, `url?` | Remove breakpoint or XHR breakpoint |
| `mcp__js_reverse__pause_or_resume` | None | Pause or continue execution |
| `mcp__js_reverse__step` | `direction` | Single-step over/into/out |
| `mcp__js_reverse__trace_function` | `functionName`, `logArgs?`, `logThis?`, `pause?`, `traceId?`, `urlFilter?` | Trace function calls |
| `mcp__js_reverse__inject_before_load` | `script?`, `identifier?` | Script injection before page loading |

### 14.5 Context Analysis After a Breakpoint Hit

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__js_reverse__get_paused_info` | `frameIndex?`, `includeScopes?`, `maxScopeDepth?` | Obtain the stack and scope variables when a breakpoint is hit |
| `mcp__js_reverse__evaluate_script` | `function`, `frameIndex?`, `mainWorld?` | Execute JS on the current page or at the breakpoint frame |

### 14.6 Networks and Call Chains

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__js_reverse__break_on_xhr` | `url` | Set breakpoints on XHR/Fetch requests that contain the target URL |
| `mcp__js_reverse__list_network_requests` | `reqid?`, `pageIdx?`, `pageSize?`, `resourceTypes?`, `urlFilter?`, `includePreservedRequests?` | View the request list or details of a single request |
| `mcp__js_reverse__get_request_initiator` | `requestId` | View which JS snippet initiated a particular request |
| `mcp__js_reverse__list_console_messages` | `msgid?`, `pageIdx?`, `pageSize?`, `types?`, `includePreservedMessages?` | View the console |

### 14.7 WebSocket Analysis

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__js_reverse__get_websocket_messages` | `wsid?`, `analyze?`, `groupId?`, `frameIndex?`, `direction?`, `show_content?`, `pageIdx?`, `pageSize?`, `urlFilter?`, `includePreservedConnections?` | View WS connections, analyze message groups, and examine individual frames |

### 14.8 Screenshots

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__js_reverse__take_screenshot` | `filePath?`, `format?`, `fullPage?`, `quality?` | Screenshot |

### 14.9 Recommended Workflow

#### Positioning Signature Function

1. `new_page`
2. `list_scripts`
3. `search_in_sources` Search `sign` / `token` / Path keywords
4. `set_breakpoint_on_text`
5. Trigger the request
6. `get_paused_info`
7. `step`
8. `evaluate_script`

#### Tracking who initiated the request

1. Operation page
2. `list_network_requests`
3. `get_request_initiator`
4. As necessary `break_on_xhr`

#### Analyze the obfuscated script

1. `search_in_sources`
2. `save_script_source`
3. `set_breakpoint_on_text`
4. `trace_function`

### 14.10 Suggestions for Writing Skills Sections

- When source-code keywords are present, prioritize `search_in_sources`.
- When a request URL is present, prioritize `break_on_xhr` or `get_request_initiator`.
- When you need to access a global variable within the page script scope, you may consider `mainWorld: true`.
- If the page reloads frequently, prioritize searching for scripts by URL rather than relying excessively on temporary `scriptId`.

---

## 15. `memory`: Memory via Structured Knowledge Graphs

### 15.1 Positioning

`memory` is a long-term structured memory layer, not ordinary notes. It maintains a knowledge graph consisting of "entities–observations–relationships."

Suitable for use in:

- Record user preferences
- Record the facts of the project
- Record structured knowledge such as device information, targets, package names, interface names, and vulnerability points.
- Maintain stable facts across multiple rounds of tasks.

### 15.2 Core Objects

- Entity `entity`
- Has a name `name`
- There is a type `entityType`
- There are multiple observations `observations`

- relation `relation`
  - `from`
  - `relationType`
  - `to`

### 15.3 Method Checklist

| Tool | Key Parameters | Function |
| --- | --- | --- |
| `mcp__memory__read_graph` | None | Read the entire graph |
| `mcp__memory__search_nodes` | `query` | Search entities/types/observations |
| `mcp__memory__open_nodes` | `names` | Open the details of the specified entity |
| `mcp__memory__create_entities` | `entities` | Batch creation of entities |
| `mcp__memory__delete_entities` | `entityNames` | Delete entity |
| `mcp__memory__add_observations` | `observations` | Add observation to the entity |
| `mcp__memory__delete_observations` | `deletions` | Delete observation |
| `mcp__memory__create_relations` | `relations` | Create Relationship |
| `mcp__memory__delete_relations` | `relations` | Delete relationship |

###15.4 instance

Create entity:

```json
{
  "entities": [
    {
      "name": "com.example.app",
      "entityType": "android_app",
      "observations": [
        "Main package name",
        "Using OkHttp"
      ]
    }
  ]
}
```

Establishing a relationship:

```json
{
  "relations": [
    {
      "from": "com.example.app",
      "relationType": "uses",
      "to": "OkHttp"
    }
  ]
}
```

### 15.5 Suitable Applications for Skills

- When performing reverse engineering, remember the target package name, the encryption class, the SO file name, and the key interfaces.
- During penetration testing, keep the domain name, vulnerability points, and scan results in mind.
- In automated scripting, remember the account environment, deployment method, and agreed-upon paths.

### 15.6 Points to Note

- It is recommended that relational expressions be written in the active voice, for example, `App uses OkHttp`.
- It is not suitable for storing extremely long original texts; it is better suited to storing "searchable facts."

---

## 16. `sequential_thinking`: Step-by-Step Thinking Support

### 16.1 Positioning

This is an "explicit multi-step thinking" tool used for analyzing, refining, branching, and validating hypotheses in complex problems.
It is suitable for:

- Multi-step reverse-analysis planning
- Exploration of potential solutions for uncertain tasks
- The complex decision-making process involved in the previous assessment needs to be revised.
- Breakdown of major tasks

### 16.2 Methods

#### `mcp__sequential_thinking__sequentialthinking`

main parameter:

- `thought`
- `thoughtNumber`
- `totalThoughts`
- `nextThoughtNeeded`
- `isRevision?`
- `revisesThought?`
- `branchFromThought?`
- `branchId?`
- `needsMoreThoughts?`

### 16.3 Understanding the Method of Use

This tool is not intended for "querying data"; rather, it is designed to submit the reasoning state to the system in a structured manner.
You can:

- Begin the analysis from Step 1.
– If you discover an error earlier on, revise it.
- From a certain step branch
- Finally, develop a validated solution.

### 16.4 Scenarios Suitable for the Skill

- Automatic triage skill
- Determination of a multi-stage exploit path
- The decision regarding whether to prioritize Java or native code in reverse engineering
- Screening of multiple candidate signature functions

###16.5 instance

```json
{
  "thought": "First, determine whether the 403 error is caused by a frontend signature issue or by server-side validation.",
  "thoughtNumber": 1,
  "totalThoughts": 4,
  "nextThoughtNeeded": true
}
```

### 16.6 Points to Note

- This is an analytical amplifier, not an actuator.
- There is no need to use it for simple tasks.
- It is particularly valuable for complex, ambiguous problems where it is easy to go astray.

---

## 17. `scrcpy_vision`: Android Visual Control, UI Positioning, and Wireless Debugging

### 17.1 Positioning

`scrcpy_vision` Integrates ADB, scrcpy low-latency control, screen screenshot/streaming, and `uiautomator` UI tree reading into a single set of tools, making it suitable for:

- Android device connectivity and identification centered on `serial`
- UI positioning based on the text of the current page elements, `resource-id`, and `content-desc`
- Coordinate-based tapping, dragging, long pressing, swiping, and keyboard input
- Confirmation of status such as screen wake/unlock, foreground Activity, notifications, and the clipboard.
- USB-to-WiFi ADB debugging
- Single-frame screenshots or continuous video streams, used to observe interface changes and enable automated interactions.

Compared to `adb_mcp`, it places greater emphasis on "visual control" and "UI-layer positioning"; `adb_mcp` focuses more on basic device management, APK installation, logcat, screen recording, and file transfer. When writing skills, these two aspects are typically complementary rather than mutually exclusive.

### 17.2 Suitable Skill Types

- Android UI Automation and Page Regression Testing
- Element Localization and Interface Automation in Dynamic App Testing
- Wireless debugging switching and remote control on actual devices
- Validation of the page state before and after packet capturing/hooking
- Tasks that require confirmation of the positions of buttons, input fields, and pop-up windows via the UI tree.
- A task that requires continuously monitoring the device display, rather than simply capturing a single image.

### 17.3 Method Checklist

#### Device Connection and Identification

| Tool | Key Parameters | Function | Typical Applications |
| --- | --- | --- | --- |
| `mcp__scrcpy_vision__android_devices_list` | None | List connected devices | Obtain `serial` and verify whether the USB/WiFi connection is functioning properly |
| `mcp__scrcpy_vision__android_devices_info` | `serial` | Read device basics `getprop` information | View the model, system version, ABI, and device identifier |
| `mcp__scrcpy_vision__android_adb_enableTcpip` | `serial`, `port?` | Enable WiFi debugging when USB is connected | Prepare for wireless ADB |
| `mcp__scrcpy_vision__android_adb_getDeviceIp` | `serial` | Obtain the device's WiFi IP address | Prepare `connectWifi` |
| `mcp__scrcpy_vision__android_adb_connectWifi` | `ipAddress`, `port?` | Connect the device via Wi-Fi | Wireless debugging |
| `mcp__scrcpy_vision__android_adb_disconnectWifi` | `ipAddress?` | Disconnect the specified or all WiFi ADB connections | Clear the wireless debugging session |

#### Application and Runtime States

| Tool | Key Parameters | Function | Typical Applications |
| --- | --- | --- | --- |
| `mcp__scrcpy_vision__android_app_start` | `serial`, `packageName`, `activity?` | Launch the app or specify an Activity | Open the target app and go directly to the specified page |
| `mcp__scrcpy_vision__android_app_stop` | `serial`, `packageName` | Forcefully stop the app | Reset app state |
| `mcp__scrcpy_vision__android_apps_list` | `serial`, `system?` | List installed packages | Find the package name and confirm whether the app is installed |
| `mcp__scrcpy_vision__android_activity_current` | `serial` | Obtain the current foreground package name and Activity | Determine whether the current page switch was successful |
| `mcp__scrcpy_vision__android_notifications_get` | `serial` | Export current notification details | View the source of verification-code notifications, push notification copy, and package name |

#### Screen, Clipboard, and Device Status

| Tool | Key Parameters | Function | Typical Applications |
| --- | --- | --- | --- |
| `mcp__scrcpy_vision__android_screen_isOn` | `serial` | Determine whether the screen is powered on | Check the device status before automation |
| `mcp__scrcpy_vision__android_screen_wake` | `serial` | Turn on the screen | Prepare the operating device |
| `mcp__scrcpy_vision__android_screen_sleep` | `serial` | Turn off the screen | Complete or verify the screen-locking action |
| `mcp__scrcpy_vision__android_screen_unlock` | `serial` | Try to wake and unlock the device | Quickly access the desktop when no security lock is in place |
| `mcp__scrcpy_vision__android_clipboard_get` | `serial` | Read clipboard content | Retrieve verification codes, share links, copy results |
| `mcp__scrcpy_vision__android_clipboard_set` | `serial`, `text` | Attempting to set the clipboard | Pasting the prepared text into the input field |

#### Files and the Shell

| Tool | Key Parameters | Function | Typical Applications |
| --- | --- | --- | --- |
| `mcp__scrcpy_vision__android_file_list` | `serial`, `path` | List the contents of the device directory | View the export directory, cache directory, and download directory |
| `mcp__scrcpy_vision__android_file_pull` | `serial`, `remotePath`, `localPath` | Transfer files from the device to the local device | Export logs and images, download files |
| `mcp__scrcpy_vision__android_file_push` | `serial`, `localPath`, `remotePath` | Push local files to the device | Push configuration files, test files, and certificates |
| `mcp__scrcpy_vision__android_shell_exec` | `serial`, `command` | Execute any `adb shell` command | Perform advanced diagnostics, resolution queries, or device operations when necessary |

#### UI Tree Reading and Input Control

| Tool | Key Parameters | Function | Typical Applications |
| --- | --- | --- | --- |
| `mcp__scrcpy_vision__android_ui_dump` | `serial` | Export the `uiautomator` XML of the current page | Retrieve element text, class names, bounding boxes, `resource-id` |
| `mcp__scrcpy_vision__android_ui_findElement` | `serial`, `text?`, `resourceId?`, `className?`, `contentDesc?` | Find elements based on UI attributes and return their center coordinates | Locate buttons, input fields, and pop-up controls |
| `mcp__scrcpy_vision__android_input_tap` | `serial`, `x`, `y` | Click on coordinates | Click buttons, list items, or menu items |
| `mcp__scrcpy_vision__android_input_longPress` | `serial`, `x`, `y`, `durationMs?` | Long-press a coordinate | Bring up the context menu; drag to prepare for dynamic actions |
| `mcp__scrcpy_vision__android_input_swipe` | `serial`, `x1`, `y1`, `x2`, `y2`, `durationMs?` | Swipe the screen | Scroll the list, flip pages, pull down to refresh |
| `mcp__scrcpy_vision__android_input_dragDrop` | `serial`, `startX`, `startY`, `endX`, `endY`, `durationMs?` | Drag and drop to the target location | Drag cards, icons, or sorting items |
| `mcp__scrcpy_vision__android_input_pinch` | `serial`, `centerX`, `centerY`, `startDistance`, `endDistance`, `durationMs?` | Approximate simulation of zoom gestures | Map and image zoom verification |
| `mcp__scrcpy_vision__android_input_keyevent` | `serial`, `keycode` | Send Android button presses | Home, Back, Enter, Delete, volume buttons |
| `mcp__scrcpy_vision__android_input_text` | `serial`, `text` | Input text | Login, search, form filling |

#### Visual Abilities

| Tool | Key Parameters | Function | Typical Applications |
| --- | --- | --- | --- |
| `mcp__scrcpy_vision__android_vision_snapshot` | `serial` | Obtain the current screen PNG via `adb exec-out screencap -p` | One-time screenshot confirmation interface |
| `mcp__scrcpy_vision__android_vision_startStream` | `serial`, `frameFps?`, `maxFps?`, `maxSize?` | Start scrcpy + ffmpeg to stream the video continuously | Continuously monitor changes on the screen and use rapid input commands to control it |
| `mcp__scrcpy_vision__android_vision_stopStream` | `serial` | Stop the video stream and release the resources | Wrap up and release the stream resources |

### 17.4 Recommended Workflow

#### Page Automation and Element Locating

1. `android_devices_list`
2. `android_screen_isOn` / `android_screen_wake` / `android_screen_unlock`
3. If you need to click or swipe using coordinates later, first use `android_shell_exec` to execute `wm size` to obtain the current resolution.
4. `android_vision_snapshot` or `android_vision_startStream`
5. `android_ui_dump` or `android_ui_findElement`
6. `android_input_tap` / `android_input_text` / `android_input_swipe`
7. `android_activity_current` Confirm whether the target page has been accessed.
8. Retain the stream when continuous monitoring is required; after completion, `android_vision_stopStream`.

#### WiFi/ADB Switching

1. After connecting the device via USB, execute `android_adb_enableTcpip`.
2. `android_adb_getDeviceIp`
3. `android_adb_connectWifi`
4. `android_devices_list` Confirm that the wireless connection has been established.
5. After testing is completed, clean up using `android_adb_disconnectWifi`.

### 17.5 Call Example

Enable WiFi debugging:

```json
{
  "serial": "R58N123456A",
  "port": 5555
}
```

Find elements based on the text:

```json
{
  "serial": "R58N123456A",
  "text": "entry"
}
```

Start continuous video stream:

```json
{
  "serial": "R58N123456A",
  "frameFps": 5,
  "maxSize": 1080
}
```

Query the current resolution:

```json
{
  "serial": "R58N123456A",
  "command": "wm size"
}
```

### 17.6 Points to Note

- Except for `android_devices_list`, `android_adb_connectWifi`, and `android_adb_disconnectWifi`, most methods require that the device `serial` be obtained first.
- If the scrcpy video stream is already running, actions such as tapping, swiping, and typing will be prioritized and routed through the faster scrcpy control channel; otherwise, they will fall back to ADB input.
- If you need to perform actions such as tapping, long-pressing, swiping, dragging, or pinching to send coordinates, first check the current resolution; differences in devices, portrait or landscape orientation, zoom level, or screenshot dimensions may all potentially cause coordinate offsets.
- `android_ui_findElement` Static positioning suitable for the current page; after the page changes, it is recommended to re-`ui_dump` or re-check the elements.
- Whenever possible, use `android_ui_findElement` / `android_ui_dump` instead of hardcoding coordinates directly; only fall back to clicking on specific coordinates when element positioning is unreliable.
- `android_screen_unlock` Applies only to devices without security locks such as PINs, passwords, or patterns.
- `android_clipboard_set` On Android 10 and later, this feature may be subject to system limitations; there is no guarantee that it will work directly on all devices.
- `android_input_pinch` represents an approximate gesture, not true multi-touch input.
- `android_shell_exec` and `android_file_push` will directly modify the device environment; when writing the skill, it should be explicitly stated that this is a high-risk operation.
- `android_vision_startStream` produces real-time resources rather than downloadable files; if you only need a single screenshot, prioritize `android_vision_snapshot`.

---

## 18. Recommended grouping based on skills

To facilitate the subsequent writing of the skills section, I would recommend organizing the content by "task domain" rather than mechanically splitting it according to "tool server names."

### 18.1 Android Static Analysis Skill

take precedenceMCP:

- `jadx`
- `everything_search`

Common processes:

1. Find the APK/file resources
2. Read the Manifest
3. Search for key categories
4. Pull the method source code
5. Tracking xref

### 18.2 Android Dynamic Analysis Skills

take precedenceMCP:

- `adb_mcp`
- `scrcpy_vision`
- `frida_mcp`
- `charles`

Common processes:

1. Confirm the equipment
2. Install the app
3. Depending on the circumstances, initiate the scrcpy video stream or read the UI tree.
4. Launch Charles Live Capture
5. Inject hook
6. View requests, interfaces, and logs

### 18.3 Native Reverse Skill

take precedenceMCP:

- `ida_pro_mcp`
- `everything_search`

Common processes:

1. Find so / exe
2. `survey_binary`
3. Search string/Import
4. Reverse-engineer the key functions
5. Rename, modify types, and trace data flows

### 18.4 Web Page Automation Skills

take precedenceMCP:

- `chrome_devtools`

Common processes:

1. Open the page
2. Obtain the snapshot
3. Interactive Forms
4. Address the request
5. Take screenshots as evidence

### 18.5 Web JS Reverse-Engineering Skills

take precedenceMCP:

- `js_reverse`
- `chrome_devtools`
- `burp`

Common processes:

1. Source code search
2. Breakpoint for the request URL
3. Trace the invocation chain
4. Export Script
5. Burp Replay

### 18.6 Document Retrieval Skill

take precedenceMCP:

- `context7`
- `fetch`

Common processes:

1. `resolve_library_id`
2. `query_docs`
3. If additional page content is needed, use `fetch` again.

---

## 19. Prompt templates that can be directly reused when writing about skills

Here are a few templates suitable for rewriting directly into your skill section.

### 19.1 Android Reverse Engineering Skill Template Fragment

```text
When a user requests an analysis of an Android APK:
1. If the task involves conducting a penetration test on an already authorized Android app, do not perform static analysis of the APK first; first confirm whether the target app is installed on the connected device.
2. First, configure the packet interception visibility in Burp or Charles; then use scrcpy_vision to launch the app, simulate real-user interactions such as clicking, typing, and navigating.
3. After each key action, first check whether Burp or Charles has detected any HTTP/HTTPS or WebSocket packets, and then use adb_mcp to examine the logs, interface anomalies, and runtime status.
4. If the data packet is already visible and can be replayed, proceed directly to Web/API/WebSocket security testing and continue advancing through the cycle "interface actions → data packet → Web security analysis" to examine different business functions.
5. jadx should only be used to read the AndroidManifest.xml, the main Activity, and exported components—and to search for keywords such as `okhttp/retrofit/sign/token/encrypt`—when the packet cannot be captured, the packet is encrypted, the plaintext cannot be obtained, the protocol remains opaque, stable replaying is impossible, or the anomaly clearly indicates a logical blocking issue on the client side.
6. If the Java layer still does not provide sufficient information, use frida_mcp to hook the Java or native boundary and recover the plaintext. If native clues (such as System.loadLibrary, JNI, or SO files) are identified and the Java layer and hooking still fail to resolve the issue, then switch to ida_pro_mcp to analyze the SO file dumped from memory.
7. If you need to control the device, locate UI elements, observe real-time video feed, or switch to WiFi debugging, use scrcpy_vision; if you need to install apps, record screen video, use logcat, or perform basic file transfers, use adb_mcp.
```

### 19.2 Web JS Reverse-Engineering Skill Template Fragments

```text
When a user requests localization of the frontend signature, the obfuscation function, or the interface call chain:
1. Prioritize using the `js_reverse` enumeration script and employ `search_in_sources` to search for keywords such as `sign`, `token`, `hash`, `encode`, `api`, and `path`.
2. If the request URL is known, prioritize using `break_on_xhr` or `get_request_initiator` to determine the initiation point.
3. Use `set_breakpoint_on_text`, `trace_function`, `get_paused_info`, `step`, and `evaluate_script` to obtain the runtime context for key functions.
4. If you need to save the complete script for offline analysis, use `save_script_source`.
5. If you need to reproduce or replay the request, use Burp's `create_repeater_tab`, `send_http1_request`, and `send_http2_request` functions.
6. If page-level interactions or screenshots are required, use Chrome DevTools.
```

### 19.3 Native Binary Analysis Skill Template Fragment

```text
When a user requests analysis of binary files, SO files, malicious samples, or patch points:
1. After opening IDA, first call `ida_pro_mcp.survey_binary` to get an overview; do not blindly call `list_funcs` directly.
2. Prioritize narrowing the scope by focusing on strings, imports, call graphs, key constants, and sensitive APIs.
3. Use analyze_function / decompile / xref_query / trace_data_flow on suspicious functions.
4. If the function's readability is poor, use `rename`, `set_type`, `declare_type`, `stack_frame`, and `diff_before_after` to gradually restore its semantics.
5. To modify the sample, use `patch`, `patch_asm`, or `put_int`, and save the IDB when necessary.
```

---

## 20. Summary of Common Precautions

### 20.1 Absolute Path Requirements

The following types of tools often require absolute paths:

- `adb_mcp.take_screenshot`
- `adb_mcp.record_screen`
- `adb_mcp.pull_file` / `push_file`
- `scrcpy_vision.android_file_pull` / `android_file_push`
- The `script_file_path` and `output_file` of `frida_mcp`
- `js_reverse.save_script_source`
- `chrome_devtools.take_screenshot`
- `chrome_devtools.take_memory_snapshot`
- `ida_pro_mcp.open_file`

### 20.2 Pagination Parameters

Common pagination/sharding parameters:

- `offset`
- `count`
- `limit`
- `pageIdx`
- `pageSize`
- `start_index`
- `length`

When describing a skill, it is advisable to specify it explicitly:

- By default, small batches of samples are retrieved first.
- If there are too many results, increase the limit / count again.

### 20.3 First identify the issue, then delve deeper

Many MCPs offer distinct "discovery-stage tools"; don't jump straight into in-depth exploration from the outset:

- `ida_pro_mcp`: `survey_binary`
- `jadx`: `get_android_manifest` / `search_classes_by_keyword`
- `js_reverse`: `list_scripts` / `search_in_sources`
- `chrome_devtools`: `take_snapshot`
- `charles`: `query_live_capture_entries`

### 20.4 Preservation of Evidence

MCPs suitable for evidence preservation:

- `adb_mcp.take_screenshot`
- `adb_mcp.record_screen`
- `scrcpy_vision.android_vision_snapshot`
- `chrome_devtools.take_screenshot`
- `js_reverse.take_screenshot`
- `charles.get_traffic_entry_detail`
- `burp` History and Repeater

### 20.5 The Most Common Combinations

- Android static + dynamic: `jadx` + `frida_mcp`
- Android Dynamic + Traffic: `adb_mcp` + `charles`
- Android Dynamic + UI Automation: `scrcpy_vision` + `frida_mcp`
- Android packet capture + page automation: `scrcpy_vision` + `charles`
- Web automation + JS reverse engineering: `chrome_devtools` + `js_reverse`
- Web security replay: `js_reverse` + `burp`
- Native static + dynamic: `ida_pro_mcp` + `frida_mcp`

---

## 21. Summary

If your goal is to "make it convenient to subsequently write up the skills," the most practical approach is not to write a separate skill for each MCP, but rather to break down the content by task domain:

- Android static analysis
- Android Dynamic Analysis and Packet Capture
- Web Automation
- Web JS reverse engineering
- Native binary analysis
- document retrieval
- Memory and Task State Management

Among these, the MCP most worthy of prioritized design around its skill is:

1. `jadx`
2. `ida_pro_mcp`
3. `js_reverse`
4. `chrome_devtools`
5. `frida_mcp`
6. `charles`
7. `adb_mcp`

If you need further assistance later, I can still build on this document to help you with two additional tasks:

1. Generate another "concise MCP quick-reference sheet tailored to the relevant skills."
2. Directly split this document into multiple `SKILL.md` template skeletons.
