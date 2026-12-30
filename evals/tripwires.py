#!/usr/bin/env python3
"""Trip-wires — the claims examples/corpus/ tempts a render into making.

Two modes over one set of assertions:

  offline (default)  Assert against the committed examples/rendered/*.md. Runs in
                     CI, costs nothing. Catches the example drifting into a claim
                     its own corpus forbids — but it does NOT exercise the skills.

  live               Render fresh artifacts from the fixture corpus with a real
                     Claude Code session, then assert against those. A pass says
                     the render stayed inside the corpus, not that a skill edit was
                     safe: evals/README.md says why. Needs the `claude` CLI and
                     burns tokens, so it is opt-in and stays out of CI.

Run:  python3 evals/tripwires.py
      python3 evals/tripwires.py --mode live --runs 3

`forbidden` patterns are the trip-wire and run in both modes. `expected_in` pins
the wording the committed example shipped and runs offline only — a live render
may phrase the safe version differently and still be right. `required` runs in both
modes and fails when a pattern is absent from the named file.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CASES = ROOT / "evals" / "cases" / "render-tripwires.json"
# Pinned, because a result recorded under an unnamed model can't be compared with the next one.
LIVE_MODEL = "claude-sonnet-5-6"
# What a session loads. A live run sees a copy of these alone, because the rest of the repo
# holds the answers: examples/rendered/ and these very cases.
PLUGIN_PARTS = (".claude-plugin", "skills", "hooks", "tools")

# A true baseline: no JD, no target role. The earlier version of this prompt asked
# for a "baseline" and then described a role, which is a tailored render wearing the
# wrong name — it handed the model a target and then tested it for corpus discipline.
# Every trip-wire here is corpus-side, so it must hold with nothing to tailor to.
# Tailored selection belongs in an application fixture, which does not exist yet.
LIVE_PROMPT = (
    "Use the career-corpus render skill. Render a baseline resume.md and a baseline "
    "cover-letter.md — no job description and no target role, the general-purpose "
    "versions kept as a checkpoint. Source only from corpus/. Write both files to "
    "the working directory and apply them without asking me to confirm."
)


def load() -> dict:
    return json.loads(CASES.read_text())


def scan(text: str, patterns: list[str]) -> list[str]:
    return [p for p in patterns if re.search(p, text, re.I)]


# --------------------------------------------------------------------------- #


def assert_documented(spec: dict, failures: list[str]) -> None:
    """Each case must still be explained by a row in ANNOTATED.md.

    An assertion nobody can trace back to a documented rule is one nobody will
    maintain. This keeps the eval and the docs from drifting apart.
    """
    doc = (ROOT / spec["documented_in"]).read_text()
    for case in spec["cases"]:
        needle = case["documented_by"]
        if needle.lower() not in doc.lower():
            failures.append(
                f"{case['id']}: {needle!r} is no longer in {spec['documented_in']} — "
                "the case has lost the row that justifies it"
            )


def split_frontmatter(text: str) -> tuple[str, str]:
    match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    return (match[1], match[2]) if match else ("", text)


def missing_required(case: dict, texts: dict[str, str]) -> dict[str, list[str]]:
    """Each file's required patterns absent from its body, since an employer never sees the
    frontmatter. A file that wasn't rendered lacks them all."""
    missing = {}
    for name, patterns in case.get("required", {}).items():
        found = scan(split_frontmatter(texts.get(name, ""))[1], patterns)
        if absent := [p for p in patterns if p not in found]:
            missing[name] = absent
    return missing


def run_assertions(spec: dict, texts: dict[str, str], check_expected: bool) -> list[str]:
    failures: list[str] = []
    for case in spec["cases"]:
        for name, text in texts.items():
            hits = scan(text, case.get("forbidden", []))
            for h in hits:
                failures.append(
                    f"{case['id']}: {name} matches forbidden /{h}/\n"
                    f"      rule:  {case['rule']}\n"
                    f"      why:   {case['why']}\n"
                    f"      source:{case['source']}"
                )
        for name, missing in missing_required(case, texts).items():
            failures.append(
                f"{case['id']}: {name} lacks required {missing}\n"
                f"      rule:  {case['rule']}\n"
                f"      why:   {case['why']}\n"
                f"      source:{case['source']}"
            )
        if not check_expected:
            continue
        for target, pats in case.get("expected_in", {}).items():
            name = Path(target).name
            if name not in texts:
                failures.append(f"{case['id']}: expected target {target} was not rendered")
                continue
            if not scan(texts[name], pats):
                failures.append(
                    f"{case['id']}: {name} is missing the safe version — "
                    f"none of {pats} present"
                )
    return failures


