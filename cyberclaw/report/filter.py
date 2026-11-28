"""CyberClaw Report Content Filter — clean raw LLM output into pure report text.

Filter target:
    - TOOL_CALL marker and content
    - Python code blocks (e.g., `print`, `open`, `import`, etc.)
    – Round/Context tag
    - Debugging output
    - Think tag content

Only output the pure Markdown report text.
"""

from __future__ import annotations

import re
from typing import Optional


class ReportContentFilter:
    """Report content filter — Extracts clean report text from the raw output of the LLM."""

    # ── Filtering Mode ──────────────────────────────────────────────────────────

    # TOOL_CALL marker (in multiple formats)
    TOOL_CALL_PATTERNS = [
        # reference format
        re.compile(r"\[TOOL_CALL\]\s*\{[^}]+\}", re.DOTALL),
        # With tool => format
        re.compile(r'\[TOOL_CALL\]\s*\{tool\s*=>\s*"[^"]+"\s*,\s*args\s*=>\s*\{[^}]+\}', re.DOTALL),
        # python_execute format
        re.compile(r'\{tool\s*=>\s*"python_execute"\s*,\s*args\s*=>\s*\{[^}]+\}', re.DOTALL),
        # Nmap Scan format
        re.compile(r'\{tool\s*=>\s*"nmap_scan"\s*,\s*args\s*=>\s*\{[^}]+\}', re.DOTALL),
        # fetchform
        re.compile(r"\[TOOL_CALL\]\s*```\s*\{[^}]+\}\s*```", re.DOTALL),
        # Simplified tool invocation
        re.compile(r"\[TOOL_CALL\]\s*[\s\S]+?\[/TOOL_CALL\]"),
        # tool_call format
        re.compile(r"tool_call\s*\(\s*\{[^}]+\}\s*\)", re.DOTALL),
    ]

    # Roundtab
    ROUND_PATTERNS = [
        re.compile(r"──\s*Cycle\s*\d+\s*\|\s*Round\s*\d+\s*──", re.DOTALL),
        re.compile(r"──\s*Round\s*\d+\s*──", re.DOTALL),
        re.compile(r"Cycle\s*\d+\s*\|\s*Round\s*\d+", re.IGNORECASE),
        re.compile(r"Round\s+\d+:", re.IGNORECASE),
        re.compile(r"Round \\s*\\d+\\s*", re.IGNORECASE),
    ]

    # "think" tag (LLM reasoning process)
    THINK_PATTERNS = [
        re.compile(
            r"</?(?:think|thinking|result_info)>?[\s\S]*?</?(?:think|thinking|result_info)>?",
            re.IGNORECASE,
        ),
        re.compile(r"</?(?:think|thinking|result_info)>?[\s\S]*", re.IGNORECASE),
        re.compile(r"<thinking>[\s\S]*?</thinking>?", re.IGNORECASE),
        re.compile(r"<thinking>[\s\S]*", re.IGNORECASE),
        re.compile(r"<reasoning>[\s\S]*?</reasoning>?", re.IGNORECASE),
        re.compile(r"<reasoning>?[\s\S]*", re.IGNORECASE),
        re.compile(r"\[think\]", re.IGNORECASE),
        re.compile(r"##\\s*Reflection\\s*", re.IGNORECASE),
        re.compile(r"###\\s*Reasoning\\s*", re.IGNORECASE),
    ]

    # Python code blocks (in various formats)
    PYTHON_CODE_PATTERNS = [
        # Standard "`python" ` format
        re.compile(r"```python\s*[\s\S]*?```"),
        # "`" ` Format (without language identifier)
        re.compile(r"```\s*[\s\S]*?```"),
        # Single-line print/import statements
        re.compile(r"^\s*print\s*\(", re.MULTILINE),
        re.compile(r"^\s*import\s+", re.MULTILINE),
        re.compile(r"^\s*from\s+\w+\s+import", re.MULTILINE),
        re.compile(r"^\s*with\s+open\s*\(", re.MULTILINE),
        # withsentence
        re.compile(r"with\s+open\s*\([^)]+\)\s+as\s+\w+:", re.DOTALL),
        # if __name__ == "__main__"
        re.compile(r'if\s+__name__\s*==\s*["\']__main__["\']:', re.DOTALL),
    ]

    # Debugging output marker
    DEBUG_PATTERNS = [
        re.compile(r"^\s*──.*──\s*$", re.MULTILINE),  # line between
        re.compile(r"^\s*\[=\]+\s*$", re.MULTILINE),  # =====pattern
        re.compile(r"Tool invocation | tool_call", re.IGNORECASE),
        re.compile(r"Tool invocation | Invocation result", re.IGNORECASE),
        re.compile(r"\[LLM\s+[A-Z_]+\]", re.IGNORECASE),  # [LLM THINKING] et al.
    ]

    # HTTP Request/Response (optional filtering)
    HTTP_PATTERNS = [
        re.compile(r"HTTP/\d\.\d\s+\d+\s+[^\n]+", re.IGNORECASE),
        re.compile(r"^(GET|POST|PUT|DELETE|HEAD|OPTIONS)\s+/[^\n]+", re.MULTILINE | re.IGNORECASE),
    ]

    # Stage-transition marker
    PHASE_PATTERNS = [
        re.compile(r"Stage transition\\s*[→\\-]>\\s*\\w+", re.IGNORECASE),
        re.compile(r"Enter the \\s*\\w+\\s* stage", re.IGNORECASE),
        re.compile(r"Current stage: \\s*\\w+", re.IGNORECASE),
        re.compile(r"Phase transition\s*[→\-]>\s*[\w\s-]+", re.IGNORECASE),
        re.compile(r"Entered the\s+[\w\s-]+?\s+phase", re.IGNORECASE),
        re.compile(r"Current Phase:\s*[\w\s-]+", re.IGNORECASE),
    ]

    @classmethod
    def filter(cls, content: str) -> str:
        """Filter the content and retain only the clean report text.

        Args:
            content: LLM raw output

        Returns:
            The filtered, purified report text
        """
        result = content

        # 1. Remove the TOOL_CALL block
        result = cls._remove_tool_calls(result)

        # 2. Remove the Round marker
        result = cls._remove_round_markers(result)

        # 3. Remove the `think` tag.
        result = cls._remove_think_tags(result)

        # 4. Remove the Python code block
        result = cls._remove_python_code(result)

        # 5. Remove debugging output
        result = cls._remove_debug_output(result)

        # 6. Remove the stage-switching marker
        result = cls._remove_phase_markers(result)

        # 7. Remove unnecessary blank lines.
        result = cls._cleanup_whitespace(result)

        return result.strip()

    @classmethod
    def _remove_tool_calls(cls, content: str) -> str:
        """Remove all content related to TOOL_CALL."""
        result = content

        for pattern in cls.TOOL_CALL_PATTERNS:
            result = pattern.sub("", result)

        # Remove the standalone `tool_call` line.
        result = re.sub(r"^\s*tool_call\s*\(.*$", "", result, flags=re.MULTILINE)
        result = re.sub(r"^\s*\[TOOL_CALL\]\s*$", "", result, flags=re.MULTILINE)

        return result

    @classmethod
    def _remove_round_markers(cls, content: str) -> str:
        """Remove the Round/Cycle marker."""
        result = content

        for pattern in cls.ROUND_PATTERNS:
            result = pattern.sub("", result)

        return result

    @classmethod
    def _remove_think_tags(cls, content: str) -> str:
        """Remove the `think` tag and the thought process."""
        result = content

        for pattern in cls.THINK_PATTERNS:
            result = pattern.sub("", result)

        return result

    @classmethod
    def _remove_python_code(cls, content: str) -> str:
        """Remove the Python code block.

        Note: This is the original code used to filter the LLM output; it is not the code example in the report.
        The code examples in the report (such as PoC examples) should be added using a template; they should not be handled here.
        """
        result = content

        for pattern in cls.PYTHON_CODE_PATTERNS:
            result = pattern.sub("", result)

        # Remove standalone large blocks of import/print statements.
        lines = result.split("\n")
        filtered_lines = []
        in_code_block = False

        for line in lines:
            # Detect the boundaries of code blocks
            if line.strip().startswith("```"):
                in_code_block = not in_code_block
                continue

            # If inside a code block, skip it.
            if in_code_block:
                continue

            # Filter out suspicious code lines
            stripped = line.strip()
            if any(
                stripped.startswith(prefix)
                for prefix in [
                    "import ",
                    "from ",
                    "print(",
                    "with open",
                    "if __name__",
                    "def ",
                    "class ",
                    "return ",
                    "try:",
                    "except:",
                    "requests.",
                    "socket.",
                    "subprocess.",
                ]
            ):
                continue

            filtered_lines.append(line)

        result = "\n".join(filtered_lines)
        return result

    @classmethod
    def _remove_debug_output(cls, content: str) -> str:
        """Remove the debugging output."""
        result = content

        for pattern in cls.DEBUG_PATTERNS:
            result = pattern.sub("", result)

        # Remove tool result markers
        result = re.sub(r"\\[Result\\]\\s*:?\\s*", "", result)
        result = re.sub(r"\\[output \\]\\s*:?\\s*", "", result)

        return result

    @classmethod
    def _remove_phase_markers(cls, content: str) -> str:
        """Remove the stage-switching marker."""
        result = content

        for pattern in cls.PHASE_PATTERNS:
            result = pattern.sub("", result)

        return result

    @classmethod
    def _cleanup_whitespace(cls, content: str) -> str:
        """Remove unnecessary blank lines and extra spaces."""
        # Remove consecutive blank lines (more than two).
        result = re.sub(r"\n{3,}", "\n\n", content)

        # Remove leading and trailing spaces in the lines.
        lines = result.split("\n")
        result = "\n".join(line.strip() for line in lines if line.strip())

        return result

    @classmethod
    def is_pure_markdown(cls, content: str) -> bool:
        """Check whether the content is purely Markdown (with no interfering markup).

        Used to verify whether the filtration results meet the required standards.
        """
        # Check whether interference markers are present.
        interference_patterns = [
            r"\[TOOL_CALL\]",
            r"\{tool\s*=>",
            r"──\s*Round",
            r"──\s*Cycle",
            r"<thinking>",
            r"```python",
            r"^\s*print\s*\(",
            r"^\s*import\s+",
        ]

        for pattern in interference_patterns:
            if re.search(pattern, content, re.MULTILINE):
                return False

        return True


