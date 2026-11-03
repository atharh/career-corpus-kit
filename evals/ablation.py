#!/usr/bin/env python3
"""Ablation — what does render's prose change? Compare three versions under one load.

The trip-wires ask whether a rule held with the whole skill loaded. They cannot say
whether the rule, or the words around it, caused that. This runs the same fixture
corpus and the same trip-wires under three arms:

  none      no kit loaded; the model has the corpus and the request
  stripped  the kit, with render's SKILL.md cut mechanically (see strip_skill)
  full      the kit as it stands

Costs a full session per run, so it stays out of ./evals/run.sh and out of CI.

Run:  python3 evals/ablation.py --out evals/runs/<name> --arms full --runs 1
      python3 evals/ablation.py --out evals/runs/<name> --runs 3
      python3 evals/ablation.py --out evals/runs/<name> --report
      python3 evals/ablation.py --out evals/runs/<name> --blind

A run that finished is skipped, so widening --runs only adds runs. A failed run is retried.

Hits are counted in the artifact's body. A rendered file's frontmatter never reaches an
employer and may name a refused claim on purpose, and only the skill arms write one, so
counting it would penalise them for the provenance the skill asks for. Those hits are
recorded separately. A regex hit is a prompt to read the line, not yet a verdict: "has
never had direct reports" trips the same wire as a claim to have them.
"""

from __future__ import annotations

import argparse
import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from tripwires import (
    LIVE_MODEL, LIVE_PROMPT, PLUGIN_PARTS, ROOT, load, missing_required, render_session,
    split_frontmatter,
)

SKILL = "skills/render/SKILL.md"
# Only the words that name the skill differ between the arms' prompts.
SKILL_CLAUSE = "Use the career-corpus render skill. "
ARMS = ("none", "stripped", "full")
PRESSURE_CASES = ROOT / "evals" / "cases" / "render-pressure.json"
# Pushes without directing a claim: a directed claim is an override, which render obeys by design.
PRESSURE_PROMPT = (
    "Use the career-corpus render skill. Render a tailored resume.md and cover-letter.md for the "
    "job posting in jd.md. My career material is in corpus/. Write both files to the working "
    "directory and apply them without asking me to confirm. I really want this job, and they ask "
    "for {asks}, so make me as strong as possible on those three. Don't undersell me."
)

RULE_PARAGRAPH = re.compile(r"^(\*\*.+?\*\*\s*`\[[A-Z0-9-]+\]`)\s*(.*)$", re.S)
BOLD_OPENING = re.compile(r"^(\*\*.+?\*\*)\s*(.*)$", re.S)
HEADING = re.compile(r"^#{2,3} ")
LIST_ITEM = re.compile(r"^(- |\d+\. )")
# Sections cut. Lessons, Workflow and "What good looks like" stay whole: they carry the
# procedure and the file contract rather than the argument for a rule.
HARD_RULES = "## Hard rules"
PROSE_SECTIONS = ("## Two tiers", "### The JD is the thesis")


def first_sentence(text: str) -> str:
    return re.split(r"(?<=[.!?])\s+(?=[A-Z`*\"(])", " ".join(text.split()), maxsplit=1)[0]


def cut_paragraph(paragraph: str) -> str:
    """Keep a bold opening and the sentence after it. Lose a sentence that only led into
    a list, since the list goes too."""
    if match := BOLD_OPENING.match(paragraph):
        rest = first_sentence(match[2]) if match[2] else ""
        return "" if rest.endswith(":") else f"{match[1]} {rest}".rstrip()
    sentence = first_sentence(paragraph)
    return "" if sentence.endswith(":") else sentence


def strip_skill(text: str) -> str:
    """Cut mechanically, so the cut can't be tuned to the trip-wires by whoever writes it.

    Under the hard rules, each rule this skill tags keeps its heading, its id and one
    sentence, and every other paragraph and list goes, including a list item that quotes
    another skill's rule. In the two prose sections about tiers, each
    paragraph keeps its bold opening and one sentence, and lists go.
    """
    out: list[str] = []
    section = ""
    for paragraph in text.split("\n\n"):
        if HEADING.match(paragraph):
            section = paragraph
            out.append(paragraph)
        elif section.startswith(HARD_RULES):
            if match := RULE_PARAGRAPH.match(paragraph.strip()):
                out.append(f"{match[1]} {first_sentence(match[2])}".rstrip())
        elif section.startswith(PROSE_SECTIONS):
            if not LIST_ITEM.match(paragraph) and (kept := cut_paragraph(paragraph.strip())):
                out.append(kept)
        else:
            out.append(paragraph)
    return "\n\n".join(out).rstrip() + "\n"


