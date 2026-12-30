# Ladder — exemplar mode

Read after [SKILL.md](SKILL.md). Shows what a different person in the same situation, era, and constraints would have done at a target level.

## Rules specific to an exemplar

**Same job, different chair.** `[SAME-SITUATION]` Inherit era, scale, tech, org shape, mandate, constraints, and what was genuinely not available; vary only judgment caliber. Read `period:` and `anachronisms_corrected:` before naming any tool, term, or practice. Any term settled in `anachronisms_corrected:` stays out of the exemplar, as does anything that did not exist that year; if unsure, name the function rather than the product (`[DATE-THE-TERM]`).

**The level is the user's parameter, and one level up is only the default.** `[NAME-THE-LEVEL]` Use the level the user names. If none is named, default to one level up from the story's role and **say in the first line of the response which level you set and that they can ask for another**. Set levels by scope and verb, never adjectives. **Match the track** from the role the story records, never the work's shape (a people-and-process story by someone with no reports gets an IC persona). If a story spans both tracks, ask which they want. When the distance is large (e.g., senior → principal), say so and list in frontmatter which gaps are *level* gaps rather than *capture* gaps.

**Reachable, not heroic.** `[REACHABLE-NOT-HEROIC]` Keep real constraints, an argument lost, a cost, and an open question at handover. Include at least one **strategy-level** misjudgment caught and corrected in public (`[DEMAND-MISTAKE]`).

**Invented numbers show the shape of the evidence, never a value.** `[SHAPE-NOT-NUMBERS]` They are never an estimate of what the user's number was or should have been, and the exemplar never says or implies what their real figure probably looked like. Every figure must differ visibly from every number in the source file — including `facts_unvetted` and `facts_disputed` — because matching values are real numbers wearing a banner. Keep every number inside the persona's account.

**Model the restraint, not just the achievement.** `[MODEL-THE-RESTRAINT]` Have the persona decline flattering causal claims, name confounds, and draw their claim boundary unprompted at the end — including stating plainly which parts belonged to others.

**Write the exemplar; don't audit the user against it.** `[DIFF-ON-REQUEST]` Stop after delivering the benchmark; never offer an unrequested comparison. On request, run a separate diff sorting findings into: **did it and never recorded it** (→ `/career-corpus:interview`), **didn't do it** (lesson, not defect), and **couldn't have done it here** (discard; check `[SAME-SITUATION]`).

## Running an exemplar

**Read before writing:** full source story, `related:` siblings, and `profile.md`. List every number in the source file (vetted, unvetted, disputed, body — durations and headcounts included) and verify none reappear in the draft (`[SHAPE-NOT-NUMBERS]`). Vetting status has no bearing on shaping the situation (nothing carries over as a claim; the persona's account is invented from line one), except struck or withdrawn claims, which never set the situation.

**Ask only two things:** which story (if only a company was named), and target level (only when the story's own role is ambiguous or spans both tracks).

**Structure:**

1. **Frontmatter** — keys from [`templates/exemplar-frontmatter.md`](templates/exemplar-frontmatter.md) in order: banner `status:`, invented persona name/role, track and resolved role file, source story path, target level and whether user-named or defaulted, `corpus_pin:`, one-line purpose, and (only when the distance is large) beats that are level gaps rather than capture gaps.
2. **What separates this telling** (four to six structural differences up front).
3. **The beats** (six to nine from the resolved role file, ordered chronologically): situation, what the persona did, artifact or number produced, then an indented **gap line** putting one question to the reader's version.
4. **Bullets this story yields** (three or four résumé lines).
5. **Questions this story answers that a weaker one doesn't** (numbered checklist).

**Voice and names:** first person; `[NO-NAMES-CODENAMES]` applies (real colleagues never appear; use roles only; banned internal codenames stay banned — render the function instead).