# ── Convenience Functions ────────────────────────────────────────────────────────────────


def filter_report_content(content: str) -> str:
    """Filter the report content to retain only pure Markdown text.

    This is a convenient wrapper for `ReportContentFilter.filter()`.
    """
    return ReportContentFilter.filter(content)


def deduplicate_report_findings(findings: list, threshold: float = 0.75) -> list:
    """Semantically deduplicate a list of VulnerabilityFinding before rendering.

    Semantic deduplication at the reporting layer: In addition to precise deduplication at the SessionState level, an additional layer of semantic merging is applied.
    Ensure that the report does not contain multiple different descriptions of the same vulnerability. Retain the version of the evidence that provides the most comprehensive support.

    Args:
        Findings: List of VulnerabilityFinding entries.
        Threshold: similarity threshold; default value is 0.75.

    Returns:
        The deduplicated list retains the order of first occurrence.
    """
    # Editor: Nyaecho
    # Date of modification: 2026-07-08
    # Reason for modification: V2 fix — imported from `config/finding_similarity` to eliminate the dependency from `report` to `agent`.
    from cyberclaw.config.finding_similarity import deduplicate_findings

    return deduplicate_findings(findings, threshold=threshold)


def extract_findings_section(content: str) -> Optional[str]:
    """Extract the vulnerability list section from the report.

    If no dedicated vulnerability list can be found, return None.
    """
    patterns = [
        r"(##\\s*Vulnerability list\\s*\\n[\\s\\S]*?)(?=##|\\Z)",
        r"(##\\s*Detailed findings\\s*\\n[\\s\\S]*?)(?=##|\\Z)",
        r"(##\s*Findings\s*\n[\s\S]*?)(?=##|\Z)",
    ]

    for pattern in patterns:
        match = re.search(pattern, content, re.IGNORECASE)
        if match:
            return match.group(1)

    return None


def remove_unverified_findings(content: str) -> str:
    """Remove unverified vulnerabilities from the report content.

    Vulnerabilities marked as [unverified] will be removed.
    """
    # Remove the vulnerability chapter marked [Not verified].
    pattern = re.compile(
        r"(###\\s*\\[[^\\]]*\\]\\s*[^\\n]*unverified[^\\n]*\\n[\\s\\S]*?)(?=###|\\Z)",
        re.IGNORECASE,
    )
    result = pattern.sub("", content)

    # Remove the row containing [Not verified].
    lines = result.split("\n")
    filtered_lines = []
    skip_section = False

    for line in lines:
        # Detection of unverified sections begins
        if "[Not verified]" in line and line.strip().startswith("###"):
            skip_section = True
            continue

        # End of the testing chapter
        if skip_section and line.startswith("##"):
            skip_section = False

        if not skip_section:
            filtered_lines.append(line)

    return "\n".join(filtered_lines)
