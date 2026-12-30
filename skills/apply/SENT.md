# Apply — the sent stage

Read at stage 4 of [SKILL.md](SKILL.md), before writing the `sent` event, and whenever a check reports on a `sent:` block, a `lifecycle:` value, or a pin. `[PIN-THE-INPUTS]` lives in SKILL.md.

## Rules specific to the sent stage

**A pin is a fingerprint, not a copy — so keep the copy.** `[PIN-NOT-ARCHIVE]` A `sha256` verifies whether a file you still hold matches what went out; it never recovers lost bytes, and PDF/DOCX writers usually cannot be rebuilt identically. Run `git add -f <what went out>` at freeze (the `sent` event, when `lifecycle:` becomes `submitted`), never before freeze. This covers kit-generated files from committed source only; inbound binaries never qualify (`[FOLDER-IS-SENSITIVE]`), and leave `.gitignore` alone. Keep `sha256` for bytes that genuinely cannot be tracked (sent from another machine, portal upload with no copy, or user opts out — warn that opting out makes the sent bytes unrecoverable). Never pin a hash inside the file it hashes — hash a separate file or delimited block, or record the commit instead.

**Record which files the employer actually received.** `[SENT-NAMES-WHAT-WENT]` `sent:` names them; ask for the list and never infer it from the folder. There is no fourth `lifecycle:` value for *prepared and not sent* (it is absence from `artifacts:` and `pasted:`). Use `pasted:` for folder Markdown files whose text went into a web form rather than as an uploaded binary; they require `lifecycle: submitted` without requiring a tracked sibling PDF or DOCX. Two paired invariants apply: every file in `artifacts:` or `pasted:` carries `lifecycle: submitted`, and nothing outside them does. Use `baselines:` for sent files living outside the folder; baselines are never set to `lifecycle: submitted`, and one `baseline_pin` repo commit covers all of them (`git show <pin>:<path>`), never per-file pins.

## Enforcing the freeze

`tools/freeze_guard.py` (PreToolUse hook) blocks Edit, Write, or MultiEdit changes to the body of any file with `lifecycle: submitted` or changes moving `lifecycle:` off `submitted`. Frontmatter (such as `submitted:` and `sha256`) stays writable. The hook reads the field on disk, not the folder, so `fit.md` and prep packs stay writable and the edit setting `submitted` goes through. When it refuses, render a new artifact; the user unfreezes mistakes by hand.

The hook cannot catch shell commands, renames, or deletes. A git pre-commit gate covers those; a plugin cannot install one, so it is the user's to add: read each file's freeze from `HEAD` (not the staged copy) via `lifecycle_of` in `tools/appthread.py`, and treat a rename or delete of a frozen file as a change.
