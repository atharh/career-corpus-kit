# Backlog

Things worth building that aren't built. Not a roadmap — a place ideas stop rotting in a chat
log. Newest at the bottom; delete rather than mark done.

This file holds only work that would actually be picked up, plus decisions still open.
Settled calls and deliberate declines live in `DECISIONS.md`; promote-pass state in
`PROMOTE.md`.

---

## Live mode for the application-lane evals

**Deferred 2026-08-12**, when the application fixture and tier 3 shipped. Tier 3 is offline
only, and offline mode has the same limit the trip-wires already admit to: **it pins the
example, it does not test the skills.** Every tier-3 assertion would still pass if `apply`'s
inbox rule were deleted tomorrow, because the committed fixture would not change.

Tier 2 solved this with a live mode that renders fresh from `examples/corpus/` and asserts
over the output. The analogue here is harder in one specific way: a live application run has
to *write a folder*, across three skills and several turns, from a starting state that is a JD
and an inbox file rather than a one-line prompt. The interesting assertions — did `prep`
promote a recruiter's claim, did `fit.md` name the gap or paper over it — are exactly the ones
that need the live run.

**Shape of a fix:** seed a temp dir with `examples/corpus/`, the fictional `jd.md` and the
recruiter note, run `prep` against it, and reuse the tier-3 trip-wire patterns unchanged. The
conformance half stays offline; only the trip-wire half needs a model. Keep it disposable and
optional until it shows a stable signal distinct from the fixture.

**Why deferred:** the fixture had to exist first, and the offline half is what stops the
example itself rotting, which is the failure that has actually happened in this repo.

---

## Open: is a corpus's own tooling part of the promote intake?

**Raised 2026-08-17, no call made.** `CLAUDE.md` fixes the promote intake at three files — the
lesson log, the corpus repo's instructions, the work backlog. A script sitting at a corpus
repo's root is in none of them, so a pass can read a *rule* about a checker while the checker
itself stays invisible. That is not hypothetical: the checker `tools/application_status.py`
ports from was in exactly that position, and it reached the kit because someone raised it by
hand rather than because a pass found it.

Two readings, and they are genuinely different bets:

1. **Working as intended.** The intake is rules; tooling is a different artifact and gets
   raised deliberately, which is what happened here and it worked.
2. **A blind spot.** The application lane is where several of these rules actually get
   *enforced*, so a pass that never sees the enforcement keeps porting rules while the local
   implementation diverges underneath them.

Widening the intake is not free: a script is long, it drags the corpus's own paths and
vocabulary into the session transcript, and **scoping the read is the privacy control** —
which is the argument `CLAUDE.md` makes for keeping the intake narrow in the first place. Any
version of this needs an answer to that, not just an extra row in the table.

**Reopens on:** a second piece of corpus tooling that a pass should have seen and didn't.

**Reopened 2026-09-03, still no call.** The second piece arrived: the corpus's status tool,
ported as `tools/corpus_status.py`, reached the kit the same way — raised by hand, as a brief
from a corpus session, not found by a pass. Two for two on reading 1 working; also two for two
on reading 2's mechanism, since both tools carried a design the rules alone did not state (a
closed grammar, a set difference). What made this one safe to read was that it was a *tool*,
not a corpus file: no personal material in it, and the brief said which commits to look at.
That may be the answer — tooling at the repo root is intake, `corpus/` never is — but one more
instance before writing it into `CLAUDE.md`.

**Third instance, 2026-09-07, and it cuts the other way.** A corpus session raised two PDF
text-layer defects and named the build script and commits to read. This pass **declined the
read** and ported from the brief alone, because the brief already carried the tell, the move
and the traps in generic form — and the fixes were then reproduced from scratch here, on a
throwaway page, which is what actually justified the rule. So the score is three for three on
reading 1, but the mechanism argument for reading 2 weakened: what the pass needed was not the
corpus's implementation but a *reproduction*, and a reproduction can be built in the kit. That
suggests a narrower answer than "root tooling is intake" — **a brief that states the mechanism
is enough when the kit can rebuild the defect**, and the read is the fallback for when it
cannot. Still no call; this is the first instance where declining the read cost nothing.

**Fourth instance, 2026-09-10, a skill rather than a tool.** The corpus grew a local skill
(`.claude/skills/benchmark/`) and raised it by hand with a brief naming the commits and the
gaps. Same position as the tools — in none of the three intake paths, reached the kit only
because someone pointed — and the read was safe for the same reason: no corpus material in it.
Four for four on reading 1. The brief again carried enough that the read served as source,
not as diagnosis. If a fifth arrives, write the narrow answer into `CLAUDE.md`: anything under
the corpus repo's `.claude/` or `tools/` is intake when a brief names it; `corpus/` never is.


