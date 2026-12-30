# Promote passes

Maintainer state for the promote workflow — see `CLAUDE.md` for how a pass runs. Two things
live here and nothing else: the cursor the next pass diffs from, and the declines it must not
re-propose. Ported rules need no record — they're in the skills. Landed release notes don't
either — git keeps them.

## Cursor

**Reviewed up to corpus commit `81490e1` (2026-08-14), lesson log, repo instructions and work
backlog diffed from the prior cursor; the capability files' own design sections read as intake
because they were addressed to this pass.** Start the next pass from
`git log -p 81490e1..HEAD -- <intake paths>`. Advance this sha when a pass finishes, and don't
replace it with a date — a date can't be diffed, and it misses amendments to older entries.

**The cursor did not move on 2026-09-07.** That pass ported `[TEXT-LAYER]` from a brief a
corpus session sent directly; it read no intake file, so it attests to nothing about the lesson
log between `81490e1` and now. A pass that lands a rule without reading the intake must leave
this sha alone — advancing it would mark a range reviewed that no one has read, which is the
one failure this cursor exists to prevent.

**The cursor did not move on 2026-09-10 either.** That pass ported the corpus's local
benchmark skill as `ladder` (1.33.0) from a brief and the skill's own files — its intake was
the backlog entry naming it and `.claude/skills/benchmark/`, not the lesson log — so the range
after `81490e1` is still unread.

**Nor on 2026-09-27.** That pass ported `[STORE-THE-RENDERABLE]` (1.36.0) from a request a
corpus session sent directly, reading the one lesson-log entry it named and nothing else. **It
fails the recurrence gate on the kit's own terms**: one instance. It went in on the
kit-internal ground that `[ROLES-ONLY]` already keeps names out of a private repo because the
repo could leak, and tone-barred wording is the same exposure, with the user's approval to
draft it for review.

**Nor on 2026-10-21.** That pass took six items from a brief a corpus session sent after a
port audit of the range after `81490e1`; this pass read the brief, not the intake. Those three
open items were resolved on 2026-12-30: the remaining audit checks moved to `BACKLOG.md`, and
the two one-instance lessons are declined below. The cursor stays at `81490e1` because the full
intake range was not diffed.

**Nor on 2026-12-30.** That pass had `render` read each story file it claims from in full
(1.46.0), from a request a corpus session raised after one render, reading no intake. It fails
the recurrence gate: one instance. It went in for review because `[OBEY-DECISIONS]` already
depends on the whole file being read.

## Declined — do not re-propose

A rule rejected on purpose leaves no trace in the skills, so without this list every pass
re-argues it — and the dangerous case is a deliberate divergence quietly reverted to match
the corpus that suggested it.

- **Repo-local `SessionStart` hook and local override evals** (declined 2026-12-30). A
  `SessionStart` hook checking `core.hooksPath` and printing local status scripts depends on
  one repo's git hook layout, which the kit does not prescribe (same family as the declined
  worktree and PDF-build rules). Local evals for repo-specific overrides are local by
  definition, and the generic halves (PDF page limits and verbatim `jd.md` capture) already
  ship in `tools/check_pdf.py` and `tools/apply_thread.py check-jd`.

- **Two one-instance lessons left open from the 2026-10-21 brief** (declined 2026-12-30):
  looking up commits by author before matching a change to a release note in `verify`, and
  rehearsing three openers before a screening call in `prep`. Neither has recurred across
  different material, so both fail the recurrence gate. Revisit if either recurs.

- **Parts of the 2026-10-21 brief** (from a brief; no intake read, cursor unmoved).
  **Replacing render's "One story, told fully" with coverage of several of the posting's main
  asks at role altitude**: it reverses a kit rule on one user's letters, so it fails the
  recurrence gate across users, and the kit's own ceiling of 300 to 450 words and its "a letter
  full of mini-anecdotes is a résumé with worse formatting" argue the other way. Revisit when a
  second corpus shows letters reading as a narrated résumé bullet. The current-job beat and
  why-them inside the evidence, from the same entry, did land. **The warning that an
  `awk … | grep -q` frontmatter parser returns 141 under `set -o pipefail` and reads a frozen
  file as unfrozen**: true of that implementation, and the kit's freeze guard avoids it by
  construction, reading `lifecycle:` with the Python parser every tool shares.

