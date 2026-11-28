# A Quick Reference Guide to Practical SQL Injection Attacks: One-Time Exploitation

> Source: fushuling "SQL injection: one attempt to pass!"
> URL: `fushuling.com`
> Publication date: 2023-04-07
>
This entry is an original quick-reference note compiled by CyberClaw based on publicly available articles; it is not a verbatim reproduction of the original text. When using this material, please adhere to the boundaries defined by authorized use for CTFs, CTF labs, SRCs, or explicitly permitted testing.

##applicable scene

- There are controllable parameters in the page, API endpoints, cookies, or request headers, such as `id`, `search`, `keyword`, `user`, `pass`, `sort`, and `page`.
- The target exhibits SQL error messages, Boolean differences, delayed responses, echo bits, login bypass attempts, or signs of WAF filtering.
- In CTF web challenges where clear forms, GET parameters, or clues are present, prioritize testing the visible entry points; do not spend numerous attempts on directory brute-forcing first.
- The evidence related to manual SQLi attacks, SQLmap acceleration, tampering/WAF bypass techniques, blind SQLi attacks, and reporting evidence must be organized into a reproducible workflow.

## Model-Dominated Execution Principle

1. First, identify the actual input sources: HTML forms `action/method/name`, URL query strings, XHR/API requests, cookies, Referer headers, User-Agent headers, and X-Forwarded-For headers.
2. If the page source code already indicates `form` or `name=id`, directly request that endpoint and construct the parameters accordingly; do not be diverted by uniform 200 responses, meaningless directory scanning, or the template phase.
3. Validate only one hypothesis at a time: closure method, number of columns, echo flag, database type, filtering rules, and whether multi-statement support is available.
4. Use `fetch` for simple requests; use `http_probe_batch` when batch comparisons of true/false values, ORDER BY, UNION, or time-based payloads are required; use `python_execute` only for blind injection loops, encoding combinations, or complex parsing scenarios.
5. Determining the outcome depends on differences in the evidence: status code, length, body hash, title, key excerpts, error message text, and response time. Do not conclude success based solely on the fact that the "payload has been sent."

## Minimum Evidence Gate

| Conclusion | Evidence that must be recorded |
| --- | --- |
| SQL injection present | Original URL/method/parameters, baseline response, true/false or error/time differences |
| Can be queried jointly | `order by` or equivalent probe-column evidence, echo-bit evidence, and successfully echoed test values |
| Blind injection possible | Stable true/false differences or delay differences, with at least two rounds of cross-validation |
| Stackable | Observable side effects or echo changes resulting from multiple statements; authorization must be confirmed in the actual environment |
| Flag/sensitive data obtained | Data that appears verbatim in the tool output; retain the request, response, and evidence IDs |
|Writable files/command execution| Clearly define the scope of authorization, database permissions, and evidence of the target path/command output |

## Manual Verification of Decision Trees

### 1. Baseline and Closure

- First request the normal value, for example `id=1`, and save the length, hash, page title, and key fragments.
- Try single quotes, double quotes, parentheses, backslashes, and comment symbols in sequence, and observe any error messages or changes in the page structure.
- For numeric parameters, comparison is prioritized between `id=1`, `id=2-1`, and `id=1*1`; for character parameters, comparison is prioritized based on the true/false values after closure.

### 2. Boolean and Temporal Differences

- Boolean validation: Construct always-true/always-false conditions and compare the response content rather than relying solely on the status code.
- Time-based verification: Use this only when there is no Boolean echo or when page differences are unstable. First, establish the normal range of response times; then use a delay function to perform two rounds of confirmation.
- When a delay function is filtered out, attempt database-specific alternatives: computational delays, lock waits, regular backtracking, Cartesian products, or side effects of error-raising functions.

### 3. Joint Query

- Use `order by N` or `group by N` to determine the number of columns; the failure boundary is the upper limit on the number of columns.
- Use a negative value or a non-existent ID to make the original query return no results; then insert `union select` in the identifiable numeric field to confirm the echo bit.
- For MySQL 5.0+, priority is given to the `information_schema` path: database name → table name → column name → data.
- In the absence of `information_schema` or when filtering is severe, switch to blind injection, injection without column name specification, join-based column name enumeration, or guessing of business-table names.

### 4. Stacking, preprocessing, and special syntax

- Stack-based injection only occurs when the target execution environment supports multiple statements; many front-end applications simply echo the first query result.
- If the keyword is filtered, you may consider CTF techniques such as preprocessing, string concatenation, `handler` reading, and modifying table/column names.
- Such operations may alter the database state; real SRC/production environments are by default prohibited from performing these operations, and CTF/challenge environments must also retain evidence of the operations performed.

