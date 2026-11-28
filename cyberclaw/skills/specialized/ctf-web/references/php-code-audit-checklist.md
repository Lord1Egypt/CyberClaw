# PHP Code Audit Checklist

## Step 1: Identify the input entry point

### Super-global variables
```php
$_GET['param']        // URL query parameters
$_POST['param']       // POST form data
$_REQUEST['param']    // GET + POST + COOKIE
$_COOKIE['param']     // Cookieprice
$_SERVER['HTTP_X']    // HTTPrequest header
$_FILES['file']       // Upload file
$_SESSION['key']      // Session data (if controllable)
```

### Hidden Input
```php
php://input           // POST raw data
getallheaders()       // All HTTP headers
getenv()              // environment variable
file_get_contents()   // Read from file/URL
```

## Step 2: Identify Hazard Functions

### Code Execution
```php
eval()                // Execute arbitrary PHP code
assert()              // PHP <7 executable code
preg_replace(/e)      // The /e modifier executes the replacement result.
create_function()     // Creating an anonymous function
call_user_func()      // Call the callback function
call_user_func_array()// Calling the callback function (with an array parameter)
array_map()           // Applying a callback to array elements
usort()               // Custom sorting (callback injection supported)
array_filter()        // Filter array (callback injection supported)
```

### Command Execution
```php
system()              // Execute an external program and output the results.
exec()                // Execute an external program and return the last line.
shell_exec()          // Execute the command and return the full output.
passthru()            // Execute an external program and output the raw data.
popen()               // Open the process pipeline
proc_open()           // Open the process (more flexible)
pcntl_exec()          // Execution procedure (requires the pcntl extension)
Backtick`cmd`           // Equivalent to `shell_exec()`
```

###document function
```php
include() / require()          // The file contains:
include_once() / require_once()
file_get_contents()            // Read the file
file_put_contents()            // Write to file
fopen() + fread()              // Open and read.
readfile()                     // Output file content
highlight_file() / show_source()// Highlight source code display
unlink()                       // deleted file
rename()                       // Rename file
copy()                         // copy file
move_uploaded_file()           // Upload files via mobile device
```

### Deserialization
```php
unserialize()        // Deserialize an object
__wakeup()           // Called during deserialization
__destruct()         // Called when the object is destroyed.
__toString()         // Called when the object is used as a string.
__call()             // Triggered when calling a method that does not exist.
__get()              // Triggered when accessing a non-existent property.
```

## Step 3: Analyze the filtering/inspection logic

### Regular Expression Filtering Analysis Checklist
```php
preg_match("/pattern/flags", $input)

□ Is there an `i` modifier? → No → Case sensitivity can be bypassed.
□ Is the m modifier available? → Yes → Consider using line break characters to bypass ^$
□ Is there an `s` modifier? → Yes → `.` matches newline characters.
□ Is the check being performed on a string or an array? → Array bypass
□ Is it possible to backtrack beyond the limit? → Bypassing PCRE backtracking limits
```

### Common Filtering Functions
```php
str_replace()        // String replacement (can be bypassed using double writing)
str_ireplace()       // Case-insensitive replacement
strstr() / strpos()  // String matching (supporting case-insensitive bypass / array-based bypass)
strlen()             // Length check (can be bypassed using certain characteristics)
in_array()           // Array checking (weak-type comparison)
is_numeric()         // Digital inspection (hexadecimal/scientific notation)
intval()             // Integer conversion (feature bypass)
trim()               // Remove blanks (%0a%0d bypass)
htmlspecialchars()   // HTML escaping (single quotes are not escaped by default)
addslashes()         // Add a backslash (to bypass wide-byte/GBK encoding issues)
mysql_real_escape_string() // Escape sequences (wide-byte/GBK bypass)
```

## Step 4: Draw the data flow diagram

```
User input→ [filterA] → [filterB] → dangerous function
          ↓
          Filtered?
          ↓deny
          [Bypass the inspection] → Execution of the hazard function
```

### Principles for Path Selection
1.**Prioritize paths with the fewest filters**
2.**Priority is given to paths with the fewest parameters**(paths with 3 parameters take precedence over paths with 5 parameters).
3.**Path priority in the visible results**(system takes precedence over exec)
4.**Simple bypass of priority**(case-insensitive bypass <encoding bypass <chained bypass)

## Step 5: Output the Visibility Analysis

### Confirm whether the command output is visible
```
1. system() Output → directly in the HTTP response
2. exec() Output → An additional echo is required.
3. eval() + system() → Output in the eval context
4. highlight_file() + system() → Output after the source code has been highlighted.
```

### When in doubt, test first.
```php
// First, use a simple command to test the visibility of the output.
system('id');
system('echo TESTFLAG123');
// Search for TESTFLAG123 in the HTTP response.
```

### Response Analysis Techniques
```python
# Use `python_execute` to analyze the response.
import requests
r = requests.get(url, params=payload)
print(f"Status: {r.status_code}")
print(f"Length: {len(r.text)}")
print(f"Headers: {dict(r.headers)}")
# Consider only the last N characters (flags are often located at the end)
print(f"Tail: {r.text[-500:]}")
# Search for the "flag" pattern
import re
flags = re.findall(r'(NSSCTF\{[^}]+\}|flag\{[^}]+\}|CTF\{[^}]+\})', r.text)
if flags:
    print(f"FLAG FOUND: {flags}")
```
