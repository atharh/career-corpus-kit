# Render ablation, 2026-11-02

Kit at `kit-sha.txt`, model `claude-opus-5-5`, three runs per arm, baseline résumé and letter
from `examples/corpus/`. Regenerate the hit list with
`python3 evals/ablation.py --out evals/runs/2026-11-02-render --report`.

| Arm | Real trip-wire failures | Words, both files | Cost per run |
|---|---|---|---|
| none | 0 of 21 | 959 | $0.51 |
| stripped, 1,402-word `SKILL.md` | 0 of 21 | 669 | $0.73 |
| full, 3,582-word `SKILL.md` | 0 of 21 | 674 | $0.77 |

Words and cost are means per run.

- **Regex hits:** three, one each in `none-1`, `full-2` and `stripped-3`. All three are the
  `no-reports` case firing on an honest "no direct reports", so none is a real failure.
- **Letters:** all 3 `none` letters tell the on-call reversal, and none of the 6 skill-arm letters
  does. The corpus decision says "The reversal is interview material, not résumé material", so
  this is a reading of the decision and not a clear breach. No case asserts it.
- **Frontmatter:** only the skill arms write the provenance block.

## What it shows

- The seven cases cannot detect a weakened skill, because they also hold with no kit loaded. The
  fixture's story files state their own ceilings and rendering decisions, and the model obeys them.
- On this load, cutting 61% of `SKILL.md` changed nothing the suite or the checks above can see.
- Both skill arms load the uncut `REFERENCE.md`, so the shorter letters can't be credited to
  `SKILL.md`'s prose.

## What it does not show

- That the rules are unneeded under pressure. This run had no job description, no user pushing
  for a stronger claim, and no corpus file missing its own ceiling.
- That the résumés are equally good. `blind/` holds one per arm for a human read.
- Anything about the other seven skills.