### 5. Error Injection

- When the target returns a database error, prioritize ensuring that the error-reporting function outputs the query results.
Common issues in MySQL include errors related to XML, geometry, and mathematics; the available functions vary across different versions, so first determine the version and the format of the error message.
- If the error is uniformly hidden, return to the Boolean, temporal, or union query approach.

### 6. Nonconventional Entry Points

- Transit injection: When the data written via Request A is concatenated and executed via Request B, the complete trigger chain must be recorded.
- DNSLog external module: To be used only within the authorized scope; suitable for scenarios where no echo response is generated, but DNS/HTTP outbound traffic can be triggered.
- For pseudo-static rendering, Limit injection, secondary injection, encoding injection, HTTP header injection, and file-type injection, it must first be demonstrated that the respective input point actually reaches the SQL semantic layer.

## WAF and Filtering Bypass Strategies

| Filtering Phenomenon | Preferred Strategy |
| --- | --- |
| Case-sensitive keyword filtering | Random case variation, keyword splitting, double-word expansion |
| Spaces are filtered | Comments, line breaks, tabs, parentheses, plus signs, and database blank characters |
| Quotation marks filtered | Hexadecimal, `CHAR`, backslash closing, numeric semantics |
| Comma filtered | `from ... to`, `join`, `offset`, function substitution |
| Comparison operators are filtered | `between`, `like`, `regexp/rlike`, `in`, string comparison functions |
| `and/or/not/xor` Filtered | Symbol substitution, nested conditions, equivalent arithmetic or bitwise expressions, etc. |
| Comment symbols are filtered | After closing, the statement is completed, parentheses are balanced, line breaks or inline comment variants are added |
| Unified interception of SQLMap signatures | `--random-agent`, reduce concurrency, specify parameters, select tampering methods based on evidence |

## sqlmap Acceleration Rules

sqlmap is suitable for accelerating enumeration after the injection point has been manually identified; it should not replace the initial identification of entry points.

```bash
# GET injection point
sqlmap -u "https://target/path.php?id=1" -p id --batch

# POST/Complex request: prioritize saving the original request packet.
sqlmap -r request.txt -p id --batch

# Current database, database table columns, and field data
sqlmap -u "https://target/path.php?id=1" --current-db --batch
sqlmap -u "https://target/path.php?id=1" -D dbname --tables --batch
sqlmap -u "https://target/path.php?id=1" -D dbname -T users --columns --batch
sqlmap -u "https://target/path.php?id=1" -D dbname -T users -C username,password --dump --batch

# Custom SQL shell; available only in authorized environments.
sqlmap -r request.txt -p id --sql-shell
```

High-risk parameters are to be used only in authorized ranges/CTF environments: `--file-read`, `--file-write`, `--file-dest`, `--os-cmd`, `--os-shell`, stacked writes, or writing a WebShell.

## Tamper Quick-Select Lookup

| Objective | Common tampering vectors |
| --- | --- |
| Blank character transformations | `space2comment`, `space2plus`, `space2randomblank`, database-specific blank characters |
| Encoding transformations | URL encoding, Unicode encoding, Base64 wrapping, percent-encoding |
| Keyword format | Random capitalization, double-letter repetition, inline comments, `union all` → `union` |
| Comparison symbol substitution | `between`, `greatest/least`, `like`, `regexp/rlike` |
| Specific databases | MSSQL log obfuscation, ASP/ASP.NET encoding, MySQL version comments |
| Custom WAF | Write minimal tamper: modify only the intercepted token, while preserving the payload's semantics and readable evidence |

## CyberClaw Self-Check Prompt

- If no new evidence is added across the three requests, first revisit the HTML source code, the form, and the network requests; do not continue exploring random paths or random payloads.
- If the target consistently returns a 200 status code for any path, the directory scanning result can only indicate that "path enumeration is invalid"; it cannot rule out the existence of known endpoints.
- If the user's objective is to obtain the CTF flag, prioritize the shortest verifiable path: entry point → parameters → differences → enumeration → flag.
- If the model intends to use sqlmap, it should first specify the confirmed parameters, methods, closure mechanisms, or response variations.
- If there is progress in the current direction but the work is not yet complete, do not stop simply because the fixed iteration cycle has ended; continue iterating around the confirmed entry points until you set a flag, generate a report, or ask the user for feedback.

## Search Keywords

SQL injection, SQLi, sqlmap, tampering, WAF bypass, union injection, boolean blind, time-based blind, error-based, stacked query, information_schema, DNSLog, second-order injection, wide-byte, no-column-name injection, handler, prepare, CTF web, SRC evidence.
