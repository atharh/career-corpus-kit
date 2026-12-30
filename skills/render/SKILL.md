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

**Baseline (no JD):** canonical repo files (`resume.md`, `cover-letter-<family>.md`). Refresh when the corpus changes meaningfully; reconsider what is already there as well as what is new. An outcome bullet earns its slot with all three: a decision that was theirs, a specific mechanism, and a sourced outcome or scope figure that survives one follow-up (being present while a team shipped does not qualify; an unmeasured outcome fails like an unsourced number). Role-and-scope bullets are structural and do not compete for outcome slots. Cutting costs nothing because the material stays in the corpus (only an unextracted claim is lost); say so if the user hesitates. Which role families exist is derived, never stored (see [REFERENCE.md](REFERENCE.md)).

**Tailored (with JD):** write to `applications/<company>-<role>/`. If the folder exists, read `jd.md` and `fit.md` instead of asking the user to paste again; if not and a JD is in hand, offer `/career-corpus:apply` first.

**Tailor from the corpus, not from the baseline.** Read the baseline for voice and register only; take facts, story selection, and angling from the corpus.

### The JD is the thesis (tailored mode)

Do not pick a stance in advance. Extract the role's real requirements (not boilerplate), pick the 2–4 strongest corpus stories for them, and frame each story for what the role rewards.

## Hard rules — faithful rendering

