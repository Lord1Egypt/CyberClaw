"""CyberClaw Vulnerability Verifier — validate findings before they enter the report.

Core principle: Unverified vulnerabilities = false positives = not included in the report.

flow of work:
    1. Accepted vulnerability hypothesis (pending finding)
    2. Generate PoC code
    3. Execute the PoC using `python_execute`.
    4. Determination result: verified / rejected
    5. Only verified vulnerabilities may be included in the report.
"""

from __future__ import annotations

import logging
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any, Optional

# Editor: Nyaecho
# Date of modification: 2026-07-08
# Reason for modification: To resolve the V2 violation — the leaf type has been moved to `config/domain_models.py`.
from cyberclaw.config.domain_models import VulnerabilityFinding

logger = logging.getLogger(__name__)


class VerificationStatus(str, Enum):
    """Vulnerability verification status."""

    PENDING = "pending"  # Pending verification
    VERIFIED = "verified"  # Verification passed.
    REJECTED = "rejected"  # Verification failure/false positive
    SKIPPED = "skipped"  # Skip verification (e.g., for facts that have already been confirmed)


class VerificationResult(str, Enum):
    """Details of the verification results."""

    # Verified outcomes
    VULN_CONFIRMED = "vuln_confirmed"  # Vulnerability confirmation
    SENSITIVE_DATA_EXPOSED = "sensitive_data"  # Sensitive data breach
    SECURITY_BYPASS = "security_bypass"  # Bypassing security restrictions

    # Rejected outcomes
    FALSE_POSITIVE = "false_positive"  # misdescription
    NO_RESPONSE_DIFF = "no_response_diff"  # Indifferent response
    PARAM_INVALID = "param_invalid"  # Invalid parameter
    NORMAL_RESPONSE = "normal_response"  # normal response
    TIMEOUT = "timeout"  # overtime
    ERROR_403_404 = "error_403_404"  # 403/404 Normal rejection
    EXECUTION_ERROR = "execution_error"  # PoC execution environment error (e.g., missing interpreter)
    APPROVAL_REQUIRED = "approval_required"  # Execution approval has not been granted; the PoC is not running.


@dataclass
class VerifiedFinding:
    """Verified vulnerability discovery."""

    # Information from the original finding
    original_finding: VulnerabilityFinding

    # Verification Status
    status: VerificationStatus = VerificationStatus.PENDING
    result: Optional[VerificationResult] = None

    # PoCinformation
    poc_code: Optional[str] = None
    poc_output: Optional[str] = None
    poc_executed_at: Optional[str] = None

    # Verification Conclusion
    verified_description: str = ""
    verified_evidence: str = ""
    verified_severity: str = ""  # The severity may be adjusted based on the validation results.

    # Exclude the cause (if validation fails)
    rejection_reason: str = ""

    # Validator (metadata)
    verified_by: str = "verifier_module"
    verified_at: str = field(default_factory=lambda: datetime.now().isoformat())


# ── PoC Generator ────────────────────────────────────────────────────────────────


