#!/usr/bin/env python3
"""Refuse an Edit or Write to a frozen artifact — the plugin's PreToolUse hook.

A `lifecycle: submitted` artifact is frozen evidence of what a reader saw
(`interview`'s `[MARK-DONT-FIX]`): superseded, never rewritten. Stated only as a
rule, the freeze holds exactly as long as every session remembers it. This makes
the Edit and Write tools refuse instead.

It keys on the file's own frontmatter, never its folder, so a sent thread's
`fit.md` and prep pack stay writable. It reads the file as it is on disk, so the
edit that sets `submitted` passes and every edit after it is refused. It reads
`lifecycle:` with the parser every other tool uses, so the hook cannot disagree
with the status checker about what is frozen.

What it cannot see: a write made through a shell command, a rename, a delete.
The optional pre-commit gate in `skills/apply/SENT.md` covers those.

Reads the hook payload on stdin. Exit 2 refuses the call, with the reason on
stderr for the model; exit 0 lets it through. Anything it cannot read lets the
call through, because a guard that fails closed on its own bug blocks every
edit in the repo.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import appthread as at  # noqa: E402


def main() -> int:
    try:
        payload = json.load(sys.stdin)
        path = Path(payload["tool_input"]["file_path"])
        text = path.read_text()
    except (ValueError, KeyError, TypeError, OSError, UnicodeDecodeError):
        return 0
    if at.lifecycle_of(text) != "submitted":
        return 0
    print(
        f"{path} is `lifecycle: submitted`: frozen evidence of what a reader saw, so it is "
        "superseded and never rewritten (interview's [MARK-DONT-FIX]). Render a new artifact "
        "instead. If it was frozen by mistake, the user changes the field by hand.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
