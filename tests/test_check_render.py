#!/usr/bin/env python3
"""Tier 3c — the post-render checker tool. No model, no network, no dependencies.

Pins `tools/check_render.py` on both synthetic temp corpora (covering
`never_render:` lists, `⚠️`/`never render` quoted spans, `_inbox/` and
`benchmarks/` source bans, missing sources, word-boundary matching, and format
errors) and the committed example artifacts under `examples/`.

Run:  python3 tests/test_check_render.py
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_render as cr  # noqa: E402

TOOL = ROOT / "tools" / "check_render.py"
EXAMPLE = ROOT / "examples"


class Report:
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.checks = 0

    def check(self, name: str, ok: bool, detail: str = "") -> bool:
        self.checks += 1
        if not ok:
            self.failures.append(f"{name}: {detail}" if detail else name)
        return ok

    def summary(self) -> int:
        print(f"\n{self.checks} checks run.")
        if not self.failures:
            print("render checker: PASS")
            return 0
        print(f"render checker: FAIL ({len(self.failures)})\n")
        for f in self.failures:
            print(f"  ✗ {f}")
        return 1


def build(tmp: Path, files: dict[str, str]) -> Path:
    for rel, text in files.items():
        path = tmp / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    (tmp / "corpus").mkdir(exist_ok=True)
    return tmp


def run_cli(root: Path, *artifacts: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(TOOL), *[str(a) for a in artifacts], "--root", str(root)],
        capture_output=True, text=True, timeout=60,
    )


def check_frontmatter_never_render(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = build(Path(tmp), {
            "corpus/a/inline.md": (
                "---\n"
                'never_render: ["data mesh", org-wide]  # comment\n'
                "---\n\nstory\n"
            ),
            "corpus/a/block.md": (
                "---\n"
                "never_render:\n"
                '  - "managed infrastructure"\n'
                "  - 'led the team'\n"
                "---\n\nstory\n"
            ),
            "corpus/_inbox/draft.md": (
                "---\n"
                'never_render: ["inbox phrase"]\n'
                "---\n\n"
                '⚠️ never render "another inbox phrase"\n'
            ),
            "resume.md": (
                "---\n"
                "artifact: resume\n"
                "generated: 2026-04-09\n"
                "corpus_pin: a3f19c2\n"
                "sources:\n"
                "  - corpus/a/inline.md\n"
                "note: data mesh excluded\n"
                "---\n\n"
                "Built a Data Mesh and led the team.\n"
                "Used inbox phrase and another inbox phrase.\n"
                "Re-org-wide? No, org-wide adoption.\n"
            ),
        })
        barred = cr.collect_barred_phrases(root / "corpus")
        phrases = {b.phrase for b in barred}
        r.check(
            "collects inline and block never_render phrases, excludes _inbox/",
            phrases == {"data mesh", "org-wide", "managed infrastructure", "led the team"},
            repr(phrases),
        )
        findings, _ = cr.check_artifact(root / "resume.md", root, barred)
        joined = "\n".join(findings)
        r.check("matches multi-word phrase case-insensitively in body", '"data mesh"' in joined, joined)
        r.check("matches block single-quoted phrase in body", '"led the team"' in joined, joined)
        r.check("ignores barred phrase inside frontmatter", "note:" not in joined, joined)
        r.check("ignores _inbox/ barred phrases", "inbox phrase" not in joined, joined)
        r.check("exits 1 when findings are reported", run_cli(root, root / "resume.md").returncode == 1)


def check_word_boundaries(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = build(Path(tmp), {
            "corpus/a/story.md": '---\nnever_render: ["architected"]\n---\n\nbody\n',
            "clean.md": "We rearchitected the queue cleanly.\n",
            "hit.md": "I architected the queue.\n",
        })
        barred = cr.collect_barred_phrases(root / "corpus")
        clean_findings, _ = cr.check_artifact(root / "clean.md", root, barred)
        hit_findings, _ = cr.check_artifact(root / "hit.md", root, barred)
        r.check("word boundary avoids substring false positive", clean_findings == [], repr(clean_findings))
        r.check("word boundary catches exact word", len(hit_findings) == 1, repr(hit_findings))


def check_prose_never_extraction(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = build(Path(tmp), {
            "corpus/profile.md": (
                '⚠️ **Ceiling:** Render as *"deploys to Kubernetes"*, never *"Kubernetes expertise"* '
                'or *"managed infrastructure"*.\n'
            ),
            "corpus/capabilities/pg.md": (
                'Export was **not** a replica, and is never rendered as "built replication".\n'
            ),
            "good.md": "I deploys to Kubernetes on AWS.\n",
            "bad.md": "Kubernetes expertise and built replication.\n",
        })
        barred = cr.collect_barred_phrases(root / "corpus")
        phrases = {b.phrase for b in barred}
        r.check(
            "extracts quoted phrases after never, skips allowed phrase before never",
            phrases == {"Kubernetes expertise", "managed infrastructure", "built replication"},
            repr(phrases),
        )
        good_findings, _ = cr.check_artifact(root / "good.md", root, barred)
        bad_findings, _ = cr.check_artifact(root / "bad.md", root, barred)
        r.check("allowed phrase before never passes", good_findings == [], repr(good_findings))
        joined = "\n".join(bad_findings)
        r.check(
            "barred prose phrases fail with owning file citations",
            "profile.md:1" in joined and "capabilities/pg.md:1" in joined,
            joined,
        )


def check_sources_validation(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = build(Path(tmp), {
            "corpus/a/story.md": "ok\n",
            "corpus/_inbox/raw.md": "raw\n",
            "benchmarks/a/story.md": "fiction\n",
            "bad.md": (
                "---\n"
                "artifact: resume\n"
                "sources:\n"
                "  - corpus/a/story.md\n"
                "  - corpus/a/missing.md\n"
                "  - corpus/_inbox/raw.md\n"
                "  - benchmarks/a/story.md\n"
                "---\n\nbody\n"
            ),
            "ok.md": (
                "---\n"
                "artifact: cover-letter\n"
                "generated: 2026-04-09\n"
                "corpus_pin: a3f19c2\n"
                "sources:\n"
                "  - corpus/a/story.md\n"
                "---\n\n" + ("word " * 455) + "\n"
            ),
        })
        barred = cr.collect_barred_phrases(root / "corpus")
        bad_findings, _ = cr.check_artifact(root / "bad.md", root, barred)
        joined = "\n".join(bad_findings)
        r.check("missing source path is reported", "does not exist" in joined and "missing.md" in joined, joined)
        r.check("_inbox/ source path is reported", "_inbox/" in joined, joined)
        r.check("benchmarks/ source path is reported", "benchmarks/" in joined, joined)
        ok_findings, ok_info = cr.check_artifact(root / "ok.md", root, barred)
        r.check("455-word cover letter passes with info count only",
                ok_findings == [] and ok_info == ["words: 455 (cover-letter)"],
                repr((ok_findings, ok_info)))


def check_format_errors(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = build(Path(tmp), {
            "corpus/a/scalar.md": "---\nnever_render: data mesh\n---\n\nbody\n",
            "resume.md": "clean\n",
        })
        proc = run_cli(root, root / "resume.md")
        r.check("scalar never_render exits 2 with path", proc.returncode == 2 and "scalar.md" in proc.stderr,
                f"rc={proc.returncode} stderr={proc.stderr}")

    with tempfile.TemporaryDirectory() as tmp:
        root = build(Path(tmp), {
            "corpus/a/story.md": "ok\n",
            "unclosed.md": "---\nartifact: resume\nsources:\n  - corpus/a/story.md\n",
        })
        proc = run_cli(root, root / "unclosed.md")
        r.check("unclosed artifact frontmatter exits 2", proc.returncode == 2 and "unclosed.md" in proc.stderr,
                f"rc={proc.returncode} stderr={proc.stderr}")

    r.check("missing corpus/ exits 2", run_cli(ROOT / "evals", ROOT / "README.md").returncode == 2)


def check_directions_and_pins(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = build(Path(tmp), {
            "corpus/directions.md": "# Directions\n",
            "corpus/a/story.md": "ok\n",
            "bad.md": (
                "---\n"
                "artifact: resume\n"
                "generated: 2026-06-31\n"
                "corpus_pin: <commit>\n"
                "sources:\n"
                "  - corpus/directions.md\n"
                "---\n\nbody\n"
            ),
            "missing_pin.md": (
                "---\n"
                "artifact: resume\n"
                "sources:\n"
                "  - corpus/a/story.md\n"
                "---\n\nbody\n"
            ),
        })
        barred = cr.collect_barred_phrases(root / "corpus")
        bad_findings, _ = cr.check_artifact(root / "bad.md", root, barred)
        joined = "\n".join(bad_findings)
        r.check("directions.md source is rejected", "directions.md" in joined, joined)
        r.check("invalid generated date is rejected", "generated:" in joined, joined)
        r.check("placeholder corpus_pin is rejected", "corpus_pin:" in joined, joined)

        miss_findings, _ = cr.check_artifact(root / "missing_pin.md", root, barred)
        miss_joined = "\n".join(miss_findings)
        r.check("missing generated and corpus_pin are rejected",
                "missing generated:" in miss_joined and "corpus_pin:" in miss_joined, miss_joined)


def check_anachronisms(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = build(Path(tmp), {
            "corpus/a/story.md": (
                "---\n"
                "anachronisms_corrected:\n"
                "  - \"'ETL pipeline' is fine. 'Analytics platform' is not — there was no platform.\"\n"
                "  - \"'data mesh' → 'nightly pg_dump'\"\n"
                "  - old: \"data lake\"\n"
                "  - \"Never render 'data platform' for this work.\"\n"
                "---\n\nbody\n"
            ),
            "good.md": "Built an ETL pipeline.\n",
            "bad.md": "Built an analytics platform, a data mesh, a data lake, and a data platform.\n",
        })
        barred = cr.collect_barred_phrases(root / "corpus")
        phrases = {b.phrase.lower() for b in barred}
        r.check(
            "extracts retired anachronism terms and skips allowed term",
            phrases == {"analytics platform", "data mesh", "data lake", "data platform"},
            repr(phrases),
        )
        r.check("allowed anachronism term passes", cr.check_artifact(root / "good.md", root, barred)[0] == [])
        hits = cr.check_artifact(root / "bad.md", root, barred)[0]
        r.check("all four retired anachronism terms fail", len(hits) == 4, repr(hits))


def check_examples(r: Report) -> None:
    targets = [
        EXAMPLE / "rendered" / "resume.md",
        EXAMPLE / "rendered" / "cover-letter.md",
        EXAMPLE / "applications" / "kestrel-freight-engineering-lead" / "resume.md",
        EXAMPLE / "applications" / "kestrel-freight-engineering-lead" / "cover-letter.md",
    ]
    proc = run_cli(EXAMPLE, *targets)
    r.check("all committed example artifacts pass check_render", proc.returncode == 0,
            f"rc={proc.returncode}\n{proc.stdout}{proc.stderr}")
    r.check("cover-letter word count info is printed", "words: 455 (cover-letter)" in proc.stdout, proc.stdout)

    barred = cr.collect_barred_phrases(EXAMPLE / "corpus")
    for phrase, owner in [
        ("Kubernetes expertise", "profile.md"),
        ("architected", "bellhaven/reporting-migration.md"),
        ("Analytics platform", "bellhaven/reporting-migration.md"),
        ("built replication", "capabilities/postgresql.md"),
    ]:
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.md"
            bad.write_text(f"Claiming {phrase} here.\n")
            findings, _ = cr.check_artifact(bad, EXAMPLE, barred)
            joined = "\n".join(findings)
            r.check(
                f"example corpus catches injected {phrase!r} citing {owner}",
                phrase.lower() in joined.lower() and owner in joined,
                joined,
            )


def check_internal_names(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = build(Path(tmp), {
            "corpus/a/story.md": (
                "---\n"
                "internal_names:\n"
                "  - Project Lantern\n"
                "---\n\nbody\n"
            ),
            "clean.md": "---\nsources:\n  - corpus/a/story.md # Project Lantern\n---\n\nPublic text.\n",
            "leak.md": "Shipped Project Lantern in Q2.\n",
        })
        barred = cr.collect_barred_phrases(root / "corpus")
        r.check("internal_names ignored in artifact frontmatter",
                cr.check_artifact(root / "clean.md", root, barred)[0] == [])
        hits = cr.check_artifact(root / "leak.md", root, barred)[0]
        r.check("internal_names caught in artifact body",
                len(hits) == 1 and "Project Lantern" in hits[0], repr(hits))


def main() -> int:
    print(f"render checker — {ROOT}\n")
    r = Report()
    check_frontmatter_never_render(r)
    check_word_boundaries(r)
    check_prose_never_extraction(r)
    check_sources_validation(r)
    check_directions_and_pins(r)
    check_anachronisms(r)
    check_internal_names(r)
    check_format_errors(r)
    check_examples(r)
    return r.summary()


if __name__ == "__main__":
    sys.exit(main())
