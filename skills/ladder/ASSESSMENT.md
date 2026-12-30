# Ladder — assessment mode

Read after [SKILL.md](SKILL.md). Evidence in, level out.

## Rules specific to an assessment

**The level comes from the evidence, never from the title.** `[LEVEL-FROM-EVIDENCE]` Set the title aside; grade what was owned, who was influenced, and over what horizon. If the verdict matches the title, say what carried it.

**A thin file is a capture gap, not a competence gap — and the two get different verdicts.** `[CAPTURE-GAP-ISNT-A-GAP]` Sort every shortfall before scoring into: **missing from the file** (name the story → `/career-corpus:interview`), **missing from the work** (real gap), or **not available in that role** (excluded, not held against them). When unsure, ask.

**Only vetted facts score.** `[VETTED-ONLY]` Only `facts_vetted` counts. `facts_unvetted` and `facts_disputed` are neither credit nor penalty — log them as capture gaps in the interview queue naming the story. Claims struck or withdrawn in place are excluded outright.

**The recorded ceilings bind the verdict.** `[CEILINGS-BIND-THE-VERDICT]` Grade the fenced contribution, never the unfenced version (air cover for a report's programme is manager evidence, not director evidence).

**The most recent role carries the verdict, and an old story is graded in its own year.** `[RECENT-ROLE-CARRIES]` Consistency beats peaks: each pillar sits at its weakest recent story (spikes are named, not awarded). Earlier roles can fill empty pillars, never lower covered ones. Grade old stories on scope, reach, and horizon in their own year (`period:`, `anachronisms_corrected:`, counterpart to `[SAME-SITUATION]`); never dock for craft dimensions, artifacts, or practices that did not exist then.

**Report a range and name the floor, because the floor is what gates a promotion.** `[RANGE-NOT-A-POINT]` State the spread, name the weakest pillar holding the level down, and name spikes separately. One story grades that instance only; never generalise one file into a career level.

**Cite every grade, and say the uncomfortable one plainly.** `[CITE-THE-GRADE]` Cite `file:line` for every pillar grade (mark uncited ones as impressions). If evidence reads below the current title, state that in the first two sentences without cushioning or apology. State the delta to the next level as two or three concrete work or capture steps, never as a verdict on them (`[REACHABLE-NOT-HEROIC]`).

## The procedure

1. **Fix the target** (company, period, or whole corpus, plus track; ask only if ambiguous).
2. **Read stories in scope**, including ceilings, withdrawals, and rendering decisions. Score `facts_vetted` only (`[VETTED-ONLY]`).
3. **Grade** against `SKILL.md`'s calibration table (scope and reach carry the verdict), then the resolved role file's dimensions (explain it), artifacts (turn soft grades into named questions), and blind spots.
4. **Sort every shortfall** into `[CAPTURE-GAP-ISNT-A-GAP]`'s three buckets.
5. **Deliver in the terminal** unless the user asks to save it. Saved assessments go to `benchmarks/<company>/assessment.md` (or `benchmarks/assessment.md` for the whole corpus) using [`templates/assessment.md`](templates/assessment.md) with `generated:` and `corpus_pin:` (commit SHA, never date alone), labelled as one session's read, not a rating of the person.

## The report

Terminal output matches [`templates/assessment.md`](templates/assessment.md) without frontmatter:

- **One-sentence verdict** with range and any track caveat.
- **Pillar table** (dimension, supported level, `file:line`), sorted **floor first**.
- **Strongest evidence** (two or three items).
- **The floor** (what is thin and its bucket).
- **The delta** (two or three concrete items phrased as work or capture, not a personal quality).
- **Interview queue** (stories where the level is probably in the work, not the file → `/career-corpus:interview`).