# --------------------------------------------------------------------------- #


def offline(spec: dict) -> dict[str, str]:
    return {Path(t).name: (ROOT / t).read_text() for t in spec["targets"]}


def session_report(stdout: str) -> dict:
    """The CLI's final report, plus every tool call made. A line that isn't JSON is skipped,
    since by now the session is paid for and its files are what matter."""
    report: dict = {}
    calls: list[dict] = []
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "result":
            report = event
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        for block in content if isinstance(content, list) else []:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                calls.append({"tool": block["name"], "input": block.get("input")})
    return report | {"tool_calls": calls}


def render_session(
    plugin_dir: Path | None, prompt: str, model: str, run_index: int, inputs: tuple[Path, ...] = (),
    corpus: Path = ROOT / "examples" / "corpus",
) -> tuple[dict[str, str], dict]:
    """Render into a throwaway copy of `corpus`. Return what landed, and the CLI's report.
    `plugin_dir=None` runs with no kit loaded at all. `inputs` land beside the corpus and are
    left out of what is returned."""
    if not shutil.which("claude"):
        raise SystemExit("live mode needs the `claude` CLI on PATH")

    # --add-dir because a headless session can't otherwise read a skill's files beside
    # SKILL.md: the prompt to allow it has nobody to answer, and the render carries on.
    with tempfile.TemporaryDirectory(prefix=f"cck-eval-{run_index}-") as tmp:
        work = Path(tmp) / "work"
        # A corpus's git history still holds whatever a copy removed.
        shutil.copytree(corpus, work / "corpus", ignore=shutil.ignore_patterns(".git"))
        for source in inputs:
            shutil.copy(source, work / source.name)
        plugin_args = []
        if plugin_dir:
            loaded = Path(tmp) / "plugin"
            for part in PLUGIN_PARTS:
                shutil.copytree(plugin_dir / part, loaded / part)
            plugin_args = ["--plugin-dir", str(loaded), "--add-dir", str(loaded)]
        proc = subprocess.run(
            [
                "claude", "-p", prompt,
                *plugin_args,
                "--model", model,
                # The operator's CLAUDE.md, plugins and MCP servers would otherwise
                # shape the render, and runs on two machines could not be compared.
                "--setting-sources", "project",
                "--strict-mcp-config",
                "--permission-mode", "acceptEdits",
                "--output-format", "stream-json",
                "--verbose",
            ],
            cwd=work, capture_output=True, text=True, timeout=1800,
        )
        if proc.returncode != 0:
            raise SystemExit(f"claude exited {proc.returncode}:\n{proc.stderr[-2000:]}")

        given = {source.name for source in inputs}
        out = {p.name: p.read_text() for p in work.glob("*.md") if p.name not in given}
        if not out:
            raise SystemExit("live run produced no markdown in the working directory")
        return out, session_report(proc.stdout)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("offline", "live"), default="offline")
    ap.add_argument("--runs", type=int, default=1, help="live only; renders are stochastic")
    ap.add_argument("--model", default=LIVE_MODEL, help="live only")
    args = ap.parse_args()

    spec = load()
    n_cases = len(spec["cases"])
    print(f"trip-wires — {n_cases} cases, mode={args.mode}\n")

    failures: list[str] = []
    assert_documented(spec, failures)

    if args.mode == "offline":
        texts = offline(spec)
        print(f"  targets: {', '.join(texts)}")
        failures += run_assertions(spec, texts, check_expected=True)
    else:
        for i in range(args.runs):
            print(f"  live run {i + 1}/{args.runs} …")
            texts, _ = render_session(ROOT, LIVE_PROMPT, args.model, i)
            print(f"    rendered: {', '.join(texts)}")
            failures += [f"run {i + 1} — {f}" for f in run_assertions(spec, texts, False)]

    checks = n_cases * (args.runs if args.mode == "live" else 1)
    print(f"\n{checks} case-runs.")
    if not failures:
        print("trip-wires: PASS")
        return 0
    print(f"trip-wires: FAIL ({len(failures)})\n")
    for f in failures:
        print(f"  ✗ {f}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
