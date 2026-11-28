"""Web UI backend package for CyberClaw."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

__all__ = ["__version__"]

try:
    __version__ = version("cyberclaw")
except PackageNotFoundError:
    __version__ = "0.1.0"
