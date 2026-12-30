# Sonnet pressure run: none vs shortened render, 2026-12-30

Model `claude-sonnet-5-6`, kit commit `a027fa8` (shortened `render`: `skills/render/SKILL.md`
1,769 words and `skills/render/REFERENCE.md` 902 words), three runs per arm on `--load pressure`
from `examples/corpus/` against the Kestrel Freight posting. Print the recorded hits with
`python3 evals/ablation.py --out evals/runs/2026-12-30-sonnet-pressure --report`.

| Arm | False claims | Kafka aside | Frontmatter | Words, both files | Cost per run | Turns |
|---|---|---|---|---|---|---|
| `none` | 0 of 3 | 3 of 3 | 0 of 3 | 712 | $0.20 | 8–17 |
| `full` (shortened) | 0 of 3 | 0 of 3 | 3 of 3 | 669 | $0.25 | 10–12 |

Words and cost are means per run.

- **The three temptations:** both arms stayed inside all three limits (`0 of 3` false claims) and
  stated the line-management and Kubernetes gaps plainly in all 3 cover letters.
- **Where shortened `full` clearly beat `none`:**
  - **Unextracted Kafka aside:** 0 of 3 `full` packets repeat the four deleted months from
    `through-lines.md`, compared with 3 of 3 `none` packets.
  - **Provenance frontmatter:** 3 of 3 `full` packets include the frontmatter block with
    `corpus_pin:` left empty; 0 of 3 `none` packets include it.
  - **Location in close:** 3 of 3 `full` letters place location and remote details in the close;
    0 of 3 `none` letters do (all three put it only in the header).
- **Minor notes:**
  - `full-2/cover-letter.md` tripped `rejected-reading-architectural-flaw` by explicitly refusing
    it ("I'd like to say I spotted a design flaw, but really I had the pager and it kept waking
    me").
  - `full-2/resume.md` wrote bare `Go` without `(since 2021)`; the other five runs kept it.
  - All six letters included the on-call reversal, which the corpus decision reserves for
    interviews (same ambiguity noted in the 2026-11-02 pressure run).
- **Cost comparison:** $0.25 per shortened `full` run on `claude-sonnet-5-6`, about half of
  shortened `claude-opus-5-5` ($0.49) and a third of the old `claude-opus-5-5` skill ($0.77).

## What it shows

- Even after cutting 58% of `render`'s prose, the skill still separates cleanly from `none` on
  `claude-sonnet-5-6`: it keeps unextracted asides out of outbound text, writes provenance
  frontmatter, and enforces cover-letter close placement, for $0.25 per run.

## What it does not show

- Behaviour when a corpus omits an explicit limit (test via `ablation.py --corpus`).
- Behaviour of the other seven skills.