class PoCGenerator:
    """Generate PoC code based on the vulnerability hypothesis."""

    # Vulnerability Type → PoC Template Mapping
    #
    # ⚠️ The template uses *single curly braces* in accordance with Python syntax (dict literals and f-string interpolation).
    # The only template placeholders are "{target}" / "{payload}" / "{baseline_len}" /
    # "{path}" are precisely replaced using "str.replace" by the:meth:`generate_poc` method.
    # Do not use "{{" / "}}" for escaping—the renderer is not "str.format"; double curly braces will be rendered literally.
    # The residual element remains in the generated PoC, causing the "dict" literal to be converted into a "set" ("TypeError") or
    # An f-string prints the literal text "{var}" rather than the interpolation result.
    POC_TEMPLATES: dict[str, str] = {
        "sql_injection": """
import requests

target = "{target}"
params = {
    "id": "{payload}",
}

try:
    r = requests.get(target, params=params, timeout=10, verify=False)
    text = r.text.lower()

    # SQL Error Characteristics
    sql_errors = [
        "sql syntax", "mysql", "sqlite", "postgres", "oracle",
        "sqlstate", "microsoft sql", "odbc", "syntax error",
        "you have an error in your sql", "warning: mysql",
    ]

    for err in sql_errors:
        if err in text:
            print(f"[CONFIRMED] SQL injection vulnerability: SQL error pattern '{err}' detected")
            print(f"[INFO] Response status code: {r.status_code}")
            exit(0)

    # Check for response differences (if a normal baseline is provided)
    baseline_len = {baseline_len}
    if len(r.content) != baseline_len and baseline_len > 0:
        print(f"[POSSIBLE] Abnormal response length: {len(r.content)} vs baseline {baseline_len}")

    print("[REJECTED] No SQL injection signatures detected")
except requests.Timeout:
    print("[REJECTED] Request timeout")
except Exception as e:
    print(f"[ERROR] {e}")
""",
        "xss": """
import requests

target = "{target}"
payload = "{payload}"

try:
    r = requests.get(target, params={"q": payload}, timeout=10, verify=False)

    if payload in r.text:
        print("[CONFIRMED] XSS vulnerability: payload appears in the response")
        print("[INFO] XSS payload sent; raw reflection detected")
        exit(0)

    print("[REJECTED] The XSS payload did not appear in the response")
except Exception as e:
    print(f"[ERROR] {e}")
""",
        "command_injection": """
import requests

target = "{target}"
params = {
    "cmd": "{payload}",
}

try:
    r = requests.get(target, params=params, timeout=10, verify=False)
    text = r.text

    # Command Injection Characteristics
    cmd_indicators = ["uid=", "gid=", "root:", "/bin/bash", "whoami", "linux"]

    for indicator in cmd_indicators:
        if indicator in text:
            print(f"[CONFIRMED] Command injection vulnerability: '{indicator}' detected")
            exit(0)

    print("[REJECTED] No command injection signature detected")
except Exception as e:
    print(f"[ERROR] {e}")
""",
        "debug_mode": """
import requests

target = "{target}"

try:
    # Normal Request
    r_normal = requests.get(target, timeout=10, verify=False)
    len_normal = len(r_normal.content)

    # Debug Mode Request
    r_debug = requests.get(target + "/?debug=1", timeout=10, verify=False)
    len_debug = len(r_debug.content)

    print(f"[INFO] Normal response length: {len_normal}")
    print(f"[INFO] debug=1 Response length: {len_debug}")

    # Check for leaks in debugging information
    if len_debug != len_normal:
        diff = len_debug - len_normal
        print(f"[POSSIBLE] The debug-mode response differs from the normal response; difference: {diff} bytes")

        # Check whether sensitive information has indeed been leaked
        debug_content = r_debug.text.replace(r_normal.text, "")
        if debug_content:
            sensitive_keywords = ["password", "secret", "api_key", "token", "db_", "connection"]
            for kw in sensitive_keywords:
                if kw.lower() in debug_content.lower():
                    print(f"[CONFIRMED] Sensitive information leaked in debug mode: '{kw}' detected")
                    exit(0)

        # If the only difference is in the response length and no sensitive information is present, downgrade the response to Info level.
        print("[INFO] The responses differ in debug mode, but no sensitive information leakage was detected; therefore, the severity is downgraded to Info")

    # Check keywords related to debugging
    if "debug" in r_debug.text.lower() and r_debug.text.lower().count("debug") > r_normal.text.lower().count("debug"):
        print("[POSSIBLE] debug mode includes additional debug information")

    print("[REJECTED] No significant sensitive information leaks were detected in debug mode")

except Exception as e:
    print(f"[ERROR] {e}")
""",
        "lfi": """
import requests

target = "{target}"
payload = "{payload}"

try:
    r = requests.get(target, params={"file": payload}, timeout=10, verify=False)
    text = r.text.lower()

    #LFI feature
    lfi_indicators = ["root:", "/bin/bash", "/bin/sh", "[boot loader]", "windows"]

    for indicator in lfi_indicators:
        if indicator in text:
            print(f"[CONFIRMED] LFI vulnerability: '{indicator}' detected")
            exit(0)

    print("[REJECTED] LFI feature not detected")
except Exception as e:
    print(f"[ERROR] {e}")
""",
        "sensitive_file": """
import requests

target = "{target}"
path = "{path}"

try:
    r = requests.get(target + path, timeout=10, verify=False)

    if r.status_code == 200 and len(r.content) > 10:
        print(f"[CONFIRMED] Sensitive file accessible: {path}")
        print(f"[INFO] Status code: {r.status_code}, length: {len(r.content)}")

        # Check Content Type
        ct = r.headers.get("content-type", "")
        print(f"[INFO] Content-Type: {ct}")

        exit(0)

    print(f"[REJECTED] File is inaccessible or empty: {r.status_code}")
except Exception as e:
    print(f"[ERROR] {e}")
""",
        "info_disclosure": """
import requests

target = "{target}"

try:
    r = requests.get(target, timeout=10, verify=False)
    headers = {k.lower(): v.lower() for k, v in r.headers.items()}

    # Check sensitive headers
    sensitive_headers = {
        "x-powered-by": "Technology stack information",
        "server": "server information",
        "x-aspnet-version": "ASP.NET version",
        "x-generator": "Generator information",
    }

    found = []
    for header, desc in sensitive_headers.items():
        if header in headers:
            found.append(f"{header}: {headers[header][:50]}")

    if found:
        print(f"[CONFIRMED] Information leakage: {len(found)} sensitive headers")
        for item in found:
            print(f"  - {item}")
        exit(0)

    print("[INFO] No significant information leakage was detected; this is a normal security configuration issue.")
    print("[REJECTED] Response header leakage – This is a configuration issue, not a vulnerability")
except Exception as e:
    print(f"[ERROR] {e}")
""",
    }

    @classmethod
    def generate_poc(
        cls,
        finding: VulnerabilityFinding,
        target: str,
        baseline_len: int = 0,
    ) -> str:
        """Generate PoC code based on the type of vulnerability.

        Args:
            Finding: Vulnerability discovery
            target: target URL
            baseline_len: Normal response length (for comparison)

        Returns:
            PoC Python code string
        """
        vuln_type = (finding.vuln_type or "").lower().replace(" ", "_")
        template = cls.POC_TEMPLATES.get(vuln_type)

        if not template:
            # General PoC Template
            template = cls._generic_template()

        payload = cls._guess_payload(finding)
        replacements = {
            "{target}": target,
            "{payload}": payload,
            "{baseline_len}": str(baseline_len),
            "{path}": payload,
        }
        for placeholder, value in replacements.items():
            template = template.replace(placeholder, value)
        return template

    @classmethod
    def _generic_template(cls) -> str:
        """Generate a generic PoC template.

        Use this when there is no dedicated template for the vulnerability type. By comparing the baseline response with the response after the injected payload has been applied,
        Perform heuristic validation on common injection parameters: reflection detection, error/sensitive feature scanning, and status-code/
        Account for differences in response length and output something consistent with `VerifierExecutor.parse_result` in the `meth:` section.
        "[CONFIRMED]" / "[POSSIBLE]" / "[REJECTED]" markers.
        """
        return """
import requests

target = "{target}"
payload = "{payload}"

# Common injectable parameter names: attempt injecting payloads one by one and compare the results with the baseline response.
CANDIDATE_PARAMS = ["id", "q", "search", "name", "file", "page", "cmd", "url"]

# Common characteristics of anomalies/sensitive information
SIGNATURES = [
    "sql syntax", "sqlstate", "mysql", "odbc", "you have an error in your sql",
    "traceback (most recent call last)", "stack trace", "fatal error",
    "warning:", "exception", "root:", "/bin/bash", "uid=", "gid=",
]


def fetch(params=None):
    return requests.get(target, params=params, timeout=10, verify=False)


try:
    baseline = fetch()
    base_status = baseline.status_code
    base_len = len(baseline.content)
    print(f"[*] Benchmark response: status={base_status}, len={base_len}")

    confirmed = False
    for name in CANDIDATE_PARAMS:
        try:
            r = fetch(params={name: payload})
        except Exception:
            continue

        # 1) Reflective detection: The payload appears unchanged in the response (potential XSS / template injection)
        if payload and payload in r.text:
            print(f"[CONFIRMED] The payload was reflected verbatim in the response at the parameter '{name}' ")
            confirmed = True
            break

        # 2) Error/Sensitive Information Feature Scanning
        low = r.text.lower()
        hit = next((s for s in SIGNATURES if s in low), None)
        if hit:
            print(f"[CONFIRMED] Parameter '{name}' triggered an exception/sensitive feature: '{hit}' ")
            confirmed = True
            break

        # 3) Response differences: changes in the status code or significant changes in the response length
        if r.status_code != base_status:
            print(f"[POSSIBLE] Parameter '{name}' changed the response status code: {base_status} -> {r.status_code}")
        elif base_len and abs(len(r.content) - base_len) > max(50, int(base_len * 0.2)):
            print(f"[POSSIBLE] Parameter '{name}' significantly changed the response length: {base_len} -> {len(r.content)}")

    if not confirmed:
        print("[REJECTED] The generic verification did not detect any clear vulnerability signatures")

except requests.Timeout:
    print("[REJECTED] Request timeout")
except Exception as e:
    print(f"[ERROR] {e}")
"""

    @classmethod
    def _guess_payload(cls, finding: VulnerabilityFinding) -> str:
        """Guess the payload based on the type of vulnerability."""
        vuln_type = (finding.vuln_type or "").lower()

        payloads = {
            "sql": "1' OR '1'='1",
            "xss": "<script>alert(1)</script>",
            "command": ";id",
            "lfi": "../../../etc/passwd",
        }

        for key, payload in payloads.items():
            if key in vuln_type:
                return payload

        return "test"


