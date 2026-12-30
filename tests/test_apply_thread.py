#!/usr/bin/env python3
"""Tier 3d — the application thread scaffolder. No model, no network, no dependencies.

Pins `tools/apply_thread.py` on temp corpora: `open` writes conformant
`application.md`, `jd.md`, and `_inbox/` matching the templates and passing both
`application_status.py` and `corpus_doctor.py`; `event` appends validated events
to both `events:` and `## Log`, preserves existing lines and comments, writes
`sent:` blocks on `sent`, and rejects bad inputs without modifying disk.

Run:  python3 tests/test_apply_thread.py
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import appthread as at  # noqa: E402

TOOL = ROOT / "tools" / "apply_thread.py"
STATUS_TOOL = ROOT / "tools" / "application_status.py"
DOCTOR_TOOL = ROOT / "tools" / "corpus_doctor.py"
BEGIN = "<!-- BEGIN VERBATIM POSTING -->"
END = "<!-- END VERBATIM POSTING -->"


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
            print("apply thread scaffolder: PASS")
            return 0
        print(f"apply thread scaffolder: FAIL ({len(self.failures)})\n")
        for f in self.failures:
            print(f"  ✗ {f}")
        return 1


def run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(TOOL), *args],
        capture_output=True, text=True, timeout=60,
    )


def run_tool(tool: Path, root: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(tool), str(root)],
        capture_output=True, text=True, timeout=60,
    )


def required_keys(template_rel: str) -> list[str]:
    text = (ROOT / template_rel).read_text()
    parts = at.split_frontmatter(text)
    out = []
    for line in (parts[0] if parts else []):
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):", line)
        if m and "# optional" not in line:
            out.append(m.group(1))
    return out


def top_keys(text: str) -> list[str]:
    parts = at.split_frontmatter(text)
    assert parts is not None
    return [m.group(1) for ln in parts[0] if (m := re.match(r"^([A-Za-z_][A-Za-z0-9_]*):", ln))]


def check_open_happy(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        posting = root / "posting.txt"
        verbatim = "Line one of posting.\nLine two with 100% verbatim text.\n"
        posting.write_text(verbatim)

        proc = run_cli(
            "open",
            "--company", "Northstar Rail",
            "--role", "Platform Engineer",
            "--found-via", "company careers page",
            "--url", "https://example.com/jobs/1",
            "--capture-method", "rendered in a browser, innerText",
            "--posting-file", str(posting),
            "--date", "2026-04-01",
            "--root", str(root),
        )
        r.check("open exits 0", proc.returncode == 0, proc.stderr)
        folder = root / "applications" / "northstar-rail-platform-engineer"
        r.check("open derives kebab-case slug", folder.is_dir(), str(list((root / "applications").iterdir())))
        r.check("open creates _inbox/", (folder / "_inbox").is_dir())
        r.check("open creates application.md and jd.md",
                (folder / "application.md").is_file() and (folder / "jd.md").is_file())

        app_text = (folder / "application.md").read_text()
        jd_text = (folder / "jd.md").read_text()
        app_keys = top_keys(app_text)
        jd_keys = top_keys(jd_text)

        for key in required_keys("skills/apply/templates/application.md"):
            r.check(f"application.md has required key {key!r}", key in app_keys, repr(app_keys))
        for key in required_keys("skills/apply/templates/jd.md"):
            r.check(f"jd.md has required key {key!r}", key in jd_keys, repr(jd_keys))
        r.check("application.md has no status: or lifecycle:",
                "status" not in app_keys and "lifecycle" not in app_keys, repr(app_keys))

        i, j = jd_text.index(BEGIN), jd_text.index(END)
        between = jd_text[i + len(BEGIN):j].strip() + "\n"
        r.check("jd.md preserves posting verbatim between markers", between == verbatim, repr(between))
        r.check("jd.md ends at END marker", jd_text[j + len(END):].strip() == "")

        status_proc = run_tool(STATUS_TOOL, root)
        r.check(
            "application_status.py reports opened thread conformant",
            status_proc.returncode == 0 and "NEEDS ATTENTION" not in status_proc.stdout,
            status_proc.stdout + status_proc.stderr,
        )
        doc_proc = run_tool(DOCTOR_TOOL, root)
        r.check(
            "corpus_doctor.py finds no BLOCKING, MECHANICAL, or EDITORIAL issues on opened thread",
            doc_proc.returncode == 0
            and "BLOCKING" not in doc_proc.stdout
            and "MECHANICAL" not in doc_proc.stdout
            and "EDITORIAL" not in doc_proc.stdout,
            doc_proc.stdout + doc_proc.stderr,
        )

        # YAML-special characters in company/role stay readable.
        special = run_cli(
            "open",
            "--company", "Acme: North #1",
            "--role", "Lead: Data & Infra",
            "--slug", "acme-special",
            "--date", "2026-04-02",
            "--root", str(root),
        )
        r.check("open handles YAML-special characters cleanly", special.returncode == 0, special.stderr)
        sp_text = (root / "applications" / "acme-special" / "application.md").read_text()
        sp_parts = at.split_frontmatter(sp_text)
        r.check(
            "YAML-special company/role round-trip via appthread",
            sp_parts is not None and at.parse_events(sp_parts[0]) == [("2026-04-02", "opened")],
            sp_text,
        )


def check_open_errors(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        r.check(
            "invalid --slug exits 2",
            run_cli("open", "--company", "A", "--role", "B", "--slug", "Bad_Slug!", "--root", str(root)).returncode == 2,
        )
        r.check(
            "invalid --date exits 2",
            run_cli("open", "--company", "A", "--role", "B", "--date", "2026-06-31", "--root", str(root)).returncode == 2,
        )
        ok = run_cli("open", "--company", "A", "--role", "B", "--slug", "a-b", "--date", "2026-04-01", "--root", str(root))
        r.check("first open succeeds", ok.returncode == 0, ok.stderr)
        marker = root / "applications" / "a-b" / "application.md"
        before = marker.read_text()
        dup = run_cli("open", "--company", "A", "--role", "B", "--slug", "a-b", "--date", "2026-04-02", "--root", str(root))
        r.check("existing folder exits 2 without overwriting", dup.returncode == 2 and marker.read_text() == before)


def check_event_happy(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        folder = root / "applications" / "kestrel-lead"
        folder.mkdir(parents=True)
        app = folder / "application.md"
        original_lines = (
            "---\n"
            "company: Kestrel\n"
            "role: Lead\n"
            "opened: 2026-04-01\n"
            "events:  # preserve this comment\n"
            "  - 2026-04-01 opened  # initial\n"
            "contacts:\n"
            "  - recruiter: email\n"
            "---\n\n"
            "# Kestrel — Lead\n\n"
            "Waiting on fit check. Next move: user.\n\n"
            "## Log\n\n"
            "<details>\n<summary>Earlier</summary>\n\n"
            "- 2026-04-01 — **opened** — captured posting.\n\n"
            "</details>\n\n"
            "## Open questions\n\n"
            "- Ask about team shape.\n"
        )
        app.write_text(original_lines)

        p1 = run_cli(
            "event", "kestrel-lead", "fit-checked",
            "--date", "2026-04-02",
            "--note", "Five backed,\n  two thin.",
            "--root", str(root),
        )
        r.check("event appends fit-checked by slug", p1.returncode == 0, p1.stderr)
        p2 = run_cli(
            "event", str(folder), "inbound",
            "--date", "2026-04-03",
            "--note", "Recruiter replied with dates.",
        )
        r.check("event appends inbound by explicit folder path", p2.returncode == 0, p2.stderr)

        mid = app.read_text()
        r.check("existing comment and contacts: preserved",
                "events:  # preserve this comment" in mid
                and "  - 2026-04-01 opened  # initial" in mid
                and "contacts:\n  - recruiter: email" in mid, mid)
        r.check("existing log line and details block preserved verbatim",
                "- 2026-04-01 — **opened** — captured posting." in mid
                and "<details>" in mid and "</details>" in mid
                and "- 2026-04-02 — **fit-checked** — Five backed, two thin." in mid
                and "- 2026-04-03 — **inbound** — Recruiter replied with dates." in mid, mid)
        r.check("Open questions section preserved", "## Open questions\n\n- Ask about team shape." in mid, mid)

        (folder / "resume.md").write_text("---\nartifact: resume\nlifecycle: submitted\ngenerated: 2026-04-04\n---\n\nbody\n")
        p3 = run_cli(
            "event", "kestrel-lead", "sent",
            "--date", "2026-04-04",
            "--note", "Sent via portal.",
            "--sent-artifact", "resume.md",
            "--root", str(root),
        )
        r.check("event appends sent with --sent-artifact", p3.returncode == 0, p3.stderr)
        status_proc = run_tool(STATUS_TOOL, root)
        r.check(
            "application_status.py reports sent thread conformant at stage sent",
            status_proc.returncode == 0
            and re.search(r"kestrel-lead\s+sent\b", status_proc.stdout) is not None,
            status_proc.stdout + status_proc.stderr,
        )

        # Baseline-only sent thread.
        run_cli("open", "--company", "Base", "--role", "Eng", "--slug", "base-eng", "--date", "2026-04-01", "--root", str(root))
        pb = run_cli(
            "event", "base-eng", "sent",
            "--date", "2026-04-02",
            "--note", "Sent baseline resume.",
            "--sent-baseline", "rendered/resume.md",
            "--baseline-pin", "a3f19c2",
            "--root", str(root),
        )
        r.check("event appends baseline-only sent", pb.returncode == 0, pb.stderr)
        b_text = (root / "applications" / "base-eng" / "application.md").read_text()
        r.check(
            "baseline-only sent writes artifacts: [], baselines:, and baseline_pin:",
            "  artifacts: []" in b_text
            and "  baselines:\n    - rendered/resume.md" in b_text
            and "  baseline_pin: a3f19c2" in b_text,
            b_text,
        )
        r.check("application_status.py accepts baseline-only sent thread",
                run_tool(STATUS_TOOL, root).returncode == 0)

        # Hash-pinned PDF opt-out where resume.pdf is absent on disk.
        run_cli("open", "--company", "Hash", "--role", "Eng", "--slug", "hash-eng", "--date", "2026-04-01", "--root", str(root))
        (root / "applications" / "hash-eng" / "resume.md").write_text(
            "---\nartifact: resume\nlifecycle: submitted\ngenerated: 2026-04-02\n"
            "submitted:\n  date: 2026-04-02\n  as: resume.pdf\n  sha256: 0f0f0f0f\n---\n\nbody\n"
        )
        ph = run_cli(
            "event", "hash-eng", "sent",
            "--date", "2026-04-02",
            "--note", "Sent PDF with sha256 opt-out.",
            "--sent-artifact", "resume.pdf",
            "--root", str(root),
        )
        r.check("event accepts absent PDF with hash-pinned Markdown sibling", ph.returncode == 0, ph.stderr)

        # Pasted-only sent thread with an untracked working PDF beside it.
        run_cli("open", "--company", "Paste", "--role", "Eng", "--slug", "paste-eng", "--date", "2026-04-01", "--root", str(root))
        (root / "applications" / "paste-eng" / "cover-letter.md").write_text(
            "---\nartifact: cover-letter\nlifecycle: submitted\ngenerated: 2026-04-02\n---\n\nbody\n"
        )
        (root / "applications" / "paste-eng" / "cover-letter.pdf").write_bytes(b"%PDF-1.4\n")
        pp = run_cli(
            "event", "paste-eng", "sent",
            "--date", "2026-04-02",
            "--note", "Pasted cover letter into form.",
            "--sent-pasted", "cover-letter.md",
            "--root", str(root),
        )
        r.check("event appends pasted-only sent", pp.returncode == 0, pp.stderr)
        p_text = (root / "applications" / "paste-eng" / "application.md").read_text()
        r.check(
            "pasted-only sent writes artifacts: [] and pasted:",
            "  artifacts: []" in p_text and "  pasted:\n    - cover-letter.md" in p_text,
            p_text,
        )
        r.check("application_status.py accepts pasted-only sent thread with working PDF",
                run_tool(STATUS_TOOL, root).returncode == 0)

        # Combined artifact + pasted sent thread.
        run_cli("open", "--company", "Combo", "--role", "Eng", "--slug", "combo-eng", "--date", "2026-04-01", "--root", str(root))
        (root / "applications" / "combo-eng" / "resume.md").write_text(
            "---\nartifact: resume\nlifecycle: submitted\ngenerated: 2026-04-02\n---\n\nbody\n"
        )
        (root / "applications" / "combo-eng" / "cover-letter.md").write_text(
            "---\nartifact: cover-letter\nlifecycle: submitted\ngenerated: 2026-04-02\n---\n\nbody\n"
        )
        pc = run_cli(
            "event", "combo-eng", "sent",
            "--date", "2026-04-02",
            "--note", "Uploaded resume and pasted letter.",
            "--sent-artifact", "resume.md",
            "--sent-pasted", "cover-letter.md",
            "--root", str(root),
        )
        r.check("event appends sent with both --sent-artifact and --sent-pasted", pc.returncode == 0, pc.stderr)
        r.check("application_status.py accepts combined artifact + pasted thread",
                run_tool(STATUS_TOOL, root).returncode == 0)


def check_event_errors(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        run_cli("open", "--company", "Err", "--role", "Co", "--slug", "err-co", "--date", "2026-04-10", "--root", str(root))
        app = root / "applications" / "err-co" / "application.md"

        r.check("unknown event exits 2",
                run_cli("event", "err-co", "ghosted", "--date", "2026-04-11", "--note", "x", "--root", str(root)).returncode == 2)
        r.check("invalid calendar date exits 2",
                run_cli("event", "err-co", "inbound", "--date", "2026-06-31", "--note", "x", "--root", str(root)).returncode == 2)
        r.check("backwards date exits 2",
                run_cli("event", "err-co", "inbound", "--date", "2026-04-09", "--note", "x", "--root", str(root)).returncode == 2)
        r.check("sent without artifact or baseline exits 2",
                run_cli("event", "err-co", "sent", "--date", "2026-04-11", "--note", "x", "--root", str(root)).returncode == 2)
        r.check("sent with missing artifact exits 2",
                run_cli("event", "err-co", "sent", "--date", "2026-04-11", "--note", "x",
                        "--sent-artifact", "missing.md", "--root", str(root)).returncode == 2)
        r.check("--sent-artifact on non-sent event exits 2",
                run_cli("event", "err-co", "inbound", "--date", "2026-04-11", "--note", "x",
                        "--sent-artifact", "resume.md", "--root", str(root)).returncode == 2)
        r.check("--sent-pasted with missing file exits 2",
                run_cli("event", "err-co", "sent", "--date", "2026-04-11", "--note", "x",
                        "--sent-pasted", "missing.md", "--root", str(root)).returncode == 2)
        r.check("--sent-pasted on non-sent event exits 2",
                run_cli("event", "err-co", "inbound", "--date", "2026-04-11", "--note", "x",
                        "--sent-pasted", "cover-letter.md", "--root", str(root)).returncode == 2)

        # Second sent event must fail.
        (root / "applications" / "err-co" / "resume.md").write_text("---\nartifact: resume\nlifecycle: submitted\n---\n")
        ok = run_cli("event", "err-co", "sent", "--date", "2026-04-11", "--note", "first send",
                     "--sent-artifact", "resume.md", "--root", str(root))
        r.check("first sent succeeds", ok.returncode == 0, ok.stderr)
        before = app.read_text()
        second = run_cli("event", "err-co", "sent", "--date", "2026-04-12", "--note", "second send",
                         "--sent-artifact", "resume.md", "--root", str(root))
        r.check("second sent exits 2 without modifying file", second.returncode == 2 and app.read_text() == before)

        # Unmigrated thread (no events: block) must fail without modifying file.
        unmig = root / "applications" / "unmigrated"
        unmig.mkdir()
        unmig_app = unmig / "application.md"
        unmig_text = "---\ncompany: Old\nrole: Role\n---\n\n# Old — Role\n\n## Log\n\n- 2026-01-01 — **opened** — old\n"
        unmig_app.write_text(unmig_text)
        p_unmig = run_cli("event", "unmigrated", "inbound", "--date", "2026-04-12", "--note", "x", "--root", str(root))
        r.check("unmigrated thread exits 2 without modifying file",
                p_unmig.returncode == 2 and unmig_app.read_text() == unmig_text)


def check_jd_command(r: Report) -> None:
    example_jd = ROOT / "examples" / "applications" / "kestrel-freight-engineering-lead" / "jd.md"
    p = run_cli("check-jd", str(example_jd))
    r.check("check-jd passes on example jd.md", p.returncode == 0, p.stdout + p.stderr)

    long_body = (
        "We are hiring a backend engineer to run reliable nightly batch pipelines, "
        "maintain contractual morning delivery targets, collaborate across scheduler "
        "and platform teams, and improve on-call ergonomics with clear runbooks and "
        "evidence-based alert tuning."
    )

    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        good_jd = base / "good.md"
        good_jd.write_text(
            "---\nsource_url: https://example.com/j\ncaptured: 2026-04-01\n"
            "capture_method: rendered in a browser, innerText\n---\n\n"
            "# Role\n\n<!-- BEGIN VERBATIM POSTING -->\n\n"
            f"{long_body}\n\n<!-- END VERBATIM POSTING -->\n"
        )
        raw_same = base / "raw-same.txt"
        raw_same.write_text("\n\n".join(long_body.split("  ")) + "\n")
        p = run_cli("check-jd", str(good_jd), "--diff", str(raw_same))
        r.check("check-jd --diff passes on matching word sequence", p.returncode == 0, p.stdout + p.stderr)

        raw_diff = base / "raw-diff.txt"
        raw_diff.write_text(long_body.replace("reliable", "realtime"))
        p = run_cli("check-jd", str(good_jd), "--diff", str(raw_diff))
        r.check("check-jd --diff fails on mismatched word", p.returncode == 1 and "mismatch" in p.stdout, p.stdout)

        bad_cases = {
            "missing END marker": "---\ncapture_method: pasted by the user\n---\n<!-- BEGIN VERBATIM POSTING -->\n" + long_body,
            "duplicate BEGIN marker": "---\ncapture_method: pasted by the user\n---\n<!-- BEGIN VERBATIM POSTING -->\n<!-- BEGIN VERBATIM POSTING -->\n" + long_body + "\n<!-- END VERBATIM POSTING -->\n",
            "inverted markers": "---\ncapture_method: pasted by the user\n---\n<!-- END VERBATIM POSTING -->\n" + long_body + "\n<!-- BEGIN VERBATIM POSTING -->\n",
            "short stub": "---\ncapture_method: pasted by the user\n---\n<!-- BEGIN VERBATIM POSTING -->\ntoo short\n<!-- END VERBATIM POSTING -->\n",
            "trailing commentary": "---\ncapture_method: pasted by the user\n---\n<!-- BEGIN VERBATIM POSTING -->\n" + long_body + "\n<!-- END VERBATIM POSTING -->\nSummary here.\n",
            "HTML tag in verbatim block": "---\ncapture_method: pasted by the user\n---\n<!-- BEGIN VERBATIM POSTING -->\n<p>" + long_body + "</p>\n<!-- END VERBATIM POSTING -->\n",
            "disallowed capture_method": "---\ncapture_method: WebFetch summary\n---\n<!-- BEGIN VERBATIM POSTING -->\n" + long_body + "\n<!-- END VERBATIM POSTING -->\n",
        }
        for label, content in bad_cases.items():
            f = base / (label.replace(" ", "-") + ".md")
            f.write_text(content)
            proc = run_cli("check-jd", str(f))
            r.check(f"check-jd rejects {label}", proc.returncode == 1, f"rc={proc.returncode} out={proc.stdout}")

        r.check("check-jd missing file exits 2", run_cli("check-jd", str(base / "absent.md")).returncode == 2)


def main() -> int:
    print(f"apply thread scaffolder — {ROOT}\n")
    r = Report()
    check_open_happy(r)
    check_open_errors(r)
    check_event_happy(r)
    check_event_errors(r)
    check_jd_command(r)
    return r.summary()


if __name__ == "__main__":
    sys.exit(main())