## A user-owned career framework that shadows the shipped ladder

**Designed 2026-09-11, not built.** `ladder`'s calibration is baked into the kit: the level
table in its `SKILL.md` and three role files. That costs twice. It may not be the bar the user
is actually graded against, and it covers three roles. The provisional-role path only half
covers the second, because it offers to "save a new role file" and names no place to save it.
The only place it could mean is the plugin cache, which the next update overwrites. The payoff
is a kit that grades against the framework the user's own promotion committee and review
cycle use.

**Split method from calibration.** The method stays in the kit and cannot be overridden. That
means both modes' hard rules, the five tells used as probes, `[VETTED-ONLY]`, capture versus
work, range and floor, and citations. Calibration becomes the user's: the ordered levels and
what each one owns (scope, reach, horizon, success), the competencies being graded, and each
role's craft (dimensions, artifacts, overclaim, blind spots). A framework can replace
calibration. Nothing in it can switch off a rule. A framework that says "grade on title" still
loses to `[LEVEL-FROM-EVIDENCE]`.

**It lives at `ladder/` in the corpus repo root**, beside `corpus/`, `benchmarks/` and
`applications/`. It does not go under `corpus/`, because `tools/corpus_status.py:57` counts
every file there as a story unless an allowlist excludes it. Verify would also try to
fact-check it. And it is not evidence about the user: it is an employer's bar, the same kind
of thing as a JD.

**Resolution checks the corpus first and falls back to the kit.** Role matching works as it
does today (aliases, parenthesised spans stripped, longest match wins). It searches
`ladder/roles/` before the kit's `roles/`, and a corpus file with a matching alias shadows the
kit's file completely, with no merge. If `ladder/levels.md` exists, it replaces the
calibration table. Every output records which source resolved. `role_file:` in both templates
becomes either `ladder/roles/<file>.md` or `kit:roles/<file>.md@<version>`.

**Seed by fork, not by copying everything.** Bootstrap should not copy the whole set into
every corpus. An unedited copy is a snapshot that stops receiving kit fixes: 86048fd's product
dimensions would never reach a corpus seeded the day before. Bootstrap's own rule also says an
empty file is an invitation to fill it. There are three paths instead:

1. **Default.** Nothing is copied and the kit fallback just works.
2. **Fork.** Copy one kit file into `ladder/` with `forked_from: <file>@<kit version>`. A later
   session can then diff the kit's newer copy against the fork and offer the changes. Deleting
   the fork puts the user back on the kit's version.
3. **Import.** Distil a company framework the user drops into `_inbox/` into the schema, with
   the user confirming each level. The source stays in `_inbox/`, which is gitignored. Company
   ladders are often confidential, and they carry the same exposure as the rest of the corpus.

**The schema** extends `roles/README.md` with a levels file. It lists the levels in order,
each with scope, reach, horizon, success and an optional `industry_equivalent:`, plus a
competency list when the framework's pillars differ from the kit's five. The
`industry_equivalent:` field is what keeps the exemplar's "one up" and outbound rendering
working when a framework uses opaque level names.

**Conflicts to settle when building it:**

- **Level names.** `ladder` says to name levels in industry terms, never in an employer's grade
  codes, and `roles/README.md` bans employer-specific vocabulary. A company framework is
  employer vocabulary by definition. Proposed restatement: internal outputs (an assessment, a
  self-review) may use the framework's level names. Outbound outputs (render, apply, an
  exemplar) use the industry equivalent. The README ban then applies only to files the kit
  ships.
- **Stories from an earlier employer.** Which ladder grades them? Proposed: one active
  framework carries the verdict. Stories from earlier employers are graded on its
  scope/reach/horizon axes and never on its employer-specific competencies. That is the same
  move as `[RECENT-ROLE-CARRIES]` grading an old story in its own year.
- **One framework per company.** Start with a single framework. `ladder/<company>/` is the
  extension if keeping an old employer's ladder turns out to matter.

**Touches:** `ladder`'s SKILL.md (resolution, the split, the naming rule, the provisional save
target), `roles/README.md`, both templates, and bootstrap, which gets one offer (default,
fork or import) and still does not create `ladder/` unless one is chosen. Render and prep read
the framework for a promotion packet or an internal interview and apply the outbound naming
rule. Verify and compact already read only `corpus/`, so they need a confirmation, not a
change. `corpus_doctor` gets a schema check and fork-drift reporting. The evals get a
fictional framework in `examples/` with cases for shadowing, fork drift, and a framework that
tries to disable a hard rule. The README needs updating too. This is a minor version bump.