# ── Actuator Verification ───────────────────────────────────────────────────────────────


class VerifierExecutor:
    """Perform the PoC verification and evaluate the results."""

    # Python interpreter path: Use the interpreter currently in use to avoid relying on "python" when only...
    # In the "python3" environment, the required component was missing, leading to a false negative in the vulnerability verification process.
    PYTHON_CMD = sys.executable or "python"

    @classmethod
    def execute_poc(cls, poc_code: str, timeout: int = 30) -> tuple[int, str]:
        """Execute the PoC code.

        The generated PoC is arbitrary code: it only runs when a local
        synchronous approval hook has been installed on the ExecutionGate
        (interactive CLI) or when the operator explicitly opts in. Silent
        auto-execution is refused.

        Args:
            poc_code: PoC Python code
            timeout: number of seconds before the timeout occurs

        Returns:
            (Return code, output content)
        """
        # ── ExecutionGate: generated PoC needs explicit local consent ────
        from cyberclaw.agent.exec_gate import GateRequest, get_execution_gate

        gate = get_execution_gate()
        if not gate.confirm_sync(
            GateRequest(
                kind="poc",
                display=poc_code,
                detail="generated PoC verification",
            )
        ):
            return (
                -4,
                "[REFUSED] generated PoC execution requires per-request "
                "operator approval, but approval was not granted.",
            )

        # Write to a temporary file
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".py",
            delete=False,
            encoding="utf-8",
        ) as f:
            f.write(poc_code)
            temp_path = f.name

        try:
            # carry outPoC
            result = subprocess.run(
                [cls.PYTHON_CMD, temp_path],
                capture_output=True,
                text=True,
                timeout=timeout,
            )

            output = result.stdout + result.stderr
            return result.returncode, output

        except subprocess.TimeoutExpired:
            return -1, "[TIMEOUT] PoC execution timed out"
        except FileNotFoundError:
            return -2, f"[ERROR] Python interpreter not found: {cls.PYTHON_CMD}"
        except Exception as e:
            return -3, f"[ERROR] Execution failed: {e}"
        finally:
            # Clear temporary files
            try:
                Path(temp_path).unlink()
            except Exception:
                pass

    @classmethod
    def parse_result(cls, output: str, returncode: int) -> VerificationResult:
        """Analyze the PoC output and determine the verification result.

        Args:
            Output: PoC output content
            returncode: return code

        Returns:
            verification result
        """
        output_lower = output.lower()

        # Execution failed
        if returncode == -4 or "[refused]" in output_lower:
            return VerificationResult.APPROVAL_REQUIRED
        if returncode == -1:
            return VerificationResult.TIMEOUT
        if returncode in (-2, -3):
            # - 2: The Python interpreter is missing; -3: The PoC execution itself throws an exception.
            # All of these are execution-environment issues rather than issues related to the target; therefore, return codes 403/404 should not be returned.
            return VerificationResult.EXECUTION_ERROR
        if returncode != 0:
            return VerificationResult.FALSE_POSITIVE

        # Inspection confirmation mark
        if "[CONFIRMED]" in output or "[VERIFIED]" in output:
            if "Sensitive information" in output or "sensitive" in output_lower:
                return VerificationResult.SENSITIVE_DATA_EXPOSED
            if "bypass" in output or "bypass" in output_lower:
                return VerificationResult.SECURITY_BYPASS
            return VerificationResult.VULN_CONFIRMED

        # Inspection rejection flag
        if "[REJECTED]" in output or "[FALSE]" in output:
            return VerificationResult.FALSE_POSITIVE

        # Check for differences in responses
        if "[POSSIBLE]" in output:
            return VerificationResult.NO_RESPONSE_DIFF

        # Check the normal response.
        if returncode == 0 and "[CONFIRMED]" not in output:
            return VerificationResult.NORMAL_RESPONSE

        return VerificationResult.FALSE_POSITIVE


