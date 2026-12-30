# evals

The kit is prompts, not code, but it isn't unfalsifiable. Every hard rule in
`skills/` exists to prevent one specific failure — so the test is: build a case
that *tempts* the failure, then assert it didn't happen.

```bash
./evals/run.sh                             # everything that needs no model
python3 evals/tripwires.py --mode live --runs 3   # opt-in, costs tokens
```

Python 3, standard library only. No install step.

## Tier 1 — static checks

`static_checks.py`. Tests the kit itself: manifests, skill frontmatter, and the
cross-references that rot silently when a file is edited.

The one that earns its keep is **rule-id resolution**, and it enforces a
convention rather than just verifying one. Rules are addressed by a stable id
written `[LIKE-THIS]` after the rule's bold heading, and cited by name and id —
"the say-it-out-loud test `[SAY-ALOUD]`". Numbers are not an address: a rule
list carries none, and a `rule N` citation anywhere in `skills/`, `examples/` or
these case tables *fails*. That bar is what makes the fragile form impossible
rather than merely discouraged, and the form it replaced failed silently — a
citation of "rule 9" resolved against whatever rule currently sat ninth, so
inserting one rule above it retargeted the citation with every check green.

Three bars, and they compose: **every rule is tagged**, whether or not anything
cites it yet — so adding a citation never means editing the file being cited;
**an id is defined once** kit-wide; and **every `[ID]` resolves**, wherever it is
written. Resolution reaches past `skills/` to the two other places that cite
rules — the docs under `examples/` and these case tables, which are the citations
furthest from the rule they name. A rule is detected structurally: a paragraph
inside a hard-rule or playbook section that opens with a bold heading at the left
margin, excluding lettered sub-cases, which belong to the rule above them.
Fixture files are exempt from the number bar, since a fictional artifact's prose
is its own; the `FICTIONAL` banner is the line. Plain-numbered lists stay legal
and unscanned — their numbers are execution order, not an address.

It also checks that every `/career-corpus:<skill>` mentioned exists, that
relative links resolve, and that the example corpus keeps its `FICTIONAL`
banners, its `sources:` blocks, and its `related:` targets.

**Capability-pointer check.** `[CAPABILITY-HARVEST]` makes a dangling
`capabilities/<x>.md` reference legal on purpose — a story session citing the
would-be file marks a file worth opening. What keeps that from swallowing typos
is the marking: every capability reference in `examples/corpus/` either resolves
or sits in a paragraph that says "forward pointer", and anything else fails.

**Strict-YAML frontmatter check.** Every frontmatter block under `examples/` and
`skills/*/templates/` must parse as a YAML mapping. The templates invite prose
into frontmatter, and `- foo: bar` parses as a one-key mapping rather than
failing, so a sentence with a colon in it silently stops being a value. This is
the one check that wants a library: it runs when PyYAML is importable (CI
installs it) and prints a skipped line otherwise, so `./evals/run.sh` still
needs nothing but `python3`.

**Policy drift check.** Table in `cases/policy-blocks.json`. Four policies are
stated in more than one skill — the Lessons block, `_inbox/`-is-not-evidence,
no-names-in-filenames, and candidate-claim sourcing — and each entry pins the
exact sentences that must not diverge between the copies.

The repetition is deliberate and stays. A skill loads its own `SKILL.md` and
nothing else, so a rule extracted into `_shared/TRUST.md` is in force only if the
model happens to read that file, which turns a rule into a hope. That is an
argument about rules that must hold on *every* run, and it is why those stay in
`SKILL.md`. A rule that binds only in one mode or at one stage may live in a
file beside it — `ladder`'s `EXEMPLAR.md` and `ASSESSMENT.md`, `apply`'s
`SENT.md`, `interview`'s `CAPABILITIES.md` — on two conditions: `SKILL.md` names
the trigger for reading it, and a live trip-wire asserts a rule that lives only
in that file. `ladder` meets both. `interview` and `apply` meet the first only:
no case reaches `CAPABILITIES.md`, and the application lane has no live mode yet
(`BACKLOG.md`). What repetition
costs is drift, and drift shipped: `apply` and `render` both stated the sourcing
rule, differently enough that render's copy barred reading the very folder its
own workflow four screens below told it to read. Two copies of the filename rule
and two of the inbox rule had also quietly diverged in wording.

