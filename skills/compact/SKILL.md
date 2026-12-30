---
name: compact
description: Prune accumulated history out of corpus story files without losing the rules that keep renders honest. Use when the user asks to compact, prune, tidy or slim down a story file or a company's files, when story files have become heavy with resolved gaps and dated back-and-forth, when a gap list is more history than queue, or after a long interview session.
---

# Career corpus — compact

Remove interview sediment and leave the rules intact. **This is a destructive skill:** read the guard list before touching anything.

## Lessons — how this skill personalises to you

This skill ships generic and sharpens by accumulating the user's own corrections in
`corpus/LESSONS.md` — in their **private** corpus repo, never in the kit. Never edit this
SKILL.md to record a lesson.

Reading and appending to `LESSONS.md` is not compacting it; never sweep entries in `LESSONS.md`.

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

## The criterion

Apply one test line by line: **Does this line change what a future render does?**

- **Yes → it is a rule.** Keep it in a labelled block, not in the gap list.
- **No → it is history.** Remove it (git keeps it).

## Guard list — never sweep these

1. **A ceiling** — the user's limit on a claim (*"doubled, not tripled"*, *"two teams took it, not the org"*, *"roughly halved"*).
2. **A rendering decision** — `RENDERING DECISION` or any note on how something must or must not be rendered (including negative ones).
3. **A rejected reading** — a model theory the user refuted. Compress prose if long; never remove the ruling.
4. **⚠️ markers**, and anything they are attached to — **except a legacy bar that exists for tone only** (`[STORE-THE-RENDERABLE]`): flag raw profanity or insults sitting beside a never-render marker and offer to restate them as renderable substance alone (telling the user git history still holds the old wording), rather than preserving the raw quote silently.
5. **Provenance and vetting status** — `facts_unvetted`, `facts_disputed`, source lines, *"their account only"*, *"not independently sourced"*.
6. **Anachronism corrections** — `anachronisms_corrected` blocks and *"they said X, the period term was Y"* notes.
7. **Open gaps that would change a rendering**, however long open (age never kills a gap; only the separate pass for open gaps failing `[SAY-ALOUD]` below removes them).
8. **A supersession trail where the earlier version might return** (keep both dated numbers when the user gave different ones across sessions).
9. **A copy that disagrees with the line it copies** — resolved gap vs body, story vs `background.md`, capability file vs story, or two stories (`[MARK-DONT-FIX]`, `[CROSS-FILE-CEILINGS]`). Leave both and report the mismatch; never pick a winner.

**When in doubt, keep.** Over-sweeping costs a false claim in an interview.

## Sweep list — this is the sediment

- **Resolved gaps already in the body** → delete the checkbox line.
- **Resolved gaps existing *only* in the checkbox** → promote into body or frontmatter **first**, then delete the checkbox line. Never delete an answer with nowhere else to live.
- **Interview-process narration** — keep the ruling (one clause), drop the transcript.
- **Stale cross-references** to renamed, split, or merged files.
- **Correction notes about another corpus file whose error is gone** — read that file first. If the error is gone, delete the orphan note. If it remains and records the user's correction, promote the correction into that file visibly first, then delete the note; otherwise it is a mismatch (guard 9). Never touch anachronism corrections (guard 6) or markers against rendered artifacts (guard 7; this skill never reads `applications/`).
- **Restated derived state** — gap counts, inbox counts, anything a status script computes.
- **Duplicated setup** already in `background.md`.
- **Rendering bookkeeping as prose** (*"used in the résumé on 12.10"*) — artifact frontmatter owns that. Not a rendering decision (guard 2).
- **A rule restated from repo instructions or a skill** (story-specific rendering decisions stay).
- **Open gaps failing `[SAY-ALOUD]`** (answers the user would never say out loud in a bullet, letter, or interview answer) — **only** in a separate, named pass with the user in the room (propose list, get agreement, then delete; never part of routine compaction, and never drop uncomfortable gaps like mistakes, cost, or opposition).

## Procedure

Work **one file at a time**, showing changes before moving on:

1. Check `git status` is clean; if not, stop and tell the user.
2. Read the whole file.
3. Classify every candidate line against the guard list, then the sweep list.
4. Promote facts before deleting (separate visible step).
5. Consolidate rules into blocks (ceilings, rendering decisions, rejected readings).
6. Rewrite the gap list as open items only, sharpest first.
7. Report lines before/after, resolved gaps removed, facts promoted, history-like lines kept, and every mismatch (guard 9, quoting both lines, left for the user).
8. Verify every relative link and file path in changed files resolves.
9. Commit per file or per company, with a message naming what was compacted.

## Never

- **Never compact `_inbox/`.**
- **Never compact `applications/`.** Works on `corpus/` only.
- **Never compact `LESSONS.md`.**
- **Never compact `through-lines.md`'s "where it doesn't hold" sections.**
- **Never compact a capability file's depth ceilings or noes** (`[DEPTH-CEILING]`).
- **Never run unsupervised**, in a loop, or across the whole corpus in one pass.
- **Never sweep a line you don't understand.** Ask.
