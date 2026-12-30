---
name: ladder
description: Measure the user's work against a career ladder. Use when the user asks what level their work reads as (senior, staff, principal, EM, director, or the equivalent rung in any role), asks to benchmark a story or wants a target to compare against, is building a promotion case and needs the bar made concrete, or wants a mock interview or "how would an ideal <level> answer this". Three modes. Assessment says which level the vetted corpus supports, with citations and an honest floor. Exemplar writes how an invented stranger at a named level would tell one story, as an instrument, never as material. Mock interview answers questions live in chat as an invented candidate at a named level, and writes nothing to disk.
---

# Career corpus — ladder

Three modes share one calibration table and one set of role files: **assessment** (evidence in, level out), **exemplar** (invented telling in `benchmarks/`), and **mock interview** (exemplar spoken live in chat, nothing written to disk). Run assessment first when the user does not yet know which level to aim at. The exemplar and mock interview are instruments, not evidence; their invented detail is never a record.

## Lessons — how this skill personalises to you

This skill ships generic and sharpens by accumulating the user's own corrections in
`corpus/LESSONS.md` — in their **private** corpus repo, never in the kit. Never edit this
SKILL.md to record a lesson.

- **At the start of a session, read `corpus/LESSONS.md`** if it exists. Treat each entry as an
  additional rule for this user, on equal footing with this skill's hard rules.
- **After a correction that generalises, append one dated line**: the mistake, and the rule to
  apply next time. Route it first — a rule that would still hold if the corpus were about
  someone else belongs to the method, not this file. (Here, miscalibrated levels, horizons,
  dimensions, or tells belong to the kit; domain limits, era constraints, and story ceilings
  belong in `LESSONS.md`.) Either way the rule lives in a *file*: a
  rule nobody can diff is a rule nobody can review, port, or undo.
- **A lesson leaves this file only on the user's explicit say-so, entry by entry, by the two
  exits its header states.** A struck entry — `~~<the entry>~~ retired YYYY-MM-DD: <one clause
  of why>` — is never applied again. Delete an absorbed one only once nothing local remains in
  it, trimming it to that residue if any does.

## Which file to read

This file is not runnable on its own. Read the mode file(s) in `${CLAUDE_PLUGIN_ROOT}/skills/ladder/` first:

- **Exemplar:** read [EXEMPLAR.md](EXEMPLAR.md) in full before opening the source story.
- **Assessment:** read [ASSESSMENT.md](ASSESSMENT.md) in full before opening the corpus.
- **Mock interview:** read [EXEMPLAR.md](EXEMPLAR.md), then [MOCK.md](MOCK.md), in full before the first answer.

## Hard rules

**Fiction lives outside the corpus, labelled, in `benchmarks/`.** `[FICTION-IS-QUARANTINED]` Never write a benchmark into `corpus/` or a story file. Mirror `corpus/` exactly (`corpus/tidewater/batch-window.md` → `benchmarks/tidewater/batch-window.md`). Permitted layouts beyond direct mirroring: a level suffix (`batch-window-staff.md`), a level subfolder (`benchmarks/tidewater/staff/batch-window.md`), or posting benchmarks under `benchmarks/postings/` (still carrying the banner). `render`, `apply`, and `prep` read `corpus/` only, and `verify` skips `benchmarks/`. Open every benchmark with [`templates/exemplar-frontmatter.md`](templates/exemplar-frontmatter.md); its `status:` block is the banner within the first ten lines (invented, not a record, no line may be cited, rendered, or spoken). Mock mode writes nothing to disk (`[BANNER-IN-THE-CHAT]`). `tools/corpus_doctor.py` flags any sentence shared between a story file and a benchmark.

**The only exit is a question.** `[ONLY-EXIT-IS-A-QUESTION]` A benchmark beat the user says *"I actually did that"* to is unrecorded, not recovered. Route it to `/career-corpus:interview`. Never lift an exemplar sentence into a story file, never turn it into a leading prompt, and never record *"yes, that's roughly what we did"* as fact (not even under `facts_unvetted`). The most a session may write into a story file is the question as a gap item (`[NEVER-INVENT]`).

## Calibrating the level

Levels separate by **unit acted on** and **verb**: **does → owns → drives → defines → evangelises, until other teams adopt it without you.** Keep **scope** (what I own) separate from **reach** (whose plans I influence without owning them).

| | Scope: what I own | Reach: who I influence | Horizon | Success looks like |
|---|---|---|---|---|
| **Senior IC** | a service or workstream end to end, ambiguity included | my team, starting to spill past it | half a year to a year | shipped, holds up, team standard rose |
| **Staff / lead IC** | multi-team goals; seams between teams | other teams' roadmaps bend to mine | one to two years | system others depend on; standards the team keeps unprompted |
| **Principal IC** | org-wide goals or estate | a group's technical direction; senior leadership as peers | multi-year | something new to the company exists; other orgs run it without me |
| **Manager** | team delivery and people, well-defined projects | my team and cross-functional partners | this quarter to next | predictable shipping, people grow, problems surface early |
| **Senior manager** | several teams/workstreams and operating model | peer orgs; initiatives outside my area | six to twelve months | outcomes hold across teams I don't run |
| **Director** | strategic objective tied to company goal; portfolio/budget | managers below me; partner functions up-levelled | one to two years | survives my departure; executives fund it on my framing |

**The five tells:**

- **Ambiguity and guidance:** clarity inside a defined problem with guidance → ambiguous with little → very ambiguous with none → decomposed remits handed to others.
- **Handoff:** senior finishes; principal clears ambiguity so someone else can carry it.
- **Propagation:** lead advocates; principal/senior manager builds the mechanism that spreads without them (treating organic diffusion as a design failure).
- **Stopping:** senior+ also stops work (kills bets, retires tools, cuts scope).
- **Local sacrifice:** staff+ chooses what helps the wider org even when their own team takes the worse deal on purpose, and says why.

**The five pillars** (defined here and nowhere else): **results**, **direction**, **talent**, **culture** (expected at every senior level), and **craft** (defined only in role files; no role is excused from the pillars its list under-serves).

**Name levels in industry terms, never in an employer's grade codes.**

## Roles — where the craft lives

Role files live in `${CLAUDE_PLUGIN_ROOT}/skills/ladder/roles/` and templates in `${CLAUDE_PLUGIN_ROOT}/skills/ladder/templates/` (never under the user's corpus).

**Resolve the role before writing or grading.** Match the story's `role:` (or requested role) against each file's `role:` and `aliases:` by case-insensitive substring after stripping parenthesised spans. Longest alias wins; for an arrow between two roles, resolve the later one and say so. Read the matched file plus anything in `extends:` (`_` filenames are shared fragments, never roles). Use six to nine dimensions per story, never all of them.

**If no role matches, derive one provisionally** from the five pillars and five tells, mark the output provisional, and offer to save a new role file per [`roles/README.md`](roles/README.md). Never silently grade against another craft's list. For stories spanning two roles, borrow from each rather than running both lists end to end, and name both.

## What this skill is not

- **Not the interviewer** (asks almost nothing; never mines the user for material).
- **Not verification** (grades corpus claims at face value and never corrects one; use `/career-corpus:verify` first).
- **Not a promotion decision or rating of the person** (reads one snapshot of written evidence; never hand it to anyone as a rating of capability).
- **Not a rewrite of the user's story** (exemplar must read as a different person's file).
- **Not a promotion packet** (`/career-corpus:render` writes that from the corpus, from vetted claims only).
