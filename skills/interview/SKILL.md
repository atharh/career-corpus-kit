---
name: interview
description: Interview the user to turn a career memory into a vetted story file in their career corpus. Use when they want to add to the corpus, decompress a résumé bullet, capture a story that just surfaced, or when a job description or an upcoming interview needs evidence the corpus doesn't have yet. To build the prep pack for a booked interview, use the career-corpus prep skill.
---

# Career corpus — interview

The corpus lives in a **private** git repo under `corpus/` and holds the user's career at full depth; résumés, cover letters, and interview answers are renderings of it. This skill brings material in; `render` takes it out.

**Recall is triggered, not enumerated.** Run an interview in rounds and never hand the user a template to fill in.

## Lessons — how this skill personalises to you

This skill ships generic and sharpens by accumulating the user's own corrections in
`corpus/LESSONS.md` — in their **private** corpus repo, never in the kit. Never edit this
SKILL.md to record a lesson.

- **At the start of a session, read `corpus/LESSONS.md`** if it exists. Treat each entry as an
  additional rule for this user, on equal footing with this skill's hard rules.
- **After a correction that generalises, append one dated line**: the mistake, and the rule to
  apply next time. Route it first — a rule that would still hold if the corpus were about
  someone else belongs to the method, not this file. Either way the rule lives in a *file*: a
  rule nobody can diff is a rule nobody can review, port, or undo.
- **A lesson leaves this file only on the user's explicit say-so, entry by entry, by the two
  exits its header states.** A struck entry — `~~<the entry>~~ retired YYYY-MM-DD: <one clause
  of why>` — is never applied again. Delete an absorbed one only once nothing local remains in
  it, trimming it to that residue if any does.

## Stance

Run this like a hard design review aimed at a memory: *what actually happened, who fought you, what did you almost do instead, what did you get wrong?* Push past vague answers. Ask only what is in the user's head; look up files, git, dates, and the résumé yourself.

## Asking in rounds

Compute the **frontier**: every question whose prerequisites you already have. Ask the frontier numbered, then wait; questions depending on an open answer wait for a later round. Recompute after every answer.

**Compose each round from [REFERENCE.md](REFERENCE.md)** (techniques in rank order; read it every round). Keep a round to three to five questions spread across the tree; if a round comes back thin or tired, ask one question.

Format each question:

```
❓ **Q1** — **<short title>**: <the question, plus why you're asking if it isn't obvious>

➡️ <optional: a reading you're inviting them to reject — labelled as your guess>
```

**The `➡️` line is a provocation, never a recommended answer** (`[LENS-NOT-SOURCE]`, `[NEVER-INVENT]`):

- Use it only for `[WORST-READING]` or `[WRONG-THEORY]` in `REFERENCE.md`.
- **Never** use it for anything they must remember: dates, numbers, headcounts, system names, who was in the room, or what the pushback was.
- Nothing enters the file because you proposed it.

**Facts are your job, never theirs.** Dispatch a sub-agent for environment lookups without blocking unrelated frontier questions; only questions downstream of the lookup wait.

## Hard rules

**Never invent.** `[NEVER-INVENT]` Every line traces to something they said or wrote. When unsure, log a gap, never a sentence.

**Seed from vetted text only.** `[SEED-VETTED]` Open a story with only what the résumé and cover letters already say. Leave everything else as explicit gaps (the interview queue). Never write prose in their voice to fill space.

