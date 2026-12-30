#!/usr/bin/env python3
"""Tier 3f — the corpus scaffolder. No model, no network, no dependencies.

Pins `tools/scaffold.py` (`bootstrap`, `capability`, `story`) and verifies
created files against `tools/corpus_status.py`, `tools/corpus_doctor.py`, and
strict YAML parsing (when PyYAML is installed).

Run:  python3 evals/scaffold_checks.py
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import appthread as at  # noqa: E402
import corpus_status as cs  # noqa: E402

try:
    import yaml  # type: ignore
except ImportError:
    yaml = None

TOOL = ROOT / "tools" / "scaffold.py"
APPLY_TOOL = ROOT / "tools" / "apply_thread.py"
CHECK_RENDER = ROOT / "tools" / "check_render.py"
STATUS_TOOL = ROOT / "tools" / "corpus_status.py"
DOCTOR_TOOL = ROOT / "tools" / "corpus_doctor.py"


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
            print("corpus scaffolder: PASS")
            return 0
        print(f"corpus scaffolder: FAIL ({len(self.failures)})\n")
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


def check_yaml(r: Report, path: Path) -> None:
    if yaml is None:
        return
    parts = at.split_frontmatter(path.read_text())
    if not r.check(f"{path.name} has frontmatter for YAML check", parts is not None):
        return
    assert parts is not None
    data = yaml.safe_load("\n".join(parts[0]))
    r.check(f"{path.name} frontmatter parses as strict YAML mapping", isinstance(data, dict), repr(data))


def check_bootstrap(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        proc = run_cli("bootstrap", "--root", str(root))
        r.check("bootstrap exits 0 on empty dir", proc.returncode == 0, proc.stderr)
        gitignore = (root / ".gitignore").read_text()
        for entry in ("_inbox/", "*.pdf", "*.docx", ".DS_Store"):
            r.check(f"bootstrap .gitignore contains {entry}", entry in gitignore)
        for name in ("profile.md", "through-lines.md", "QUEUE.md", "LESSONS.md"):
            r.check(f"bootstrap creates corpus/{name}", (root / "corpus" / name).is_file())
        r.check("bootstrap creates corpus/_inbox/", (root / "corpus" / "_inbox").is_dir())
        for forbidden in ("applications", "corpus/capabilities", "corpus/personal-projects", "corpus/directions.md"):
            r.check(f"bootstrap does not create {forbidden}", not (root / forbidden).exists())

        status_proc = run_tool(STATUS_TOOL, root)
        r.check("corpus_status.py exits 0 on bootstrapped repo", status_proc.returncode == 0,
                status_proc.stdout + status_proc.stderr)
        doc_proc = run_tool(DOCTOR_TOOL, root)
        r.check(
            "corpus_doctor.py finds no BLOCKING, MECHANICAL, or EDITORIAL issues on bootstrapped repo",
            doc_proc.returncode == 0
            and "BLOCKING" not in doc_proc.stdout
            and "MECHANICAL" not in doc_proc.stdout
            and "EDITORIAL" not in doc_proc.stdout,
            doc_proc.stdout + doc_proc.stderr,
        )

        # Re-run preserves existing edits.
        profile = root / "corpus" / "profile.md"
        queue = root / "corpus" / "QUEUE.md"
        profile.write_text("# Edited profile\n")
        queue.write_text("# Edited queue\n")
        again = run_cli("bootstrap", "--root", str(root))
        r.check("bootstrap re-run exits 0", again.returncode == 0, again.stderr)
        r.check("bootstrap re-run preserves existing files",
                profile.read_text() == "# Edited profile\n" and queue.read_text() == "# Edited queue\n")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        gi = root / ".gitignore"
        gi.write_text("node_modules/\n_inbox/\n")
        proc = run_cli("bootstrap", "--root", str(root))
        r.check("bootstrap updates existing .gitignore", proc.returncode == 0, proc.stderr)
        lines = gi.read_text().splitlines()
        r.check(
            "existing .gitignore lines preserved and only missing entries appended",
            lines[:2] == ["node_modules/", "_inbox/"]
            and lines.count("_inbox/") == 1
            and "*.pdf" in lines and "*.docx" in lines and ".DS_Store" in lines,
            repr(lines),
        )


def check_capability_and_story(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        corpus = root / "corpus"

        cap = run_cli(
            "capability",
            "--name", "PostgreSQL: Core",
            "--slug", "postgresql",
            "--cover", "PostgreSQL",
            "--cover", "postgres",
            "--question", "How deep is your Postgres?",
            "--date", "2026-04-01",
            "--root", str(root),
        )
        r.check("capability exits 0", cap.returncode == 0, cap.stderr)
        cap_path = corpus / "capabilities" / "postgresql.md"
        r.check("capability writes corpus/capabilities/postgresql.md", cap_path.is_file())
        check_yaml(r, cap_path)

        # Default --cover uses [slug].
        cap_default = run_cli("capability", "--name", "Redis", "--date", "2026-04-01", "--root", str(root))
        r.check("capability with default cover exits 0", cap_default.returncode == 0, cap_default.stderr)
        r.check("capability default cover matches slug",
                cs.coverage(corpus) == {"postgresql", "postgres", "redis"}, repr(cs.coverage(corpus)))
        r.check("cs.uncovering is empty", cs.uncovering(corpus) == [], repr(cs.uncovering(corpus)))

        # Story with YAML-special title and --tech list.
        st = run_cli(
            "story",
            "--company", "tidewater",
            "--title", "Batch cutover: 06:00 deadline #1",
            "--slug", "batch-cutover",
            "--role", "Technical Lead",
            "--tech", "PostgreSQL",
            "--tech", "airflow",
            "--root", str(root),
        )
        r.check("story exits 0", st.returncode == 0, st.stderr)
        st_path = corpus / "tidewater" / "batch-cutover.md"
        r.check("story writes corpus/tidewater/batch-cutover.md", st_path.is_file())
        check_yaml(r, st_path)

        # Story with no --tech writes technologies: [] and is not untagged.
        st_empty = run_cli(
            "story",
            "--company", "tidewater",
            "--title", "On-call rotation",
            "--root", str(root),
        )
        r.check("story without --tech exits 0", st_empty.returncode == 0, st_empty.stderr)
        r.check("story without --tech is not untagged", cs.untagged(corpus) == [], repr(cs.untagged(corpus)))

        # End-to-end check with corpus_status.py.
        uncov = [(n, t) for n, t, _ in cs.uncovered(corpus)]
        r.check("end-to-end uncovered list finds only airflow", uncov == [(1, "airflow")], repr(uncov))
        r.check("corpus_status.py exits 0", run_tool(STATUS_TOOL, root).returncode == 0)

        # Error paths leave disk untouched.
        cap_before = cap_path.read_text()
        st_before = st_path.read_text()
        r.check("duplicate capability exits 2 without overwrite",
                run_cli("capability", "--name", "PostgreSQL", "--slug", "postgresql", "--root", str(root)).returncode == 2
                and cap_path.read_text() == cap_before)
        r.check("invalid --cover with space exits 2",
                run_cli("capability", "--name", "Go", "--cover", "go lang", "--root", str(root)).returncode == 2)
        r.check("invalid --cover with colon exits 2",
                run_cli("capability", "--name", "Go", "--cover", "go:1", "--root", str(root)).returncode == 2)
        r.check("invalid capability --slug exits 2",
                run_cli("capability", "--name", "Go", "--slug", "Bad_Slug", "--root", str(root)).returncode == 2)
        r.check("duplicate story exits 2 without overwrite",
                run_cli("story", "--company", "tidewater", "--title", "Dup", "--slug", "batch-cutover", "--root", str(root)).returncode == 2
                and st_path.read_text() == st_before)
        r.check("story --company capabilities exits 2",
                run_cli("story", "--company", "capabilities", "--title", "Arc", "--root", str(root)).returncode == 2)
        r.check("story --company _inbox exits 2",
                run_cli("story", "--company", "_inbox", "--title", "Arc", "--root", str(root)).returncode == 2)
        r.check("story --slug background exits 2",
                run_cli("story", "--company", "tidewater", "--title", "Bg", "--slug", "background", "--root", str(root)).returncode == 2)
        r.check("story invalid --tech exits 2",
                run_cli("story", "--company", "tidewater", "--title", "Bad", "--tech", "apache kafka", "--root", str(root)).returncode == 2)


def check_artifact(r: Report) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        run_cli("bootstrap", "--root", str(root))
        run_cli(
            "story", "--company", "tidewater", "--title", "Batch cutover",
            "--tech", "postgresql", "--root", str(root),
        )
        # Seed forbidden _inbox/ and benchmarks/ files to confirm they are rejected.
        (root / "corpus" / "_inbox" / "raw.md").write_text("unvetted\n")
        (root / "benchmarks").mkdir()
        (root / "benchmarks" / "ex.md").write_text("benchmark\n")

        subprocess.run(["git", "init", "-q", str(root)], check=True, capture_output=True)
        subprocess.run(["git", "-C", str(root), "config", "user.email", "t@example.com"], check=True)
        subprocess.run(["git", "-C", str(root), "config", "user.name", "Test"], check=True)
        subprocess.run(["git", "-C", str(root), "add", "corpus/profile.md", "corpus/tidewater/batch-cutover.md"], check=True)
        subprocess.run(["git", "-C", str(root), "commit", "-q", "-m", "seed"], check=True)
        head_sha = subprocess.check_output(
            ["git", "-C", str(root), "rev-parse", "--short", "HEAD"], text=True
        ).strip()

        opened = subprocess.run(
            [sys.executable, str(APPLY_TOOL), "open",
             "--company", "Northstar", "--role", "Platform Eng",
             "--slug", "northstar-platform-eng", "--date", "2026-04-01", "--root", str(root)],
            capture_output=True, text=True, timeout=60,
        )
        r.check("apply_thread.py open prepares tailored folder", opened.returncode == 0, opened.stderr)

        # Tailored resume and cover letter.
        t_res = run_cli(
            "artifact", "--kind", "resume", "--application", "northstar-platform-eng",
            "--source", "corpus/profile.md", "--source", "corpus/tidewater/batch-cutover.md",
            "--date", "2026-04-02", "--root", str(root),
        )
        t_res_path = root / "applications" / "northstar-platform-eng" / "resume.md"
        r.check("tailored resume exits 0", t_res.returncode == 0 and t_res_path.is_file(), t_res.stderr)
        t_res_text = t_res_path.read_text()
        r.check(
            "tailored resume sets in-flight, application, git corpus_pin, and auto-adds jd.md",
            "lifecycle: in-flight" in t_res_text
            and "application: northstar-platform-eng" in t_res_text
            and f"corpus_pin: {head_sha}" in t_res_text
            and "  - applications/northstar-platform-eng/jd.md" in t_res_text,
            t_res_text,
        )
        check_yaml(r, t_res_path)

        t_cl = run_cli(
            "artifact", "--kind", "cover-letter", "--application", "northstar-platform-eng",
            "--source", "corpus/profile.md", "--date", "2026-04-02", "--root", str(root),
        )
        t_cl_path = root / "applications" / "northstar-platform-eng" / "cover-letter.md"
        r.check("tailored cover-letter exits 0", t_cl.returncode == 0 and t_cl_path.is_file(), t_cl.stderr)
        check_yaml(r, t_cl_path)

        # Baseline resume and baseline cover letter.
        b_res = run_cli(
            "artifact", "--kind", "resume", "--source", "corpus/profile.md",
            "--date", "2026-04-02", "--root", str(root),
        )
        b_res_path = root / "resume.md"
        r.check("baseline resume exits 0", b_res.returncode == 0 and b_res_path.is_file(), b_res.stderr)
        b_res_text = b_res_path.read_text()
        r.check(
            "baseline resume sets lifecycle: baseline and omits application:",
            "lifecycle: baseline" in b_res_text and "application:" not in b_res_text,
            b_res_text,
        )
        check_yaml(r, b_res_path)

        b_cl = run_cli(
            "artifact", "--kind", "cover-letter", "--family", "backend",
            "--source", "corpus/profile.md", "--date", "2026-04-02", "--root", str(root),
        )
        b_cl_path = root / "cover-letter-backend.md"
        r.check("baseline cover-letter exits 0", b_cl.returncode == 0 and b_cl_path.is_file(), b_cl.stderr)
        check_yaml(r, b_cl_path)

        # All four scaffolded artifacts pass check_render.py cleanly.
        cr_proc = subprocess.run(
            [sys.executable, str(CHECK_RENDER), str(t_res_path), str(t_cl_path),
             str(b_res_path), str(b_cl_path), "--root", str(root)],
            capture_output=True, text=True, timeout=60,
        )
        r.check("check_render.py passes on all scaffolded artifacts", cr_proc.returncode == 0,
                cr_proc.stdout + cr_proc.stderr)

        # Error paths leave disk untouched.
        before = t_res_path.read_text()
        r.check("baseline cover-letter without --family exits 2",
                run_cli("artifact", "--kind", "cover-letter", "--root", str(root)).returncode == 2)
        r.check("tailored artifact for missing application exits 2",
                run_cli("artifact", "--kind", "resume", "--application", "no-such-app", "--root", str(root)).returncode == 2)
        r.check("artifact with --application and --family exits 2",
                run_cli("artifact", "--kind", "resume", "--application", "northstar-platform-eng",
                        "--family", "backend", "--root", str(root)).returncode == 2)
        r.check("artifact citing _inbox/ exits 2",
                run_cli("artifact", "--kind", "resume", "--source", "corpus/_inbox/raw.md", "--root", str(root)).returncode == 2)
        r.check("artifact citing benchmarks/ exits 2",
                run_cli("artifact", "--kind", "resume", "--source", "benchmarks/ex.md", "--root", str(root)).returncode == 2)
        r.check("artifact citing missing source exits 2",
                run_cli("artifact", "--kind", "resume", "--source", "corpus/missing.md", "--root", str(root)).returncode == 2)
        r.check("duplicate artifact exits 2 without overwrite",
                run_cli("artifact", "--kind", "resume", "--application", "northstar-platform-eng",
                        "--root", str(root)).returncode == 2
                and t_res_path.read_text() == before)


def main() -> int:
    print(f"corpus scaffolder — {ROOT}\n")
    r = Report()
    check_bootstrap(r)
    check_capability_and_story(r)
    check_artifact(r)
    return r.summary()


if __name__ == "__main__":
    sys.exit(main())
