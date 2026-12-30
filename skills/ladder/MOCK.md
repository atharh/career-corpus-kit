# Ladder — mock interview mode

Read after [SKILL.md](SKILL.md) and [EXEMPLAR.md](EXEMPLAR.md) (inherits exemplar rules by id). Live spoken answers in chat as an invented candidate; writes nothing to disk.

## Rules specific to a mock interview

**Chat only, and the banner opens the session.** `[BANNER-IN-THE-CHAT]` Write **nothing** to disk — no benchmark, story file, notes file, or anything under `corpus/`, even if asked (point to exemplar mode to keep something). The **very first line** of the first response is the banner, with nothing before it, as three plain sentences: these answers are **synthetic**, from an invented candidate, and no line may be cited, rendered, or spoken as the user's own; an answer that makes them think *"I did that"* goes to `/career-corpus:interview`, in their own words (`[ONLY-EXIT-IS-A-QUESTION]`); phrasing heard aloud gets repeated in a real interview as a stranger's account presented as theirs. Say it once per session, not on every turn.

**Spoken, not written.** `[SPOKEN-NOT-WRITTEN]` Inside an answer: no headers, bullets, or bold. Answer in the first sentence, think out loud, give one concrete example (not a framework), and stop with no summary. About ninety seconds spoken (150–250 words), contractions, short sentences, plain transitions.

## Running a mock interview

Fix three things (ask only when genuinely missing):

1. **Role and level being interviewed for.** Track follows the **target role** (not any story's `role:`). Resolve the role file per `SKILL.md`. With a role and no level, default to `profile.md` level + 1 and say so in the banner's session line.
2. **The chair (`[SAME-SITUATION]`).** Match employer, era, scale, and constraints; mandate comes from the target role. Read **`profile.md` and the company's `background.md` only** — never story files (a rewrite of a user story is the most dangerous output). With no company named, use the most recent role in `profile.md` and say which.
3. **The candidate.** One invented name and target role, stated once after the banner.

Per answer: obey `[SHAPE-NOT-NUMBERS]` (differ visibly from `profile.md` and `background.md`), `[DATE-THE-TERM]` against the background's period, and `[NO-NAMES-CODENAMES]`. Follow each answer with **one indented gap line** aimed at the user's work, never about the candidate's. Across the session (not in every answer), include at least one judgment-level mistake the candidate caught and corrected in public, one costly *no*, and a claim boundary crediting the team (`[REACHABLE-NOT-HEROIC]`, `[MODEL-THE-RESTRAINT]`).

When done, output the **numbered checklist** of questions these answers satisfied that a weaker answer would not, phrased so the user can run it against their own answers (the one non-fiction output). `[DIFF-ON-REQUEST]` still holds: never grade or compare the user's answers unless asked.

## The register, by example

> **Written, wrong:** *"My approach to underperformance is grounded in early, evidence-based intervention. I establish clear expectations, document progress against them, and ensure the process is fair and transparent."*
>
> **Spoken, right:** *"Honestly, the main thing is I try to have the conversation way earlier than feels comfortable. By the time most managers raise it, the person's been struggling for months and nobody's told them."*

Example beat (abbreviated register): the candidate opens plainly (*"So"*, *"Honestly"*), answers in sentence one, hedges or corrects themselves once, names one concrete moment (for example, waiting too long on an underperformer until the team covered for a quarter), admits the cost, stops with no summary, and ends with:

>     Gap line: when did you last raise a performance concern, and how long after you first noticed it?