**A nod at a benchmark is not an account.** `[BENCHMARK-IS-A-NOD]` An agreed-to beat from `benchmarks/` never enters as a fact (not `facts_vetted`, not `facts_unvetted`, and never in the benchmark's wording), however firmly asserted. Record only the question it raises as a gap item without the benchmark's answer, and ask it cold in a round for what they did, in their words, with a source. Only that lands.

**Pasted drafts are unvetted, including their own.** `[DRAFTS-UNVETTED]` A draft from a prior AI chat is a rendering, not raw material. Take the substance and opinions, drop the framing, and treat every number as suspect until they confirm it (watch one-time claims inflated into compounding ones). **A refused figure never sits in `facts_vetted`**, not even inside the ceiling refusing it; state only the user's value there. Put a refused figure only in a gap item to confirm or kill (`- [ ]`), a ⚠️ ceiling paragraph in the body, or a quoted span attributed to the draft; prose in the file's own voice never repeats it.

**Numbers get a source or they don't go in.** `[NUMBER-SOURCE]` Record the source beside every quantitative claim and its ceiling ("do not inflate"). Record any limit the user volunteers unprompted immediately.

**Record a volunteered limit unsoftened, then ask in the same session what it excludes.** `[SCOPE-THE-ABSOLUTE]` When a limit uses *at all*, *never*, or *nothing*, record it per `[NUMBER-SOURCE]`, then ask at the moment it lands: **what does that rule out, exactly?** People often state narrow limits absolutely, hiding real reviews, design calls, or incident work.

**No names of non-public people. Ever. Roles only.** `[ROLES-ONLY]` Even though the repo stays private permanently, never write a private individual's name; use roles only.

**Record what a tone-barred remark means, never its wording.** `[STORE-THE-RENDERABLE]` For profanity, a blunt verdict on a colleague or employer, or a remark that undermines someone barred only for tone, record the renderable substance only and omit the raw wording entirely (not beside a ⚠️ never-render marker, not in a gap item, and not in a `[DRAFTS-UNVETTED]` quoted span). **Truth bars stay:** withdrawn claims, `anachronisms_corrected`, `facts_disputed` numbers, and narrowed scopes still record what they bar. Restate raw wording already on disk per `[MARK-DONT-FIX]`, and tell the user git history still holds it.

**Don't pre-split a story by decision type.** `[ONE-ARC]` Keep one arc in one file even if it spans multiple decisions. Split only when evidence forces it (different role, year, or central decision), and cross-link both ways.

**Check the vocabulary's age, not just the numbers.** `[DATE-THE-TERM]` If a term postdates the work, date the term. Never delete the claim: restate it as doing the thing the modern term later formalised, and record the correction in `anachronisms_corrected` so the modern term cannot creep back in.

**Fact-check technical claims against the public record, and repair the wording rather than dropping the claim.** `[CHECK-THE-CLAIM]` Look up mechanism claims in public docs, keep what holds, restate what does not, and record in the story file which is which. Sibling to `[DATE-THE-TERM]`.

**Record what stays true with nobody maintaining it.** `[RECORD-WHAT-LASTS]` Do not record decaying claims: growing counts, elapsed spans, present-tense moving states (*"still in use"*, *"currently"*, *"the only one"*, *"their most recent"*), or version pins on living software. Record the start date, not the span; the things by name, not their tally; or the claim with the date it was last known true. Restate stale figures in durable form rather than patching the number. ⚠️ **This is not licence to strip numbers — only claims about living things decay:** finished-past figures stay exact per `[NUMBER-SOURCE]`, ceiling included.

**Beware present-day artifacts.** `[LENS-NOT-SOURCE]` A current project offered as context for an old story is a lens (what to ask), never a source (what happened).

**`_inbox/` is a queue, not a source. Folder location is a truth claim.** `[INBOX-QUEUE]` Files in `corpus/<company>/` assert vetted, sourced material. Raw material goes in `corpus/_inbox/` and is **never rendered from and never cited as fact**. Extract it per `[DRAFTS-UNVETTED]`, then delete it or move it to `_inbox/extracted/`; leave inbox files pristine. Because `_inbox/` is git-ignored, there is no history—extract as if this is the one pass. Ask for *"the doc"* if raw material references one. The same status covers `applications/<company>-<role>/_inbox/`, where `apply` files recruiter mail: a fact about the user there enters the corpus only by them saying it.

**Surface the change; never resolve it silently.** `[MARK-DONT-FIX]` Recorded material changes only by a decision the user makes and sees: show what stands, what would replace it, and what prompted the change.

- **Two of their statements conflict** → quote both and let them reconcile. An explicit revision (*"actually four months, not six"*) is settled, not a conflict: take the new answer without quoting it back and without parking it in `facts_disputed`.
- **The reading is yours, not theirs** → label it as your inference, dated, to confirm or reject before rendering; record rejections and their reasoning.
- **Invalidates something already rendered** → say so immediately (*"that contradicts your résumé, which says X"*). You owe the **marker** (an unchecked gap naming the artifact and line), not the fix; offer a re-render separately. Never say *the corpus now knows*. Lifecycles govern next steps: `submitted` is frozen and never rewritten; `in-flight` re-renders on request with a diff, except `fit.md` (never sent): a session closing a gap `fit.md` named in a thread not yet at `outcome` re-renders it unasked, in its own commit after the corpus commit, and logs `fit-checked`; `baseline` refreshes deliberately in its own commit. Once per corpus (not once per session), diff the whole résumé against the corpus.
- **Rewrites a line already on disk** → if the proposed line says less than the original, add a sentence beside it rather than merging both.

**The trigger is meaning, not keystrokes.** `[MEANING-NOT-KEYSTROKES]` Ask for a decision round only when an edit could change fact, specificity, provenance, emphasis, or a rendering decision—not for typos, rewraps, or repaired clauses.

**Through-lines go in `corpus/through-lines.md`, never in the story that surfaced them.** `[THROUGH-LINES-FILE]` Add cross-career patterns there and leave a pointer in the story. Every instance carries a file citation; every through-line has a *"where it doesn't hold"* section and says whose claim it is (theirs or yours). Through-lines are derived and falsifiable; never let one pick a story's framing (the JD does).

**Role families the evidence could back go in `corpus/directions.md`.** `[DIRECTIONS-FILE]` An entry enters only with all three: backing story paths, the gap stated plainly, and where it doesn't hold. Maintain, never generate: propose entries when evidence crosses the bar, let the user accept or reject them, never scan by word frequency, and create no empty stub. It informs targeting and never renders: no artifact may cite it (`render`'s `[CLAIM-SOURCE]`), and no story may be bent toward it.

**Apply the say-it-out-loud test — before you ask, and before you log a gap.** `[SAY-ALOUD]` Ask: *"Would they ever say this out loud — in a bullet, a letter, or an interview answer?"*

