# Rendering reference — per-artifact shapes

## Contents

- Where files live
- Deriving the family list
- Résumé entry
- Cover letter
- Interview-prep answers
- The outbound file

Shared rules live in SKILL.md. This file is the shape each artifact takes.

## Where files live

| | Baseline (no JD) | Tailored (with JD) |
|---|---|---|
| Résumé | `resume.md` | `applications/<company>-<role>/resume.md` |
| Cover letter | `cover-letter-<family>.md` | `applications/<company>-<role>/cover-letter.md` |

Inside `applications/<company>-<role>/`, read what `apply` and `prep` already placed:

| File | Owner | What it is |
|---|---|---|
| `jd.md` | `apply` | Verbatim posting, URL, and capture date. Read it; do not ask again. |
| `fit.md` | `apply` | What the corpus backs, backs thinly, or cannot back. Selection pointers only. |
| `application.md` | `apply` | Event log and contacts in `apply`'s format. Read for thread state. |
| `_inbox/` | `apply` | Raw inbound. Unvetted. Never evidence for a candidate claim: attributed employer context and operational facts only. |
| `interview-prep.md`, `01-…`–`05-…` | `prep` | Study pack for a booked interview. Not this skill's output. |

Open every artifact (baseline, tailored, and `prep` pack files) with [`templates/artifact-frontmatter.md`](templates/artifact-frontmatter.md), or use the shape templates [`templates/resume.md`](templates/resume.md) and [`templates/cover-letter.md`](templates/cover-letter.md). To create a validated skeleton (with `corpus_pin` from `git HEAD`, `jd.md` auto-added for tailored renders, and `_inbox/` or `benchmarks/` rejected in `sources:`), run `python3 "${CLAUDE_PLUGIN_ROOT}/tools/scaffold.py" artifact --kind resume|cover-letter [--application <slug> | --family <slug>]`. Fill slots you know and leave the rest empty; never guess `corpus_pin`. Source no candidate claim from `applications/` (`[CLAIM-SOURCE]`); open the corpus story file instead. If a PDF build globs top-level `*.md`, pass explicit paths for tailored files.

## Deriving the family list

Derive role families on the spot from what `applications/` has targeted and what the corpus can evidence. Report which baseline artifacts exist and which are missing. Never store the family list. Suggest a missing baseline and stop; never create one unasked or retire a role family without the user. On a baseline refresh, show what is in, what is out, and one line of why.

## Résumé entry

`###` role, then `**Company** | dates | location`, then terse verb-led bullets.

- Lead with the strongest evidence for this JD, not chronology.
- Keep one arc per bullet; merge bullets only when it fits the role.
- Put sourced numbers early, within their ceiling.
- Propose what comes out whenever adding a bullet.
- Keep detailed narrative out; save it for interview prep.
- Entry length is the user's call, recorded in `corpus/LESSONS.md`; reopen only if a refresh would exceed their target.

## Cover letter

**Form:** prose, ~300–450 words, never over one page including greeting and sign-off (under ~200 reads as an afterthought). Three or four tight paragraphs, each doing one job. If a build turns single newlines into breaks, keep signature lines on their own lines.

**Structure checklist:**

- **Opening (~3 sentences):** role, why this role, and a thesis tied to the work done on a Wednesday rather than culture boilerplate (the culture register gets a clause, not a beat).
- **Positioning summary (2–3 sentences):** years, domains, contexts, and through-line aimed at this role. A stack gets a clause where the role demands one, never a list.
- **Current-job beat (1–2 sentences):** what the user owns now (or most recently), at what scale, for whom, framed for this role (not a résumé bullet).
- **One story, told fully (3–4 sentences; a marginal second match gets a clause, not a paragraph):** introduce with the claim it proves, pick by honest relevance, position in the posting's lane (leadership vs IC), tell a concrete moment as calls made and measurable outcome rather than scope held (`[HONEST-ATTRIBUTION]`, `[TRUE-VERSION]`). Weave why-them into the evidence so it is true of the user and not the next applicant; real contact earns sentences of its own.
- **Honest gaps:** when a core requirement in the posting hits a gap or ceiling the corpus explicitly records, state it plainly rather than hiding it or stretching past the ceiling, unless a `RENDERING DECISION` or explicit user direction says otherwise. If the corpus is silent, ask or omit it rather than claiming it is absent.
- **Close:** one plain ask, with location, timezone, and availability here and nowhere else. No boilerplate.

**Bans:**

- Never mirror the posting's structure or quote its lines back as bridges.
- Never restate the résumé (no sentence that would work unchanged as a résumé bullet).
- Never use an indefensible framing device.
- Never describe the letter's own structure.

**Baseline (no JD) letter:** lead with the opening tie and positioning summary, one clause per story at most. Tell the user it is a starting draft, not a finished letter, before sending.

## Interview-prep answers

`prep` owns booked interview packs. For ad-hoc single answers, hang corpus prose (setup → beats → outcome → what-it-cost) on STAR as a skeleton (never a filled-in template), keep through-lines as talking points rather than scripts (never as claims to recite), and follow `prep`'s `[NO-SCRIPT]`, `[DEPTH-THREE]`, `[CARRY-MISTAKE]`, and `[SPEND-STORIES]`. See [`../prep/SKILL.md`](../prep/SKILL.md).

## The outbound file

Only when Markdown becomes PDF or DOCX. Visual styling is the user's; text-layer readability is a fact about the reader.

- **Ligatures:** some browser builds map fi/ff/ffi to U+FB00–FB04, breaking keyword matching. Fix with `font-variant-ligatures: none` on the body.
- **List markers:** vector bullets carry no character. Emit real bullets with:

  ```css
  ul { list-style: none; }
  li { text-indent: -13.7px; }
  li::before { content: "\2022"; padding-right: 10px; }
  ```

  Those numbers are calibration for one font size and padding; re-measure if the font changes. Tell the user the bullet renders as a smaller font `•`.
- **Verify extracted text, never by eye:** run `python3 "${CLAUDE_PLUGIN_ROOT}/tools/check_pdf.py" <file.pdf>` (add `--no-bullets` for cover letters, `--max-pages`, `--expect`, or `--previous-hash`) to confirm U+2022 is present, U+FB00–FB04 are absent, expected words appear, page count fits, and the file hash changed after a rebuild. Keep one broken case around to confirm the check still fails.
