#!/usr/bin/env python3
"""Unit tests for `tools/corpus_doctor.py` Tier 2 checks. No model, no network, stdlib only.

Pins `check_benchmark_quarantine` (`[FICTION-IS-QUARANTINED]`) and
`check_capability_citations` (`[OWNS-NO-FACTS]`).

Run:  python3 tests/test_corpus_doctor.py
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools" / "corpus_doctor.py"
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
            print("corpus doctor: PASS")
            return 0
        print(f"corpus doctor: FAIL ({len(self.failures)})\n")
        for f in self.failures:
            print(f"  ✗ {f}")
        return 1


def run_cli(root: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(TOOL), str(root)],
        capture_output=True, text=True, timeout=60,
    )


def section(out: str, cls: str) -> str:
    m = re.search(rf"^{cls}[^\n]*\n(.*?)(?=^[A-Z]{{4,}} —|\nNothing was written|\Z)", out, re.M | re.S)
    return m.group(1) if m else ""


def check_examples(r: Report) -> None:
    proc = run_cli(EXAMPLE)
    r.check("corpus_doctor exits 0 on examples/", proc.returncode == 0, proc.stderr)
    r.check("examples/ has no FICTION-IS-QUARANTINED findings",
            "FICTION-IS-QUARANTINED" not in proc.stdout, proc.stdout)
    r.check("examples/ has no OWNS-NO-FACTS findings",
            "OWNS-NO-FACTS" not in proc.stdout, proc.stdout)


def check_benchmark_quarantine(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "corpus" / "tidewater").mkdir(parents=True)
        (root / "corpus" / "tidewater" / "batch.md").write_text("# Batch\n")
        (root / "corpus" / "tidewater" / "leaked.md").write_text(
            "---\nstatus: SYNTHETIC BENCHMARK\n---\n\nbody\n"
        )

        bench = root / "benchmarks" / "tidewater"
        bench.mkdir(parents=True)
        (bench / "batch.md").write_text("---\nstatus: SYNTHETIC BENCHMARK\n---\n\nbody\n")
        (bench / "batch-staff.md").write_text("---\nstatus: SYNTHETIC BENCHMARK\n---\n\nbody\n")
        (bench / "no-banner.md").write_text("---\ntitle: missing banner\n---\n\nbody\n")
        (bench / "late-banner.md").write_text("\n" * 11 + "SYNTHETIC BENCHMARK\n")
        (bench / "orphan.md").write_text("---\nstatus: SYNTHETIC BENCHMARK\n---\n\nbody\n")
        nested = bench / "principal"
        nested.mkdir(parents=True)
        (nested / "batch.md").write_text("---\nstatus: SYNTHETIC BENCHMARK\n---\n\nbody\n")
        postings = root / "benchmarks" / "postings"
        postings.mkdir(parents=True)
        (postings / "sample-role.md").write_text("---\nstatus: SYNTHETIC BENCHMARK\n---\n\nbody\n")
        (postings / "unlabelled.md").write_text("---\ntitle: missing banner\n---\n\nbody\n")
        (root / "benchmarks" / "README.md").write_text("# Benchmarks\n")

        out = run_cli(root).stdout
        blocking = section(out, "BLOCKING")
        mechanical = section(out, "MECHANICAL")
        editorial = section(out, "EDITORIAL")

        r.check("SYNTHETIC BENCHMARK inside corpus/ is BLOCKING",
                "corpus/tidewater/leaked.md" in blocking, out)
        r.check("clean direct mirror passes quarantine checks",
                "benchmarks/tidewater/batch.md" not in out, out)
        r.check("clean level-suffix mirror passes quarantine checks",
                "benchmarks/tidewater/batch-staff.md" not in out, out)
        r.check("clean level-nested mirror passes quarantine checks",
                "benchmarks/tidewater/principal/batch.md" not in out, out)
        r.check("labelled posting benchmark skips mirror check",
                "benchmarks/postings/sample-role.md" not in out, out)
        r.check("unlabelled posting benchmark is MECHANICAL",
                "benchmarks/postings/unlabelled.md" in mechanical, out)
        r.check("missing banner in benchmarks/ is MECHANICAL",
                "benchmarks/tidewater/no-banner.md" in mechanical, out)
        r.check("banner past line 10 in benchmarks/ is MECHANICAL",
                "benchmarks/tidewater/late-banner.md" in mechanical, out)
        r.check("unmirrored benchmark file is EDITORIAL",
                "benchmarks/tidewater/orphan.md" in editorial, out)
        r.check("benchmarks/README.md is skipped",
                "benchmarks/README.md" not in out, out)


def check_capability_citations(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "corpus" / "tidewater").mkdir(parents=True)
        (root / "corpus" / "tidewater" / "batch.md").write_text("# Batch\n")

        caps = root / "corpus" / "capabilities"
        caps.mkdir(parents=True)
        (caps / "rel-ok.md").write_text(
            "---\ncovers: [a]\n---\n\n## Beat: one\n\nSee `../tidewater/batch.md`.\n"
        )
        (caps / "root-ok.md").write_text(
            "---\ncovers: [b]\n---\n\n## Beat: one\n\nSee `corpus/tidewater/batch.md`.\n"
        )
        (caps / "empty-beat.md").write_text(
            "---\ncovers: [c]\n---\n\n## Beat:\n\n## The noes\n\nnone.\n"
        )
        (caps / "homeless.md").write_text(
            "---\ncovers: [d]\n---\n\n## Beat: one\n\nMarked homeless until placed.\n"
        )
        (caps / "dangling.md").write_text(
            "---\ncovers: [e]\n---\n\n## Beat: one\n\nSee `../tidewater/missing.md`.\n"
        )
        (caps / "uncited.md").write_text(
            "---\ncovers: [f]\n---\n\n## Beat: one\n\nClaimed with no story link.\n"
        )

        out = run_cli(root).stdout
        editorial = section(out, "EDITORIAL")

        r.check("relative existing story citation is clean", "rel-ok.md" not in out, out)
        r.check("repo-root existing story citation is clean", "root-ok.md" not in out, out)
        r.check("empty Beat heading is clean", "empty-beat.md" not in out, out)
        r.check("homeless Beat claim is clean", "homeless.md" not in out, out)
        r.check("dangling story citation is EDITORIAL",
                "capabilities/dangling.md — cites ../tidewater/missing.md" in editorial, out)
        r.check("uncited populated Beat claim is EDITORIAL",
                "capabilities/uncited.md — has beat claims" in editorial, out)


def check_corpus_crossrefs(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        story_dir = root / "corpus" / "tidewater"
        story_dir.mkdir(parents=True)
        (story_dir / "batch.md").write_text("# Batch\n")
        (story_dir / "caller.md").write_text(
            "---\n"
            "related:\n"
            "  - batch.md (valid sibling)\n"
            "  - missing-related.md (broken sibling)\n"
            "---\n\n"
            "Valid ref `tidewater/batch.md`.\n"
            "Broken ref `tidewater/missing.md`.\n"
            "Spent inbox `corpus/_inbox/old.md`.\n"
            "Forward capability `../capabilities/airflow.md`.\n"
            "Placeholder `<company>/<story>.md`.\n"
            "Bare prose filename `resume.md`.\n"
            "```md\n"
            "Ignored fence `tidewater/fenced.md`.\n"
            "```\n"
        )
        out = run_cli(root).stdout
        editorial = section(out, "EDITORIAL")

        r.check("valid related: sibling is clean", "batch.md" not in editorial, editorial)
        r.check("broken related: sibling is EDITORIAL",
                "related: missing-related.md does not exist on disk." in editorial, editorial)
        r.check("broken story cross-ref is EDITORIAL",
                "references tidewater/missing.md, which does not exist on disk." in editorial, editorial)
        r.check("spent _inbox/ ref is skipped", "_inbox/old.md" not in editorial, editorial)
        r.check("forward capabilities/ ref is skipped", "capabilities/airflow.md" not in editorial, editorial)
        r.check("placeholder cross-ref is skipped", "<company>/<story>.md" not in editorial, editorial)
        r.check("bare filename in prose is skipped", "resume.md" not in editorial, editorial)
        r.check("fenced code block path is skipped", "fenced.md" not in editorial, editorial)


def check_rendered_audits(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        story_dir = root / "corpus" / "tidewater"
        story_dir.mkdir(parents=True)
        story = story_dir / "batch.md"
        story.write_text(
            "---\n"
            "internal_names:\n"
            "  - Project Lantern\n"
            "facts_vetted:\n"
            "  - ran nightly batch jobs\n"
            "---\n\n"
            "Initial story prose.\n"
        )
        subprocess.run(["git", "init", "-q", tmp], check=True)
        subprocess.run(["git", "-C", tmp, "config", "user.email", "test@example.com"], check=True)
        subprocess.run(["git", "-C", tmp, "config", "user.name", "Test User"], check=True)
        subprocess.run(["git", "-C", tmp, "add", "corpus/tidewater/batch.md"], check=True)
        subprocess.run(["git", "-C", tmp, "commit", "-q", "-m", "init"], check=True)
        pin = subprocess.run(
            ["git", "-C", tmp, "rev-parse", "--short", "HEAD"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()

        app = root / "applications" / "kestrel-lead"
        app.mkdir(parents=True)
        (app / "application.md").write_text(
            "---\ncompany: Kestrel\nevents:\n  - 2026-04-01 opened\n  - 2026-04-02 sent\n"
            "sent:\n  date: 2026-04-02\n  artifacts:\n    - cover-letter.md\n---\n\n# Kestrel\n\nWaiting.\n"
        )
        (app / "resume.md").write_text(
            f"---\nartifact: resume\nlifecycle: in-flight\ngenerated: 2026-04-01\n"
            f"corpus_pin: {pin}\nsources:\n  - corpus/tidewater/batch.md\n---\n\n"
            "Built Project Lantern for nightly jobs.\n"
        )
        (app / "fit.md").write_text(
            f"---\nartifact: fit\ngenerated: 2026-04-01\n"
            f"corpus_pin: {pin}\nsources:\n  - corpus/tidewater/batch.md\n---\n\n"
            "Note mentions Project Lantern as internal context.\n"
        )
        (app / "cover-letter.md").write_text(
            f"---\nartifact: cover-letter\nlifecycle: submitted\ngenerated: 2026-04-01\n"
            f"corpus_pin: {pin}\nsources:\n  - corpus/tidewater/batch.md\n---\n\n"
            "Sent text mentioning Project Lantern.\n"
        )

        # Ordinary prose edit must not trigger [STALE-PIN].
        story.write_text(
            "---\n"
            "internal_names:\n"
            "  - Project Lantern\n"
            "facts_vetted:\n"
            "  - ran nightly batch jobs\n"
            "---\n\n"
            "Updated story prose only.\n"
        )
        subprocess.run(["git", "-C", tmp, "add", "corpus/tidewater/batch.md"], check=True)
        subprocess.run(["git", "-C", tmp, "commit", "-q", "-m", "prose edit"], check=True)

        out1 = section(run_cli(root).stdout, "EDITORIAL")
        r.check("live outbound resume with internal name is EDITORIAL",
                'kestrel-lead/resume.md — contains internal name "Project Lantern"' in out1, out1)
        r.check("non-outbound fit.md skips internal_names check",
                'fit.md — contains internal name' not in out1, out1)
        r.check("frozen cover-letter.md skips internal_names check",
                'cover-letter.md — contains internal name' not in out1, out1)
        r.check("ordinary prose edit does not trigger STALE-PIN",
                "[STALE-PIN]" not in out1, out1)

        # Load-bearing edit must trigger [STALE-PIN] on live resume, not frozen letter.
        story.write_text(
            "---\n"
            "internal_names:\n"
            "  - Project Lantern\n"
            "facts_vetted:\n"
            "  - ran nightly batch jobs\n"
            "---\n\n"
            "Updated story prose only.\n\n"
            "⚠️ Ceiling: never claim org-wide rollout.\n"
        )
        subprocess.run(["git", "-C", tmp, "add", "corpus/tidewater/batch.md"], check=True)
        subprocess.run(["git", "-C", tmp, "commit", "-q", "-m", "add ceiling"], check=True)

        out2 = section(run_cli(root).stdout, "EDITORIAL")
        r.check("load-bearing edit triggers STALE-PIN on live resume.md",
                f"kestrel-lead/resume.md — corpus_pin {pin} predates load-bearing edits in "
                "corpus/tidewater/batch.md (`[STALE-PIN]`)" in out2, out2)
        r.check("frozen cover-letter.md skips STALE-PIN",
                "cover-letter.md — corpus_pin" not in out2, out2)


def main() -> int:
    print(f"corpus doctor — {ROOT}\n")
    r = Report()
    check_examples(r)
    check_benchmark_quarantine(r)
    check_capability_citations(r)
    check_corpus_crossrefs(r)
    check_rendered_audits(r)
    return r.summary()


if __name__ == "__main__":
    sys.exit(main())
