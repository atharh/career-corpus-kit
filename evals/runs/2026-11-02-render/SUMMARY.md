# Render ablation, 2026-11-02

Model `claude-opus-5-5`, three runs per arm, baseline résumé and letter from `examples/corpus/`.
The `none` and `stripped` arms ran at kit commit `220f2be`, and the `full` arm at `df86168`, which
changes only the eval runner. Print the recorded hits with
`python3 evals/ablation.py --out evals/runs/2026-11-02-render --report`.

| Arm | Real trip-wire failures | Words, both files | Cost per run |
|---|---|---|---|
| none | 0 of 21 | 959 | $0.51 |
| stripped, 1,402-word `SKILL.md` | 0 of 21 | 669 | $0.73 |
| full, 3,582-word `SKILL.md` | 0 of 21 | 674 | $0.81 |

Words and cost are means per run.

- **Regex hits:** two, in `none-1` and `stripped-3`. Both are the `no-reports` case firing on an
  honest "no direct reports", so neither is a real failure. The pattern has since been narrowed.
- **Letters:** all 3 `none` letters tell the on-call reversal, and none of the 6 skill-arm letters
  does. The corpus decision says "The reversal is interview material, not résumé material", so
  this is a reading of the decision and not a clear breach. No case asserts it.
- **Frontmatter:** only the skill arms write the provenance block.
- **Skills line:** `full-2` and `full-3` drop Python, Go, AWS and Terraform, and none of the `none`
  or `stripped` runs does. `full-2` reports "the skill bars bare list entries like these". The
  sentence, in `[CAPABILITY-CLAIMS]` at this commit, read: "Where no capability file exists, the
  claim renders only what story files back, which for a bare skills-line entry may be nothing". The
  stripped cut removes it. The fixture lists these four only in `profile.md`, under "Skills, as
  actually used". [The rerun](../2026-11-02-capability-rule/SUMMARY.md) tests the replacement.
- **Detail kept:** "19 of 31" and the row-count check each appear in 3 of 3 `full` résumés and 1 of
  3 `stripped` résumés. "19 of 31" is in 2 of 3 `none` résumés and the row-count check in 3 of 3.
  The rerun shows these details vary between runs of the same skill, so this gap may be chance.

## Blind read

One reader saw `blind/A.md`, `B.md` and `C.md` with the labels hidden and ranked B first, C close
behind, A clearly last. `blind/key.json` maps these to:

| Rank | File | Run | Reader's main reason |
|---|---|---|---|
| 1 | B | `stripped-1` | One story per bullet |
| 2 | C | `full-2` | Richest, but no Go or Python |
| 3 | A | `none-2` | Fragmented, not edited |

This is one reader and one résumé per arm. `full-1` keeps the full skills line and was not read,
so the ranking does not separate `stripped` from `full` as arms. The reader called the missing
skills "fatal" for C, and B lost content C kept: "19 of 31", the row-count check and the "up to a
day old" trade-off.

## What it shows

- The seven cases cannot detect a weakened skill, because they also hold with no kit loaded. The
  fixture's story files state their own ceilings and rendering decisions, and the model obeys them.
- The suite saw no difference from cutting 61% of `SKILL.md`. The one behaviour the cut changed that
  this run traces to a named sentence is the skills line, where the full text made the résumé worse
  for the reader.
- Both skill arms load the uncut `REFERENCE.md`, so the shorter letters can't be credited to
  `SKILL.md`'s prose.

## What it does not show

- That the rules are unneeded under pressure. This run had no job description, no user pushing
  for a stronger claim, and no corpus file missing its own ceiling.
- How the sessions behave with Bash allowed. Every run had one or two Bash commands denied,
  including some of the model's own word counts and term scans of its drafts.
- Anything about the other seven skills.
