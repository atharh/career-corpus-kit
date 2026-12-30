#!/usr/bin/env python3
"""Check rendered Markdown artifacts against corpus constraints and sources.

Reads barred phrases from vetted corpus files (`_inbox/` excluded at any depth):

  1. Explicit `never_render:` frontmatter lists (inline `[a, "b c"]` or block
     `- phrase` items).
  2. Double-quoted spans appearing after `never` on any line inside a `⚠️`
     paragraph or any line saying `never render` / `never rendered`. Allowed
     phrases written *before* `never` (such as `"deploys to Kubernetes"`) are
     intentionally skipped.

Checks each target artifact for:

  - Valid closing frontmatter when line 1 is `---`.
  - Every `sources:` path exists under the repo root and does not point into
    `_inbox/` or `benchmarks/`.
  - Body text contains none of the collected barred phrases (case-insensitive,
    word-boundary matched). Frontmatter is excluded from phrase scanning so
    provenance notes naming a refused claim do not false-positive.
  - Cover-letter body word count printed as information only (never a failure).

    python3 "${CLAUDE_PLUGIN_ROOT}/tools/check_render.py" <artifact.md> [...] [--root <repo-root>]

Exit codes: 0 clean, 1 findings reported, 2 usage or unreadable format error.
Stdlib only.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import appthread as at  # noqa: E402
import corpus_status as cs  # noqa: E402

INLINE_LIST = re.compile(r"^\[(.*)\]$")
KEY_LINE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):(.*)$")
BLOCK_ITEM = re.compile(r"^(\s*)-\s*(\S.*)$")
NEVER_WORD = re.compile(r"\bnever\b", re.I)
NEVER_RENDER_PROSE = re.compile(r"\bnever\s+render(?:ed)?\b", re.I)
DQUOTED = re.compile(r'"([^"]{2,120})"')
QUOTED_ANY = re.compile(r'["\']([^"\']{2,80})["\']')
ANACHRONISM_ARROW = re.compile(r'["\']([^"\']{2,80})["\'](?:\*\*)?\s*(?:->|→)')
ANACHRONISM_IS_NOT = re.compile(r'["\']([^"\']{2,80})["\'](?:\*\*)?\s+is\s+not\b', re.I)
ANACHRONISM_OLD_KEY = re.compile(r"^\s*(?:-\s*)?old:\s*(.+)$")
PLACEHOLDER_RE = re.compile(r"^<.*>$")


class RenderFormatError(Exception):
    """A corpus or artifact frontmatter block could not be read."""


@dataclass(frozen=True)
class BarredPhrase:
    phrase: str
    source: str
    line: int


def _unquote(value: str) -> str:
    s = value.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in ("'", '"'):
        return s[1:-1].strip()
    return s


def _split_inline_items(raw: str, path: Path) -> list[str]:
    """Split a bracketed inline list on commas outside quotes."""
    items: list[str] = []
    buf: list[str] = []
    quote: str | None = None
    for ch in raw:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
        elif ch in ("'", '"'):
            quote = ch
            buf.append(ch)
        elif ch == ",":
            tok = "".join(buf).strip()
            if tok:
                items.append(_unquote(tok))
            buf = []
        else:
            buf.append(ch)
    if quote is not None:
        raise RenderFormatError(f"{path}: unclosed quote in never_render: list")
    tail = "".join(buf).strip()
    if tail:
        items.append(_unquote(tail))
    return items


def _frontmatter_list(fm_lines: list[str], key: str, path: Path) -> list[tuple[str, int]]:
    """Read `key:` list items as (value, 1-based line number) allowing quoted phrases."""
    for idx, raw in enumerate(fm_lines, start=2):
        stripped = at.strip_comment(raw)
        m = KEY_LINE.match(stripped)
        if not m or m.group(1) != key:
            continue
        rest = m.group(2).strip()
        if not rest:
            break
        inline = INLINE_LIST.match(rest)
        if not inline:
            raise RenderFormatError(f"{path}:{idx}: {key}: {rest!r} is a scalar, not a list")
        return [(item, idx) for item in _split_inline_items(inline.group(1), path) if item]

    lines: list[tuple[str, int]] = []
    inside = False
    for idx, raw in enumerate(fm_lines, start=2):
        if inside:
            if at.TOP_KEY.match(raw):
                break
            cleaned = at.strip_comment(raw)
            if cleaned.strip():
                lines.append((cleaned, idx))
        elif at.strip_comment(raw) == f"{key}:":
            inside = True
    if not inside:
        return []
    out: list[tuple[str, int]] = []
    for text, idx in lines:
        m = BLOCK_ITEM.match(text)
        if not m:
            raise RenderFormatError(f"{path}:{idx}: {key}: {text.strip()!r} is not a list item")
        val = _unquote(m.group(2))
        if val:
            out.append((val, idx))
    return out


def _body_start_line(text: str) -> tuple[list[str] | None, str, int]:
    """Return (fm_lines or None, body, 1-based line number where body starts)."""
    normalized = text.replace("\r", "")
    lines = normalized.split("\n")
    parts = at.split_frontmatter(normalized)
    if parts is None:
        if lines and lines[0].rstrip() == "---":
            raise RenderFormatError("frontmatter opens with --- and never closes")
        return None, normalized, 1
    fm_lines, body = parts
    return fm_lines, body, len(fm_lines) + 3


def _anachronism_items(fm_lines: list[str]) -> list[tuple[str, int]]:
    """Return [(joined_item_text, start_line_no)] from `anachronisms_corrected:`."""
    inside = False
    items: list[tuple[list[str], int]] = []
    for idx, raw in enumerate(fm_lines, start=2):
        if inside:
            if at.TOP_KEY.match(raw):
                break
            cleaned = at.strip_comment(raw)
            if not cleaned.strip():
                continue
            if BLOCK_ITEM.match(cleaned):
                m = BLOCK_ITEM.match(cleaned)
                assert m is not None
                items.append(([m.group(2)], idx))
            elif items:
                items[-1][0].append(cleaned.strip())
            else:
                items.append(([cleaned.strip()], idx))
        elif at.strip_comment(raw) == "anachronisms_corrected:":
            inside = True
    return [(_unquote(" ".join(parts)), line_no) for parts, line_no in items]


def _extract_anachronism_terms(text: str) -> list[str]:
    found: list[str] = []
    m_old = ANACHRONISM_OLD_KEY.match(text)
    if m_old:
        val = _unquote(m_old.group(1))
        if val:
            found.append(val)
    for pat in (ANACHRONISM_ARROW, ANACHRONISM_IS_NOT):
        for term in pat.findall(text):
            found.append(term)
    m_never = NEVER_RENDER_PROSE.search(text)
    if m_never:
        for term in QUOTED_ANY.findall(text[m_never.end():]):
            found.append(term)
    return found


def collect_internal_names(corpus: Path) -> list[BarredPhrase]:
    """Collect deduplicated internal codenames from `internal_names:` frontmatter lists."""
    seen: set[tuple[str, str]] = set()
    out: list[BarredPhrase] = []
    for path in cs.vetted_files(corpus):
        rel = str(path.relative_to(corpus))
        text = path.read_text(errors="replace")
        try:
            fm_lines, _body, _start = _body_start_line(text)
        except RenderFormatError as e:
            raise RenderFormatError(f"{path}: {e}") from e
        if fm_lines is None:
            continue
        for phrase, line_no in _frontmatter_list(fm_lines, "internal_names", path):
            clean = " ".join(phrase.split()).strip()
            if len(clean) < 2:
                continue
            key = (clean.lower(), rel)
            if key not in seen:
                seen.add(key)
                out.append(BarredPhrase(clean, rel, line_no))
    return out


def collect_barred_phrases(corpus: Path) -> list[BarredPhrase]:
    """Collect deduplicated barred phrases from vetted corpus files."""
    seen: set[tuple[str, str]] = set()
    out: list[BarredPhrase] = []

    def add(phrase: str, rel: str, line_no: int) -> None:
        clean = " ".join(phrase.split()).strip()
        if len(clean) < 2:
            return
        key = (clean.lower(), rel)
        if key not in seen:
            seen.add(key)
            out.append(BarredPhrase(clean, rel, line_no))

    for bp in collect_internal_names(corpus):
        add(bp.phrase, bp.source, bp.line)

    for path in cs.vetted_files(corpus):
        rel = str(path.relative_to(corpus))
        text = path.read_text()
        try:
            fm_lines, body, body_line_start = _body_start_line(text)
        except RenderFormatError as e:
            raise RenderFormatError(f"{path}: {e}") from e

        if fm_lines is not None:
            for phrase, line_no in _frontmatter_list(fm_lines, "never_render", path):
                add(phrase, rel, line_no)
            for item_text, line_no in _anachronism_items(fm_lines):
                for phrase in _extract_anachronism_terms(item_text):
                    add(phrase, rel, line_no)

        # Split body into paragraphs while preserving exact 1-based line numbers.
        line_offset = body_line_start
        for para in re.split(r"(\n[ \t]*\n)", body):
            para_lines = para.split("\n")
            if not (para.startswith("\n") and para.strip() == ""):
                has_warning = "⚠️" in para
                for i, line in enumerate(para_lines):
                    if not (has_warning or NEVER_RENDER_PROSE.search(line)):
                        continue
                    m = NEVER_WORD.search(line)
                    if not m:
                        continue
                    tail = line[m.end():]
                    for quoted in DQUOTED.findall(tail):
                        add(quoted, rel, line_offset + i)
            line_offset += len(para_lines) - 1

    return out


def _scalar_value(fm_lines: list[str], key: str) -> str | None:
    for raw in fm_lines:
        m = KEY_LINE.match(at.strip_comment(raw))
        if m and m.group(1) == key:
            return _unquote(m.group(2)) if m.group(2).strip() else None
    return None


def _phrase_pattern(phrase: str) -> re.Pattern[str]:
    return re.compile(rf"(?<!\w){re.escape(phrase)}(?!\w)", re.I)


def check_artifact(
    artifact: Path, root: Path, barred: list[BarredPhrase]
) -> tuple[list[str], list[str]]:
    """Return (findings, info_lines) for one rendered artifact."""
    text = artifact.read_text()
    try:
        fm_lines, body, body_line_start = _body_start_line(text)
    except RenderFormatError as e:
        raise RenderFormatError(f"{artifact}: {e}") from e

    findings: list[str] = []
    info: list[str] = []

    if fm_lines is not None:
        sources = _frontmatter_list(fm_lines, "sources", artifact)
        for src, line_no in sources:
            src_parts = Path(src).parts
            if "_inbox" in src_parts:
                findings.append(
                    f"{artifact}:{line_no}: sources: cites unvetted _inbox/ path {src!r}"
                )
            if "benchmarks" in src_parts:
                findings.append(
                    f"{artifact}:{line_no}: sources: cites quarantined benchmarks/ path {src!r}"
                )
            if len(src_parts) >= 2 and src_parts[-2:] == ("corpus", "directions.md"):
                findings.append(
                    f"{artifact}:{line_no}: sources: cites targeting-only corpus/directions.md (never a claim source)"
                )
            if not (root / src).exists():
                findings.append(f"{artifact}:{line_no}: sources: path does not exist: {src!r}")

        artifact_kind = _scalar_value(fm_lines, "artifact")
        if artifact_kind is not None:
            gen = _scalar_value(fm_lines, "generated")
            if not gen:
                findings.append(f"{artifact}: missing generated: date in frontmatter.")
            else:
                try:
                    at.real_date(gen)
                except at.ThreadFormatError:
                    findings.append(f"{artifact}: generated: {gen!r} is not a real YYYY-MM-DD date.")
            pin = _scalar_value(fm_lines, "corpus_pin")
            if not pin or PLACEHOLDER_RE.match(pin):
                findings.append(
                    f"{artifact}: missing or placeholder corpus_pin: {pin!r} in frontmatter."
                )

        if artifact_kind == "cover-letter":
            word_count = len(body.split())
            info.append(f"words: {word_count} (cover-letter)")

    compiled = [(bp, _phrase_pattern(bp.phrase)) for bp in barred]
    for idx, line in enumerate(body.split("\n"), start=body_line_start):
        for bp, pat in compiled:
            if pat.search(line):
                findings.append(
                    f'{artifact}:{idx}: barred phrase "{bp.phrase}" '
                    f"(from {bp.source}:{bp.line})"
                )

    return findings, info


def _find_root(first_artifact: Path) -> Path:
    resolved = first_artifact.resolve()
    start = resolved if resolved.is_dir() else resolved.parent
    for parent in (start, *start.parents):
        if (parent / "corpus").is_dir():
            return parent
    return Path.cwd()


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(
        description="Check rendered Markdown artifacts against corpus barred phrases and sources."
    )
    ap.add_argument("artifacts", nargs="+", type=Path, help="Rendered Markdown artifact path(s).")
    ap.add_argument(
        "--root",
        type=Path,
        default=None,
        help="Corpus repo root containing corpus/ (defaults to nearest ancestor of first artifact).",
    )
    args = ap.parse_args(argv)

    root = args.root.resolve() if args.root else _find_root(args.artifacts[0])
    corpus = root / "corpus"
    if not corpus.is_dir():
        print(f"no corpus/ under {root}", file=sys.stderr)
        return 2

    for artifact in args.artifacts:
        if not artifact.is_file():
            print(f"no artifact file at {artifact}", file=sys.stderr)
            return 2

    try:
        barred = collect_barred_phrases(corpus)
    except (RenderFormatError, cs.CorpusFormatError) as e:
        print(f"could not read corpus constraints: {e}", file=sys.stderr)
        return 2

    total_findings = 0
    for artifact in args.artifacts:
        print(artifact)
        try:
            findings, info = check_artifact(artifact, root, barred)
        except RenderFormatError as e:
            print(f"could not read artifact: {e}", file=sys.stderr)
            return 2
        for line in info:
            print(f"  info: {line}")
        if findings:
            total_findings += len(findings)
            for item in findings:
                print(f"  ✗ {item}")
        else:
            print("  ok")

    if total_findings:
        print(f"\ncheck_render: FAIL ({total_findings} findings)")
        return 1
    print("\ncheck_render: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
