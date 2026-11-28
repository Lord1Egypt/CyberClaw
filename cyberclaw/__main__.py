"""Module entry point so ``python -m cyberclaw`` works.

The Rust ratatui TUI (``tui/``) spawns the Python core via
``python -m cyberclaw``; without this file that invocation fails with
"``No module named cyberclaw.__main__``". Keep this in sync with the
console script entry point (``cyberclaw.cli.main:app`` in pyproject.toml).
"""

from cyberclaw.cli.main import app

if __name__ == "__main__":
    app()
