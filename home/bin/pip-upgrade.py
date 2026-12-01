#!/usr/bin/env -S uv run --script
# /// script
# dependencies = ["pip", "pip-upgrader"]
# ///
""" Upgrade project requirement pins using pip-upgrader in an isolated uv environment.

    Usage: pip-upgrade [requirements.txt | pyproject.toml] [--dry-run]
    Pass --help for all upstream options.
"""
import sys
from pip_upgrader.cli import main

if __name__ == "__main__":
    sys.exit(main())
