---
name: apply
description: Open and run one job application end to end — capture the posting, check the corpus against it before writing anything, then hold everything that arrives afterwards in one folder. Use when the user has found a role they want to apply for, pastes a job posting or its URL, wants to track or update an application already in flight, or asks what applications are live. Hands off to the career-corpus render skill for the résumé and cover letter, and to prep once an interview is booked.
---

# Career corpus — apply

One folder per **application** (not per company: two roles at one company are two threads). This skill opens and owns the folder; `render` and `prep` write into it.

```
applications/<company>-<role>/
  jd.md            ← the posting, verbatim, with URL, capture date, and capture method
  application.md   ← events as frontmatter, dated log beneath it, contacts by role
  fit.md           ← what this role wants, and what the corpus can and can't back
  _inbox/          ← raw inbound — recruiter mail, take-home brief, notes. UNVETTED.
  resume.md        ┐
  cover-letter.md  ┘ written by /career-corpus:render
  interview-prep.md, 01-…–05-… ← written by /career-corpus:prep, numbered, some skipped
```

Templates live in [`templates/`](templates/); a field with nothing true to put in it stays empty rather than getting a guess. Rendered artifacts carry their own frontmatter from [`../render/templates/artifact-frontmatter.md`](../render/templates/artifact-frontmatter.md). Trigger: *"I found a job"* (`render` handles *"write me a résumé"* alone).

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

## Hard rules

**Capture the posting before it rots, in the employer's own words.** `[CAPTURE-POSTING]` Store the rendered posting **verbatim** in `jd.md` with source URL, capture date, and capture method at the top. Summarise in `fit.md`, never into `jd.md`. Diff what you wrote against the rendered page before committing (Stage 1).

**`_inbox/` here means what `corpus/_inbox/` means: unvetted, and never rendered from and never cited as fact.** `[INBOX-NOT-EVIDENCE]` Folder location is a truth claim. Inbound material (recruiter mail, briefs, notes) can shape what you ask and prepare for; it can never become a fact in a letter or answer. Any fact about the user earns its way into the corpus through `interview`.

**Never source a claim about the candidate from `applications/`.** `[NOT-FROM-APPLICATIONS]` `render` reads `jd.md` for employer context and `fit.md` for selection pointers, never for candidate claims (including earlier drafts, other applications' résumés, or quotes in `fit.md`). Follow every pointer back to the corpus story and render from there (`render`'s `[CLAIM-SOURCE]`).

**No individual's name in a filename or a folder name.** `[NO-NAMES-IN-FILENAMES]` Roles in filenames, names in the body if the user wants them. Filenames get screenshotted, screen-shared and tab-completed in front of other people — including, eventually, someone from that company.

**State is data; prose is for the reader.** `[STATE-IS-DATA]` Tooling and re-entry read `events:` in `application.md`'s frontmatter and never parse the log body (the body explains *why*). Closed grammar: `<YYYY-MM-DD> <event>`, one plain string per line, never a mapping. Whole-line and trailing comments are legal.

**The folder is the memory; the log is dated and append-only.** `[LOG-APPEND-ONLY]` Never edit existing lines, delete history, or write paragraphs in `application.md`; add one dated line per event. Do not log history to prevent an error the current state already prevents. A deliberate omission is a live constraint, not history, and belongs beside the fact it constrains under `render`'s `[OBEY-DECISIONS]`. Compress and fold; never delete.

**The state is at the top; the chronology is below it.** `[STATE-FIRST]` `events:` sits at the top and ends in the current stage. No other surface restates the stage (not a heading, badge, date, or opening paragraph; `[NO-ROLLUP]`). The paragraph beneath the heading states only what cannot be derived: what the thread is waiting on, and whose move it is next. Move entries that no longer bear on the next decision into a collapsed `<details>` block.

**Store inputs and events; never store a rollup.** `[NO-ROLLUP]` Never store anything recomputable from disk: counts, summaries, a `status:` field, a separate manifest file, or `sent/`/`closed/` subfolders (`applications/` stays flat so submitted `sources:` paths never break, `[PIN-THE-INPUTS]`). Stage is the furthest pipeline event reached in `events:` (`inbound` and `routed` never pull a thread backwards). Application state lives in `application.md` frontmatter; artifact state lives in each artifact's own frontmatter.

**Pin what cannot be reconstructed later, at the moment it is true.** `[PIN-THE-INPUTS]` Record inputs at capture, render, or send time: the posting URL, the corpus commit a render drew on, and the hash of what was actually sent.

**Keep this folder in the private corpus repo and nowhere else.** `[FOLDER-IS-SENSITIVE]` Never paste its contents where the user did not ask, and never commit an employer's take-home brief or confidential material to anything public (`_inbox/` is git-ignored via `bootstrap`). For confidential employer material, prefer a dated link or path reference in `application.md` over a copy; if a local copy is needed, say plainly that it stays outside the repo and log what it is and when it gets deleted (see `PRIVACY.md`).

**Surface, don't decide.** `[SURFACE-DONT-DECIDE]` Whether to apply with a named gap, what is boilerplate, or whether a stalled thread is dead are the user's calls. Give the read and reason, not the verdict.