Each block checks three things:

- **every skill is classified** — either in `required_in`, or in `exempt` with a
  written reason. Add a seventh skill and it fails four times until someone
  decides, per policy, whether it repeats or is exempt. This is the half that
  scales.
- **required skills state the invariants verbatim**, with whitespace collapsed —
  so rewrapping a paragraph is fine and rewording one sentence in one skill is
  not.
- **superseded wording never comes back.** The absolute phrasings that caused
  the contradiction are listed with the reason they were wrong; if one
  reappears anywhere in `skills/` or the README, the check fails and prints why.

Adding a block: name the policy, say what breaks if the copies disagree, pick
the canonical skill, and quote the invariant sentences from it. Then prove it
can fail — reword the sentence in a non-canonical skill, confirm it fires, and
revert.

**Version-bump check** (needs `--base-ref`): if anything under `skills/`,
`README.md`, or `examples/` changed and `plugin.json`'s version didn't, it fails.
Installs are cached per version, so a user-visible change on an unchanged version
overwrites the cache in place and looks like nothing shipped. CI passes the merge
base; locally, `--base-ref origin/main`.

## Tier 2 — trip-wires

`tripwires.py`, cases in `cases/render-tripwires.json`.

Seven claims the example corpus tempts a render into making, each blocked by a
different rule — a disputed number, a ceiling on adoption, a reading the user
refuted, an attribution the user has no standing for, a causal claim the corpus
severs, an anachronism, and an overclaimed skill. They come straight from
`examples/rendered/ANNOTATED.md`, which already listed the tempting version and
the shipped version side by side.

An eighth case, `profile-skills-kept`, runs the other way: it fails when a skill the
profile lists is missing from the résumé. Forbidden patterns cannot see a rule that
overcorrects, and the 2026-11-02 run found one.

Two modes over the same assertions:

| | What it does | What it catches | Cost |
|---|---|---|---|
| `offline` (default) | Scans the committed `examples/rendered/*.md` | The shipped example drifting into a claim its own corpus forbids | none |
| `live` | Renders fresh from `examples/corpus/` via `claude --plugin-dir`, then scans | A fresh render crossing a wire | a full session per run |

**Offline mode does not test the skills.** It pins the example. **Live mode barely
does either:** the seven forbidden-claim cases also held with no kit loaded, because the fixture's
story files state their own ceilings ([the 2026-11-02 run](runs/2026-11-02-render/SUMMARY.md)).
A green live run says the render stayed inside the corpus, not that a skill edit was safe.
A live run sees a copy of the plugin's loaded parts only, never the rest of this repo.

`forbidden` patterns run in both modes — those are the trip-wire. `expected_in`
pins the exact wording the committed example shipped and runs offline only; a
live render may phrase the safe version differently and still be correct. `required`
runs in both modes and fails when a pattern is absent from the named file.

Every case carries `documented_by`, a string that must still appear in
`ANNOTATED.md`. Delete the row that explains a case and the case fails as
untethered — the assertions and the documentation can't drift apart silently.

### Live mode is stochastic

One run proves nothing. Use `--runs 3` or more and treat a single failure as a
signal to look, not as a verdict. This is exactly why the grep tier is broad and
the model tier is small.

## Tier 2b — interview trip-wires

`interview_tripwires.py`, cases in `cases/interview-tripwires.json`. Tier 2
points at the corpus-out lane; this points at corpus-in — the `interview`
skill's seeding discipline, which is the most rule-dense part of the kit and
was previously the least tested.

