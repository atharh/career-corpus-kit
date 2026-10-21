#!/usr/bin/env python3
"""Refuse an edit to what a frozen artifact's reader saw — the plugin's PreToolUse hook.

A `lifecycle: submitted` artifact is frozen evidence of what a reader saw
(`interview`'s `[MARK-DONT-FIX]`): superseded, never rewritten. Stated only as a
rule, the freeze holds exactly as long as every session remembers it. This makes
Edit, Write and MultiEdit refuse instead.

What is frozen is the body, because that is what the reader saw; the frontmatter
is repository-only and never reaches one. So an edit that leaves the body as it
is and keeps `lifecycle: submitted` goes through — that is how a `submitted:`
block or its `sha256` gets recorded after the freeze, which `application_status`
asks for. Changing the body, or the lifecycle away from `submitted`, is refused.

It keys on the file's own frontmatter, never its folder, so a sent thread's
`fit.md` and prep pack stay writable. It reads the file as it is on disk, so the
edit that sets `submitted` passes. It reads `lifecycle:` with the parser every
other tool uses, so the hook cannot disagree with the status checker about what
is frozen.

What it cannot see: a write made through a shell command, a rename, a delete.
`skills/apply/SENT.md` describes a git pre-commit check that would, which the
user installs; the plugin cannot.

Reads the hook payload on stdin. Exit 2 refuses the call, with the reason on
stderr for the model; exit 0 lets it through. A payload or file it cannot read
lets the call through, because a guard that fails closed on its own bug blocks
every edit in the repo.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import appthread as at  # noqa: E402


def replace(text: str, edit: dict) -> str:
    old, new = edit["old_string"], edit["new_string"]
    return text.replace(old, new) if edit.get("replace_all") else text.replace(old, new, 1)


def after(tool: str, tool_input: dict, text: str) -> str:
    """The file as the call would leave it."""
    if tool == "Write":
        return tool_input["content"]
    if tool == "MultiEdit":
        for edit in tool_input["edits"]:
            text = replace(text, edit)
        return text
    return replace(text, tool_input)


def body(text: str) -> str | None:
    parts = at.split_frontmatter(text)
    return None if parts is None else parts[1]


def main() -> int:
    try:
        payload = json.load(sys.stdin)
        tool_input = payload["tool_input"]
        path = Path(tool_input["file_path"])
        # Every Edit in every repo the plugin is enabled in passes through here,
        # so a file that cannot open with frontmatter is let go unread.
        with path.open(encoding="utf-8") as f:
            if f.readline().rstrip() != "---":
                return 0
        text = path.read_text(encoding="utf-8")
    except (ValueError, KeyError, TypeError, OSError, UnicodeDecodeError):
        return 0
    if at.lifecycle_of(text) != "submitted":
        return 0
    try:
        new = after(payload.get("tool_name", "Edit"), tool_input, text)
    except (KeyError, TypeError):
        new = None
    if new is not None and at.lifecycle_of(new) == "submitted" and body(new) == body(text):
        return 0
    print(
        f"{path} is `lifecycle: submitted`: its body is frozen evidence of what a reader saw, so "
        "it is superseded and never rewritten (interview's [MARK-DONT-FIX]). Render a new "
        "artifact instead. The frontmatter can still take a pin; if the file was frozen by "
        "mistake, the user changes the field by hand.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
