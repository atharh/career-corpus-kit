#!/usr/bin/env python3
"""Unit tests for `tools/check_prep.py`. No model, no network, stdlib only.

Run:  python3 tests/test_check_prep.py
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_prep as cp  # noqa: E402

TOOL = ROOT / "tools" / "check_prep.py"
EXAMPLE_APP = ROOT / "examples" / "applications" / "kestrel-freight-engineering-lead"
TEMPLATE = cp.DEFAULT_TEMPLATE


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
            print("prep checker: PASS")
            return 0
        print(f"prep checker: FAIL ({len(self.failures)})\n")
        for f in self.failures:
            print(f"  ✗ {f}")
        return 1


def run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(TOOL), *args],
        capture_output=True, text=True, timeout=60,
    )


def _style_block() -> str:
    text = TEMPLATE.read_text()
    m = cp.STYLE_RE.search(text)
    assert m is not None
    return m.group(0)


def _write_pack(
    folder: Path,
    *,
    say_html: str,
    story_answer: str,
    style: str | None = None,
) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    style_text = _style_block() if style is None else style
    (folder / "interview-prep.md").write_text("# Prep\n\nOpening line.\n")
    (folder / "03-story-bank.md").write_text(
        f"# Stories\n\n**Spoken answer:**\n\n> {story_answer}\n"
    )
    (folder / "06-interview-script.html").write_text(
        f"<!doctype html><html><head>{style_text}</head><body>{say_html}</body></html>\n"
    )


def check_cases(r: Report) -> None:
    p = run_cli(str(EXAMPLE_APP))
    r.check("example application prep pack passes check_prep", p.returncode == 0, p.stdout + p.stderr)

    good_ans = "First sentence here. Second sentence here. Third sentence here."
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)

        ok_dir = base / "ok"
        _write_pack(ok_dir, say_html=f'<p class="say">{good_ans}</p>', story_answer=good_ans)
        r.check("clean synthetic pack exits 0", run_cli(str(ok_dir)).returncode == 0)

        bad_style = base / "bad-style"
        _write_pack(
            bad_style,
            say_html=f'<p class="say">{good_ans}</p>',
            story_answer=good_ans,
            style="<style>body { color: red; }</style>",
        )
        p = run_cli(str(bad_style))
        r.check("altered stylesheet exits 1", p.returncode == 1 and "style" in p.stdout, p.stdout)

        invented = base / "invented"
        _write_pack(
            invented,
            say_html=f'<p class="say">{good_ans}</p><p class="say">Unbacked extra line.</p>',
            story_answer=good_ans,
        )
        p = run_cli(str(invented))
        r.check("invented SAY line exits 1", p.returncode == 1 and "SAY-FROM-PACK" in p.stdout, p.stdout)

        dupe = base / "dupe"
        _write_pack(
            dupe,
            say_html=f'<p class="say">{good_ans}</p><p class="say">{good_ans}</p>',
            story_answer=good_ans,
        )
        p = run_cli(str(dupe))
        r.check("duplicate SAY line exits 1", p.returncode == 1 and "SAY-IT-ONCE" in p.stdout, p.stdout)

        short_ans = "Only one sentence. Only two sentences."
        short_dir = base / "short"
        _write_pack(short_dir, say_html=f'<p class="say">{short_ans}</p>', story_answer=short_ans)
        p = run_cli(str(short_dir))
        r.check("2-sentence spoken answer exits 1", p.returncode == 1 and "2 sentences" in p.stdout, p.stdout)

        long_ans = "One. Two. Three. Four. Five."
        long_dir = base / "long"
        _write_pack(long_dir, say_html=f'<p class="say">{long_ans}</p>', story_answer=long_ans)
        p = run_cli(str(long_dir))
        r.check("5-sentence spoken answer exits 1", p.returncode == 1 and "5 sentences" in p.stdout, p.stdout)

        missing_ans = base / "missing-ans"
        _write_pack(missing_ans, say_html='<p class="say">Opening line.</p>', story_answer=good_ans)
        p = run_cli(str(missing_ans))
        r.check("omitted spoken answer exits 1", p.returncode == 1 and "missing or altered" in p.stdout, p.stdout)

        r.check("missing directory exits 2", run_cli(str(base / "nope")).returncode == 2)
        empty = base / "empty"
        empty.mkdir()
        r.check("missing 06-interview-script.html exits 2", run_cli(str(empty)).returncode == 2)


def main() -> int:
    print(f"prep checker — {ROOT}\n")
    r = Report()
    check_cases(r)
    return r.summary()


if __name__ == "__main__":
    sys.exit(main())
