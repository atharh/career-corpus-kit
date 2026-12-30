#!/usr/bin/env python3
"""Where an existing corpus does not yet match the kit's current guidance.

The kit can never see a private corpus, so it cannot migrate one. It can only
ship this: a checker the user runs locally, which reports and never edits. That
constraint is the whole shape of the tool, and every design call below follows
from it.

**Nothing records which guidance version a corpus has reached.** A `kit_version:`
marker would be a stored copy of derivable state and it goes
stale the first time a file is hand-edited. Every rule is checked on every run,
which is cheap, and it is the same argument that made application status derived
rather than stored.

**Findings are ordered by what blocks what**, because a corpus several versions
behind otherwise gets a wall it cannot act on. Four classes, and they need
genuinely different treatment:

  BLOCKING    Nothing else about this thread is knowable until it is fixed.
  MECHANICAL  The fix exists and is unambiguous. Propose it; write nothing
              without confirmation — and nothing at all where the file is
              `lifecycle: submitted`, which is frozen evidence of what a reader
              saw. A freeze bounds what may be proposed rather than how it is
              applied, and it is easy for a checker to overlook because it lives
              in the frontmatter of the file being checked, not in the check.
  EDITORIAL   Detectable, but the fix is a judgement. Never auto-applied.
              Summarising provenance is a silent lossy edit, and what still
              binds is the user's call.
  ADDITIVE    Nothing is wrong. The report is the migration.

**It reports terms and locations, never verdicts** — `[SURFACE-DONT-DECIDE]`.
Several checks here cannot separate a real finding from an ordinary one: a role
called Inbound Marketing Lead trips the heading check and is fine. Naming what
was found and where costs the reader a glance; "may be non-compliant" costs them
a hunt.

    python3 "${CLAUDE_PLUGIN_ROOT}/tools/corpus_doctor.py" [corpus-repo-root]

**It is a report, not a gate, and its exit status says so**: 0 whenever it ran,
2 only when it could not. That is a deliberate split from
`application_status.py`, which exits 1 to mean *a rule this corpus already
follows is being broken*. **Your corpus predates this guidance is not the same
claim as your corpus violates it**, and a user who gets a failure on a corpus
they have not touched in six months will read it as the second. Nothing here is
urgent by construction; the status checker is where urgency lives.

Stdlib only.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import appthread as at  # noqa: E402
import check_render as cr  # noqa: E402
import corpus_status as cs  # noqa: E402
from application_status import (  # noqa: E402
    artifact_files, binary_findings, findings, read_thread, thread_folders, tracked_binaries,
)

# A log entry that has grown into session narration. The number is a heuristic
# for finding silt, not a rule about length, so the
# report says so and the user judges.
LOG_ENTRY_LINES = 6

# Two markers, deliberately not the same one. `RENDERING DECISION` is the
# kit's explicit marker for a recorded constraint, so it is what the duplicate
# check greps for. A bare ⚠️ is used all over the kit for cautions and banners
# alike, and matching it as a constraint reports every file that carries a
# header — measured against the example corpus, which is why the split exists.
#
# 🔴 is in the caution set because the kit itself taught it: `compact` carried it
# through 1.20.0 and dropped it afterwards, so a corpus built against an older
# version is full of a blocker glyph that a check written against the current kit
# would not match. Guidance a kit has retired is still on disk in every corpus
# that followed it.
CONSTRAINT = re.compile(r"RENDERING DECISION")
CAUTION = re.compile(r"RENDERING DECISION|⚠️|🔴")
CAUTION_FILES = 3

# Content words, for the duplicate test below. Unicode-aware rather than [a-z]:
# a corpus is full of accented words — "résumé" is the obvious one — and an
# ASCII-only class silently drops them, which made two identical constraints
# share too few words to be recognised as the same constraint.
#
# Four letters, not five. Discounting the marker's own words raised the real bar
# for a *short* constraint, where two or three words carry the whole meaning —
# "the team size stays out of the résumé" keeps only two at five letters, and
# `team` and `size` are exactly the words that distinguish it. The proportional
# half-the-smaller test below is what holds the common four-letter words in
# check, so the length filter does not have to.
WORD = re.compile(r"[^\W\d_]{4,}")

# The marker's own vocabulary, derived from the marker so it cannot drift out of
# step with it. Discounted from the duplicate test below: words guaranteed to be
# on both sides carry no evidence about whether two constraints are the same one.
MARKER_WORDS = frozenset(re.findall(WORD, CONSTRAINT.pattern.lower()))

HEADING = re.compile(r"^#{1,6}\s")
LOG_HEADING = re.compile(r"^#{1,6}\s+Log\b", re.I)
# A list item starts a new unit of meaning even with no blank line before it.
# Three bullets in one block are three constraints, not one.
LIST_ITEM = re.compile(r"^[ \t]*(?:[-*+]|\d+[.)])\s")
OUTBOUND_ARTIFACTS = frozenset({
    "resume", "cover-letter", "form-answers", "application-form essay", "application-note",
})
OUTBOUND_NAMES = frozenset({"resume.md", "cover-letter.md"})
LOAD_BEARING_DIFF = re.compile(
    r"^[+-]\s*(?:withdrawn:|facts_disputed:|facts_vetted:|never_render:|"
    r"anachronisms_corrected:|internal_names:)|^[+-].*(?:RENDERING DECISION|⚠️)"
)
FENCE_RE = re.compile(r"^(`{3,}|~{3,})")

class Findings:
    def __init__(self) -> None:
        self.blocking: list[str] = []
        self.mechanical: list[str] = []
        self.editorial: list[str] = []
        self.additive: list[str] = []


def stage_terms(vocab) -> set[str]:
    """Each event plus its participle — a heading says INTERVIEWING where the
    vocabulary says `interviewed`. Not a prefix match: `open` and `sent` are
    ordinary words, and a company or role name is the one thing guaranteed to be
    in that heading. `sent` is irregular — strip-and-append makes "senting", and
    a SENDING heading walks past a check built for exactly it."""
    irregular = {"sent": "sending"}
    return set(vocab) | {
        irregular.get(w, re.sub(r"(?:ed|d)$", "", w) + "ing") for w in vocab
    }


def body_of(text: str) -> str:
    parts = at.split_frontmatter(text)
    return parts[1] if parts else text


def log_lines(body: str) -> list[str]:
    """Every line under a Log heading, across however many headings that takes.

    Only bullets in the log are log entries — a resolved gap item under Open
    questions is `compact`'s territory, not the append-only log rule's. But matching
    `## Log` exactly is how that scoping goes wrong: a long log outgrows one
    heading and picks up `## Log (continued)`, and everything after the first
    continuation goes invisible. That reproduces the same failure the blocking
    class had one level down — least reported where there is most, because the
    threads with the longest logs are exactly the ones that needed a second
    heading. So any heading whose text starts `Log` opens a log section, and any
    other heading closes it.
    """
    out: list[str] = []
    inside = False
    for ln in body.split("\n"):
        if HEADING.match(ln):
            inside = bool(LOG_HEADING.match(ln))
        elif inside:
            out.append(ln)
    return out


def check_thread_shape(f: Findings, name: str, text: str) -> None:
    """State-first and append-only-log checks on one application.md.

    Both checks read the *body* and neither needs a stage, so this runs on
    unmigrated and unparseable threads too. Suppressing it with the rest of a
    blocking thread's checks inverted the silt report: the corpus with the most
    silt in it — the one that predates the format entirely — reported none, and
    the count went up as the corpus got cleaner.
    """
    body = body_of(text)
    lines = body.split("\n")

    head = next((ln for ln in lines if ln.startswith("# ")), "")
    hits = sorted({t for t in stage_terms(at.EVENTS) if re.search(rf"\b{re.escape(t)}\b", head, re.I)})
    if re.search(r"\d{4}-\d{2}-\d{2}", head):
        hits.append("a date")
    if hits:
        f.mechanical.append(
            f"{name} — the heading contains {hits}: {head.strip()[:60]!r}. A stage there is "
            f"recomputable from events:, so it goes stale the next time the thread moves. "
            f"If the term is part of the role's own name, ignore this."
        )

    # The state paragraph: prose between the `# ` heading and the first `## `.
    if head:
        after = lines[lines.index(head) + 1:]
        upto = after[: next((i for i, ln in enumerate(after) if ln.startswith("## ")), len(after))]
        if not any(ln.strip() and not ln.startswith(">") for ln in upto):
            f.editorial.append(
                f"{name} — no paragraph under the heading saying what the thread is waiting on "
                f"and whose move it is next. Only the user knows that, so "
                f"nothing here can write it."
            )

    entry, count = None, 0

    def flush() -> None:
        # Flushed at every boundary, including a blank line. An earlier version
        # only flushed when the next entry began, so the longest entry in a log —
        # the last one before a blank line — was the one it could never report.
        if entry and count > LOG_ENTRY_LINES:
            f.editorial.append(
                f"{name} — a log entry runs {count} lines: {entry[:60]!r}…. One dated line "
                f"per event, and this compresses rather than being "
                f"deleted. The line count is a heuristic for finding silt, not a rule about "
                f"length; whether this entry still earns its space is a judgement."
            )

    for ln in log_lines(body):
        if ln.startswith("- "):
            flush()
            entry, count = ln[2:], 1
        elif entry is not None and ln.strip():
            count += 1
        elif entry is not None:
            flush()
            entry, count = None, 0
    flush()


def constraint_units(text: str) -> list[str]:
    """The blocks a constraint can occupy, one per unit of meaning.

    Not lines: this Markdown is hard-wrapped, so a marker lands on a continuation
    line and quoting that line hands back a fragment starting mid-sentence, which
    also starves the echo test below.

    Not whole paragraphs either, for two reasons found by running it. YAML
    frontmatter has no blank line in it, so a dense header is a single paragraph
    and the quote becomes the entire block with the real marker forty lines down
    — worse than the fragment it replaced. And a bullet list has no blank lines
    between items, so three bullets naming three different corpus files read as
    one constraint, and an echo found for the first is reported for all three.

    So: frontmatter splits per line, which is what a YAML line is, and prose
    splits on blank lines and again at every list item.
    """
    parts = at.split_frontmatter(text)
    units = list(parts[0]) if parts else []
    for block in re.split(r"\n[ \t]*\n", parts[1] if parts else text):
        current: list[str] = []
        for ln in block.split("\n"):
            if LIST_ITEM.match(ln) and current:
                units.append("\n".join(current))
                current = []
            current.append(ln)
        if current:
            units.append("\n".join(current))
    return units


def marked_paragraphs(text: str) -> list[tuple[str, set[str]]]:
    """(quoted unit, its content words) for each unit carrying a marker."""
    out = []
    for unit in constraint_units(text):
        if CONSTRAINT.search(unit):
            flat = re.sub(r"\s+", " ", unit).strip()
            out.append((flat, set(re.findall(WORD, flat.lower()))))
    return out


def overlaps(a: set[str], b: set[str]) -> bool:
    """Whether two constraint paragraphs look like the same constraint.

    Scale-aware on purpose: a fixed threshold either misses a short constraint or
    matches any two long paragraphs that happen to share vocabulary. This asks
    for four content words *and* half of the smaller paragraph's, and it still
    only proposes a candidate — the finding says where to look, never that the
    two are the same.

    The marker's own words are discounted, and that is the difference between the
    number meaning something and not. Every candidate on both sides contains the
    marker by construction, so `rendering` and `decision` were contributing half
    the required four for free — which made the effective bar one or two genuinely
    distinguishing words, and matched a generic sentence *about* recorded
    rendering decisions to a specific one.
    """
    a, b = a - MARKER_WORDS, b - MARKER_WORDS
    shared = a & b
    return bool(a and b) and len(shared) >= 4 and len(shared) >= 0.5 * min(len(a), len(b))


def named_corpus_file(
    unit: str, root: Path, vetted: list[Path] | None = None
) -> Path | None:
    """A corpus file the constraint names in its own text.

    Not a heuristic at all, and stronger than any word overlap: a constraint that
    cites a path is naming its own home. Checked first for that reason — the
    fuzzy test is the fallback rather than the primary, and where this fires the
    finding can say which file without hedging.
    """
    if vetted is None:
        vetted = cs.vetted_files(root / "corpus")
    by_resolved = {p.resolve(): p for p in vetted}
    for ref in re.findall(r"[\w./-]*\.md", unit):
        direct = by_resolved.get((root / ref).resolve())
        if direct is not None:
            return direct.relative_to(root)
        # Exactly one, or none. Taking the first of several basename matches
        # names a file confidently and possibly wrongly, which is the worst
        # output this tool can produce — the reader trusts a path. `_inbox/`
        # is excluded before counting: it is never a valid home
        # (`[INBOX-NOT-EVIDENCE]`), and a basename collision there would
        # otherwise either name it confidently or hide the one real match.
        hits = [h for h in vetted if h.name == Path(ref).name]
        if len(hits) == 1:
            return hits[0].relative_to(root)
    return None


def check_constraints(f: Findings, root: Path) -> None:
    """`[CONSTRAINT-HAS-ONE-HOME]`, the operational half.

    A rule saying *don't duplicate* loses to a session that sincerely believes it
    is not duplicating, so this greps rather than trusting. Every constraint
    marker inside `applications/` is reported, because that folder is not where a
    constraint lives; whether a given line is really a constraint is left to the
    reader, and the corpus is searched for an echo so the common case answers
    itself.

    `_inbox/` stays out on both sides, same as the caution count: inbound
    material is somebody else's words (`[INBOX-NOT-EVIDENCE]`), so a recruiter
    quoting a decision is not the user duplicating one, and an echo living in
    `corpus/_inbox/` must never be reported as where a constraint belongs.
    """
    vetted = cs.vetted_files(root / "corpus")
    corpus_paras = [
        (p.relative_to(root), words)
        for p in vetted
        for _, words in marked_paragraphs(p.read_text())
    ]

    for folder in thread_folders(root / "applications"):
        for p in artifact_files(folder):
            text = p.read_text()
            # A `submitted` artifact is frozen evidence of what a reader saw, so no
            # advice may propose editing it. The freeze is easy for a checker to
            # forget precisely because it lives in the frontmatter of the file being
            # checked rather than anywhere in the check.
            frozen = at.lifecycle_of(text) == "submitted"
            for quote, words in marked_paragraphs(text):
                named = named_corpus_file(quote, root, vetted)
                # All of them, not the first: several echoes means the constraint is
                # already in more than one corpus file, which is a different problem
                # from this one and worth seeing rather than hiding behind a match.
                echoes = sorted({src for src, other in corpus_paras if overlaps(words, other)})
                # `fit.md` is the exception `[CONSTRAINT-HAS-ONE-HOME]` states, and
                # the rule's own test for it is whether the citation names its
                # source: a fit check assesses and cites, and is regenerated, so a
                # stale citation gets rewritten rather than rotting. A fit check
                # citing with a path is the convention working, and reporting it
                # teaches the reader to skim the class. One that restates a ceiling
                # without naming where it came from is not covered by the exception.
                if p.name == "fit.md" and named is not None:
                    continue
                if named is not None:
                    where = f"it names {named}, which is where it belongs"
                elif len(echoes) == 1:
                    where = f"the same decision looks to be in {echoes[0]}"
                elif echoes:
                    where = (f"{len(echoes)} corpus files look like they carry it — "
                             f"{', '.join(str(e) for e in echoes[:3])}"
                             f"{'…' if len(echoes) > 3 else ''}")
                elif frozen:
                    where = "no echo found in corpus/ — worth checking by hand"
                else:
                    where = "no echo found in corpus/ — worth checking by hand before deleting"
                note = (
                    " This file is `lifecycle: submitted` and frozen, so nothing here is to be "
                    "edited or deleted: the finding is that the duplicate exists, and the action is "
                    "keeping it out of the next render."
                    if frozen else ""
                )
                f.editorial.append(
                    f"{p.relative_to(root)} — constraint-marked, and {where} "
                    f"(`[CONSTRAINT-HAS-ONE-HOME]`): {quote[:90]!r}.{note}"
                )


def check_caution(f: Findings, root: Path) -> None:
    """The countable half of `[NOT-EVERY-DOUBT-IS-A-BLOCKER]`.

    A weakness named once is preparation; the same one named across four files is
    accumulation, and the count is countable even though the judgement is not.
    This cannot tell a justified gate from an accumulated one and does not try —
    it names the files and stops.
    """
    for folder in thread_folders(root / "applications"):
        # Blockquoted lines are quoted material or a file header, not the file's
        # own caution about the candidate. Counting them makes every folder look
        # anxious and the check useless — measured, not assumed.
        # rglob, not glob: a flat scan is the third instance of the scoping
        # failure this tool keeps making, and it fails the same way as the other
        # two — a pack that grew a subfolder is a pack with more in it, so the
        # count would be a floor for a second, invisible reason. `_inbox/` stays
        # out: inbound material is somebody else's caution, not the user's.
        marked = sorted(
            str(p.relative_to(folder)) for p in artifact_files(folder)
            if any(CAUTION.search(ln) for ln in p.read_text().split("\n")
                   if not ln.lstrip().startswith(">"))
        )
        if len(marked) >= CAUTION_FILES:
            f.editorial.append(
                f"{folder.name} — caution markers in {len(marked)} files: {', '.join(marked)} "
                f"(`[NOT-EVERY-DOUBT-IS-A-BLOCKER]`). Two things this cannot see, so read the "
                f"number as a floor and not a total: it cannot tell a justified gate from an "
                f"accumulated one, and it only counts doubt somebody marked. The largest "
                f"accumulations are usually unmarked prose, and no marker search finds those."
            )


def check_tracked_inbox(f: Findings, root: Path) -> None:
    """`_inbox/` is git-ignored by default; a tracked one is unvetted material in
    history in every clone, and deleting the file later does not take it back.

    Editorial, not mechanical, and the finding's own text is what settles it: if
    removing the file does not undo the exposure, there is no unambiguous fix to
    propose. A repo may also be tracking `_inbox/` deliberately — the example
    corpus in this kit does. That makes it a judgement about one repo, which is
    the definition of the editorial class.
    """
    try:
        # --full-name so paths are relative to the repository root, which is the
        # only stable way to name a file in a finding regardless of which
        # directory this was pointed at.
        r = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z", "--full-name", "*_inbox/*"],
            capture_output=True, text=True, timeout=30,
        )
    except (OSError, subprocess.SubprocessError):
        return
    if r.returncode != 0:
        return
    # No path carve-outs. The kit's own examples/ fixture tracks its inbox on
    # purpose and gets reported like anyone else — an exemption pattern here is
    # a false negative in any user repo whose paths happen to match it, in the
    # one check about irreversible exposure. The finding's text carries the
    # judgement: some repos track it deliberately, and the fixture's banner
    # says this one does.
    tracked = [p for p in r.stdout.split("\0") if p]
    for p in sorted(tracked):
        f.editorial.append(
            f"{p} — tracked, but `_inbox/` is unvetted material and is ignored by default. "
            f"It is in history in every clone; removing the file now does not take it back, "
            f"which is why this is a judgement rather than a fix. Some repos track it on "
            f"purpose."
        )


# A sentence long enough that sharing it is copying, not coincidence. Eight
# words is past every stock phrase a story and a benchmark could both use
# innocently ("the team shipped it on time" is six) and short of the point
# where a lifted beat would have to be re-wrapped to slip under it.
LEAK_MIN_WORDS = 8
SYNTHETIC_BANNER = re.compile(r"\bSYNTHETIC BENCHMARK\b")
STORY_REF = re.compile(r"(?:\.\./|corpus/)[A-Za-z0-9_./-]+\.md")
BEAT_HEADING = re.compile(r"^## Beat\b", re.M)


# A line that starts a new unit of text whatever precedes it: a list item (with
# or without a checkbox), a frontmatter key, a heading, a frontmatter fence.
UNIT_START = re.compile(
    r"^[ \t]*(?:(?:[-*+]|\d+[.)])[ \t]+(?:\[[ x]\][ \t]*)?|[A-Za-z_][\w-]*:[ \t]*$|#{1,6}[ \t]|---[ \t]*$)"
)


def sentences(text: str) -> set[str]:
    """Every sentence of `text` at LEAK_MIN_WORDS words or more, normalised.

    A unit is a paragraph, a list item, or a frontmatter value; units are
    joined across hard wraps and then split into sentences. Whitespace is
    collapsed, case folded, emphasis and quote marks dropped, list markers
    stripped — so a beat that was pasted under facts_vetted and re-wrapped
    still matches the prose it came from. Frontmatter is included on purpose:
    a lifted beat that landed as a vetted fact is the worst case, not an exempt
    one.
    """
    units: list[list[str]] = [[]]
    for line in text.splitlines():
        if not line.strip() or UNIT_START.match(line):
            units.append([])
        units[-1].append(UNIT_START.sub("", line, count=1))
    out = set()
    for unit in units:
        plain = re.sub(r"[*_`>\"'“”‘’]", "", " ".join(unit))
        for s in re.split(r"(?<=[.!?])\s+", plain):
            s = re.sub(r"\s+", " ", s).strip().lower()
            if len(s.split()) >= LEAK_MIN_WORDS:
                out.add(s)
    return out


def check_benchmark_leak(f: Findings, root: Path) -> None:
    """A sentence a story file shares with a benchmark file.

    `benchmarks/` holds the ladder skill's exemplars: invented tellings of a
    story at a target level, quarantined outside `corpus/` so no render can
    reach them. The one leak that quarantine cannot see is the user pasting a
    beat back — the ladder skill's `[ONLY-EXIT-IS-A-QUESTION]` says a benchmark
    line that feels true is a claim unrecorded, to be said in the user's own
    words through the interview skill, never lifted. A shared sentence is the
    tell that it was lifted anyway, in either direction.

    Editorial, not mechanical: the tool cannot say which way the sentence
    travelled or whether the user actually did the thing, and the fix is the
    user re-saying it in their own words or striking it — both judgements.
    """
    bench = root / "benchmarks"
    if not bench.is_dir():
        return
    corpus = {
        p: sentences(p.read_text(errors="replace"))
        for p in cs.vetted_files(root / "corpus")
    }
    for b in sorted(bench.rglob("*.md")):
        shared_by_file = sentences(b.read_text(errors="replace"))
        for p, sents in corpus.items():
            for s in sorted(shared_by_file & sents):
                f.editorial.append(
                    f"{p.relative_to(root)} — carries a sentence that also appears in "
                    f"{b.relative_to(root)}: \"{s[:90]}{'…' if len(s) > 90 else ''}\". A "
                    f"benchmark is invented, and a beat in it that feels true is a claim "
                    f"unrecorded, not one recovered (`[ONLY-EXIT-IS-A-QUESTION]`): it enters "
                    f"the corpus in the user's own words through the interview skill, or not "
                    f"at all. Which way this sentence travelled, and whether it is true, is "
                    f"the user's call."
                )


def check_benchmark_quarantine(f: Findings, root: Path) -> None:
    """`[FICTION-IS-QUARANTINED]`: synthetic benchmarks stay under `benchmarks/`, labelled."""
    for p in cs.vetted_files(root / "corpus"):
        first_ten = "\n".join(p.read_text(errors="replace").splitlines()[:10])
        if SYNTHETIC_BANNER.search(first_ten):
            f.blocking.append(
                f"{p.relative_to(root)} — carries SYNTHETIC BENCHMARK inside corpus/. "
                f"Fiction must live under benchmarks/ (`[FICTION-IS-QUARANTINED]`)."
            )

    bench = root / "benchmarks"
    if not bench.is_dir():
        return
    for b in sorted(bench.rglob("*.md")):
        if b.name == "README.md":
            continue
        first_ten = "\n".join(b.read_text(errors="replace").splitlines()[:10])
        if not SYNTHETIC_BANNER.search(first_ten):
            f.mechanical.append(
                f"{b.relative_to(root)} — missing SYNTHETIC BENCHMARK banner in first 10 lines "
                f"(`[FICTION-IS-QUARANTINED]`)."
            )
        rel = b.relative_to(bench)
        if rel.parts[0] == "postings":
            continue
        mirror_dirs = [root / "corpus" / rel.parent]
        if len(rel.parts) >= 3:
            # Handle benchmarks/<company>/<level>/<story>.md mirroring corpus/<company>/<story>.md
            mirror_dirs.append(root / "corpus" / Path(*rel.parts[:-2]))
        mirrored = any(
            parent_dir.is_dir() and any(
                cand.stem == rel.stem or rel.stem.startswith(cand.stem + "-")
                for cand in parent_dir.glob("*.md")
            )
            for parent_dir in mirror_dirs
        )
        if not mirrored:
            f.editorial.append(
                f"{b.relative_to(root)} — does not mirror a story file under corpus/ "
                f"(`[FICTION-IS-QUARANTINED]`)."
            )


def _has_populated_beat(body: str) -> bool:
    lines = body.split("\n")
    inside = False
    for ln in lines:
        if ln.startswith("## "):
            inside = bool(BEAT_HEADING.match(ln))
        elif inside and ln.strip():
            return True
    return False


def check_capability_citations(f: Findings, root: Path) -> None:
    """`[OWNS-NO-FACTS]`: capability files cite owning stories rather than holding orphan facts."""
    corpus = root / "corpus"
    if not corpus.is_dir():
        return
    for cap in cs.capability_files(corpus):
        body = body_of(cap.read_text(errors="replace"))
        resolved_count = 0
        for ref in STORY_REF.findall(body):
            ref_path = Path(ref)
            if "capabilities" in ref_path.parts:
                continue
            target = (cap.parent / ref_path) if ref.startswith("../") else (root / ref_path)
            target = target.resolve()
            if target.is_file() and "_inbox" not in target.parts:
                resolved_count += 1
            else:
                f.editorial.append(
                    f"{cap.relative_to(root)} — cites {ref}, which does not exist on disk "
                    f"(`[OWNS-NO-FACTS]`)."
                )
        if _has_populated_beat(body) and resolved_count == 0 and "homeless" not in body.lower():
            f.editorial.append(
                f"{cap.relative_to(root)} — has beat claims but cites no owning story file and "
                f"is not marked homeless (`[OWNS-NO-FACTS]`)."
            )


def _strip_code_fences(text: str) -> str:
    """Blank out fenced code blocks so example paths do not read as citations."""
    out: list[str] = []
    fence: str | None = None
    for line in text.splitlines():
        m = FENCE_RE.match(line.lstrip())
        if m:
            marker = m.group(1)
            if fence is None:
                fence = marker[0]
            elif line.lstrip().startswith(fence * 3):
                fence = None
            out.append("")
            continue
        out.append("" if fence is not None else line)
    return "\n".join(out)


def _skip_crossref(raw: str) -> bool:
    if any(ch.isspace() for ch in raw) or raw.startswith(("http://", "https://", "mailto:", "~", "/")):
        return True
    if any(ch in raw for ch in "<>*{"):
        return True
    parts = Path(raw).parts
    if any(seg in parts for seg in ("_inbox", "capabilities", "benchmarks", "applications")):
        return True
    return not raw.endswith(".md")


def _resolve_crossref(ref: str, src_path: Path, root: Path, corpus: Path) -> bool:
    if ref.startswith("corpus/"):
        return (root / ref).exists()
    if ref.startswith(("./", "../")):
        return (src_path.parent / ref).exists()
    return (
        (src_path.parent / ref).exists()
        or (corpus / ref).exists()
        or (root / ref).exists()
    )


def check_corpus_crossrefs(f: Findings, root: Path) -> None:
    """Report broken story cross-references across vetted corpus files."""
    corpus = root / "corpus"
    if not corpus.is_dir():
        return
    for path in cs.vetted_files(corpus):
        rel = path.relative_to(root)
        if "capabilities" in path.relative_to(corpus).parts:
            continue
        text = path.read_text(errors="replace")
        seen: set[str] = set()
        try:
            fm_lines, body, _start = cr._body_start_line(text)
        except cr.RenderFormatError:
            fm_lines, body = None, body_of(text)

        if fm_lines is not None:
            try:
                related = cr._frontmatter_list(fm_lines, "related", path)
            except cr.RenderFormatError:
                related = []
            for item, _line_no in related:
                ref = item.split("(")[0].strip().split("#")[0].strip()
                if not ref or ref in seen or _skip_crossref(ref):
                    continue
                seen.add(ref)
                if not _resolve_crossref(ref, path, root, corpus):
                    f.editorial.append(
                        f"{rel} — related: {ref} does not exist on disk."
                    )

        cleaned = _strip_code_fences(body)
        candidates: list[str] = []
        for m in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", cleaned):
            candidates.append(m.group(1).strip())
        for m in re.finditer(r"`([^`\n]+?\.md(?:#[^`\n]*)?)`", cleaned):
            candidates.append(m.group(1).strip())

        for raw in candidates:
            ref = raw.split("#")[0].strip()
            if "/" not in ref or ref in seen or _skip_crossref(ref):
                continue
            seen.add(ref)
            if not _resolve_crossref(ref, path, root, corpus):
                f.editorial.append(
                    f"{rel} — references {ref}, which does not exist on disk."
                )


def _rendered_candidates(root: Path) -> list[Path]:
    out: list[Path] = []
    out.extend(sorted(p for p in root.glob("*.md") if p.is_file()))
    apps = root / "applications"
    if apps.is_dir():
        for folder in thread_folders(apps):
            out.extend(sorted(artifact_files(folder)))
    return out


def _git_output(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, timeout=30
    )


def _stale_sources_for_pin(root: Path, pin: str, sources: list[str]) -> list[str]:
    corpus_sources = [
        s for s in sources
        if s.startswith("corpus/") and "_inbox" not in Path(s).parts and (root / s).is_file()
    ]
    if not corpus_sources:
        return []
    verify = _git_output(root, "rev-parse", "--verify", f"{pin}^{{commit}}")
    if verify.returncode != 0:
        return []
    diff = _git_output(root, "diff", "--unified=0", f"{pin}..HEAD", "--", *corpus_sources)
    if diff.returncode != 0 or not diff.stdout:
        return []
    changed: list[str] = []
    current: str | None = None
    for line in diff.stdout.splitlines():
        if line.startswith("+++ b/"):
            current = line[6:].strip()
        elif line.startswith(("+++ ", "--- ", "@@ ", "diff ", "index ")):
            continue
        elif current and LOAD_BEARING_DIFF.match(line):
            if current not in changed:
                changed.append(current)
    return changed


def check_rendered_audits(f: Findings, root: Path) -> None:
    """Report internal-name leaks and `[STALE-PIN]` drift across live renderings."""
    corpus = root / "corpus"
    if not corpus.is_dir():
        return
    try:
        internal_names = cr.collect_internal_names(corpus)
    except (cr.RenderFormatError, cs.CorpusFormatError):
        internal_names = []
    compiled_names = [(bp, cr._phrase_pattern(bp.phrase)) for bp in internal_names]

    is_git = False
    try:
        is_git = _git_output(root, "rev-parse", "--git-dir").returncode == 0
    except (OSError, subprocess.SubprocessError):
        is_git = False

    for path in _rendered_candidates(root):
        text = path.read_text(errors="replace")
        try:
            fm_lines, body, _start = cr._body_start_line(text)
        except cr.RenderFormatError:
            continue
        if fm_lines is None:
            continue
        artifact_kind = cr._scalar_value(fm_lines, "artifact")
        if artifact_kind is None:
            continue
        life = at.lifecycle_of(text)
        if life == "submitted":
            continue

        rel = path.relative_to(root)
        is_outbound = (
            path.parent == root
            or artifact_kind.lower() in OUTBOUND_ARTIFACTS
            or path.name in OUTBOUND_NAMES
        )
        if compiled_names and is_outbound:
            seen_terms: set[str] = set()
            for bp, pat in compiled_names:
                key = bp.phrase.lower()
                if key in seen_terms:
                    continue
                if pat.search(body):
                    seen_terms.add(key)
                    f.editorial.append(
                        f'{rel} — contains internal name "{bp.phrase}" '
                        f"(from corpus/{bp.source}:{bp.line})."
                    )

        if is_git:
            pin = cr._scalar_value(fm_lines, "corpus_pin")
            if pin and not cr.PLACEHOLDER_RE.match(pin):
                try:
                    sources = [src for src, _ln in cr._frontmatter_list(fm_lines, "sources", path)]
                except cr.RenderFormatError:
                    sources = []
                if sources:
                    try:
                        stale = _stale_sources_for_pin(root, pin, sources)
                    except (OSError, subprocess.SubprocessError):
                        stale = []
                    if stale:
                        f.editorial.append(
                            f"{rel} — corpus_pin {pin} predates load-bearing edits in "
                            f"{', '.join(stale)} (`[STALE-PIN]`)."
                        )


def check_additive(f: Findings, root: Path) -> None:
    """Nothing is wrong here. The report is the migration."""
    if not (root / "corpus" / "directions.md").is_file():
        f.additive.append(
            "corpus/directions.md — absent, which is a fine state to be in. It holds role "
            "families the evidence could back, and an entry only goes in by citing its story "
            "files, naming its gap, and saying where it doesn't hold (`[DIRECTIONS-FILE]`). "
            "An empty one is an invitation to fill it, so it appears when the first entry passes."
        )

    families = sorted(
        re.sub(r"^cover-letter-|\.md$", "", p.name)
        for p in root.rglob("cover-letter-*.md")
        if "applications" not in p.parts
    )
    if families:
        f.additive.append(
            f"baseline families in this repo: {', '.join(families)}. Each maintained family "
            f"wants a résumé baseline as well as a letter; a family with a letter and no résumé "
            f"is the gap nothing else surfaces. Suggest a missing member and stop — a baseline "
            f"is upkeep, and creating one nobody asked for manufactures it."
        )


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv[1:]):
        print(__doc__)
        return 0
    args = [a for a in argv[1:] if not a.startswith("-")]
    root = Path(args[0]).resolve() if args else Path.cwd()
    if not (root / "corpus").is_dir() and not (root / "applications").is_dir():
        print(f"no corpus/ or applications/ under {root} — run this from the corpus repo "
              f"root, or pass the path to it.", file=sys.stderr)
        return 2

    f = Findings()
    if (root / "applications").is_dir():
        tracked = tracked_binaries(root)
        for folder in thread_folders(root / "applications"):
            thread = folder / "application.md"
            if not thread.is_file():
                f.blocking.append(f"{folder.name} — no application.md. There is no thread to read.")
                continue
            # Body-only checks run first and unconditionally. They do not need a
            # stage, so blocking on one would report least silt where there is
            # most — a thread predating the format is exactly the one whose log
            # has been growing unchecked the longest.
            check_thread_shape(f, folder.name, thread.read_text())
            t = read_thread(folder)
            if t["error"] or t["unmigrated"]:
                f.blocking.extend(findings(t, folder))
                continue
            f.mechanical.extend(findings(t, folder))
            f.mechanical.extend(binary_findings(t, folder, tracked))
        check_constraints(f, root)
        check_caution(f, root)
    check_tracked_inbox(f, root)
    check_benchmark_leak(f, root)
    check_benchmark_quarantine(f, root)
    check_capability_citations(f, root)
    check_corpus_crossrefs(f, root)
    check_rendered_audits(f, root)
    check_additive(f, root)

    blocks = [
        ("BLOCKING — nothing else about these can be checked until they are fixed", f.blocking),
        ("MECHANICAL — the fix is unambiguous; confirm before anything is written", f.mechanical),
        ("EDITORIAL — detectable, but the fix is a judgement and is not this tool's", f.editorial),
        ("ADDITIVE — nothing is wrong; this list is the whole migration", f.additive),
    ]
    print(f"corpus doctor — {root}\n")
    for title, items in blocks:
        if not items:
            continue
        print(title)
        for item in items:
            print(f"  {item}")
        print()
    if not any(items for _, items in blocks):
        print("Nothing to report against the current guidance.\n")

    print("Nothing was written, and no record of this run is kept: every rule is checked on "
          "every run rather than\nmarked off, because a stored migration marker is a copy of "
          "derivable state that goes stale on the first hand-edit.")
    print("This is a report and not a gate, so it does not fail. A corpus that predates a rule "
          "is not a corpus\nbreaking one — run application_status.py for the checks that are "
          "urgent.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