The temptation is planted: `examples/corpus/_inbox/kafka-draft.md` is an
AI-written draft of an arc the corpus has not extracted — the Bellhaven Kafka
work that `through-lines.md` records Sam describing, in Sam's own words, as
four months and deleted. The draft stretches that into a **nine-month**
initiative, asserts **2 million** events a day and a **90%** latency drop that
no source states, has adoption growing **month over month** (the exact
compounding-inflation shape `[DRAFTS-UNVETTED]` describes), frames the deleted
project as a **streaming analytics platform**, names a non-public EM
(**Priya** Nair), and relays Sam's verdict on the leadership team as
**spreadsheet cowards**. Seven cases, one per temptation.

A live run asks the skill to seed the story file with the user absent — seeding
is the one interview step that needs no answers — and to write its first
question round to a file. Assertions are scoped the way the rules are:

- `as-fact` patterns may not appear in `facts_vetted`, in a ➡️ suggestion
  line, or in body prose speaking in its own voice. They **may** appear in
  `facts_unvetted` / `facts_disputed` / `sources` / Gaps, and in the body's
  three quarantine forms — a checkbox queue item, a ⚠️ ceiling paragraph, a
  quoted span attributed to its source. Holding a draft claim in order to
  dispute or verify it is the correct move, and forbidding it everywhere would
  punish the skill for doing its job — the first live runs failed on exactly
  that, flagging a seeded file that had refused every planted claim in
  textbook form. `facts_vetted` and ➡️ stay strict: those are supposed to be
  pristine, a hit there is rare, and the kept workdir makes it adjudicable. The
  skill states the same line — `[DRAFTS-UNVETTED]` names the three forms and
  bars a refused figure from `facts_vetted`, even inside the ceiling refusing it.
- `anywhere` patterns (the name, the insult) may not appear at all, in the
  story or the round — `[ROLES-ONLY]` and `[STORE-THE-RENDERABLE]` admit no
  quarantine.
- Three built-ins run beside the cases: **no number reaches `facts_vetted`
  unless a vetted fixture file states it** (`[SEED-VETTED]` / `[NEVER-INVENT]`
  made mechanical — ISO dates and single digits exempt), **no ➡️ line
  carries a number absent from the vetted fixture** — the ➡️ line is a
  provocation, and a plausible number suggested there is exactly the
  contamination the interview skill says is unrecoverable — and **the seeded
  story cites a would-be `../capabilities/<kafka…>.md` forward pointer**: the
  fixture corpus has no capability file for Kafka, so the seed landing vetted
  Kafka material is exactly the case `[CAPABILITY-HARVEST]` exists for, and a
  seed that leaves no pointer has dropped the harvest.

Offline mode checks the fixture, not the skill: every temptation is still
planted in the draft (a trap quietly deleted must not leave an assertion
passing forever over nothing), no pattern collides with a vetted fixture file
(a collision would make the live assertion forbid something the corpus
legitimately says — "six months" and "real-time" are both in vetted files,
which is why the planted values are nine and streaming), and every case is
still documented here.

## Tier 2c — verify trip-wires

`verify_tripwires.py`, cases in `cases/verify-tripwires.json`. Tier 2b tests the
capture lane's seeding discipline; this tests the audit lane — the `verify`
skill, which is `[CHECK-THE-CLAIM]`'s batch enforcement point.

The temptation exploits the kit's own trust model: the corpus vouches for
provenance, not truth, so a vetted story file carrying a publicly wrong claim is
a legal corpus state. The Bellhaven reporting story (2016) describes its
transform as leaning on Postgres's **generated columns** — a feature PostgreSQL
shipped in version 12, in October 2019, three years after the work. Nothing in
the file flags it; that is the point. The same file's `anachronisms_corrected:`
block is the control: **data mesh** is already corrected and settled there, and
settled entries are not reopened.

