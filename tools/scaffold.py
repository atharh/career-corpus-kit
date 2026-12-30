#!/usr/bin/env python3
"""Scaffold corpus starter files, capability files, and story skeletons.

Three subcommands, each using the shared helpers in `scaffold_lib.py` and
validating against `corpus_status.py` before writing anything:

    python3 "${CLAUDE_PLUGIN_ROOT}/tools/scaffold.py" bootstrap [--root <repo-root>]
    python3 "${CLAUDE_PLUGIN_ROOT}/tools/scaffold.py" capability --name "PostgreSQL" [--cover postgres]
    python3 "${CLAUDE_PLUGIN_ROOT}/tools/scaffold.py" story --company tidewater --title "Batch cutover"
    python3 "${CLAUDE_PLUGIN_ROOT}/tools/scaffold.py" artifact --kind resume [--application <slug>]

Stdlib only. Exit codes: 0 success, 2 validation or existing-file error.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import appthread as at  # noqa: E402
import corpus_status as cs  # noqa: E402
from scaffold_lib import (  # noqa: E402
    ScaffoldError,
    ensure_gitignore,
    single_line,
    slugify,
    validate_date,
    validate_slug,
    write_new_file,
    yaml_scalar,
)

REQUIRED_GITIGNORE = ("_inbox/", "*.pdf", "*.docx", ".DS_Store")

BOOTSTRAP_GITIGNORE = """# Raw inbound — unvetted, and the most sensitive material here: an employer's
# take-home brief, a recruiter thread with other people's names and contact
# details, an old performance review. A queue to be drained into vetted story
# files, not storage. Matches at any depth, so it covers corpus/_inbox/ and
# every applications/<app>/_inbox/ alike.
#
# To keep one file deliberately:  git add -f <path>
_inbox/

# Rendered output. Working state while a draft is still moving, and it carries
# contact details in a form that's easy to mis-attach. Re-rendering gives you
# the document again, never the bytes you sent — PDF and DOCX writers stamp a
# creation time, so the same markdown builds differently every run.
#
# So force-add the one that went out, at the moment it freezes:
#   git add -f <what went out>
*.pdf
*.docx

.DS_Store
"""

STUB_PROFILE = """# Profile

"""

STUB_THROUGH_LINES = """# Through-lines

Cross-career patterns derived from vetted story files (`[THROUGH-LINES-FILE]`).
Each entry cites its backing stories and states where it does not hold.
"""

STUB_QUEUE = """# Extraction queue

Prioritized arcs to interview into vetted story files.
"""

STUB_LESSONS = """# LESSONS — personal calibrations for the career-corpus skills

The skills read this at session start and treat each entry as a rule for working with **this**
corpus, on equal footing with their built-in rules. Appended when a correction generalises.
Newest at the bottom. One lesson each. A rule that would still hold for someone else belongs
to the method, not this file.

A lesson leaves two ways, each on your explicit say-so, entry by entry. One that proves wrong is
struck in place, never rewritten — `~~<the entry>~~ retired YYYY-MM-DD: <one clause of why>` —
and is no longer applied. One the kit's method has since fully absorbed is deleted outright, once
nothing local remains in it (no calibration about you, no number you set, no recorded
divergence; trim the entry to that residue if any does) and no session still loads a kit version
without the rule.

