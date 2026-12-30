---
name: verify
description: Fact-check the user's vetted corpus story files against the public record, the way a technical interviewer would — release dates, feature sets, how a mechanism actually works — reporting findings with citations and proposed restatements, never patching silently. Use when the user asks to verify, fact-check, or audit a story file, a company directory, or the whole corpus, or after an interview session has landed new technical material. Corpus only — it never reads renderings or _inbox/, and it is not drift detection.
---

# Career corpus — verify

The corpus vouches for **provenance**, not truth. This skill checks the **public record** — release dates, feature sets, how mechanisms actually work — with citations, so the corpus stays technically sound and the user learns every correction. It is the batch version of `interview`'s `[CHECK-THE-CLAIM]` and `[DATE-THE-TERM]`.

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

## Scope — where it must not reach

- **The corpus only** (one story file, a company directory, or every vetted `.md` under the target). If no target is named, ask; never guess.
- **Never a rendering.** Never read or edit renderings; drift in rendered artifacts is out of scope.
- **Never `_inbox/`** (`[INBOX-QUEUE]`).
- **`anachronisms_corrected:` is the settled ledger.** Never reopen settled entries.

## Hard rules

**No citation, no correction.** `[CITE-OR-ASK]` Every finding cites a clickable source that would survive being checked by a stranger (release history, changelog, official docs) looked up fresh in this run; training memory is a hypothesis, never a citation. Unsourceable items become questions to the user marked unverified, never written into a story file as fact.

**Report first; patch only on the user's decision.** `[REPORT-DONT-PATCH]` Batch form of `[MARK-DONT-FIX]`: land the full report before changing any file. Per finding, the user accepts, amends, or rejects (record rejections with their reasoning). Apply accepted findings in the same session.

**Restate, never delete.** `[RESTATE-NOT-DELETE]` Replace wrong labels with the true sentence (as `[DATE-THE-TERM]` does). A proposed line that says less than the original is not a fix. Deleting a claim outright is the user's call alone, and only when nothing true remains under it.

**Verify the world, never the person.** `[PUBLIC-FACTS-ONLY]` Check public facts only (dates, features, mechanisms, era terms). This skill has **no standing** on the user's numbers, attribution, or memory of who decided. A throughput figure is not a finding; one attributed to a feature the tool never had is.

**Scepticism is symmetric.** `[CHECK-THE-CHECK]` Try to refute every finding first (older feature name, earlier release, plugin/extension). When the record is genuinely ambiguous, classify the claim as uncheckable rather than picking a side.

## The four finding classes

| Class | Looks like | Handling |
|---|---|---|
| **Anachronism** — true work, wrong-era word | tool or feature named before it shipped | Cite release history. Restate as doing what the modern term later formalised (`[DATE-THE-TERM]`), log in `anachronisms_corrected:` |
| **Wrong about the technology** | mechanism wrong, or feature attributed to a version without it | Cite docs. Correct the sentence; tutor note explains why |
| **Compressed, not false** — shorthand that fails a follow-up | *"the broker gave us retries"* when retries sat above it | Not an error: cite docs and restate to survive the room (record as shorthand, not a gap) |
| **Uncheckable** | internal systems, private metrics, user's own designs | Name explicitly with no opinion attached |

## The report

Rank findings by what an interviewer would catch first. Each carries:

1. **Quoted claim** with `file:line`.
2. **Class** from the table.
3. **What the record says** with citation.
4. **Tutor note** explaining *why* the true version holds.
5. **Proposed restatement** (defensible and specific).

Close with the **clean bill**: claims checked and held.

## Applying accepted findings

- Edit only the owning story file: restate the body and add a dated `anachronisms_corrected:` entry (old wording, new wording, citation).
- **Never touch a rendering.** If a corrected claim appears in a rendered artifact, name the artifact and line and stop — you owe the marker, never the fix (`[MARK-DONT-FIX]`).

## What this skill is not

- **Not the interviewer.** Only asks about unsourceable/uncheckable claims (*"this is uncheckable; do you want it flagged or left?"*); no frontier rounds or story-shaping.
- **Not a style pass.** Prose, story shape, ceilings, and attribution are out of scope.