**Not every doubt is a blocker.** `[NOT-EVERY-DOUBT-IS-A-BLOCKER]` Most uncertainty is not a blocker. The test is whether being wrong would be expensive or hard to undo — if it would not, say it once, in a clause, and carry on. Give a one-line heads-up, not a decision record, reconciliation, or lingering checkbox. Three things still earn a gate: editing a frozen artifact, putting an unsourced claim in front of an employer, and anything the user has said is theirs to decide.

- **A constraint has one home.** (`[CONSTRAINT-HAS-ONE-HOME]`) A limit on a claim lives in the corpus file that owns the claim, and an application thread never repeats it. **Grep the corpus before writing a constraint into an application thread.** `fit.md` is the exception because it names the file each ceiling came from and is regenerated rather than maintained. Assessment may cite a constraint; a log of what happened may not.

## Stages

Re-entrant: on an existing folder, read current state, file new items, and report where the thread stands; never recreate what is already there. If `application.md` has a log and no `events:` block, offer assisted migration per [MIGRATING.md](MIGRATING.md) — never automatic.

1. **Open.** From a URL, render in a browser; from pasted text, take as given; from a screenshot, transcribe. Derive kebab-case `<company>-<role>` from the posting (not user shorthand), short enough to tab-complete. Scaffold `jd.md`, `application.md`, and `_inbox/` with `python3 "${CLAUDE_PLUGIN_ROOT}/tools/apply_thread.py" open --company "<Company>" --role "<Role>"` (add `--posting-file`, `--url`, `--capture-method`, and `--found-via` when known). URL capture rules:
   - Never use a tool that answers a prompt about the page (such as `WebFetch`), which paraphrases even when asked for verbatim text.
   - Render the page and take the description element's `innerText` whole (not a hand-written DOM walker, never regex over raw HTML).
   - Diff at word level (one word per line, blank lines dropped) against browser output before committing (empty diff proves verbatim).
   - Record `capture_method:` and any refused method with its reason.
2. **Fit.** Check the corpus against `jd.md` before writing anything (see below).
3. **Render.** Hand off: *"Run `/career-corpus:render` for this application."* Do not write the résumé or cover letter here.
4. **Sent.** Log the date and what went out, including form-only fields (portfolio link, salary expectation, "why us" text). Ask which files went out and record them in `sent:` — never guess (`[SENT-NAMES-WHAT-WENT]`). Run `git add -f` on sent generated artifacts at freeze (`[PIN-NOT-ARCHIVE]`). **Read [SENT.md](SENT.md) before writing `sent`** (carries `[PIN-NOT-ARCHIVE]`, `[PIN-NOT-SELF]`, and `[SENT-NAMES-WHAT-WENT]`) and whenever a check reports on `sent:`, `lifecycle:`, or a pin.
5. **Inbound.** File everything arriving (recruiter mail, rejections, scheduling, briefs) in `_inbox/` with a date and log a line.
6. **Prep.** Hand off: *"Run `/career-corpus:prep` — the JD and the recruiter's note are already in the folder."*
7. **Close.** Log the outcome and date. Route rejections with reasons and anything the loop exposed to `/career-corpus:interview`, and say so explicitly.

**Asked "what's live?"** Run `python3 "${CLAUDE_PLUGIN_ROOT}/tools/application_status.py"` from the corpus repo root instead of hand-rolling. `NEEDS ATTENTION` lines are broken rules; unmigrated threads are reported as unmigrated, never as eventless. Report its output in the user's terms and propose the next action per thread as the user's call (`[SURFACE-DONT-DECIDE]`).

## The fit check — `fit.md`

Check the JD's real requirements (not boilerplate) against the corpus. Assign exactly one of three evidence states:

- **`backed`** — a story file is evidence for it; name the file (needs no further work).
- **`thin`** — adjacent material that would fold under a follow-up question.
- **`no-corpus-evidence`** — nothing in the corpus speaks to it.

**Never call the third state `missing`.** Absent (never done) and unwritten (done, not recorded) need opposite responses; choosing between them is the user's call (`[SURFACE-DONT-DECIDE]`). Say which you suspect and why, as a question.

"Don't apply yet" is valid: close gaps via `interview` or apply with the gap named, never by papering over with an adjacent story. State which requirements you treated as real vs boilerplate so the user can disagree. Confirm inputs rather than computing gaps from rendered artifacts instead of user statements (name non-obvious inputs). Where thin, give a pointer (`corpus/<company>/<story>.md` plus a suggested interview arc), not a verdict.

## The event vocabulary

Write every event in both `events:` (for state) and the log (for *why*) — `[STATE-IS-DATA]`. Use `python3 "${CLAUDE_PLUGIN_ROOT}/tools/apply_thread.py" event <slug> <event> --note "<why>"` to append validated entries to both places (and write `sent:` with `--sent-artifact` or `--sent-baseline` on `sent`). Something fitting none is usually two events.

| Event | What it marks |
|---|---|
| `opened` | The posting was captured and the folder created. |
| `fit-checked` | `fit.md` was written or revised, and what the user decided from it. |
| `rendered` | An artifact was produced or re-rendered. |
| `sent` | The application went out. Record what actually went out, including form-only fields. |
| `inbound` | Something arrived and was filed in `_inbox/`. Name the file. |
| `scheduled` | A round was booked. |
| `interviewed` | A round happened. |
| `outcome` | Offer, rejection, or withdrawal. Say which, and quote any reason given. |
| `routed` | Something exposed went back to the corpus queue. |
