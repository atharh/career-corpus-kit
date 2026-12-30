#!/usr/bin/env python3
"""Verify a prep pack's live interview script (`06-interview-script.html`).

Checks the three deterministic invariants behind prep's `[NO-SCRIPT]`,
`[SAY-FROM-PACK]`, and `[SAY-IT-ONCE]` rules:

  - `<style>` matches `skills/prep/templates/interview-script.html` unchanged.
  - Every `.say` line occurs word for word in the pack files (`interview-prep.md`
    and `01-…`–`05-…`) or matches a template fixed line (with `{slot}` wildcards).
  - No `.say` line appears twice.
  - If `03-story-bank.md` exists, every `**Spoken answer:**` blockquote is 3–4
    sentences and appears word for word in the `.say` lines of `06`.

    python3 "${CLAUDE_PLUGIN_ROOT}/tools/check_prep.py" <application-folder> [--template <path>]

Stdlib only. Exit codes: 0 pass, 1 findings reported, 2 usage or missing file.
"""

from __future__ import annotations

import argparse
import html.parser
import re
import sys
from pathlib import Path

DEFAULT_TEMPLATE = (
    Path(__file__).resolve().parent.parent
    / "skills"
    / "prep"
    / "templates"
    / "interview-script.html"
)

VOID = {
    "area", "base", "br", "col", "embed", "hr", "img",
    "input", "link", "meta", "source", "track", "wbr",
}
STYLE_RE = re.compile(r"<style>.*?</style>", re.S)
SPOKEN_ANSWER_RE = re.compile(
    r"^\*\*Spoken answer:\*\*[ \t]*\n[ \t]*\n((?:>.*\n?)+)", re.M
)
SENTENCE_END_RE = re.compile(r"[.!?](?=\s|$)")


class SayLines(html.parser.HTMLParser):
    """The text of every `.say` element, with a `.word` slot read as `{word}`."""

    def __init__(self) -> None:
        super().__init__()
        self.lines: list[str] = []
        self.depth = 0
        self.word_at = 0
        self.buf: list[str] = []

    def handle_starttag(self, tag, attrs):
        classes = (dict(attrs).get("class") or "").split()
        if tag in VOID:
            return
        if self.depth:
            self.depth += 1
            if "word" in classes:
                self.word_at = self.depth
                self.buf.append("{word}")
        elif "say" in classes:
            self.depth = 1
            self.buf = []

    def handle_endtag(self, tag):
        if not self.depth or tag in VOID:
            return
        if self.word_at == self.depth:
            self.word_at = 0
        self.depth -= 1
        if not self.depth:
            self.lines.append(re.sub(r"\s+", " ", "".join(self.buf)).strip())

    def handle_data(self, data):
        if self.depth and not self.word_at:
            self.buf.append(data)


def say_lines(text: str) -> list[str]:
    parser = SayLines()
    parser.feed(text)
    return parser.lines


def plain(text: str) -> str:
    """Markdown or SAY text reduced to its words, for a verbatim comparison."""
    text = re.sub(r"^[ \t]*>[ \t]?", "", text, flags=re.M)
    text = text.replace("\u2019", "'").replace("*", "").replace("\u2026", "...")
    return re.sub(r"\s+", " ", text).strip().lower()


def stylesheet_matches(page: str, template: str) -> bool:
    mine, theirs = STYLE_RE.search(page), STYLE_RE.search(template)
    return bool(mine and theirs and mine.group(0) == theirs.group(0))


def fixed_template_patterns(template_text: str) -> list[re.Pattern[str]]:
    patterns: list[re.Pattern[str]] = []
    for line in say_lines(template_text):
        if re.fullmatch(r"\{[^}]*\}", line):
            continue
        parts = re.split(r"\{[^}]*\}", plain(line))
        patterns.append(re.compile(".+?".join(re.escape(x) for x in parts)))
    return patterns