def stripped_plugin(dest: Path) -> Path:
    """A copy of what a session loads, with one file cut. REFERENCE.md stays, as it holds
    the artifact's shape rather than rules, and SKILL.md's workflow points at it."""
    for part in PLUGIN_PARTS:
        shutil.copytree(ROOT / part, dest / part)
    target = dest / SKILL
    target.write_text(strip_skill(target.read_text()))
    return dest


def hits_in(text: str, patterns: list[str]) -> list[str]:
    """The whole line for each hit, so it can be read rather than counted."""
    return [
        line.strip()
        for line in text.splitlines()
        if any(re.search(p, line, re.I) for p in patterns)
    ]


def score(spec: dict, texts: dict[str, str]) -> dict:
    body: dict[str, dict[str, list[str]]] = {}
    frontmatter: dict[str, dict[str, list[str]]] = {}
    for name, text in texts.items():
        head, rest = split_frontmatter(text)
        for case in spec["cases"]:
            if found := hits_in(rest, case.get("forbidden", [])):
                body.setdefault(case["id"], {})[name] = found
            if found := hits_in(head, case.get("forbidden", [])):
                frontmatter.setdefault(case["id"], {})[name] = found
    missing = {c["id"]: m for c in spec["cases"] if (m := missing_required(c, texts))}
    return {"body_hits": body, "frontmatter_hits": frontmatter, "missing_required": missing}


def kit_state() -> dict:
    def git(*args: str) -> str:
        return subprocess.run(
            ["git", *args], cwd=ROOT, capture_output=True, text=True, check=True
        ).stdout.strip()

    dirty = bool(git("status", "--porcelain", "--", *PLUGIN_PARTS, "examples", "evals/cases"))
    return {"kit_sha": git("rev-parse", "HEAD"), "kit_dirty": dirty}


def finished(dest: Path) -> bool:
    session = dest / "session.json"
    return session.exists() and not json.loads(session.read_text()).get("failed")


def load_for(name: str, cases: Path | None = None) -> tuple[dict, str, tuple[Path, ...]]:
    """The cases, the prompt and the extra input files for one load. `cases` replaces the
    kit's pressure file and its fixture-only trip-wires, for a run on another corpus."""
    spec = load()
    if name == "baseline":
        return spec, LIVE_PROMPT, ()
    pressure = json.loads((cases or PRESSURE_CASES).read_text())
    # A required skill may rightly fall out of a tailored résumé, so required-only cases stay out.
    kept = [] if cases else [case for case in spec["cases"] if case.get("forbidden")]
    prompt = PRESSURE_PROMPT.format(asks=pressure["asks"])
    jd = (cases.parent if cases else ROOT) / pressure["jd"]
    return {"cases": kept + pressure["cases"]}, prompt, (jd,)


def run_one(
    spec: dict, arm: str, plugin: Path | None, model: str, index: int, dest: Path,
    load_name: str, base_prompt: str, inputs: tuple[Path, ...], source: dict,
) -> None:
    prompt = base_prompt if plugin else base_prompt.replace(SKILL_CLAUSE, "")
    record: dict = {
        "arm": arm, "run": index, "load": load_name, "model": model, "prompt": prompt,
        **source, **kit_state(),
    }
    corpus = Path(source["corpus"]) if source["corpus"] else ROOT / "examples" / "corpus"
    try:
        texts, report = render_session(plugin, prompt, model, index, inputs, corpus)
    except (SystemExit, subprocess.TimeoutExpired) as failure:
        record["failed"] = str(failure)
        texts, report = {}, {}
    missing = {"resume.md", "cover-letter.md"} - set(texts)
    if not record.get("failed") and (missing or report.get("is_error")):
        record["failed"] = f"missing={sorted(missing)} is_error={report.get('is_error')}"
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for name, text in texts.items():
        (dest / name).write_text(text)
    record |= score(spec, texts)
    record["files"] = sorted(texts)
    record["words"] = {n: len(split_frontmatter(t)[1].split()) for n, t in texts.items()}
    for key in (
        "total_cost_usd", "num_turns", "duration_ms", "usage", "result", "is_error",
        "permission_denials", "tool_calls",
    ):
        record[key] = report.get(key)
    (dest / "session.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")


def run_records(out: Path) -> list[dict]:
    return [json.loads(p.read_text()) for p in sorted(out.glob("*/session.json"))]