# ── Main Validator ────────────────────────────────────────────────────────────────


class VulnerabilityVerifier:
    """Vulnerability Validator — Core validation process."""

    def __init__(self, target: str, baseline_len: int = 0) -> None:
        """Initialize the validator.

        Args:
            target: target URL
            baseline_len: normal response length
        """
        self.target = target
        self.baseline_len = baseline_len
        self.verified_findings: list[VerifiedFinding] = []
        self.rejected_findings: list[VerifiedFinding] = []
        self.skipped_findings: list[VerifiedFinding] = []

    def verify(self, finding: VulnerabilityFinding) -> VerifiedFinding:
        """Verify the discovery of a vulnerability.

        Args:
            Finding: Vulnerability discovery

        Returns:
            Verified findings (including status and evidence)
        """
        vf = VerifiedFinding(original_finding=finding)

        # createPoC
        poc_code = PoCGenerator.generate_poc(
            finding=finding,
            target=self.target,
            baseline_len=self.baseline_len,
        )
        vf.poc_code = poc_code

        # carry outPoC
        returncode, output = VerifierExecutor.execute_poc(poc_code)
        vf.poc_output = output

        # Analysis results
        result = VerifierExecutor.parse_result(output, returncode)
        vf.result = result
        if result != VerificationResult.APPROVAL_REQUIRED:
            vf.poc_executed_at = datetime.now().isoformat()

        # Determine the status based on the results
        if result in (
            VerificationResult.VULN_CONFIRMED,
            VerificationResult.SENSITIVE_DATA_EXPOSED,
            VerificationResult.SECURITY_BYPASS,
        ):
            vf.status = VerificationStatus.VERIFIED
            self.verified_findings.append(vf)
            self._build_verified_finding(output)
        elif result == VerificationResult.APPROVAL_REQUIRED:
            vf.status = VerificationStatus.SKIPPED
            self.skipped_findings.append(vf)
        else:
            vf.status = VerificationStatus.REJECTED
            self.rejected_findings.append(vf)
            self._build_rejected_finding(result, output)

        return vf

    def verify_batch(self, findings: list[VulnerabilityFinding]) -> list[VerifiedFinding]:
        """Batch vulnerability detection and verification.

        Args:
            Findings: List of identified vulnerabilities

        Returns:
            Verified findings list (contains only verified entries)
        """
        verified = []

        for finding in findings:
            vf = self.verify(finding)
            if vf.status == VerificationStatus.VERIFIED:
                verified.append(vf)

        return verified

    def _build_verified_finding(self, output: str) -> None:
        """Construct the discovery details for the successfully validated finding."""
        vf = self.verified_findings[-1] if self.verified_findings else None
        if not vf:
            return

        original = vf.original_finding

        # Extract confirmation information from the output.
        confirmed_lines = [
            line.strip()
            for line in output.split("\n")
            if "[CONFIRMED]" in line or "[VERIFIED]" in line
        ]

        vf.verified_description = (
            f"The PoC validation has been passed. Original description: {original.description}"
            if original.description
            else "The PoC validation confirms the presence of the vulnerability."
        )
        vf.verified_evidence = "\n".join(confirmed_lines) if confirmed_lines else output[:500]
        vf.verified_severity = original.severity  # Maintain the original severity level; adjustments may be made based on the results.

    def _build_rejected_finding(
        self,
        result: VerificationResult,
        output: str,
    ) -> None:
        """Create details for the discovery of validation failures."""
        vf = self.rejected_findings[-1] if self.rejected_findings else None
        if not vf:
            return

        original = vf.original_finding

        # Exclusion Cause Mapping
        rejection_reasons = {
            VerificationResult.FALSE_POSITIVE: "After the PoC execution, no vulnerability signature was detected; therefore, it was classified as a false positive.",
            VerificationResult.NO_RESPONSE_DIFF: "The response is indistinguishable; the parameters are invalid or did not trigger the vulnerability.",
            VerificationResult.PARAM_INVALID: "The parameter is invalid; the vulnerability hypothesis cannot be verified.",
            VerificationResult.NORMAL_RESPONSE: "Return a normal response; the vulnerability does not exist.",
            VerificationResult.TIMEOUT: "PoC execution timeout",
            VerificationResult.ERROR_403_404: "The request was denied (403/404): the target is inaccessible.",
            VerificationResult.EXECUTION_ERROR: "A PoC execution environment error (such as the absence of the interpreter) prevented the vulnerability from being verified.",
        }

        vf.rejection_reason = rejection_reasons.get(
            result,
            f"Verification failed. Reason: {result.value}",
        )

        # Record the reasons for exclusion, but do not include them in the report.
        logger.info("Vulnerability excluded:%s | Reason:%s", original.title, vf.rejection_reason)

    def get_verified_report_findings(self) -> list[VulnerabilityFinding]:
        """Retrieve a list of vulnerabilities that can be reported.

        Only return vulnerabilities that have passed verification; do not return those that have failed verification.
        """
        result = []

        for vf in self.verified_findings:
            if vf.status == VerificationStatus.VERIFIED:
                # Clone the finding and update the verification information.
                finding = vf.original_finding.model_copy()
                finding.evidence = vf.verified_evidence
                finding.description = vf.verified_description
                finding.severity = vf.verified_severity
                # Stamp verification state so the produced finding passes the
                # report/SARIF/findings.json inclusion gate (verification_status
                # == "verified"), recording the actual PoC execution time.
                finding.mark_verified(
                    note=vf.verified_evidence[:200], evidence_level="L4"
                )
                if vf.poc_executed_at:
                    finding.verified_at = vf.poc_executed_at
                result.append(finding)

        return result

    def get_summary(self) -> dict[str, Any]:
        """Retrieve the verification summary."""
        return {
            "total": (
                len(self.verified_findings)
                + len(self.rejected_findings)
                + len(self.skipped_findings)
            ),
            "verified": len(self.verified_findings),
            "rejected": len(self.rejected_findings),
            "skipped": len(self.skipped_findings),
            "target": self.target,
            "verified_findings": [
                {
                    "title": vf.original_finding.title,
                    "severity": vf.verified_severity,
                    "result": vf.result.value if vf.result else None,
                }
                for vf in self.verified_findings
            ],
            "rejected_findings": [
                {
                    "title": vf.original_finding.title,
                    "reason": vf.rejection_reason,
                }
                for vf in self.rejected_findings
            ],
            "skipped_findings": [
                {
                    "title": vf.original_finding.title,
                    "result": vf.result.value if vf.result else None,
                }
                for vf in self.skipped_findings
            ],
        }
