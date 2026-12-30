---
name: prep
description: Build an interview prep pack for one scheduled interview — an opener, a story bank mapped to the employer's own hiring criteria, the probes they'll push on with defensible answers, questions to ask them, and one page to read from during the interview itself. Use when an interview or an interview loop is booked, when preparing for a specific round, or after an interview to capture what was asked.
---

# Career corpus — prep

`render` produces artifacts you **send**. This skill produces a pack you **study** for one scheduled interview, and captures what happened afterwards. The contract below is complete for a pack; read [`../render/SKILL.md`](../render/SKILL.md) only when producing something to **send**.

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

## The rendering contract

- **Every claim about the candidate comes from the vetted corpus, and from nothing else.** (`[CLAIM-SOURCE]`) `_inbox/` is not the corpus.
- **Numbers carry their source and their ceiling.** (`[NUMBER-CEILING]`) A figure in `facts_disputed` is spoken at neither value.
- **Date the vocabulary, not just the facts.** (`[DATE-VOCABULARY]`) No term that postdates the work; check `anachronisms_corrected` blocks before using any tool or role name.
- **Attribute their role honestly.** (`[HONEST-ATTRIBUTION]`) Match corpus `role:` / `authorship:` exactly. And don't render hindsight as design intent. (`[NOT-HINDSIGHT]`)
- **Prefer the true version.** (`[TRUE-VERSION]`) It survives depth three.
- **No names of non-public people. No internal codenames.** (`[NO-NAMES-CODENAMES]`) In pack prose, not only filenames.
- **Obey recorded rendering decisions.** (`[OBEY-DECISIONS]`) Never reopen a settled call.
- **Surface diffs and decisions; never silently apply.** (`[SHOW-THE-DIFF]`) Genuine choices are the user's call, not yours.
- **Make it sound like the user, not a model — always, as the last step.** (`[THEIR-VOICE]`) Use their recorded voice first; finish with a humanizing pass, which finishes and does not invent.

`[PROVENANCE-NOT-PROSE]` is omitted on purpose here: a pack is study material and *should* show its seams (`[NAME-THE-WEAK]`).

- **Not every doubt is a blocker.** (`[NOT-EVERY-DOUBT-IS-A-BLOCKER]`) Most uncertainty is not a blocker. The test is whether being wrong would be expensive or hard to undo — if it would not, say it once, in a clause, and carry on. Three things still earn a gate: editing a frozen artifact, putting an unsourced claim in front of an employer, and anything the user has said is theirs to decide. Name a weakness once; do not repeat it across four files.
- **A constraint has one home.** (`[CONSTRAINT-HAS-ONE-HOME]`) A limit on a claim lives in the corpus file that owns the claim, and an application thread never repeats it. A pack may cite a ceiling to prepare an answer, never restate it as a standing rule the folder owns. **Grep the corpus before writing a constraint into an application thread.**

## When this fires, and what it needs

