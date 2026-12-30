#!/usr/bin/env python3
"""Shared stdlib helpers for the kit's scaffolding scripts.

Holds the mechanical pieces shared by `apply_thread.py` and `scaffold.py`:
slug derivation and validation, strict YAML scalar quoting, calendar-date
checking, refuse-to-overwrite writes, and append-only `.gitignore` updates.
Domain validation stays in each caller.
"""

from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path

import appthread as at

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
YAML_START_INDICATORS = frozenset("-?:,[]{}&*!|>'\"%@`")


class ScaffoldError(Exception):
    """Input validation or scaffolding failure. Nothing is written."""


def slugify(*parts: str) -> str:
    raw = " ".join(parts).lower()
    return re.sub(r"[^a-z0-9]+", "-", raw).strip("-")


def validate_slug(raw: str, label: str = "--slug") -> str:
    slug = raw.strip()
    if not slug or not SLUG_RE.match(slug):
        raise ScaffoldError(
            f"invalid {label} {raw!r}: use lowercase letters, digits, and single hyphens."
        )
    return slug


def yaml_scalar(value: str) -> str:
    if value == "":
        return ""
    needs_quote = (
        value.strip() != value
        or ": " in value
        or value.endswith(":")
        or "#" in value
        or '"' in value
        or "'" in value
        or "\n" in value
        or "\r" in value
        or value[0] in YAML_START_INDICATORS
    )
    return json.dumps(value, ensure_ascii=False) if needs_quote else value


def single_line(text: str, label: str) -> str:
    cleaned = " ".join(text.split())
    if not cleaned:
        raise ScaffoldError(f"{label} cannot be empty.")
    return cleaned


def validate_date(raw: str | None) -> str:
    value = raw if raw is not None else dt.date.today().isoformat()
    try:
        return at.real_date(value)
    except at.ThreadFormatError as e:
        raise ScaffoldError(str(e)) from e


def write_new_file(path: Path, content: str) -> None:
    if path.exists():
        raise ScaffoldError(f"file already exists: {path}.")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def ensure_gitignore(
    path: Path,
    default_block: str,
    required_entries: tuple[str, ...],
) -> list[str]:
    """Create `.gitignore` or append only missing required lines.

    Returns the list of required entries that were added.
    """
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(default_block, encoding="utf-8")
        return list(required_entries)

    existing = path.read_text(encoding="utf-8")
    present = {
        ln.strip()
        for ln in existing.splitlines()
        if ln.strip() and not ln.lstrip().startswith("#")
    }
    missing = [entry for entry in required_entries if entry not in present]
    if not missing:
        return []

    prefix = "" if (not existing or existing.endswith("\n")) else "\n"
    path.write_text(existing + prefix + "\n".join(missing) + "\n", encoding="utf-8")
    return missing