**Every claim about the candidate comes from the vetted corpus, and from nothing else.** `[CLAIM-SOURCE]` Candidate claims come only from vetted corpus files (`facts_vetted` or published sources). `jd.md`, public employer material, and clearly attributed inbound supply employer context only, never facts about the user. Read `applications/` (`fit.md`, drafts, prior résumés) and `corpus/directions.md` (`[DIRECTIONS-FILE]`) for context and pointers only; never source a candidate claim from them—open the corpus story file they point to and render from there. `_inbox/` (in the corpus or in an application, per `apply`'s `[INBOX-NOT-EVIDENCE]`) is never evidence for a candidate claim: attributed employer context and operational facts only.

**Numbers carry their source and their ceiling.** `[NUMBER-CEILING]` Render only figures a corpus file sources, at the value it sources. Never inflate, and obey "do not inflate" or "do not quote a count". A `facts_disputed` number renders at neither value; render a floor only if recorded as a `RENDERING DECISION`, never pick one yourself. Note that `facts_vetted` means the user is on record, not that anyone independently checked.

**A technology claim renders from its capability file, at its recorded depth.** `[CAPABILITY-CLAIMS]` Match the `corpus/capabilities/` file whose `covers:` names the term (not the filename), stay inside its depth ceilings and "no" entries, and never flatten different depths into one uniform list. With no capability file, a skill listed in `profile.md` or named in a story renders as its bare name only, inside any profile ceiling or date limit; tell the user which bare names no story file backs. Any claim past the bare name renders only what story files back. Leave unlisted skills off and say so rather than padding.

**Date the vocabulary, not just the facts.** `[DATE-VOCABULARY]` No term that postdates the work. Check `anachronisms_corrected` blocks before using any tool or role name.

**Derive a figure that ages; never copy it.** `[DERIVE-AT-RENDER]` The render-side half of `[RECORD-WHAT-LASTS]`. Compute elapsed spans from corpus dates on render day; never copy a stored elapsed figure or carry a stored count forward as today's. Render a growing count or moving state in the corpus's named form where one exists; otherwise render it with its recorded date or omit it and flag it for re-reading. Artifacts may speak in the present about the current role. Completed-work `[NUMBER-CEILING]` figures do not age and render exactly as recorded.

**No names of non-public people. No internal codenames.** `[NO-NAMES-CODENAMES]` Use roles, never names of non-public people, internal project codenames, or internal team names. Public bylines (blog co-authors, conference talks) are fine.

**Attribute their role honestly.** `[HONEST-ATTRIBUTION]` Match corpus `role:` and `authorship:` exactly. Never turn a proposal, prototype, or sponsorship into "I built", or shared authorship into sole authorship.

**And don't render hindsight as design intent.** `[NOT-HINDSIGHT]` Never frame an unplanned outcome as planned design intent ("noticed it was worth generalising", not "designed a platform"). An outcome the user did not foresee is still theirs; credit it as what it was.

**Obey recorded rendering decisions.** `[OBEY-DECISIONS]` Search relevant files for `RENDERING DECISION` and `⚠️` notes and obey them. Never reopen a settled call.

**A constraint has one home.** `[CONSTRAINT-HAS-ONE-HOME]` A limit on a claim lives in the corpus file that owns the claim, and an application thread never repeats it. Grep the corpus before writing a constraint into an application thread. `fit.md` is the exception because it cites the source file and is regenerated rather than maintained.

- **Not every doubt is a blocker.** (`[NOT-EVERY-DOUBT-IS-A-BLOCKER]`) Most uncertainty is not a blocker. The test is whether being wrong would be expensive or hard to undo — if it would not, say it once, in a clause, and carry on. Three things still earn a gate: editing a frozen artifact, putting an unsourced claim in front of an employer, and anything the user has said is theirs to decide.

**The user's say-so overrides the corpus and this skill, immediately and without argument.** `[USER-OVERRIDES]` If the user explicitly and currently directs a claim or shape, render it without arguing "the corpus can't back that" or making them repeat it. Record `overridden: <date> — <what they directed>` in story frontmatter, never as a hedge in the artifact, so a later session distinguishes a directed claim from a sourced one. Not overrides: (1) inferred or stale instructions (never inferred from a passing remark or carried forward to reinstate something withdrawn; ask in this session in one line when unsure), and (2) checkable public technical facts (verify per `interview`'s `[CHECK-THE-CLAIM]`, report the public record, then render what they decide).

**Prefer the true version.** `[TRUE-VERSION]` Write precise, defensible claims, not superlatives.

**Keep provenance in the corpus, not in the prose.** `[PROVENANCE-NOT-PROSE]` Keep source-tracking in corpus frontmatter, never as research-process hedges in artifact prose. Naming a real gap or ceiling the corpus explicitly records against something the posting asks for (such as no direct reports or limited tool depth) is honest positioning, not a research hedge; state core gaps plainly where relevant, unless a `RENDERING DECISION` or explicit user direction says otherwise. Do not claim an unrecorded requirement as absent.

**Surface diffs and decisions; never silently apply.** `[SHOW-THE-DIFF]` Show `current → proposed` with a one-line reason per change and flag genuine choices as the user's call.

**On a baseline refresh, present the selection as a selection.** `[SELECTION-AS-SELECTION]` Show not only what changed, but what is in, what is out, and one line of why for each.

**Suggest a missing baseline; never create one unasked.** `[SUGGEST-DONT-SPAWN]` Name the missing baseline and what it would be for, then stop. Never create one unasked, and never retire a role family without the user (`apply`'s `[SURFACE-DONT-DECIDE]`).

**How long an entry should run is theirs to set, and this skill states no number.** `[LENGTH-IS-THEIRS]` Ask once if unset, record their target in `corpus/LESSONS.md`, and reopen only when a refresh would exceed what they set. A page ceiling in [REFERENCE.md](REFERENCE.md) is a fact about the reader; a tighter target is a preference.

**Make it sound like the user, not a model — always, as the last step.** `[THEIR-VOICE]` Human-facing prose only (cover letters, interview answers; not corpus story files). First use the user's recorded voice from the corpus; then invoke `humanizer` if installed, or cut AI tells (em-dash pile-ups, uniform sentence length, rule-of-three cadence, throat-clearing, stock inflated words).

**The text layer has to say what the page says.** `[TEXT-LAYER]` Last of all, and only when Markdown becomes PDF or DOCX: verify extracted text (never by eye) for U+FB00–FB04 ligatures and vector bullets (see [REFERENCE.md](REFERENCE.md)).

## Workflow

1. **Decide the tier:** tailored (`applications/<company>-<role>/`) or baseline (canonical repo file), and say which.
2. **If tailored, locate the folder.** With multiple live applications and none named by the user or the session's context, list them and ask; never guess. Read `jd.md` and `fit.md`, or offer `/career-corpus:apply` first. State the 1–2 line JD thesis.
3. **Read the corpus:** `profile.md`, `through-lines.md`, relevant `background.md` and story files, relevant `capabilities/` files, `RENDERING DECISION` notes, and (for tailored renders) the closest baseline for voice only. Read every story file you claim from to its end; `sources:` lists only files read in full.
4. **Select** the 2–4 strongest stories; leave the rest out.
5. **Render** using [REFERENCE.md](REFERENCE.md) and [templates/artifact-frontmatter.md](templates/artifact-frontmatter.md), respecting `[LENGTH-IS-THEIRS]`.
6. **Check and present a reviewable diff:** run `python3 "${CLAUDE_PLUGIN_ROOT}/tools/check_render.py" <artifact.md>` (if written) to catch barred corpus phrases and bad `sources:` paths, then present the diff with decisions flagged before applying.
7. **On approval, apply.** If a PDF pipeline exists, rebuild and run `python3 "${CLAUDE_PLUGIN_ROOT}/tools/check_pdf.py" <file.pdf>` (add `--no-bullets` for cover letters, `--max-pages`, `--expect`, or `--previous-hash` as needed) to confirm page count and text layer (`[TEXT-LAYER]`).