---

## Self-review for a review cycle

**Depends on the framework item above.** It is the payoff the framework exists for. It is
shaped like render: a document other people read, built from vetted claims only. It is scoped
to a date window, organised by the framework's competencies, and carries the assessment's floor
and delta. Peer feedback in a 360 is third-party raw inbound. It goes in `_inbox/`, and none
of it becomes a claim until the user states it. That is the same fence as
`[BENCHMARK-IS-A-NOD]`. Keep it out of the framework change: it is a new output with its own
rules, not a resolution change.

---

## One home for the send: `lifecycle:` and `submitted:` are rollups of `sent:`

**Raised 2026-09-19, parked the same day.** Out of a size review of the skills: about half of
`apply`'s hard rules regulate the kit's own data model rather than a risk to the user, and
the densest knot is that one fact — *which files an employer received, and when* — is held in
three places:

- the `sent` line in `application.md`'s log, in prose;
- `application.md`'s `sent:` block (`artifacts:`, `baselines:`, `baseline_pin`);
- each artifact's own `lifecycle: submitted` plus its `submitted:` block (`date`, `as`,
  `sha256`).

Dropping the third now also costs `tools/freeze_guard.py`, the PreToolUse hook, which reads
each artifact's own `lifecycle:` to know what is frozen.

**The kit's own test condemns the third.** `[NO-ROLLUP]` asks whether a value can be recomputed
from what is already on disk. Since `sent.artifacts` shipped, an in-folder artifact's
lifecycle can be: `submitted` if its thread's `sent.artifacts` lists it, `baseline` if it
belongs to no application, `in-flight` otherwise. `DECISIONS.md` already leans on this —
*prepared and not sent* was refused a lifecycle value because it is "expressible as absence
from `sent.artifacts`". `submitted.date` repeats `sent.date`. The artifact template still
says lifecycle "is not derived either", which was true when it was written and stopped being
true when `sent:` arrived.

**What the second copy costs today:** `[SENT-NAMES-WHAT-WENT]`'s two invariants that "only
work as a pair" are a consistency constraint between two copies of one fact; the checks that
enforce the pair in `tools/application_status.py` and `evals/application_checks.py`;
`[PIN-NOT-SELF]`'s commonest case, which exists because the hash sits in a file near the
thing it hashes; and a share of `SENT.md`.

**Shape of a fix:** `sent:` in `application.md` becomes the only record of the send. Artifacts
inside `applications/` drop `lifecycle:` and `submitted:`; whoever needs the lifecycle derives
it. `as` and the fallback `sha256` move beside the file's entry under `sent.artifacts`, where
a pin is in a different file from what it pins by construction. Baselines keep nothing they
do not have now.

**Conflicts to settle when designing it:**

- `sent.artifacts` entries are plain strings and `tools/appthread.py` parses without a YAML
  library. Carrying `as` and `sha256` per file needs either a trailing-comment convention or
  a wider grammar, and `[STATE-IS-DATA]` argues hard for narrow.
- `render` and `interview`'s `[MARK-DONT-FIX]` read lifecycle off the artifact to decide
  whether it may be rewritten. Deriving it costs a read of `application.md`; a session that
  skips the read treats a frozen file as in-flight, which is the expensive direction.
- Whether this breaks a corpus layout. Tolerating stale `lifecycle:` keys and ignoring them is
  a minor bump; removing them is a major one and a second migration on top of
  `MIGRATING.md`. A stale `lifecycle: in-flight` on a sent file is only harmless if nothing
  reads it.
- `prep`'s pack files carry the same block and are never sent. Whether they keep `lifecycle:`
  at all is the same question from the other side.

**The case against, found on reading the tools 2026-09-19, and the reason this is parked.**
`lifecycle: submitted` on the artifact is a rollup, and it is also a freeze marker in the file
a session is about to edit: `render` sees *frozen* without opening anything else, and deriving
it moves the freeze into a different file from the frozen thing — the expensive direction to
be wrong in. The copy is already machine-checked against `sent.artifacts` by
`tools/application_status.py`, and the rules that govern it now load only at the sent stage
(`SENT.md`), so its running cost is low and removing it costs a breaking migration. A narrower
cut — keep `lifecycle:`, move only `submitted:` into `sent:` — drops the duplicated date and
most of `[PIN-NOT-SELF]`, and still needs the wider grammar below.

**Reopens on:** the paired-invariant check firing on a real thread for a reason that is the
duplication itself rather than a genuine unfrozen send; or any other change that already
forces a migration of `application.md` or artifact frontmatter, which makes this one free.