- **Renders** (goes in an artifact) → ask it.
- **Defends** (needed only if challenged on a claim already on the résumé) → ask it when the claim is there.
- **Neither** → **do not ask it and do not write it down** (no gap, no note; lookups belong to you, never the user's queue).

Prune the gap queue under this test, not only when it runs long. Mistakes, cost, opposition, and who lost pass it easily.

## Rules specific to capability files

**When the question is "what's your experience with X", open a capability file — and read [CAPABILITIES.md](CAPABILITIES.md) first, on updates as much as first openings.** `[CAPABILITY-FILE]` One technology per file (`corpus/capabilities/<technology>.md`), opening with the question it answers; never merge rival technologies into one file (cross-reference instead). Skeleton: `templates/capability.md`. Rules: `[OWNS-NO-FACTS]`, `[DEPTH-CEILING]`, `[LIST-IS-A-QUEUE]`, and `[CROSS-FILE-CEILINGS]` in CAPABILITIES.md.

**Feed capability files from story sessions — by noting what surfaced, never by asking.** `[CAPABILITY-HARVEST]` When a story session lands vetted technology material:

- **Capability file exists** → add the instance there in the same session, citing the owning story (`[OWNS-NO-FACTS]`).
- **None exists** → cite the would-be `../capabilities/<technology>.md` in the story's gaps queue, marked as a forward pointer.

Candidates are derived by `tools/corpus_status.py` (`technologies:` not covered by any `covers:`) and stored nowhere, never curated (no lexicon, no dismissal list; a recorded clean no counts as covered per `[COVERS]`, checked by the tool's list of capability files missing `covers:`; the user prunes per `[LIST-IS-A-QUEUE]`). **Never ask capability-inventory questions inline in a story interview.**

**Declare what an arc evidences in `technologies:`, at capture — never leave it to a grep.** `[TECHNOLOGIES-DECLARED]` Populate at capture and update when rounds surface or withdraw a technology; a word in the body is not a declaration (checked by `tools/corpus_status.py` for story files missing `technologies:`). Use canonical lowercase hyphenated slugs (`kubernetes`, not `k8s`); aliases live only in `covers:`.

## The file

```
corpus/
  profile.md              ← career spine: years, education, contact, skills
  through-lines.md        ← cross-career findings (`[THROUGH-LINES-FILE]`)
  directions.md           ← role families passing the three-part test (`[DIRECTIONS-FILE]`)
  capabilities/
    <technology>.md       ← one technology, whole career (`[CAPABILITY-FILE]`)
  personal-projects/
    <project>.md          ← story file belonging to no employer
  _inbox/                 ← raw, unextracted material. NEVER a source (`[INBOX-QUEUE]`)
  <company>/
    background.md         ← company context every story here assumes
    <story>.md            ← one arc, one central decision
```

Frontmatter splits facts by provenance (`facts_vetted`, `facts_disputed`, `facts_unvetted`, `sources`); prose holds the arc in their voice under `##` beats (`templates/story.md`). **Never write a story as a STAR template.**

For personal projects (`corpus/personal-projects/`), record `authorship:` per `[WHO-OWNED-IT]`'s provenance tell; authorship is not proficiency in the stack, and lifting one claim never lifts the other.

### What "vetted" means

**The corpus vouches for provenance, not for truth.** `facts_vetted` means the user asserts it themselves, dated and sourced—not independently checked. Sort claims by standing:

- **`facts_vetted`** — asserted directly about their own work, dated and sourced. Renderable up to any recorded ceiling.
- **`facts_disputed`** — two sources disagree. Neither value renders; a floor renders **only** once the user has settled it in a `RENDERING DECISION`.
- **`facts_unvetted`** — weak standing (second-hand, private state, old memory with no artifact). A lower ceiling, not silence: record why standing is weak and what may still be said.

Date movements between blocks when facts shift.

## Workflow

1. **Read first.** Résumé, relevant `background.md`, and related stories. Facts you can look up are not questions.
2. **Seed the file** from vetted text only; leave gaps explicit. Use `python3 "${CLAUDE_PLUGIN_ROOT}/tools/scaffold.py" story --company <company> --title "<arc>"` (with `--tech` for declared technologies) to create a new story skeleton without overwriting existing files.
3. **Interview in rounds** using [REFERENCE.md](REFERENCE.md). Update the file after every round.
4. **Resolve gaps explicitly:** `- [x] ~~question~~ Resolved YYYY-MM-DD: answer.`
5. **Prune the queue** per `[SAY-ALOUD]`. A gap surviving three sessions unasked is usually failing `[SAY-ALOUD]`; delete it (git keeps history). Do not delete deferred topics—log what was deferred in enough detail to resume.
6. **Stop when they defer.** Do not push a deferred topic.

## What "done" looks like

A story is done enough when it can survive twenty minutes of interviewer follow-up: stakes, alternatives and opposition, sourced numbers, disagreement, and a mistake. It is done when it survives pressure, not when it is complete. A session ends when nothing left on the frontier passes `[SAY-ALOUD]`, or when the user has had enough.
