#!/usr/bin/env python3
"""Scaffold an application thread folder and append validated events.

Deterministic helper for the `apply` skill: creates `applications/<slug>/` with
`application.md`, `jd.md`, and `_inbox/` from the kit's schema, and appends
events to both `events:` and `## Log` without rewriting existing lines.

    python3 "${CLAUDE_PLUGIN_ROOT}/tools/apply_thread.py" open \\
      --company "Acme Corp" --role "Staff Engineer" [--posting-file posting.txt]

    python3 "${CLAUDE_PLUGIN_ROOT}/tools/apply_thread.py" event acme-corp-staff-engineer sent \\
      --note "Sent via careers portal." --sent-artifact resume.md

Stdlib only. Exit codes: 0 success, 2 usage, validation, or format error.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import appthread as at  # noqa: E402
from application_status import hash_pinned  # noqa: E402

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LOG_HEADING = re.compile(r"^## Log[ \t]*$")
NEXT_H2 = re.compile(r"^## ")
YAML_START_INDICATORS = frozenset("-?:,[]{}&*!|>'\"%@`")

BEGIN_MARKER = "<!-- BEGIN VERBATIM POSTING -->"
END_MARKER = "<!-- END VERBATIM POSTING -->"


class ThreadActionError(Exception):
    """Input validation or thread format failure. Nothing is written."""


def slugify(company: str, role: str) -> str:
    raw = f"{company} {role}".lower()
    return re.sub(r"[^a-z0-9]+", "-", raw).strip("-")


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


def _single_line(text: str, label: str) -> str:
    cleaned = " ".join(text.split())
    if not cleaned:
        raise ThreadActionError(f"{label} cannot be empty.")
    return cleaned


def _validate_date(raw: str | None) -> str:
    value = raw if raw is not None else dt.date.today().isoformat()
    try:
        return at.real_date(value)
    except at.ThreadFormatError as e:
        raise ThreadActionError(str(e)) from e


def _render_application(
    company: str,
    role: str,
    opened: str,
    found_via: str,
    has_posting: bool,
    note: str,
) -> str:
    state_line = (
        "Posting captured. Waiting on fit check. Next move: user."
        if has_posting
        else "Waiting on posting capture and fit check. Next move: user."
    )
    found_part = f" {yaml_scalar(found_via)}" if found_via else ""
    lines = [
        "---",
        f"company: {yaml_scalar(company)}",
        f"role: {yaml_scalar(role)}",
        f"opened: {opened}",
        f"found_via:{found_part}",
        "events:",
        f"  - {opened} opened",
        "---",
        "",
        f"# {company} — {role}",
        "",
        state_line,
        "",
        "## Log",
        "",
        f"- {opened} — **opened** — {note}",
        "",
        "## Open questions",
        "",
    ]
    return "\n".join(lines)


def _render_jd(
    company: str,
    role: str,
    captured: str,
    source_url: str,
    capture_method: str,
    posting_text: str | None,
) -> str:
    url_part = f" {yaml_scalar(source_url)}" if source_url else ""
    method_part = f" {yaml_scalar(capture_method)}" if capture_method else ""
    head = [
        "---",
        f"source_url:{url_part}",
        f"captured: {captured}",
        f"capture_method:{method_part}",
        "---",
        "",
        f"# {role} — {company}",
        "",
        BEGIN_MARKER,
        "",
    ]
    if posting_text is not None:
        trimmed = posting_text.rstrip("\n")
        if trimmed:
            head.extend([trimmed, ""])
    head.append(END_MARKER)
    return "\n".join(head) + "\n"


def _verify_frontmatter(fm_lines: list[str]) -> None:
    try:
        at.parse_events(fm_lines)
        at.parse_sent(fm_lines)
    except at.ThreadFormatError as e:
        raise ThreadActionError(f"generated frontmatter failed verification: {e}") from e


def cmd_open(args: argparse.Namespace) -> int:
    company = _single_line(args.company, "--company")
    role = _single_line(args.role, "--role")
    opened = _validate_date(args.date)
    found_via = " ".join(args.found_via.split()) if args.found_via else ""

    if args.slug is not None:
        slug = args.slug.strip()
        if not SLUG_RE.match(slug):
            raise ThreadActionError(
                f"invalid --slug {args.slug!r}: use lowercase letters, digits, and single hyphens."
            )
    else:
        slug = slugify(company, role)
        if not slug or not SLUG_RE.match(slug):
            raise ThreadActionError(
                f"could not derive a valid kebab-case slug from {company!r} and {role!r}; pass --slug."
            )

    root = Path(args.root).resolve() if args.root else Path.cwd()
    folder = root / "applications" / slug
    if folder.exists():
        raise ThreadActionError(
            f"application folder already exists: {folder}. Use `event` to update an existing thread."
        )

    posting_text: str | None = None
    if args.posting_file:
        posting_path = Path(args.posting_file)
        if not posting_path.is_file():
            raise ThreadActionError(f"--posting-file does not exist: {posting_path}")
        posting_text = posting_path.read_text()

    if args.url is not None:
        source_url = " ".join(args.url.split())
    elif posting_text is not None:
        source_url = "none — pasted text"
    else:
        source_url = ""

    if args.capture_method is not None:
        capture_method = " ".join(args.capture_method.split())
    elif posting_text is not None:
        capture_method = "pasted by the user"
    else:
        capture_method = ""

    if args.note is not None:
        note = _single_line(args.note, "--note")
    elif found_via:
        note = f"folder opened from {found_via}."
    else:
        note = "folder opened."

    app_text = _render_application(company, role, opened, found_via, posting_text is not None, note)
    parts = at.split_frontmatter(app_text)
    if parts is None:
        raise ThreadActionError("generated application.md has no frontmatter block.")
    _verify_frontmatter(parts[0])

    jd_text = _render_jd(company, role, opened, source_url, capture_method, posting_text)

    (folder / "_inbox").mkdir(parents=True)
    (folder / "application.md").write_text(app_text)
    (folder / "jd.md").write_text(jd_text)
    print(folder)
    return 0


def _resolve_thread(target: str, root_arg: str | None) -> Path:
    candidate = Path(target)
    if candidate.is_dir() and (candidate / "application.md").is_file():
        return candidate.resolve()
    root = Path(root_arg).resolve() if root_arg else Path.cwd()
    folder = root / "applications" / target
    if not (folder / "application.md").is_file():
        raise ThreadActionError(
            f"no application.md found for {target!r} (checked {candidate} and {folder})."
        )
    return folder.resolve()


def _validate_sent_artifact(folder: Path, raw_name: str) -> str:
    name = raw_name.strip()
    if not name:
        raise ThreadActionError("--sent-artifact cannot be empty.")
    rel = Path(name)
    if rel.is_absolute() or ".." in rel.parts:
        raise ThreadActionError(
            f"--sent-artifact must be a folder-relative path without '..': {name!r}."
        )
    target = folder / rel
    if target.is_file():
        return name
    if name.endswith((".pdf", ".docx")):
        sibling = target.with_suffix(".md")
        if sibling.is_file() and hash_pinned(sibling):
            return name
    raise ThreadActionError(
        f"--sent-artifact {name!r} does not exist in {folder}"
        " (and has no hash-pinned Markdown sibling)."
    )


def _insert_frontmatter_updates(
    fm_lines: list[str],
    date: str,
    event_name: str,
    sent_block: list[str] | None,
) -> list[str]:
    start = None
    for i, raw in enumerate(fm_lines):
        if at.strip_comment(raw) == "events:":
            start = i
            break
    if start is None:
        raise ThreadActionError("application.md has no events: block (thread is unmigrated).")

    end = start + 1
    while end < len(fm_lines) and not at.TOP_KEY.match(fm_lines[end]):
        end += 1

    insert_at = end
    while insert_at > start + 1 and not fm_lines[insert_at - 1].strip():
        insert_at -= 1

    updated = list(fm_lines)
    updated.insert(insert_at, f"  - {date} {event_name}")
    if sent_block is not None:
        sent_pos = insert_at + 1
        for offset, line in enumerate(sent_block):
            updated.insert(sent_pos + offset, line)
    return updated


def _append_log_entry(body: str, entry: str) -> str:
    lines = body.replace("\r", "").split("\n")
    log_idx = next((i for i, ln in enumerate(lines) if LOG_HEADING.match(ln)), None)
    if log_idx is None:
        raise ThreadActionError("application.md has no `## Log` heading.")

    sec_end = len(lines)
    for i in range(log_idx + 1, len(lines)):
        if NEXT_H2.match(lines[i]):
            sec_end = i
            break

    insert_at = sec_end
    while insert_at > log_idx + 1 and not lines[insert_at - 1].strip():
        insert_at -= 1

    prev = lines[insert_at - 1]
    to_insert: list[str] = []
    if insert_at == log_idx + 1 or not prev.startswith("- "):
        to_insert.append("")
    to_insert.append(entry)
    if sec_end < len(lines) and (insert_at == sec_end or lines[insert_at].strip() != ""):
        to_insert.append("")

    updated = lines[:insert_at] + to_insert + lines[insert_at:]
    text = "\n".join(updated)
    return text if text.endswith("\n") else text + "\n"


def cmd_event(args: argparse.Namespace) -> int:
    folder = _resolve_thread(args.thread, args.root)
    event_name = args.event_name.strip()
    if event_name not in at.EVENTS:
        raise ThreadActionError(
            f"unknown event {event_name!r}; expected one of: {', '.join(at.EVENTS)}."
        )
    date = _validate_date(args.date)
    note = _single_line(args.note, "--note")

    sent_artifacts_raw = args.sent_artifact or []
    sent_baselines_raw = args.sent_baseline or []
    baseline_pin = args.baseline_pin.strip() if args.baseline_pin is not None else None

    if event_name != "sent" and (sent_artifacts_raw or sent_baselines_raw or baseline_pin is not None):
        raise ThreadActionError(
            "--sent-artifact, --sent-baseline, and --baseline-pin are only valid for the `sent` event."
        )

    app_path = folder / "application.md"
    raw_text = app_path.read_text()
    parts = at.split_frontmatter(raw_text)
    if parts is None:
        raise ThreadActionError(f"{app_path} has no frontmatter block.")
    fm_lines, body = parts

    if at.block(fm_lines, "events") is None:
        raise ThreadActionError(f"{app_path} has no events: block (thread is unmigrated).")
    try:
        existing_events = at.parse_events(fm_lines)
    except at.ThreadFormatError as e:
        raise ThreadActionError(f"{app_path} events: unreadable: {e}") from e

    if existing_events:
        latest = max(d for d, _ in existing_events)
        if date < latest:
            raise ThreadActionError(
                f"date {date} is earlier than the latest recorded event ({latest})."
            )

    sent_block: list[str] | None = None
    if event_name == "sent":
        if at.block(fm_lines, "sent") is not None:
            raise ThreadActionError(f"{app_path} already has a sent: block.")
        if not sent_artifacts_raw and not sent_baselines_raw:
            raise ThreadActionError(
                "the `sent` event requires at least one --sent-artifact or --sent-baseline."
            )
        sent_artifacts = [_validate_sent_artifact(folder, a) for a in sent_artifacts_raw]
        sent_baselines = [_single_line(b, "--sent-baseline") for b in sent_baselines_raw]
        if baseline_pin is not None:
            if not sent_baselines:
                raise ThreadActionError("--baseline-pin requires at least one --sent-baseline.")
            if not baseline_pin or any(ch.isspace() for ch in baseline_pin):
                raise ThreadActionError(f"invalid --baseline-pin {args.baseline_pin!r}.")

        sent_block = ["sent:", f"  date: {date}"]
        if sent_artifacts:
            sent_block.append("  artifacts:")
            for item in sent_artifacts:
                sent_block.append(f"    - {item}")
        else:
            sent_block.append("  artifacts: []")
        if sent_baselines:
            sent_block.append("  baselines:")
            for item in sent_baselines:
                sent_block.append(f"    - {item}")
        if baseline_pin is not None:
            sent_block.append(f"  baseline_pin: {baseline_pin}")

    new_fm = _insert_frontmatter_updates(fm_lines, date, event_name, sent_block)
    _verify_frontmatter(new_fm)

    new_body = _append_log_entry(body, f"- {date} — **{event_name}** — {note}")
    output = "---\n" + "\n".join(new_fm) + "\n---\n" + new_body
    app_path.write_text(output)
    print(app_path)
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description="Scaffold application threads and append validated events."
    )
    sub = ap.add_subparsers(dest="command", required=True)

    p_open = sub.add_parser("open", help="Create applications/<slug>/ with application.md, jd.md, and _inbox/.")
    p_open.add_argument("--company", required=True, help="Company name as the posting names it.")
    p_open.add_argument("--role", required=True, help="Role title as the posting titles it.")
    p_open.add_argument("--slug", default=None, help="Explicit kebab-case folder name.")
    p_open.add_argument("--found-via", default=None, help="How the role was found.")
    p_open.add_argument("--url", default=None, help="Posting URL.")
    p_open.add_argument("--capture-method", default=None, help="How jd.md text was captured.")
    p_open.add_argument("--posting-file", default=None, help="Path to verbatim posting text file.")
    p_open.add_argument("--date", default=None, help="Opened date in YYYY-MM-DD (defaults to today).")
    p_open.add_argument("--note", default=None, help="Single-line note for the opened log entry.")
    p_open.add_argument("--root", default=None, help="Corpus repo root (defaults to cwd).")

    p_ev = sub.add_parser("event", help="Append a validated event to events: and ## Log.")
    p_ev.add_argument("thread", help="Application slug or path to an existing thread folder.")
    p_ev.add_argument("event_name", help="Event name from appthread.EVENTS.")
    p_ev.add_argument("--note", required=True, help="Single-line note for the ## Log entry.")
    p_ev.add_argument("--date", default=None, help="Event date in YYYY-MM-DD (defaults to today).")
    p_ev.add_argument("--sent-artifact", action="append", default=None, help="Folder-relative sent file.")
    p_ev.add_argument("--sent-baseline", action="append", default=None, help="Repo-relative sent baseline.")
    p_ev.add_argument("--baseline-pin", default=None, help="Commit SHA covering --sent-baseline entries.")
    p_ev.add_argument("--root", default=None, help="Corpus repo root (defaults to cwd).")

    return ap


def main(argv: list[str]) -> int:
    ap = build_parser()
    args = ap.parse_args(argv)
    try:
        if args.command == "open":
            return cmd_open(args)
        if args.command == "event":
            return cmd_event(args)
    except ThreadActionError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    ap.error(f"unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