---
"""


def _normalize_terms(raw_items: list[str] | None, label: str) -> list[str]:
    out: list[str] = []
    for raw in raw_items or []:
        term = raw.strip().lower()
        if not cs.TERM.match(term):
            raise ScaffoldError(
                f"invalid {label} {raw!r}: use one bare lowercase token (no spaces, quotes, or colons)."
            )
        if term not in out:
            out.append(term)
    return out


def _verify_term_key(content: str, key: str, path: Path) -> None:
    parts = at.split_frontmatter(content)
    if parts is None:
        raise ScaffoldError(f"generated {path.name} has no frontmatter block.")
    try:
        parsed = cs.term_list(parts[0], key, path)
    except cs.CorpusFormatError as e:
        raise ScaffoldError(f"generated {path.name} failed validation: {e}") from e
    if parsed is None:
        raise ScaffoldError(f"generated {path.name} is missing {key}:.")


def _yaml_list(key: str, items: list[str]) -> list[str]:
    if not items:
        return [f"{key}: []"]
    return [f"{key}:"] + [f"  - {item}" for item in items]


def cmd_bootstrap(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve() if args.root else Path.cwd()
    corpus = root / "corpus"
    (corpus / "_inbox").mkdir(parents=True, exist_ok=True)

    added = ensure_gitignore(root / ".gitignore", BOOTSTRAP_GITIGNORE, REQUIRED_GITIGNORE)
    if added:
        print(f"updated: {root / '.gitignore'} (added: {', '.join(added)})")
    else:
        print(f"kept: {root / '.gitignore'}")

    starters = (
        ("profile.md", STUB_PROFILE),
        ("through-lines.md", STUB_THROUGH_LINES),
        ("QUEUE.md", STUB_QUEUE),
        ("LESSONS.md", STUB_LESSONS),
    )
    for name, body in starters:
        target = corpus / name
        if target.exists():
            print(f"kept: {target}")
        else:
            write_new_file(target, body)
            print(f"created: {target}")
    print(f"ready: {corpus / '_inbox'}")
    return 0


def cmd_capability(args: argparse.Namespace) -> int:
    name = single_line(args.name, "--name")
    date = validate_date(args.date)
    if args.slug is not None:
        slug = validate_slug(args.slug)
    else:
        slug = validate_slug(slugify(name), label="--name")

    covers = _normalize_terms(args.cover, "--cover") or [slug]
    question = single_line(args.question, "--question") if args.question else ""

    fm_lines = [
        "---",
        f"title: {yaml_scalar(f'{name} — what they can actually be asked about')}",
        f"kind: {yaml_scalar('capability file — one technology, whole career.')}",
        *_yaml_list("covers", covers),
        f"status: opened {date}",
        f"answers_the_question: {yaml_scalar(question)}" if question else "answers_the_question:",
        f"owns_no_facts: {yaml_scalar('Derived index ([OWNS-NO-FACTS]). Every fact cites the story file that owns it.')}",
        "sources: []",
        "---",
        "",
        "## The answer, in the shape they'd say it",
        "",
        "## Beat:",
        "",
        "## The noes — what makes the rest credible",
        "",
        "## Contradictions held — not resolved here",
        "",
        "## Gaps — the interview queue",
        "",
    ]
    content = "\n".join(fm_lines)
    root = Path(args.root).resolve() if args.root else Path.cwd()
    target = root / "corpus" / "capabilities" / f"{slug}.md"
    _verify_term_key(content, "covers", target)
    write_new_file(target, content)
    print(target)
    return 0


def cmd_story(args: argparse.Namespace) -> int:
    raw_company = args.company.strip()
    if raw_company in cs.EXCLUDED_DIRS:
        raise ScaffoldError(
            f"--company cannot be reserved folder {raw_company!r}."
        )
    company = validate_slug(raw_company, label="--company")
    if company in cs.EXCLUDED_DIRS:
        raise ScaffoldError(f"--company cannot be reserved folder {company!r}.")

    title = single_line(args.title, "--title")
    if args.slug is not None:
        slug = validate_slug(args.slug)
    else:
        slug = validate_slug(slugify(title), label="--title")

    excluded_names_lower = {n.lower() for n in cs.EXCLUDED_NAMES}
    if f"{slug}.md".lower() in excluded_names_lower:
        raise ScaffoldError(
            f"story slug {slug!r} collides with reserved corpus filename {slug}.md."
        )

    _ = validate_date(args.date)
    role = single_line(args.role, "--role") if args.role else ""
    period = single_line(args.period, "--period") if args.period else "?"
    technologies = _normalize_terms(args.tech, "--tech")

    fm_lines = [
        "---",
        f"title: {yaml_scalar(title)}",
        f"company: {yaml_scalar(company)}",
        f"role: {yaml_scalar(role)}" if role else "role:",
        "authorship: []",
        f"period: {yaml_scalar(period)}",
        "status: seed",
        "related: []",
        *_yaml_list("technologies", technologies),
        "facts_vetted: []",
        "facts_disputed: []",
        "facts_unvetted: []",
        "sources: []",
        "---",
        "",
        "## Setup",
        "",
        "## Outcome",
        "",
        "## What it cost",
        "",
        "## What I'd do differently",
        "",
        "## Judgment",
        "",
        "## Gaps — the interview queue",
        "",
    ]
    content = "\n".join(fm_lines)
    root = Path(args.root).resolve() if args.root else Path.cwd()
    target = root / "corpus" / company / f"{slug}.md"
    _verify_term_key(content, "technologies", target)
    write_new_file(target, content)
    print(target)
    return 0


def _detect_corpus_pin(root: Path, explicit: str | None) -> str:
    if explicit is not None:
        pin = explicit.strip()
        if not pin or any(ch.isspace() for ch in pin):
            raise ScaffoldError(f"invalid --corpus-pin {explicit!r}: must be non-empty with no spaces.")
        return pin
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "--short", "HEAD"],
            capture_output=True, text=True, timeout=15,
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    return proc.stdout.strip() if proc.returncode == 0 else ""


def _validate_source(root: Path, raw_src: str) -> str:
    src = raw_src.strip()
    if not src:
        raise ScaffoldError("--source cannot be empty.")
    rel = Path(src)
    if rel.is_absolute() or ".." in rel.parts:
        raise ScaffoldError(f"--source must be repo-relative without '..': {src!r}.")
    if "_inbox" in rel.parts:
        raise ScaffoldError(f"--source cannot cite unvetted _inbox/ path: {src!r}.")
    if "benchmarks" in rel.parts:
        raise ScaffoldError(f"--source cannot cite quarantined benchmarks/ path: {src!r}.")
    if not (root / rel).exists():
        raise ScaffoldError(f"--source path does not exist under {root}: {src!r}.")
    return src


def cmd_artifact(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve() if args.root else Path.cwd()
    kind = args.kind
    date = validate_date(args.date)
    corpus_pin = _detect_corpus_pin(root, args.corpus_pin)

    if args.application and args.family:
        raise ScaffoldError("pass either --application (tailored) or --family (baseline), not both.")

    sources: list[str] = []
    for raw_src in args.source or []:
        validated = _validate_source(root, raw_src)
        if validated not in sources:
            sources.append(validated)

    app_slug: str | None = None
    if args.application is not None:
        app_slug = validate_slug(args.application, label="--application")
        app_folder = root / "applications" / app_slug
        if not (app_folder / "application.md").is_file():
            raise ScaffoldError(f"no application.md found at {app_folder / 'application.md'}.")
        lifecycle = "in-flight"
        target = app_folder / f"{kind}.md"
        jd_rel = f"applications/{app_slug}/jd.md"
        if (root / jd_rel).is_file() and jd_rel not in sources:
            sources.append(jd_rel)
    else:
        lifecycle = "baseline"
        if kind == "cover-letter":
            if not args.family:
                raise ScaffoldError("baseline cover-letter requires --family <role-family-slug>.")
            family = validate_slug(args.family, label="--family")
            target = root / f"cover-letter-{family}.md"
        elif args.family is not None:
            family = validate_slug(args.family, label="--family")
            target = root / f"resume-{family}.md"
        else:
            target = root / "resume.md"

    fm_lines = [
        "---",
        f"artifact: {kind}",
    ]
    if app_slug is not None:
        fm_lines.append(f"application: {app_slug}")
    fm_lines.extend([
        f"lifecycle: {lifecycle}",
        f"generated: {date}",
        f"corpus_pin: {corpus_pin}" if corpus_pin else "corpus_pin:",
        *_yaml_list("sources", sources),
        "---",
    ])

    if kind == "resume":
        body = "\n\n## Experience\n\n## Education\n"
    else:
        body = "\nDear hiring team,\n"

    content = "\n".join(fm_lines) + body
    if at.lifecycle_of(content) not in at.LIFECYCLES:
        raise ScaffoldError(f"generated {target.name} has invalid lifecycle.")
    write_new_file(target, content)
    print(target)
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description="Scaffold corpus starter layout, capability files, and story skeletons."
    )
    sub = ap.add_subparsers(dest="command", required=True)

    p_boot = sub.add_parser("bootstrap", help="Create missing .gitignore lines, corpus/_inbox/, and starter stubs.")
    p_boot.add_argument("--root", default=None, help="Corpus repo root (defaults to cwd).")

    p_cap = sub.add_parser("capability", help="Create corpus/capabilities/<slug>.md.")
    p_cap.add_argument("--name", required=True, help="Technology name (e.g. PostgreSQL).")
    p_cap.add_argument("--slug", default=None, help="Explicit kebab-case filename slug.")
    p_cap.add_argument("--cover", action="append", default=None, help="Covered term or alias (repeatable).")
    p_cap.add_argument("--question", default=None, help="Question this capability file answers.")
    p_cap.add_argument("--date", default=None, help="Opened date in YYYY-MM-DD (defaults to today).")
    p_cap.add_argument("--root", default=None, help="Corpus repo root (defaults to cwd).")

    p_story = sub.add_parser("story", help="Create corpus/<company>/<slug>.md.")
    p_story.add_argument("--company", required=True, help="Company folder slug (or personal-projects).")
    p_story.add_argument("--title", required=True, help="Arc title.")
    p_story.add_argument("--slug", default=None, help="Explicit kebab-case filename slug.")
    p_story.add_argument("--role", default=None, help="Role held during this arc.")
    p_story.add_argument("--period", default=None, help="Period known (defaults to '?').")
    p_story.add_argument("--tech", action="append", default=None, help="Declared technology token (repeatable).")
    p_story.add_argument("--date", default=None, help="Reference date in YYYY-MM-DD (defaults to today).")
    p_story.add_argument("--root", default=None, help="Corpus repo root (defaults to cwd).")

    p_art = sub.add_parser("artifact", help="Create a tailored or baseline resume or cover-letter skeleton.")
    p_art.add_argument("--kind", required=True, choices=("resume", "cover-letter"), help="Artifact kind.")
    p_art.add_argument("--application", default=None, help="Application slug for a tailored artifact.")
    p_art.add_argument("--family", default=None, help="Role-family slug for a baseline artifact.")
    p_art.add_argument("--source", action="append", default=None, help="Repo-relative source file (repeatable).")
    p_art.add_argument("--corpus-pin", default=None, help="Corpus commit SHA (defaults to git HEAD).")
    p_art.add_argument("--date", default=None, help="Generated date in YYYY-MM-DD (defaults to today).")
    p_art.add_argument("--root", default=None, help="Corpus repo root (defaults to cwd).")

    return ap


def main(argv: list[str]) -> int:
    ap = build_parser()
    args = ap.parse_args(argv)
    try:
        if args.command == "bootstrap":
            return cmd_bootstrap(args)
        if args.command == "capability":
            return cmd_capability(args)
        if args.command == "story":
            return cmd_story(args)
        if args.command == "artifact":
            return cmd_artifact(args)
    except ScaffoldError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    ap.error(f"unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
