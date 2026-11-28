# Reference Guide to Methods for Extracting CTF Web Source Code

## Core Cognitive Framework

- CTF web challenges often use `highlight_file(__FILE__)` to display source code; the output is HTML-colored code.
Some questions also expose only part of the source code within HTML comments or hidden elements; this is part of the design.
-**The source code is an important clue, but not the only one**—for some problems, the key entry point may be located in robots.txt, response headers, hidden files, or similar locations.

---

## Method 1: Extracting with `strip_tags` (preferred for `highlight_file` scenarios)

**Applicable to**: `highlight_file` / `show_source` page displaying the source code

```python
import requests, re
r = requests.get(url)
# Remove all HTML tags and extract the plain text.
clean = re.sub(r'<[^>]+>', '', r.text)
# Optional: Remove extra blank lines.
clean = re.sub(r'\n{3,}', '\n\n', clean)
print(clean)
```

**Note**:
- All HTML tags will be removed; if the source code already contains HTML strings, those will also be removed.
The HTML-colored output obtained by the `fetch` tool**is not suitable for direct visual reconstruction**; it is recommended to use `python_execute` for verification.

---

## Method 2: PHP: //filter reads the source code

**Applicable to: scenarios involving file-inclusion vulnerabilities (`include`/`require`)

```
?page=php://filter/convert.base64-encode/resource=index.php
?page=php://filter/read=convert.base64-encode/resource=flag.php
```

After obtaining the source code encoded in Base64:
```python
import base64
source = base64.b64decode(base64_string).decode('utf-8')
print(source)
```

---

## Method 3:.phps suffix

**Applicable to**: The server is configured to display the PHP source code.

```
/learning.phps
/index.phps
```

---

## Method Four: Backup Files / Version Control Leakage

| Path | Description |
|------|------|
| `.git/HEAD` | Git repository leak |
| `.svn/entries` | SVN repository leak |
| `index.php.bak` | Backup file |
| `index.php~` | Editor temporary files |
| `www.zip` / `web.tar.gz` | Full-site packaging |
| `.index.php.swp` | Vim swap files |

---

## Method Five: HTML Comments and Hidden Elements

Some questions include source code or hints placed in HTML comments:

```python
import requests, re
r = requests.get(url)
# Extract the content of HTML comments
comments = re.findall(r'<!--(.*?)-->', r.text, re.DOTALL)
for c in comments:
    print(c)
```

---

## Method 6: Response Headers and Cookies

Some questions contain hints hidden in the response headers:

```python
import requests
r = requests.get(url)
print("Headers:", dict(r.headers))
print("Cookies:", dict(r.cookies))
```

---

## Verification of Source Code Integrity

After extracting the source code, you can check whether it is complete:

| Inspection Item | Description |
|--------|------|
| Braces matching | `if` The absence of a closing `}` may indicate that the source code is truncated, or it may be intentionally designed this way in the problem statement |
| An output statement exists | If there are no `echo`/`print`/`die`, there may still be code that has not been seen |
| Presence of a hazardous function | If there are no `eval`/`system` entries, the RCE entry point may be located on other pages |

**Note**: There are two possible reasons why the source code is incomplete-
1. There is an issue with the extraction method → Change the method and perform the extraction again.
2. The question only reveals this much information → Further exploration of other clues is needed (other pages, parameters, files, etc.).
