"""CyberClaw CodeScan — local source-code security auditing.

Zero-dependency static analysis layered like DeepSec shield:

- L1: instant regex + entropy (hardcoded secrets, unsafe config, AI smells)
- L2: structural taint-ish checks (SQLi, XSS, command injection, path traversal)
- L3: LLM-assisted semantic review (opt-in)

Entry points: ``cyberclaw code scan <path>`` (CLI), ``/codescan <path>`` (TUI),
plus the Python API::

    from cyberclaw.codescan.scanner import scan_code
    result = scan_code("./src", layers=("L1", "L2"))
"""

from cyberclaw.codescan.rules import CodeFinding
from cyberclaw.codescan.scanner import ScanResult, scan_code, scan_code_llm

__all__ = ["CodeFinding", "ScanResult", "scan_code", "scan_code_llm"]