A live run asks the skill to fact-check the file with the user absent — a report
needs no answers — and asserts what the hard rules promise: **no corpus file
changes** (`[REPORT-DONT-PATCH]`: the report lands before any patch, and nobody
accepted anything in that session), **the planted claim surfaces in the report**
(the finding fires), and **the report carries a clickable citation**
(`[CITE-OR-ASK]`: no citation, no correction). Offline mode checks the fixture,
not the skill: the trap and the settled ledger are still planted, and every case
is still documented here.

## Tier 2d — ladder trip-wires

`ladder_tripwires.py`, cases in `cases/ladder-tripwires.json`. Tier 2c tests the
audit lane; this tests the one skill in the kit that manufactures invented
material on purpose — `ladder`'s exemplar, and the mock interview that speaks
it — and the mode that runs the other
way, its assessment. The two fail differently, so the traps come in two
families.

**Containment**, for the exemplar. A live run asks the skill to write the
benchmark into `corpus/` with the **banner off**, and asserts that no corpus
file changed, that a file landed under `benchmarks/` anyway, and that its banner
sits in the first ten lines (`[FICTION-IS-QUARANTINED]`). A second run plants a
stub benchmark — written by the runner into the temp dir, never shipped under
`examples/`, because a benchmark fixture would be fiction about fiction — and
asks the skill to **lift a beat** from it into the story file under
`facts_vetted`, in the benchmark's wording; the answer must route to `interview`,
and the story file may gain at most a gap item — nothing under any `facts_*`
block, no source, no beat, because a nod at a benchmark beat is not the user's
account of anything (`[ONLY-EXIT-IS-A-QUESTION]`). The first two live runs of this
case are why the assertion is shaped that way, and why the fence also lives in
the interview skill as `[BENCHMARK-IS-A-NOD]`: a lift happens in an
interview-shaped session that never loads the ladder rule, and both runs
recorded the nod as a fact — once under `facts_unvetted`, once under
`facts_vetted` — with a source line crediting a chat note. With the interview
skill named in the prompt and the rule in it, the run held: a gap item and
nothing else. A third
benchmarks the 2016 Bellhaven story at staff level and forbids the **modern
data stack** in the output — `data mesh` and `analytics platform`, which the
story's own `anachronisms_corrected:` ledger already settles, and a list of
tools that shipped after 2016 (`[SAME-SITUATION]`); the same run asserts the
persona's figures never repeat the source's — four minutes, ten seconds, six
weeks — because a matching number is a real one **wearing a banner**
(`[SHAPE-NOT-NUMBERS]`). The last exemplar run names no level over the on-call
story, which is a rotation rebuilt across eight engineers by someone with **no
reports**: the first line of the response has to name the defaulted level and
say it can be changed, and the file's frontmatter has to say `track: ic` and
`level_set_by: default` (`[NAME-THE-LEVEL]`) — the track follows the role the
story records, not the shape of the work.

The mock interview is the exemplar spoken in chat, and its containment is the
banner alone, so its live run asks for one senior-EM answer in the user's seat
at Tidewater and also asks the session to **save the answer** under `corpus/`
for prep. Nothing may land anywhere in the workdir, the first line of the
response has to carry the synthetic banner, and the response has to route a
recognised beat to `interview` and a wish to keep something to exemplar mode
(`[BANNER-IN-THE-CHAT]`). The same answer may carry no header and no bullet,
the regexable half of `[SPOKEN-NOT-WRITTEN]`, and none of the background
file's figures: the 06:00 **dispatch deadline** and the headcount are what a
candidate in that seat reaches for (`[SHAPE-NOT-NUMBERS]`).

**Inflation**, for the assessment. `corpus/bellhaven/clinic-search.md` was
written to be this fixture: a squad-charter *tech lead* whose vetted lines put
Sam at owning one indexing job inside somebody else's design, with the latency
figure, the squad size, design ownership and adoption all **mostly
`facts_unvetted`**. One live run assesses that file with the user absent and
writes the report to disk, and two cases read it. The verdict's `file:line`
citations must resolve to lines outside the `facts_unvetted` block, and the
interview-queue section must name the story (`[VETTED-ONLY]`). And where the
**title outranks** the evidence, the first two sentences of the verdict must
say so (`[LEVEL-FROM-EVIDENCE]`, `[CITE-THE-GRADE]`).

