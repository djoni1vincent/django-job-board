# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project status

This repository is currently an empty scaffold: `pyproject.toml` and `uv.lock` exist, but no Django project has been created yet (no `manage.py`, no apps, no commits). The dependencies declared so far are `django` (>=6.0.7) and `django-stubs` (>=6.0.7), targeting Python 3.14 (see `.python-version`).

Until a Django project is bootstrapped, there is no app structure, no `settings.py`, and no tests to run. When the project is initialized, update this file with the actual app layout (which app owns models/views/services for job postings, applications, employers, etc.) and the real test/lint commands.

## Package manager

This project uses **uv**, not pip or bare `python`:

```bash
uv sync                       # install dependencies from uv.lock
uv add <package>               # add a new dependency
uv run python manage.py <cmd>  # once manage.py exists
uv run python -m pytest        # once tests exist
```

## Bootstrapping the Django project (once, when ready)

No `django-admin startproject` has been run yet. When starting the actual Django project, do it via `uv run django-admin startproject ...` so it uses the project's managed environment, and commit the result — the repo currently has no commit history.