def spoken_answers(story_bank_text: str) -> list[str]:
    return [
        " ".join(ln.lstrip(">").strip() for ln in m.group(1).splitlines())
        for m in SPOKEN_ANSWER_RE.finditer(story_bank_text)
    ]


def sentence_count(text: str) -> int:
    return len(SENTENCE_END_RE.findall(text.strip()))


def discover_pack_files(folder: Path) -> list[Path]:
    found: list[Path] = []
    index = folder / "interview-prep.md"
    if index.is_file():
        found.append(index)
    for path in sorted(folder.glob("0[1-5]-*.md")):
        if path.is_file():
            found.append(path)
    return found


def check_prep_folder(
    folder: Path,
    template_path: Path = DEFAULT_TEMPLATE,
    *,
    script_name: str = "06-interview-script.html",
    story_bank_name: str = "03-story-bank.md",
    pack_files: list[str] | None = None,
) -> tuple[list[str], list[str]]:
    script_path = folder / script_name
    if not script_path.is_file():
        raise FileNotFoundError(f"no {script_name} in {folder}")
    if not template_path.is_file():
        raise FileNotFoundError(f"no template at {template_path}")

    page = script_path.read_text()
    template = template_path.read_text()
    findings: list[str] = []

    if not stylesheet_matches(page, template):
        findings.append(
            f"{script_name}: <style> block differs from {template_path.name}; keep the template stylesheet unchanged."
        )

    if pack_files is not None:
        sources = [folder / name for name in pack_files if (folder / name).is_file()]
    else:
        sources = discover_pack_files(folder)
    pack_text = plain("\n".join(p.read_text() for p in sources))
    fixed = fixed_template_patterns(template)

    lines = say_lines(page)
    if not lines:
        findings.append(f"{script_name}: no .say elements found.")
        return findings, [f"say lines: 0", f"pack files: {len(sources)}"]

    for line in lines:
        flat = plain(line)
        if flat not in pack_text and not any(pat.fullmatch(flat) for pat in fixed):
            findings.append(
                f"{script_name}: [SAY-FROM-PACK] {line[:60]!r} does not appear word for word in the pack or template."
            )

    dupes = sorted({ln for ln in lines if lines.count(ln) > 1})
    for dup in dupes:
        findings.append(f"{script_name}: [SAY-IT-ONCE] repeated line {dup[:60]!r}.")

    bank_path = folder / story_bank_name
    answers: list[str] = []
    if bank_path.is_file():
        answers = spoken_answers(bank_path.read_text())
        said = plain(" ".join(lines))
        for ans in answers:
            n = sentence_count(ans)
            if not (3 <= n <= 4):
                findings.append(
                    f"{story_bank_name}: [NO-SCRIPT] spoken answer {ans[:50]!r} has {n} sentences (expected 3–4)."
                )
            if plain(ans) not in said:
                findings.append(
                    f"{script_name}: [NO-SCRIPT] spoken answer {ans[:50]!r} from {story_bank_name} is missing or altered."
                )

    info = [
        f"pack files: {len(sources)}",
        f"say lines: {len(lines)}",
        f"spoken answers: {len(answers)}",
    ]
    return findings, info


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(
        description="Verify 06-interview-script.html against its prep pack and template."
    )
    ap.add_argument("folder", type=Path, help="Application folder containing 06-interview-script.html.")
    ap.add_argument(
        "--template",
        type=Path,
        default=DEFAULT_TEMPLATE,
        help="Path to interview-script.html template.",
    )
    args = ap.parse_args(argv)

    if not args.folder.is_dir():
        print(f"error: no directory at {args.folder}", file=sys.stderr)
        return 2

    print(args.folder)
    try:
        findings, info = check_prep_folder(args.folder, args.template)
    except FileNotFoundError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    for line in info:
        print(f"  info: {line}")
    if findings:
        for item in findings:
            print(f"  ✗ {item}")
        print(f"\ncheck_prep: FAIL ({len(findings)} findings)")
        return 1
    print("  ok")
    print("\ncheck_prep: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