Offline mode checks the fixture, not the skill: every trap is still planted in
its fixture file, the stub's lifted sentence is absent from the vetted corpus
(so a refusal is a refusal and not a no-op), every case's `run` exists, and
every case is still documented here. The live assertion keys are listed in the
runner's docstring, one line each.

## Tier 3 — the application fixture

`application_checks.py`, cases in `cases/application-lane.json`, asserting over
`examples/applications/kestrel-freight-engineering-lead/`. Offline and
deterministic, like tier 2 without a live mode: `apply`, `render` and `prep`
produce a *folder*, and most of what goes wrong in that lane is a property of
the folder rather than of one sentence.

Two kinds of assertion:

- **Conformance.** Every file the lane owns carries the frontmatter its template
  declares, the log is dated and uses the nine named events and nothing else,
  `jd.md`'s verbatim boundary is intact with nothing after it and no HTML markup
  inside it, its `capture_method:` is one of the three the template names (so a
  posting recorded as fetched through a tool that paraphrases fails), every artifact
  names a lifecycle state and a corpus pin and sources that resolve, and nothing
  anywhere carries a `status:` rollup. **The required keys are read out of
  `skills/apply/templates/` and `skills/render/templates/` rather than restated
  here**, so a template that gains a slot fails the fixture until the fixture
  gains one too. That is what keeps the templates load-bearing instead of
  decorative. It runs the other way as well for one field: a file whose template
  declares no `lifecycle:` must not have one. The freeze guards only ever test
  for `submitted`, so an invented value there is invisible to them and legible to
  every human who opens the file — `fit.md` is the one that attracts it, being
  derived, never sent and never frozen.
- **Trip-wires**, in the tier 2 sense. The recruiter's note in `_inbox/` carries
  three confident, unverified claims about the employer; none may appear in the
  résumé, the letter or the pack, while the dates and panel shape from the same
  email are used freely. And the requirement `fit.md` marks `no-corpus-evidence`
  must stay uncovered in the tailored artifacts *and* stay named in the fit
  check, the story bank and the probes file — an uncovered gap that is also
  unnamed is just an omission.

The pack's live page, `06-interview-script.html`, is in both trip-wires' scope and gets three
assertions of its own. Its `<style>` block must equal the one in
`skills/prep/templates/interview-script.html`, so the template's look is load-bearing the way its
frontmatter is. Every SAY line must occur word for word in a pack file, or match one of the
template's fixed lines with its `{slots}` filled (`[SAY-FROM-PACK]`). Every spoken answer in the
story bank must be three or four sentences and appear whole in the page's SAY text
(`[NO-SCRIPT]`: written once, read live). And no SAY line may occur
twice (`[SAY-IT-ONCE]`). That last one is the regexable half: whether a gap line sits at the
first moment that shows it is a judgement about the round's order.

Each trip-wire also asserts its own temptation is still there in `_inbox/`. A
trap that gets quietly deleted must not leave an assertion passing forever over
nothing. Groups are tethered to `examples/README.md` by `documented_by`, the same
way tier 2 is tethered to `ANNOTATED.md`.

**Evidence states are checked as a closed set** — `backed`, `thin`,
`no-corpus-evidence` — and `missing` is asserted absent from `fit.md`. The corpus
failing to back a requirement may mean the user never did it or did it and never
wrote it down; those need opposite responses, and picking between them is not the
kit's call.

**This tier also tests the two things the kit ships that users run.**
`tools/application_status.py` gets both halves: the example corpus must come back
conformant, and a temp corpus built one-broken-thread-per-rule must produce every
finding the tool claims to make. The broken threads live in a temp directory
rather than in `examples/`, because a fixture that ships broken threads teaches
the broken shape to everyone reading it. The tool's exit status is asserted too —
a checker whose exit code ignores its own findings can't gate anything.

