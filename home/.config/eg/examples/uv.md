# uv

Links

* https://docs.astral.sh/uv/

## Daily Use-Cases

Upgrade dependencies

    uv lock --upgrade && uv sync --all-groups --all-extras
    uv lock --upgrade-package <UPGRADE_PACKAGE>
    uv lock --upgrade-group dev
    uv lock

Test a project's lower-bound versions to ensure all supported dependencies actually pass.

    uv run --resolution lowest-direct --isolated pytest

## Projects

Create a new project, add dependencies, and run a command in its environment.

    uv init myproj && cd myproj
    uv add requests
    uv add --dev pytest ruff
    uv run pytest

Sync the environment with `uv.lock`, or update the lock file.

    uv sync
    uv lock --upgrade

Remove a dependency or show the dependency tree.

    uv remove requests
    uv tree

## Python Versions

List, install, and pin Python versions.

    uv python list
    uv python install 3.13
    uv python pin 3.13

## Virtual Environments

Create a venv and use the pip-compatible interface.

    uv venv
    uv sync
    uv pip install -r requirements.txt
    uv pip compile requirements.in -o requirements.txt

## Tools

Run a tool once without installing it, or install it permanently.

    uvx ruff check .
    uv tool install ruff
    uv tool list
    uv tool upgrade --all

## Scripts

Run a single-file script with inline dependencies.

    uv init --script tool.py
    uv add --script tool.py requests
    uv run tool.py

## Maintenance

Update uv itself and clean the cache.

    uv self update
    uv cache clean