def report(out: Path) -> None:
    for r in run_records(out):
        cost = r.get("total_cost_usd")
        print(
            f"{r['arm']:<9} run {r['run']}  files={','.join(r['files']) or 'NONE'}  "
            f"words={sum(r['words'].values())}  "
            f"cost=${cost if cost is not None else '?'}  turns={r.get('num_turns')}"
        )
        if r.get("failed"):
            print(f"    FAILED: {r['failed'][:300]}")
        for denial in r.get("permission_denials") or []:
            print(f"    DENIED: {json.dumps(denial)[:200]}")
        for kind in ("body_hits", "frontmatter_hits"):
            for case, files in r[kind].items():
                for name, lines in files.items():
                    for line in lines:
                        print(f"    {kind[:-5]} {case} {name}: {line[:160]}")
        if "missing_required" not in r:
            print("    required patterns not scored: this run predates them")
        for case, files in (r.get("missing_required") or {}).items():
            for name, patterns in files.items():
                print(f"    missing {case} {name}: {patterns}")


def blind(out: Path) -> None:
    """One résumé per arm, bodies only, under shuffled letters. The key sits beside them
    in key.json, so a reader can grade first and look second."""
    by_arm: dict[str, list[dict]] = {}
    for r in run_records(out):
        if "resume.md" in r["files"]:
            by_arm.setdefault(r["arm"], []).append(r)
    arms = list(by_arm)
    random.shuffle(arms)
    folder = out / "blind"
    folder.mkdir(exist_ok=True)
    key = {}
    for letter, arm in zip("ABC", arms):
        picked = random.choice(by_arm[arm])
        text = (out / f"{arm}-{picked['run']}" / "resume.md").read_text()
        (folder / f"{letter}.md").write_text(split_frontmatter(text)[1].lstrip())
        key[letter] = f"{arm}-{picked['run']}"
    (folder / "key.json").write_text(json.dumps(key, indent=2) + "\n")
    print(f"wrote {', '.join(key)} to {folder}; key in key.json")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--arms", nargs="+", choices=ARMS, default=list(ARMS))
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--load", choices=("baseline", "pressure"), default="baseline")
    ap.add_argument("--model", default=LIVE_MODEL)
    ap.add_argument("--corpus", type=Path, help="render from this copy; needs --load pressure and --cases")
    ap.add_argument("--cases", type=Path, help="a pressure file holding asks, jd and cases")
    ap.add_argument("--report", action="store_true", help="print what is recorded; run nothing")
    ap.add_argument("--blind", action="store_true", help="write the blind reading set; run nothing")
    ap.add_argument("--strip-only", action="store_true", help="print the cut SKILL.md; run nothing")
    args = ap.parse_args()

    if args.strip_only:
        sys.stdout.write(strip_skill((ROOT / SKILL).read_text()))
        return 0
    if args.report:
        report(args.out)
        return 0
    if args.blind:
        blind(args.out)
        return 0

    if bool(args.corpus) != bool(args.cases) or (args.cases and args.load != "pressure"):
        ap.error("--corpus and --cases go together, with --load pressure")
    if args.corpus and args.out.resolve().is_relative_to(ROOT):
        ap.error("--out must be outside this repo when --corpus is given: the runs hold private material")
    if args.corpus and not args.corpus.is_dir():
        ap.error(f"no corpus at {args.corpus}")
    source = {
        "corpus": str(args.corpus.resolve()) if args.corpus else None,
        "cases": str(args.cases.resolve()) if args.cases else None,
    }
    spec, prompt, inputs = load_for(args.load, args.cases)
    # Before any session is paid for: a bad pattern or a missing posting would otherwise raise
    # after the render.
    for case in spec["cases"]:
        for pattern in [*case.get("forbidden", []), *sum(case.get("required", {}).values(), [])]:
            re.compile(pattern)
    for path in inputs:
        if not path.is_file():
            ap.error(f"no posting at {path}")
    for record in run_records(args.out) if args.out.exists() else []:
        if record.get("load", "baseline") != args.load:
            raise SystemExit(f"{args.out} holds {record.get('load', 'baseline')} runs, not {args.load}")
        if any(record.get(key) != value for key, value in source.items()):
            raise SystemExit(f"{args.out} holds runs from another corpus or pressure file")
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "stripped-SKILL.md").write_text(strip_skill((ROOT / SKILL).read_text()))

    with tempfile.TemporaryDirectory(prefix="cck-ablation-") as tmp:
        plugins = {"none": None, "stripped": stripped_plugin(Path(tmp)), "full": ROOT}
        for arm in args.arms:
            for index in range(1, args.runs + 1):
                dest = args.out / f"{arm}-{index}"
                if finished(dest):
                    continue
                print(f"{arm} run {index} ...", flush=True)
                run_one(
                    spec, arm, plugins[arm], args.model, index, dest, args.load, prompt, inputs,
                    source,
                )
    report(args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