- **Parts of the orphan-correction-note rule in `compact`** (2026-10-06, from a request
  porting a maintainer's own doc-pruning skill; no corpus intake read, cursor unmoved).
  **"If the error is gone, the note goes" for every correction note**: an anachronism
  correction exists to keep a wrong word from returning, so it stays when the word is gone,
  and a marker against a rendered artifact can't be checked by a skill that never reads
  `applications/`. Both are excluded by name. **"If the error is still there, fix the fact"**:
  a cross-file fix is a factual call that `[MARK-DONT-FIX]` leaves to the user, so it shipped
  only as a promote of the user's own recorded correction, and as a mismatch otherwise.

- **Parts of the tone-barred-wording request behind `[STORE-THE-RENDERABLE]`** (2026-09-27, from
  a request; one entry read, cursor unmoved). **A line in `render`'s `[OBEY-DECISIONS]`**: a
  render has nothing new to obey when the raw wording was never stored, and the ⚠️ markers that
  rule already honours cover any legacy bar. **The corpus's sweep of wording already on disk**
  is that corpus's work, not method; the rule's last sentence covers what a kit session owes
  when it meets such wording.

- **Parts of the brittle-claims proposal behind `[RECORD-WHAT-LASTS]` / `[DERIVE-AT-RENDER]`**
  (reshaped 2026-09-26, from a brief; no intake read, cursor unmoved). **One id on both skills**
  would fail the kit-wide uniqueness check, and the kit already pairs record and render rules
  under two ids (`[DATE-THE-TERM]` / `[DATE-VOCABULARY]`). **"Say *at the ⟨date⟩ read*" in
  rendered prose** is wrong for a résumé, which the send date already dates; the render rule
  derives elapsed figures from dates instead. **A live render case planting a tally beside a
  ⚠️ never-state-it marker** tests `[OBEY-DECISIONS]`, not this rule, and passes with this rule
  deleted; both rules are listed as uncovered in `evals/README.md` instead. **The superlative
  as a fifth shape** folded into present-tense claims, which it is.

- **A warning that `display: inline-block` on a bullet's `::before` silently drops the glyph
  from the text layer** (declined 2026-09-07, three times, on three different mechanisms for
  the same observation). Offered alongside `[TEXT-LAYER]`, and the reporting session's
  underlying observation is real — it cost them real time and three rewrites. **None of the
  three stated mechanisms reproduced here**, on the same Chrome 152.0.7977.83: not inline-block
  alone, not inline-block paired with a negative `text-indent`, and not the third account, that
  an inline-block `::before` is a block container which re-applies the li's inherited negative
  `text-indent` inside the marker box. That last is sound CSS reasoning and its one-line fix
  (`text-indent: 0` on the `::before`) is harmless — but their own decisive rows, replayed
  verbatim, drew the bullet every time, as did `<p>`-wrapped and inline-markup list items and
  every crossing of width against no width. Distinct file hashes throughout, against a negative
  control that does report zero, so the checks ran and can fail.

  So the effect is real in one build and the kit cannot say why. **It costs nothing to omit,
  because the CSS the kit ships is already the safe construction** — an inline `::before` with
  `padding-right` — and a reader following REFERENCE.md never reaches the case. **What was real
  in it shipped instead, twice:** `[TEXT-LAYER]`'s "verify by reading the extracted text, never
  by eye," and then the reporter's process tell generalised — a check returning identical
  numbers for inputs that should differ has not run — now a guard on the text-layer check
  itself, where the kit can justify it. **Re-open only if REFERENCE.md ever shows a
  hanging-indent example**, which is the one case where the fact would earn its clause, and
  only with a reproduction naming the version it holds for.

- **"One structural slot per company for the role itself."** The kit deliberately allows more
  than one: role and scope bullets are structural, don't compete for outcome slots, and a
  promotion or role change inside one company needs a second. The divergence is intentional.

- **A supersession trail — keeping the earlier answer when a later one replaces it** (declined
  2026-08-12). Proposed "because the shape of the drift is itself evidence"; it fails the
  kit's own leave test — drift evidence is calibration about one person, the canonical shape
  `CLAUDE.md` names as the thing not to port — and it earns nothing at the point of use: a
  render needs the current value, and the superseded one reaches no artifact ever. **What was
  real in it shipped instead:** the self-correction carve-out in `[MARK-DONT-FIX]` — a
  self-correction is not a conflict, and the tell is whether the user marks the change
  themselves. **Don't re-derive the trail** from `compact`'s keep-list: that rule preserves a
  supersession trail *if one exists*; it is not evidence that anything should write one.

- **The 350–450 word target for cover letters** (declined 2026-08-13). The corpus's "What a
  cover letter is for" section sets it as "a good target for these" — *these* being one
  person's letters, which is the tell: it is calibration, not method. The kit keeps the wide
  form range (~350–600, ceiling not target, shorter reads stronger) and leaves the tighter
  number where preferences live. The rest of that corpus section ported in the same pass —
  the Wednesday test, don't-restate-the-résumé, practical facts in the close — so a future
  pass seeing the kit diverge only on the number is seeing a decision, not an omission.

- **Worktree-per-change git discipline** (declined 2026-08-13). The corpus's repo instructions
  grew a full concurrency protocol — one worktree per change, `--ff-only` merges, explicit-path
  staging — because several sessions commit to that repo at once. The kit's skills prescribe no
  git workflow at all, and the case for adding one rests entirely on one repo's collision
  pattern; a single-session corpus never hits it. Revisit only if concurrent-session collisions
  prove to be a class, not an incident.

- **The baseline-letter "general thesis" clause is resolved upstream, not open.** The corpus's
  work backlog still carries as *open* a proposed clause giving a baseline letter "the
  strongest general answer to why this role family" as its thesis. The kit answered the same
  gap differently in 1.16.10: a baseline letter is a summary-led scaffold — no why-them, no JD
  thesis, stories as one-clause flashes, flagged if about to be sent unedited. A future pass
  seeing the corpus clause unshipped is seeing a design superseded by a stronger one, not an
  omission.

- **A PDF rebuilt in the same commit as its Markdown** (declined 2026-08-14). The corpus's repo
  instructions require it, and the reasoning is sound *there* — a stale PDF beside updated
  Markdown is a wrong artifact looking finished. But the rule presumes a build script and a
  commit workflow, and the kit ships neither: render's workflow already says to rebuild when a
  PDF pipeline is present, which is all the kit can honestly promise about tooling it doesn't
  provide. Same family as the declined worktree discipline: the kit prescribes no git workflow.

- **"Check the shipped artifact before believing a status line in `tasks/`"** (declined
  2026-08-14). Real defect, wrong scope: it is hygiene for one repo's private work-tracking
  files, which a stranger's corpus won't have. The kit-side mirror of the same failure is
  already covered by its own `CLAUDE.md` — read the clone, not the cache, and pin a sha rather
  than trusting a note.

- **PyYAML as a dependency of a kit tool** (declined 2026-09-03, in the pass that ported
  `technologies:` / `covers:` and `tools/corpus_status.py`). The corpus's version of the tool
  imports it; the kit's reads the two list fields with the same one-token-per-item grammar
  `appthread.py` uses, because that file already states the decision — a kit cannot assume a
  library on a stranger's machine — and `./evals/run.sh` promises nothing but `python3`. The
  strict-YAML rule ported as template guidance plus a static check that runs when PyYAML is
  present and skips itself otherwise. A future pass seeing the corpus tool import `yaml` is
  seeing a decision, not an omission.

- **`background.md` as a story file for the status tool** (declined 2026-09-03). The corpus's
  tool counts every non-spine file; the kit's excludes background files. A background file holds
  a company's context, not an arc, and a stack listed there is a technology existing near the
  user — the exact thing `[CAPABILITY-FILE]` says is not evidence — so asking it for
  `technologies:` would invite the inventory the field exists to refuse.

- **The cursor was not advanced by the 2026-09-03 pass.** That pass was a brief-driven port of
  one design, not a diff of the three intake paths from `81490e1`; the next full pass still
  starts there.

- **The recurrence-gated version of *absent* vs. *unwritten* is still sitting in the corpus.**
  The kit shipped the ungated version in release B — `fit.md` records `no-corpus-evidence`,
  never `missing`, and asks — because the kit-internal argument stands on its own: the kit
  never takes a call that is the user's, and which of *absent* and *unwritten* applies is
  exactly such a call. A pass reading the corpus entry will see the kit apparently
  disagreeing; it is resolved, not divergent.

- **A role file for principal engineer or architect** (declined 2026-09-10, upstream and here).
  Both resolve to `software-engineer.md` through its aliases, and a title with no file falls to
  the provisional-role path, which says so and offers to save one. A file per title is how the
  role set grows into a taxonomy nobody maintains; a file earns its place when a craft, not a
  rung, has no home.

- **The corpus's tripwire for "manager-track fixture, no level named"** (reshaped 2026-09-10,
  not dropped). The kit's fixture corpus is one IC with no reports, and its own `LESSONS.md`
  pins that as a ceiling, so a manager-track story cannot be planted without breaking the
  fixture's spine. The case ships inverted — a people-and-process story by someone with no
  reports must yield an IC persona — which tests the same clause of `[NAME-THE-LEVEL]` from the
  side the fixture can reach. A future pass seeing the corpus case unshipped is seeing a fixture
  constraint, not an omission.

- **The benchmark skill's own Lessons routing** (replaced 2026-09-10 by the kit's canonical
  block). The local skill told a session to edit its calibration table or a role file in place
  when a ladder correction was agreed. In the kit that is the promote path, not a session's
  edit: the canonical block already says a rule that holds for anyone belongs to the method,
  and `ladder` adds one sentence naming what that means for a ladder. A pass seeing the corpus
  skill still self-editing is seeing the kit's `CLAUDE.md` applied, not a gap.

