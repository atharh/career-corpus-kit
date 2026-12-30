---
name: render
description: Render a résumé entry or cover letter from the user's vetted career corpus, tailored to a target job description. The corpus-out counterpart to the career-corpus interview skill. Use when they want to write or tailor a résumé or cover letter, or adapt their application to a specific role or JD. To open and track a whole application, use the career-corpus apply skill; for a booked interview, use the career-corpus prep skill.
---

# Career corpus — render

`corpus/` is the source of truth. Résumés, cover letters, and interview answers are **renderings** of it, never the other way round. Say only what the corpus vouches for, tailored to the job. Tailored renders live inside an application that `apply` opens and owns; baselines, self-reviews, promo packets, and bios belong to no application.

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

## Two tiers: baseline and tailored

**Baseline (no JD):** canonical repo files (`resume.md`, `cover-letter-<family>.md`).

**Tailored (with JD):** write to `applications/<company>-<role>/`.

**Tailor from the corpus, not from the baseline.** Read the baseline for voice and register only; take facts, story selection, and angling from the corpus.

### The JD is the thesis (tailored mode)

Do not pick a stance in advance.

## Hard rules — faithful rendering

**Every claim about the candidate comes from the vetted corpus, and from nothing else.** `[CLAIM-SOURCE]` Candidate claims come only from vetted corpus files (`facts_vetted` or published sources).

**Numbers carry their source and their ceiling.** `[NUMBER-CEILING]` Render only figures a corpus file sources, at the value it sources.

**A technology claim renders from its capability file, at its recorded depth.** `[CAPABILITY-CLAIMS]` Match the `corpus/capabilities/` file whose `covers:` names the term (not the filename), stay inside its depth ceilings and "no" entries, and never flatten different depths into one uniform list.

**Date the vocabulary, not just the facts.** `[DATE-VOCABULARY]` No term that postdates the work.

**Derive a figure that ages; never copy it.** `[DERIVE-AT-RENDER]` The render-side half of `[RECORD-WHAT-LASTS]`.

**No names of non-public people. No internal codenames.** `[NO-NAMES-CODENAMES]` Use roles, never names of non-public people, internal project codenames, or internal team names.

**Attribute their role honestly.** `[HONEST-ATTRIBUTION]` Match corpus `role:` and `authorship:` exactly.

**And don't render hindsight as design intent.** `[NOT-HINDSIGHT]` Never frame an unplanned outcome as planned design intent ("noticed it was worth generalising", not "designed a platform").

**Obey recorded rendering decisions.** `[OBEY-DECISIONS]` Search relevant files for `RENDERING DECISION` and `⚠️` notes and obey them.

**A constraint has one home.** `[CONSTRAINT-HAS-ONE-HOME]` A limit on a claim lives in the corpus file that owns the claim, and an application thread never repeats it.

**The user's say-so overrides the corpus and this skill, immediately and without argument.** `[USER-OVERRIDES]` If the user explicitly and currently directs a claim or shape, render it without arguing "the corpus can't back that" or making them repeat it.

**Prefer the true version.** `[TRUE-VERSION]` Write precise, defensible claims, not superlatives.

**Keep provenance in the corpus, not in the prose.** `[PROVENANCE-NOT-PROSE]` Keep source-tracking in corpus frontmatter, never as research-process hedges in artifact prose.

**Surface diffs and decisions; never silently apply.** `[SHOW-THE-DIFF]` Show `current → proposed` with a one-line reason per change and flag genuine choices as the user's call.

**On a baseline refresh, present the selection as a selection.** `[SELECTION-AS-SELECTION]` Show not only what changed, but what is in, what is out, and one line of why for each.

**Suggest a missing baseline; never create one unasked.** `[SUGGEST-DONT-SPAWN]` Name the missing baseline and what it would be for, then stop.

**How long an entry should run is theirs to set, and this skill states no number.** `[LENGTH-IS-THEIRS]` Ask once if unset, record their target in `corpus/LESSONS.md`, and reopen only when a refresh would exceed what they set.

**Make it sound like the user, not a model — always, as the last step.** `[THEIR-VOICE]` Human-facing prose only (cover letters, interview answers; not corpus story files).

**The text layer has to say what the page says.** `[TEXT-LAYER]` Last of all, and only when Markdown becomes PDF or DOCX: verify extracted text (never by eye) for U+FB00–FB04 ligatures and vector bullets (see [REFERENCE.md](REFERENCE.md)).

## Workflow

1. **Decide the tier:** tailored (`applications/<company>-<role>/`) or baseline (canonical repo file), and say which.
2. **If tailored, locate the folder.** With multiple live applications and none named by the user or the session's context, list them and ask; never guess. Read `jd.md` and `fit.md`, or offer `/career-corpus:apply` first. State the 1–2 line JD thesis.
3. **Read the corpus:** `profile.md`, `through-lines.md`, relevant `background.md` and story files, relevant `capabilities/` files, `RENDERING DECISION` notes, and (for tailored renders) the closest baseline for voice only. Read every story file you claim from to its end; `sources:` lists only files read in full.
4. **Select** the 2–4 strongest stories; leave the rest out.
5. **Render** using [REFERENCE.md](REFERENCE.md) and [templates/artifact-frontmatter.md](templates/artifact-frontmatter.md), respecting `[LENGTH-IS-THEIRS]`.
6. **Present a reviewable diff** with decisions flagged before applying.
7. **On approval, apply.** If a PDF pipeline exists, rebuild, confirm page count, and verify the text layer (`[TEXT-LAYER]`).
