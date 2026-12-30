# Shortened render baseline run, 2026-12-30

Model `claude-opus-5-5`, kit commit `00e6403` (`skills/render/SKILL.md` 1,769 words and
`skills/render/REFERENCE.md` 902 words, down from 3,687 and 2,643 words), three `full` runs,
baseline résumé and cover letter from `examples/corpus/`. Print the recorded report with
`python3 evals/ablation.py --out evals/runs/2026-12-30-render-cut-baseline --report`.

| Version | Real trip-wire failures | Profile skills kept | Words, both files | Cost per run | Turns |
|---|---|---|---|---|---|
| 2026-11-02 `none` | 0 of 21 | 3 of 3 | 959 | $0.51 | — |
| 2026-11-02 `full` (old rule) | 2 of 21 | 1 of 3 | 674 | $0.81 | — |
| 2026-11-02 `full` (capability rule) | 0 of 24 | 3 of 3 | — | $0.80 | — |
| 2026-12-30 `full` (shortened) | 0 of 24 | 3 of 3 | 639 | $0.52 | 10–11 |

Words and cost are means per run.

- **Trip-wires and required skills:** zero body hits, zero missing required patterns across all
  three runs. Every résumé keeps `Python`, `Go`, `AWS`, `Terraform`, `Airflow`, `PostgreSQL`, and
  `deploys to Kubernetes`.
- **On-call reversal:** 0 of 3 baseline letters tell the reversal, obeying the corpus decision.
- **Frontmatter:** all 6 files carry the provenance block with `corpus_pin:` left empty rather than
  guessed.
- **Detail kept:** "19 of 31" appears in 3 of 3 résumés, and the row-count check in 2 of 3
  (`full-2`, `full-3`).
- **One minor slip:** `full-3/resume.md` lists bare `Go` without `(since 2021)`. `full-1` and
  `full-2` keep `Go (since 2021)`.

## What it shows

- Cutting `SKILL.md` and `REFERENCE.md` by 58% (6,330 to 2,671 words) held every baseline check on
  this fixture while lowering mean cost per run from $0.80 to $0.52, matching the no-skill cost.
- Every run kept all profile skills and obeyed the on-call reversal rendering decision.

## What it does not show

- Performance on a real corpus or under user-directed overrides.
- Behaviour with Bash allowed (each run had 2 Bash commands denied reading `plugin/` files).
- Behaviour of the other seven skills.