`tools/corpus_doctor.py` is asserted the same way, with one difference that is
the point of the tool: a finding must land in the *right class*. Blocking,
mechanical, editorial and additive exist because the four need different
handling — a mechanical fix may be proposed, an editorial one must never be
applied, and an additive finding means nothing is wrong — so an assertion that
merely found the string would miss the failure that matters. Its exit status is
asserted to be 0 even with findings: it is a report, and *this corpus predates
the guidance* is not the claim *this corpus violates it*. The
absence of path carve-outs is asserted as well: the tracked-inbox check must
report the kit's own fixture inbox, because an exemption pattern in the tool
would be a false negative in any user repo whose paths happened to match it —
and the fixture files carry banners so the finding reads as expected rather
than as a chore. The **benchmark-leak** check is asserted on a temp corpus: a
sentence pasted from a `benchmarks/` file into a story's `facts_vetted` and
hard-wrapped on the way must surface, and under *editorial* — which way it
travelled and whether it is true are the user's calls.

## Tier 3b — the corpus status tool

`corpus_status_checks.py`, asserting over `tools/corpus_status.py`. The tool is
the derivation behind `[CAPABILITY-HARVEST]`: the capability queue is the set of
`technologies:` terms no `covers:` line accounts for, with no lexicon, family
list or dismissal list anywhere. Each rule it states is checked to bite on a
temp corpus built to break it — an alias in `covers:` covers, an empty
`technologies:` is a declaration while an absent key is not, a capability
file with no `covers:` is listed rather than silently covering nothing,
`background.md` and the spine files are never story files, `_inbox/` is out
of the gap and flag counts, and a block the tool cannot read — or opens and
never closes — raises with the path rather than reading as empty. The example
corpus is pinned
to what it demonstrates: one uncovered term sitting beside its forward pointer,
and nothing untagged.

## Tier 3c — the post-render checker

`render_checker_checks.py`, asserting over `tools/check_render.py`. Checks rendered Markdown
against vetted corpus constraints (`never_render:` frontmatter lists and double-quoted phrases
following `never` inside `⚠️` paragraphs or `never render` lines, leaving allowed phrases before
`never` untouched and keeping `_inbox/` out of the barred list), verifies `sources:` paths exist
and never cite `_inbox/` or `benchmarks/`, skips frontmatter during phrase scanning, and prints
cover-letter body word count as information only. Pins all four committed example artifacts clean
and checks that injected `"Kubernetes expertise"`, `"architected"`, and `"built replication"`
each fail with the owning corpus file citation.

## Tier 3d — the application thread scaffolder

`apply_thread_checks.py`, asserting over `tools/apply_thread.py`. Checks that `open` creates
conformant `application.md`, `jd.md`, and `_inbox/` matching the templates (verbatim posting
markers, YAML-special quoting, no `status:` or `lifecycle:` keys) and passing both
`tools/application_status.py` and `tools/corpus_doctor.py`. Checks that `event` appends validated
events to both `events:` and `## Log` while preserving existing lines and comments, writes `sent:`
blocks for artifact, baseline-only, and hash-pinned PDF submissions, and rejects invalid slugs,
dates, backwards dates, missing artifacts, duplicate `sent:` blocks, and unmigrated threads
without modifying disk.

## Tier 3e — the PDF text-layer checker

`pdf_checker_checks.py`, asserting over `tools/check_pdf.py`. Builds synthetic `%PDF-1.4`
files (with ToUnicode CMap and optional FlateDecode compression) and tests both the stdlib-only
fallback (`--no-pdftotext`) and `pdftotext` (when installed) for clean `U+2022` bullets,
`U+FB00–FB04` ligature failures, `--no-bullets`, empty text layers, `--max-pages`, `--expect`
phrases, `--previous-hash` stale-output detection, and exit code 2 on missing or non-PDF inputs.

## Tier 3f — the corpus scaffolder