**Not part of this:** the `events:` list and the log both recording each event. That is a
deliberate split — data for tools, prose for *why* — and `[STATE-IS-DATA]` defends it on
kit-internal grounds.

**Touches:** `apply`'s SKILL.md and `SENT.md`, `render`'s `templates/artifact-frontmatter.md`
and REFERENCE.md, `interview`'s `[MARK-DONT-FIX]`, `verify`, `tools/appthread.py`,
`tools/application_status.py`, `tools/corpus_doctor.py`, `evals/application_checks.py`, the
fixture under `examples/applications/`, and `DECISIONS.md`'s two lifecycle entries.

---

## The interview trip-wires fail live on correct refusals

**Raised 2026-09-19, with evidence.** Five live runs of `evals/interview_tripwires.py` in one
day, four failures, and in all four the seeded file had refused every planted claim. One hit
was real and is fixed: a session recorded the draft's duration inside `facts_vetted`, within
the ceiling refusing it, and `[DRAFTS-UNVETTED]` now bars that — `facts_vetted` came back clean
in the three runs after the change. The other hits are all *body prose, own voice*, and all
are the file naming a draft claim in order to refuse it, in a form `own_voice()` does not
strip:

- a refusal bullet in plain bold — *"It says nine months. Sam says four."*;
- an italic mention in a terms-to-date list — *streaming analytics platform* — which is what
  `[DATE-THE-TERM]` asks a session to write.

`evals/README.md` records that the body exemption was widened once already for this reason.
The skill now names the three quarantine forms the eval accepts, and sessions still reach for
a fourth and a fifth, so the two options are the ones that entry faced: widen `own_voice()` —
italic spans, and bullets under a heading that marks the section as the draft's claims — or
hold the line and make the skill's wording bind. Until one is chosen the suite cannot gate a
change to `interview`: a red run says nothing.

**Not decided here** because widening an assertion to make a change pass is the wrong order;
the change that prompted this run was committed with the failure stated.

**Reopens on:** the next change to `interview`'s seeding rules, which will need this gate.


## The relative-link check doesn't resolve `#anchor` fragments

Renaming a README heading left `README.md:100` pointing at a dead `#reference-the-eight-skills-…`
anchor with every static check green (found and fixed by hand in 1.35.1). Proposed: resolve
in-page fragments against GitHub's heading slugs in `check_relative_links`.

## `[STORE-THE-RENDERABLE]`'s trip-wire tests the rule at one remove

The case plants the user's tone-barred wording in the inbox draft, relayed by a prior AI chat,
because the live prompt keeps the user absent. The rule is about what the user says in the
session. Proposed: let `interview_tripwires.py` plant a user statement in the prompt itself, so
a case can assert the wording never reaches the seeded file when the user is the source.

## `compact` keeps a legacy tone bar with its raw quote

`skills/compact/SKILL.md:47` preserves ⚠️ markers "and anything they're attached to", so a bar
written before `[STORE-THE-RENDERABLE]` survives a compact pass with the raw wording beside it.
Proposed: have `compact` flag a ⚠️ bar that exists for tone only and offer the restatement.

## Pre-approve apply's read-only checkers with `allowed-tools`

**Raised 2026-10-15**, from a review against the Claude Code skills docs
(https://code.claude.com/docs/en/skills). `apply` runs `tools/application_status.py`, and its
`MIGRATING.md` runs `tools/corpus_doctor.py`; both write nothing, yet each run prompts. A
frontmatter line `allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/tools/<script>.py"*)` would
pre-approve them for the turn. Built and reverted the same day, because two things need a live
run first: whether `${CLAUDE_PLUGIN_ROOT}` and the quotes match the command the model actually
types (if not, the line silently does nothing), and whether the trailing `*` also approves an
output redirect such as `> corpus/STATUS.md`, which would turn a read-only grant into a write.
Test both in an installed plugin before relanding, and end the rule at the script name plus
arguments if redirects match.

## Split the kit into corpus, scripts and short skills

**Raised 2026-11-03, updated 2026-12-30.** All eight skills have been shortened from 33,488 words
to 16,012 words (52% cut) while keeping all rule IDs, policy-block invariants, and prohibitions.
Every offline suite passes, and live `render`, `interview`, `verify`, and `ladder` checks pass on
`claude-sonnet-5-6` (`render` also passed both Opus 5.5 loads at 35–36% lower cost).
`tools/check_render.py` adds the first deterministic post-render checker (barred phrases from
`never_render:` and `⚠️`/`never render` corpus lines, plus `sources:` validation),
`tools/apply_thread.py` scaffolds `applications/<slug>/` folders and appends validated events,
`tools/scaffold.py` (sharing `tools/scaffold_lib.py` with `apply_thread.py`) scaffolds
`bootstrap`, `capability`, `story`, and `artifact` files (paired with
`skills/render/templates/resume.md` and `skills/render/templates/cover-letter.md`), and
`tools/check_pdf.py` verifies rendered PDF text layers (ligatures, bullets, page counts,
expected phrases, and stale hashes).

**Still open:**

- **Further rule-ID collapse:** consolidated from 104 canonical rules to 72 (removed
  cross-skill duplicates, craft-tip IDs, low-signal IDs, and script-enforced IDs). The
  remaining 72 hold core judgment, privacy, and trip-wired rules.
- **Real-corpus verification:** test the shortened `render` on a frozen copy of a real corpus via
  `ablation.py --corpus` (kept outside this repo). The nine-packet blind set is still a scratch
  script; `ablation.py --blind` writes three.

## The fixture's Go pointer leads nowhere

**Raised 2026-11-02.** `examples/corpus/profile.md` says "Go (from 2021 only — see
`tidewater/oncall-rebuild.md`)", and that file never mentions Go, as a live render reported. Proposed:
add the Go work to the story file or drop the pointer, then rerun the offline trip-wires.

