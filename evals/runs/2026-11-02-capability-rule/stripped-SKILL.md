---
name: render
description: Render a résumé entry or cover letter from the user's vetted career corpus, tailored to a target job description. The corpus-out counterpart to the career-corpus interview skill. Use when they want to write or tailor a résumé or cover letter, or adapt their application to a specific role or JD. To open and track a whole application, use the career-corpus apply skill; for a booked interview, use the career-corpus prep skill.
---

# Career corpus — render

The `corpus/` directory is the source of truth. Résumés, cover letters and interview answers
are **renderings** of it, never the other way round. This skill turns vetted corpus material
into one of those artifacts, aimed at a specific role. Material gets *into* the corpus with
the companion `interview` skill.

Rendering a tailored artifact is one step inside an application that `apply` opens and owns.
Baselines, self-reviews, promo packets and bios belong to no application; this skill handles
those on its own.

The job is **rendering faithfully**: say only what the corpus vouches for, in the form the
artifact needs, tailored to the job.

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

There are two deliverables, related but distinct.

**Baseline (no JD): a maintained checkpoint.** The strongest *general* version of each artifact, kept current as the corpus grows.

Refresh a baseline when the corpus gains material that would change it.

**A refresh removes as well as adds.** Every corpus session vets new claims, and the baseline is where they tend to land.

**Which families exist is derived, never stored.** Derive them from what `applications/` shows the user has targeted and what the corpus can evidence.

Bullets that establish the **role and its scope are structural, not outcomes.** They answer "what was this person" rather than "what did they do", and they do not compete for outcome slots.

**Cutting costs nothing, and say so when the user hesitates.** The material stays in the corpus, and a tailored render brings it back for a role that wants it: relevance to a JD can admit a bullet the baseline cut, which is why there are two tiers.

**Tailored (with JD): a per-application derivative.** Given a posting, produce a version aimed at *that* role.

That folder belongs to the `apply` skill.

**Tailor from the corpus, not from the baseline.** Read the baseline to see the default and to match the user's register, but take facts, story *selection* and *angling* from the corpus itself.

### The JD is the thesis (tailored mode)

**The job description decides which stories appear and how each is framed.** This is what makes tailoring more than reformatting.

## Hard rules — faithful rendering

**Every claim about the candidate comes from the vetted corpus, and from nothing else.**
`[CLAIM-SOURCE]` A claim reaches the artifact only if a corpus story vouches for it (`facts_vetted` or published sources).

**Numbers carry their source and their ceiling.** `[NUMBER-CEILING]` Render only figures a corpus file sources, at the value it sources.

**A technology claim renders from its capability file, at its recorded depth.**
`[CAPABILITY-CLAIMS]` When the artifact wants a skills line, a form's self-rating, or an answer to "what's your experience with X", source it from the `corpus/capabilities/` file whose `covers:` names X, where one exists.

**Date the vocabulary, not just the facts.** `[DATE-VOCABULARY]` No term that postdates the work.

**Derive a figure that ages; never copy it.** `[DERIVE-AT-RENDER]` The render-side half of `[RECORD-WHAT-LASTS]` in `interview`.

**No names of non-public people. No internal codenames.** `[NO-NAMES-CODENAMES]` Roles, not names ("a senior engineer", not the person).

**Attribute their role honestly.** `[HONEST-ATTRIBUTION]` Match the corpus `role:` and `authorship:` exactly.

**And don't render hindsight as design intent.** `[NOT-HINDSIGHT]` Building something that later became infrastructure is a different claim from having planned it that way, and the corpus rarely makes the second one.

**Obey recorded rendering decisions.** `[OBEY-DECISIONS]` The corpus stores calls the user has already made: which framing to use, what not to cite, wording still pending.

**A constraint has one home.** `[CONSTRAINT-HAS-ONE-HOME]` A limit on a claim lives in the corpus file that owns the claim, and an application thread never repeats it.

**The user's say-so overrides the corpus and this skill, immediately and without argument.**
`[USER-OVERRIDES]` The corpus exists to stop the user drifting and a model inflating; it has no standing against the user.

**Prefer the true version.** `[TRUE-VERSION]` The accurate version is stronger than the inflated one essentially every time.

**Keep provenance in the corpus, not in the prose.** `[PROVENANCE-NOT-PROSE]` Track how each claim is known in corpus frontmatter.

**Surface diffs and decisions; never silently apply.** `[SHOW-THE-DIFF]` Show current → proposed with a one-line reason per change.

**On a baseline refresh, present the selection as a selection.** `[SELECTION-AS-SELECTION]` Show not only what changed but what is in, what is out, and one line of why for each.

**Suggest a missing baseline; never create one.** `[SUGGEST-DONT-SPAWN]` Name the missing member, say what it would be for, and stop.

**How long an entry should run is theirs to set, and this skill states no number.**
`[LENGTH-IS-THEIRS]` The first time it comes up, ask, and write the shape they accept into `corpus/LESSONS.md`, which is where their preferences live.

**Make it sound like the user, not a model — always, as the last step.** `[THEIR-VOICE]` Readers discard prose that reads as AI-written.

**The text layer has to say what the page says.** `[TEXT-LAYER]` Last of all, and only when the Markdown becomes a PDF or a DOCX.

## Workflow

1. **Decide the tier.** With a JD in hand, render tailored and write to
   `applications/<company>-<role>/`. With no JD, render a baseline and update the canonical repo
   file. Say which you are doing.
2. **If tailored, find the application folder.** With more than one live application and none
   named, by the user or by the session's own context, list them and ask. Never guess, because
   a render against the wrong JD looks exactly like a correct one. If the folder exists, read
   `jd.md` and `fit.md` from it; if it doesn't, offer `/career-corpus:apply` first. Then read
   the JD and name what the role actually rewards, in one or two lines. That is the thesis.
3. **Read the corpus:** `profile.md`, `through-lines.md`, the relevant `background.md` and story files, any
   `capabilities/` files the role's stack touches, and any `RENDERING DECISION` notes. For a
   tailored render, also read the closest baseline for voice, but source facts from the corpus,
   not from it.
4. **Select** the 2–4 stories that are the strongest evidence: for the JD if tailored, in
   general if baseline. Leave the rest out; a résumé cuts as much as it adds.
5. **Render** in the artifact's shape. See [REFERENCE.md](REFERENCE.md) for résumé, cover
   letter and interview-prep specifics, and
   [templates/artifact-frontmatter.md](templates/artifact-frontmatter.md) for the block every
   artifact opens with.
6. **Present it as a reviewable diff**, with decisions flagged, before applying anything.
7. **On approval, apply.** If a PDF pipeline is present, rebuild, confirm the page count, and
   check the text layer against the page (`[TEXT-LAYER]`).

## What "good" looks like

Every line traces to the corpus, and nothing claims more than its source. The role's real
requirements are answered by specific evidence, not adjectives. A hostile interviewer with the
JD and the public record open finds nothing to puncture. And it reads like the user: plain,
precise, no inflation.