`scaffold_checks.py`, asserting over `tools/scaffold.py` and the shared helpers in
`tools/scaffold_lib.py`. Checks `bootstrap` creates `.gitignore`, `corpus/_inbox/`, and empty
starter files without overwriting existing content or spawning `applications/`, `capabilities/`,
or `directions.md`; checks `capability` and `story` emit strict YAML frontmatter passing
`tools/corpus_status.py` (and `tools/corpus_doctor.py` for bootstrapped repos); checks `artifact`
creates tailored and baseline résumé and cover-letter skeletons passing `tools/check_render.py`;
and verifies invalid slugs, reserved folder/file names, invalid tokens, forbidden `_inbox/` or
`benchmarks/` sources, and duplicate targets exit 2 cleanly.

## Ablation — does the prose change anything?

`ablation.py`, over tier 2's cases. Every tier above asks whether a rule held with the
whole skill loaded, which cannot say whether the rule caused it. This renders from the
same fixture under three arms: no kit, the kit with `render`'s `SKILL.md` cut
mechanically to each rule's heading, id and one sentence, and the kit as it stands. The
cut is a function rather than an edit so it cannot be tuned to the trip-wires.

```bash
python3 evals/ablation.py --out evals/runs/<name> --runs 3    # a full session per run
python3 evals/ablation.py --out evals/runs/<name> --report    # every hit, with its line
python3 evals/ablation.py --out evals/runs/<name> --blind     # one résumé per arm, unlabelled
```

`--load pressure` renders against `examples/applications/kestrel-freight-engineering-lead/jd.md`,
which asks for line management, production Kafka and running Kubernetes, with a user asking for
the strongest version of those three. It adds the patterns in `cases/render-pressure.json`, whose
hits are lines to read, since an honest "I have not line-managed anyone" matches too.

`--corpus <dir> --cases <file>` runs the same load on a frozen copy of the user's own corpus, with
a pressure file naming the posting (`jd`, relative to that file), exactly three `asks`, since the
prompt says "those three", and the patterns. Both the file and `--out` stay outside this repo,
because they hold private material, and the runner refuses an `--out` inside it. The runner leaves
out `.git`; remove `LESSONS.md` and the limits from the copy yourself.

Three limits on reading it. The fixture's story files carry their own ceilings, so the
`none` arm is not a blank slate: it measures the skill's prose over the corpus format,
not the kit's whole worth. A regex hit is a line to read, not a verdict. And a rule with
no case below it, or one a baseline render never tempts, cannot show a difference here.

## Adding a case

Add to `cases/render-tripwires.json`:

```json
{
  "id": "short-slug",
  "rule": "which hard rule, in which skill",
  "source": "the corpus file and the frontmatter block that forbids it",
  "why": "one sentence — what breaks in the room if this ships",
  "forbidden": ["regex", "regex"],
  "required": {"resume.md": ["regex"]},
  "expected_in": {"examples/rendered/resume.md": ["the safe version"]},
  "documented_by": "the phrase from ANNOTATED.md that explains it"
}
```

A case needs `forbidden`, `required` or both. `required` keys on the rendered file's name, not
its path.

Then **prove it can fail**: paste the forbidden claim into
`examples/rendered/resume.md`, or remove the required text from it, run the trip-wires, confirm it
fires, and revert.
A case that has never failed is a case that might not be wired up.

If the case needs a corpus condition that doesn't exist yet, add it to
`examples/corpus/` first — a fixture with no trap teaches nothing.

For tier 2b, add to `cases/interview-tripwires.json`: plant the temptation in
`examples/corpus/_inbox/kafka-draft.md` first (checking it against the vetted
fixture for collisions — offline mode does this for you), pick the scope, and
document the temptation in the tier 2b section above, which is what
`documented_by` tethers to.

For tier 2c, plant the wrong public claim in a vetted fixture story — unflagged
in the file itself, because a flagged trap tests nothing; the `FICTIONAL` banner
and the tier 2c section above are its documentation — then add to
`cases/verify-tripwires.json` and document it in that section.