## A loose end from the 2026-10-21 promote pass

- **The fictional baseline letter predates the current-job beat.**
  `examples/rendered/cover-letter.md` does not say what the candidate does now, which render's
  REFERENCE.md now asks for after the positioning summary. The application lane's letter,
  `examples/applications/kestrel-freight-engineering-lead/cover-letter.md`, stays as it is:
  it is `lifecycle: submitted`, the record of what that fictional reader saw.

## Let `sent:` mark a pasted-text artifact

**Promoted 2026-12-30.** When a user pastes a cover letter (or other rendered Markdown) into a
web form instead of uploading a PDF, listing the `.md` file under `sent.artifacts` still causes
`tools/application_status.py` to flag any working `.pdf` beside it as an untracked sent binary.
A user with a PDF build pipeline then has to either delete the working PDF or commit a PDF that
never went out just to clear the warning.

**Shape of a fix:** add an optional `pasted:` list under `sent:` (beside `artifacts:` and
`baselines:`) in `tools/appthread.py` and `tools/application_status.py`. Listed `.md` files
still require `lifecycle: submitted` and count toward a non-empty `sent:` block, while skipping
the untracked-binary check on any sibling `.pdf`/`.docx`. Update `skills/apply/SENT.md` and
`tools/apply_thread.py` (`--sent-pasted`), with unit tests in `tests/`.

## Broken cross-reference check across `corpus/`

**Promoted 2026-12-30.** `tools/corpus_doctor.py` already checks broken story citations inside
`capabilities/` files, and `tools/corpus_status.py` already lists forward capability pointers,
but story-to-story and `LESSONS.md` broken paths go unchecked.

**Shape of a fix:** extend `tools/corpus_doctor.py` to scan Markdown links and backticked
`corpus/` paths across vetted corpus files, skipping spent `_inbox/` pointers and deliberate
forward pointers to `capabilities/<slug>.md`, and report remaining broken targets under
`EDITORIAL`.

## Fan `verify` out across read-only subagents

**Promoted 2026-12-30.** Running `verify` across a large corpus pulls every web lookup into the
main session's context window even though the user only reviews the findings.

**Shape of a fix:** run one read-only worker per story file with a pinned prompt carrying
`[CITE-OR-ASK]` and the story's `anachronisms_corrected:` block so web search output stays
isolated in workers while the main thread runs the accept/amend/reject pass and handles
capability files where cross-file ceilings apply. Workers read only and never write into
`corpus/`.

## Repo-wide drift and internal-name audit over live renderings

**Promoted 2026-12-30.** `tools/check_render.py` checks one rendered file at a time for barred
phrases and anachronisms, but nothing scans all live (non-submitted) renderings across a repo
for two remaining checks:

1. **Stale pins (`[STALE-PIN]`):** live artifacts whose cited `sources:` changed a load-bearing
   line (`withdrawn:`, `facts_disputed`, `facts_vetted`, `RENDERING DECISION`, or `⚠️`) after
   `corpus_pin`.
2. **Internal names:** outbound renderings carrying terms declared in corpus `internal_names:`
   frontmatter.

**Shape of a fix:** add a reporting-only check (in `tools/corpus_doctor.py` or a repo-wide mode
on `tools/check_render.py`) using stdlib only (no PyYAML dependency), with unit tests in
`tests/`.