Trigger: *"I have an interview"* (not *"I'm applying"*). Inputs: the JD, recruiter email or scheduling note (format, rounds, interviewers' roles, criteria), published hiring criteria (if any), and loop structure/dates.

**Read `applications/<company>-<role>/` before asking:** `jd.md`, `_inbox/`, `fit.md`, and `application.md`. With multiple live applications and none named by the user or session context, list them and ask — never guess. Use the application the user named or the session has already established; with multiple live applications and none named by the user or session context, list them and ask — never guess. Ask only for what is missing and file anything the user hands you now into `_inbox/`. If no folder exists, offer `/career-corpus:apply`.

**`_inbox/` is unvetted** (`apply`'s `[INBOX-NOT-EVIDENCE]`). Use it to aim the pack, never as a claim in the user's mouth.

Keep named individuals out of filenames. Roles in filenames, names in the body if the user wants them. Filenames get screenshotted, screen-shared and tab-completed in front of other people.

## The pack

Write into `applications/<company>-<role>/`, numbered in preparation order:

| File | What it holds |
|---|---|
| `interview-prep.md` | Index, main frame, loop, dates, day-by-day plan, skipped files. |
| `01-about-me.md` | 2–3 minute spoken opener ending on why you're in this conversation. |
| `02-why-<company>.md` | "Why us" built from their material, not adjectives. |
| `03-story-bank.md` | Stories mapped to **their** criteria (one section per criterion). |
| `04-probes-and-defences.md` | Expected pushes, spoken defences, and "things not to say". |
| `05-questions-to-ask.md` | What to ask them, and what not to. |
| `06-interview-script.html` | Live page for the room: round order, clock, spoken lines copied from `01`–`05`. |

Skip files that do not apply and note which were skipped in `interview-prep.md`. Open every pack file with [`../render/templates/artifact-frontmatter.md`](../render/templates/artifact-frontmatter.md) (inside an HTML comment in `06`). Packs are `in-flight`: re-render rather than editing when the corpus moves.

## `03` — map to their criteria, never to generic categories

When the employer publishes criteria, competencies, or a rubric, **use their sections verbatim**, naming the corpus stories that serve each. For a criterion naming a technology, pull the `corpus/capabilities/` file whose `covers:` names it (a family file answers for terms it isn't named after) and respect its ceilings. State any criterion with nothing behind it plainly at the top rather than papering over it. When no criteria are published, derive sections from the JD and say so.

Write each answer once, in full, under `**Spoken answer:**` (3–4 sentences in order: their question back in their words, tie to the main message, one real story with its one number, an offer of a test — the depth they can push to next). `06` copies this answer; notes around it stay bullets (beats, ceilings, follow-ups, never-say lines).

## `04` — the probes file, and where probes come from

Source probes in yield order:

1. `facts_disputed` and `facts_unvetted` (volunteer the smaller sourced figure first).
2. Open gaps from `interview`.
3. `⚠️` ceilings, including capability-file depth ceilings and noes.
4. Résumé claims with thin corpus backing.
5. Career shape (gaps, level changes, IC↔manager moves, short tenure, new domains).
6. What the JD wants that the corpus cannot evidence (if `apply` ran, `fit.md`'s `thin` and `no-corpus-evidence` items). Say "no, and here's the closest thing I have", never a stretched analogy.

Write each defence at spoken length; **never invent a strength to cover a gap.** Close with a short **"things not to say"** list (ruled-out framings, internal codenames, withdrawn numbers).

## `06` — the live script

Build one HTML page from [`templates/interview-script.html`](templates/interview-script.html), keeping its stylesheet and live clock (fill its slots, keep its look). Full ceilings, follow-ups, and never-say lists stay in `03` and `04`.

- **Round order:** one section per part with start time, length, sticky clock in the interview's time zone, and a top line on what to cut when time runs short.
- **Thread at a glance:** main message paragraph and number strip at pack ceilings.
- **Typed lines:** `SAY` (bold, exact words — only `SAY` lines are spoken), `DO` (cue), `PAUSE` (stop and wait), short never-say warning from `04` under guarded answers.
- **What each person needs:** opening asks each interviewer what would make the hour useful; note one word per person and refer back later.
- **Collapsed questions** grouped by focus area (the recruiter's stated criteria, when given) or interviewer, copying `03`'s spoken answer whole (one sentence per `SAY` line). Fixed unknown line: *"I don't have that number. I'll have it by <day>."*
- **Recovery lines:** taking a correction (*"That changes the arithmetic, not the approach."*), stopping rambling, finding the thread.
- **Earlier round's probe:** include an answer for whatever the last round pressed on. Method questions get one-line method, one story per step, one-line close.

Default shape (behavioural / hiring-manager / unpublished): open, their questions by focus area, candidate's questions. Build-and-demo panel: follows its agenda and adds a closing step-out-of-role part (decisions/why, what to change, how to lead the team).

## Rules specific to prep

**Write each answer once, to read, never to learn.** `[NO-SCRIPT]` `03` writes each spoken answer once for `06` to copy so it is read live, not memorised. Everything else stays bullets.

**The live page copies its spoken lines; it never writes them.** `[SAY-FROM-PACK]` Every `SAY` line in `06` matches a line in `01`–`05` word for word, or is one of the template's fixed lines, and `06`'s opening comment says the two must stay in step. Change facts in the pack first, then in `06`.

**Spend the stories deliberately.** `[SPEND-STORIES]` Track which story serves which criterion and question type. Avoid reusing one anecdote across three answers in a loop; if a story serves twice, note which lens each use takes and keep them genuinely different.

**A line that fits several moments is said at the first one.** `[SAY-IT-ONCE]` Put shared lines (such as a gap line) in `06` at the first likely moment, and place a `DO` cue at later moments noting it was already said.

**Carry the mistake into the room.** `[CARRY-MISTAKE]` Prep the failure in each story as an answer, not damage control.

**Prep the follow-up, not just the answer.** `[DEPTH-THREE]` Answer each story's follow-ups (usually its logged gaps) down to depth three.

**The homework is part of the pack.** `[HOMEWORK-IN-PACK]` Put take-homes, presentations, and case prep inside `interview-prep.md` with dates.

**Say what you don't have.** `[NAME-THE-WEAK]` Name weak sections at the top of `interview-prep.md`.

**Every line changes what is said or how.** `[EVERY-LINE-EARNS]` Cut reassurance (*"everything here is sourced from the corpus"*) and copied repo rules. Check legends and cover-sheet notes against actual `⚠️` marks before shipping: most `⚠️` marks limit *how* material is said, not *whether*, so never write a note like *"say nothing marked ⚠️"* that silences strong material.

## After the interview — this is half the skill

Run the same day, especially when the outcome was bad:

1. **Update the pack** with what was asked, what landed, and what missed (later rounds inherit it; `06` answers what this round pressed on).
2. **Add a dated line to `application.md`** (round, date, outcome, next step).
3. **Feed misses back to `/career-corpus:interview`** (fumbles, unsourced figures, unconsidered questions).