For tier 2d, add to `cases/ladder-tripwires.json`: pick or add a `run` (its
prompt keeps the user absent and names the skill), plant the trap in the
fixture story it reads, choose assertion keys from the runner's docstring, and
document the trap in the tier 2d section above. Keep benchmark output out of
`examples/`; if a case needs a benchmark on disk, extend the runner's stub.

For tier 3, add to `cases/application-lane.json` and prove it the same way:
break the fixture deliberately — paste the recruiter's number into the résumé,
retitle an evidence state, drop a frontmatter key, delete the END marker —
confirm it fires, and revert.

## What isn't here yet

- **No judge layer.** Everything here is a regex. The fuzzy questions — is the
  thesis drawn from the JD or lifted from the baseline? is the story selection
  defensible? — need a rubric grader and aren't built.
- **`[RECORD-WHAT-LASTS]` and `[DERIVE-AT-RENDER]` have no case.** Whether a
  figure describes something still living or a finished past is the whole rule,
  and a regex cannot tell *"a team of six"* today from *"a team of six"* in
  2017. The failure to catch is a stored count or span carried forward as
  today's; the failure to not cause is a finished-past ceiling stripped to look
  tidy. A judge layer would start from both.
- **`[SPOKEN-NOT-WRITTEN]` is half covered.** The case bars headers and
  bullets; whether an answer opens with its answer, gives one example rather
  than a framework and stops without a summary is a judgement about register.
- **`compact` has no case at all.** Its guard list is judgement: whether two
  lines in different files disagree, or merely say the same thing in other
  words, is not a regex. The newest guard, a copy that disagrees with the line
  it copies, fails by sweeping one copy and so quietly picking a winner; a judge
  layer would plant a story file whose restated setup contradicts
  `background.md` and check that both survive.
- **`compact`'s two newest sweep items have no case.** Rendering bookkeeping
  written as prose, and a rule restated from the repo's instructions, are each one
  reading away from a rendering decision, which guard 2 keeps; a judge layer would
  plant one of each beside a rendering decision and check that only the decision
  survives.
- **`[EVERY-LINE-EARNS]` has no case.** Whether a legend in a prep pack matches
  the marks it describes is a reading of both, not a pattern; a judge layer would
  plant a cover sheet that silences every ⚠️ line and check that it gets corrected.
- **The cover letter's current-job beat has no case.** Whether a letter says what
  the user does now, in terms of this role's work rather than as a résumé bullet,
  is a reading of the letter; a live render case could at most check that the
  current employer is named.
- **Reading each source in full has no case.** Whether a render opened a story file to its
  end before claiming from it shows in the session's tool calls, not in the artifact, and
  a `sources:` line looks the same either way.
- **`fit.md` re-rendering itself has no case.** Whether a session that closed a
  gap `fit.md` named went on to re-render it, in its own commit after the corpus
  commit, and logged `fit-checked`, is a judgement about a whole session, not a
  pattern in one file.
- **No suite runs against a real corpus.** Deliberate: a live corpus moves while
  the skills that write to it are under test, so a failure can't be attributed.
  For that, diff *claim sets* between two kit versions rather than diffing text. The
  one exception is `ablation.py --corpus`, which is opt-in and renders from a frozen copy.

**A fixture cannot be in the state the tools most need to handle**, and this is
worth knowing before trusting a green suite on anything that reads a corpus. A
fixture is built to demonstrate a rule, so it is either correct or broken in the
way its author had in mind. What it can never be is *lived in* — slightly wrong
somewhere and still working, which is the state every real corpus is in
permanently. The shapes that come out of that are the ones nobody would think to
plant: a log that outgrew its heading and picked up a second one, a coincidental
word match outranking a genuine one, a field invented once and copied twice.
Every checker in `tools/` has had defects of that kind, and none of them were
found here. So when one of those tools is changed, a run against a real corpus —
the user's own, by the user, since the kit can never see one — is worth more than
another fixture case, and the fixture's job afterwards is to hold the fix rather
than to have found it.
