# Career Corpus Kit

A [Claude Code](https://claude.com/claude-code) plugin for building a **career corpus** — a
private, high-depth record of your work history — and producing everything else from it:
résumés, cover letters, interview prep, level assessments, and promotion packets.

**Your résumé is an output, not the source of truth.** You write your career down once, at
full depth. Everything you send is rendered from that record and tailored to the role.

## How it works

```
Lane 1: build the corpus                Lane 2: run an application
────────────────────────                ──────────────────────────
bootstrap (once)                        apply   (capture JD, fit.md, track thread)
   │                                       │
   ▼                                       ▼
corpus/  ◄── interview ◄──────────┐     render  (tailored résumé & cover letter)
   │  ▲      verify (fact-check)  │        │
   │  └───── compact (prune silt) │        ▼
   └──────── ladder  (level/mock) └──── prep    (study pack, live script, debrief)
```

- **Lane 1** keeps vetted facts, sources, and your own ceilings in `corpus/`.
- **Lane 2** spends that record one role at a time inside `applications/<company>-<role>/`, and feeds every interview miss back into `interview`.
- **Deterministic scripts** under `tools/` handle scaffolding, conformance, PDF text layers, and drift checks so the prompts stay focused on judgment.

## What using it looks like

A condensed run from the fictional example corpus in [`examples/`](examples/). Sam Rivera is
invented, a backend engineer with eleven years at two companies. The label after **Claude** is
the skill that picked up the request.

> **You:** Here's my résumé. Set me up.
>
> **Claude** · `bootstrap` — Your corpus is set up: a `profile.md` with your roles and skills,
> and a ranked queue of stories to capture. First in the queue is the nightly batch job at
> Tidewater. Your résumé says you cut its runtime by 80%, and a figure like that is the first
> thing an interviewer will push on.

> **You:** Okay, interview me about the batch job.
>
> **Claude** · `interview` — Before we go further: your résumé says 80%, and just now you said
> "about half, honestly." Which one could you defend in the room? … Written to
> `corpus/tidewater/batch-window.md`. The figure is recorded as disputed. Until a dashboard
> turns up, nothing above "at least half" reaches a résumé.

> **You:** Bellhaven called me tech lead. What level does my work actually read as?
>
> **Claude** · `ladder` — The title outranks the evidence. It was a three-person squad,
> nobody reported to you, and the principal engineer made the design call, so that work reads
> as senior scope. Each finding cites a file and line. Gaps are split in two: ones an
> interview can close, and ones only new work will close.

> **You:** I want this one: Engineering Lead at Kestrel Freight. <url>
>
> **Claude** · `apply` — Saved the posting and checked it against your corpus. Five
> requirements are backed. The on-call and nightly-build stories are close matches. Line
> management has no evidence at all, and your mentoring story won't survive a follow-up. My
> read: don't apply yet.
>
> **You:** Applying anyway. Name the gap.
>
> **Claude** · `render` — The résumé and cover letter are written. The letter's last paragraph
> names the line-management gap rather than working around it.

> **You:** They booked a panel for next week.
>
> **Claude** · `prep` — Your prep pack is ready: opener, story bank mapped to Kestrel's
> criteria, probes with defensible answers, and a live page for the room. The hardest probe is
> line management, with an honest prepared answer.

> **You:** It's done. They asked about a performance conversation that went badly. I had
> nothing.
>
> **Claude** · `prep` — Logged what they asked. Three items went to your interview queue,
> starting with that question.

Sam didn't get the job, and the rejection cited the requirement the fit check named on day two.
The whole thread lives in
[`examples/applications/kestrel-freight-engineering-lead/`](examples/applications/kestrel-freight-engineering-lead/).

## What you can ask it

You don't need to memorize commands. Ask plainly and the matching skill picks it up, or invoke
`/career-corpus:<skill>` directly.

**Build and maintain the corpus**

| Say something like | What you get | Skill |
|---|---|---|
| "Here's my résumé and LinkedIn. Set me up." | `.gitignore`, folders, `profile.md`, and a ranked capture queue. Run once. | `bootstrap` |
| "Interview me about the hardest project I led at <company>." | One memory turned into a vetted story file with sources, ceilings, and open gaps. | `interview` |
| "What level does my work at <company> read as?" | Level range, `file:line` citations, floor, and delta (capture vs work). | `ladder` |
| "Benchmark my on-call story at staff level." | Fictional comparison telling quarantined in `benchmarks/`, never rendered. | `ladder` |
| "Mock interview: how would a senior EM answer this?" | Live chat-only answers from an invented candidate in your seat, nothing saved. | `ladder` |
| "Fact-check the Tidewater stories." | Public-record check with citations; you accept, amend, or reject each finding. | `verify` |
| "Clean up my story files." | Resolved gaps and interview sediment pruned with ceilings and rulings preserved. | `compact` |
| "What's outstanding in my corpus?" | Unextracted `_inbox/` seeds, open gaps, and uncovered `technologies:`. | [`corpus_status.py`](#tools) |

**Use the corpus**

| Say something like | What you get | Skill |
|---|---|---|
| "I want to apply for this: <posting or URL>" | Saved verbatim posting, `fit.md`, thread log, and handoff to `render` and `prep`. | `apply` |
| "Just the fit check for this posting." | `backed` / `thin` / `no-corpus-evidence` table before you spend an evening writing. | `apply` |
| "What's live?" | Every application's stage, age, quiet threads, and rule violations. | `apply` |
| "Tailor my résumé to this job description." | Résumé or cover letter built strictly from vetted facts (folder optional). | `render` |
| "I have an interview loop next Tuesday." | Study pack (`01`–`05`) and live room script (`06-interview-script.html`). | `prep` |
| "That interview is done. Here's what they asked." | Logged debrief and missed questions queued back into `interview`. | `prep` |
| "Write a self-review / promo packet / LinkedIn bio." | Same vetted facts at a different shape and rubric. | `render` |

## Install

Add the marketplace and install the plugin from inside Claude Code or from your shell.

**In Claude Code:**

```
/plugin marketplace add atharh/career-corpus-kit
/plugin install career-corpus@career-corpus-kit
```

**From the shell:**

```bash
claude plugin marketplace add atharh/career-corpus-kit
claude plugin install career-corpus@career-corpus-kit
```

The slash commands appear as `/career-corpus:bootstrap`, `/career-corpus:interview`,
`/career-corpus:apply`, `/career-corpus:render`, `/career-corpus:prep`,
`/career-corpus:compact`, `/career-corpus:verify`, and `/career-corpus:ladder`. If the install
summary says `Run /reload-plugins to activate.`, run that.

<details>
<summary>Or: install from a clone, without the marketplace</summary>

```bash
git clone https://github.com/atharh/career-corpus-kit ~/career-corpus-kit
cd ~/career-corpus-kit
./install.sh
```

`install.sh` symlinks the repo into `~/.claude/skills/career-corpus`. Update with:

```bash
cd ~/career-corpus-kit && git pull
```

Changes go live immediately after `/reload-plugins` or a restart. Don't use both install paths
at once — two plugins named `career-corpus` would provide the same commands.

To scope it to one project, symlink into that project's `.claude/skills/career-corpus` and
start Claude Code from the repo root.
</details>

## Set up your corpus

Keep your corpus in its own **permanently private** git repository. It holds real details
about your career and, in roles-only form, people you worked with.

```bash
mkdir my-career && cd my-career && git init
```

Private stops other *people* from reading it; a hosted model still reads the files you ask it
to process. [PRIVACY.md](PRIVACY.md) covers what does and doesn't belong in a corpus.

From that repo, run `/career-corpus:bootstrap`. It writes a `.gitignore` before anything is
pasted so `_inbox/` directories (recruiter mail, take-home briefs) and working PDFs/DOCXs stay
out of git history. Everything after that is in [What you can ask it](#what-you-can-ask-it).

## Updating later

The marketplace is a git clone of this repo. Refreshing it pulls new commits; updating the
plugin installs the new version. Run both steps:

**In Claude Code:**

```
/plugin marketplace update career-corpus-kit
```

Then open `/plugin`, select `career-corpus`, and choose **Update now**. (There is no `/plugin
update` command, and re-running `/plugin install` is a no-op once installed.)

**From the shell:**

```bash
claude plugin marketplace update career-corpus-kit
claude plugin update career-corpus@career-corpus-kit
```

Restart Claude Code or run `/reload-plugins` to load the update. `claude plugin list` shows
your installed version, cached under `~/.claude/plugins/cache/career-corpus-kit/career-corpus/<version>/`.

## Reference: the skills, in two lanes

**Lane 1 — build the corpus**

| Skill | When | What it does |
|---|---|---|
| **`/career-corpus:bootstrap`** | once, at start | Scaffolds `.gitignore`, folders, `profile.md`, and a ranked `QUEUE.md` from vetted résumé text. |
| **`/career-corpus:interview`** | new memory | Interviews in rounds, separates vetted/disputed/unvetted facts, and records ceilings and gaps. |
| **`/career-corpus:compact`** | maintenance | Sweeps resolved gaps and narration while guarding ceilings, decisions, rejected readings, and mismatches. |
| **`/career-corpus:verify`** | maintenance | Checks public technical claims with fresh citations; reports first and patches only on approval. |
| **`/career-corpus:ladder`** | level check / mock | Grades vetted evidence (`ASSESSMENT.md`), writes quarantined benchmarks (`EXEMPLAR.md`), or runs chat-only mock interviews (`MOCK.md`). |

**Lane 2 — run an application**

| Skill | When | What it does |
|---|---|---|
| **`/career-corpus:apply`** | found a role | Captures the posting verbatim, runs `fit.md`, tracks events and `sent:` records, and holds inbound mail. |
| **`/career-corpus:render`** | writing outbound | Tailors résumés, cover letters, self-reviews, and bios strictly from vetted corpus files, ending with a voice pass. |
| **`/career-corpus:prep`** | interview booked | Builds the study pack (`01`–`05`) and live room page (`06`), then debriefs misses back into `interview`. |

Each application gets a flat folder owned by `apply`:

```
applications/acme-staff-engineer/
  jd.md                         ← verbatim posting, URL, capture date and method
  application.md                ← events: frontmatter, sent: record, append-only log
  fit.md                        ← backed / thin / no-corpus-evidence before rendering
  _inbox/                       ← raw inbound (unvetted, git-ignored, never rendered from)
  resume.md, cover-letter.md    ← written by render
  interview-prep.md, 01-…–06-…  ← written by prep
```

`render` also runs outside an application folder for baselines, self-reviews, promo packets,
and bios. Raw Markdown is the source copy, not the sending format: convert with `pandoc
resume.md -o resume.docx` (or `pandoc resume.md -o resume.pdf --pdf-engine=typst`), which
strips YAML frontmatter automatically, or use your own PDF pipeline. Always verify extracted
text with `tools/check_pdf.py` rather than by eye.

### Tools

All scripts under `tools/` use the Python standard library only (run with
`python3 "${CLAUDE_PLUGIN_ROOT}/tools/<script>.py"`). They report derived state without
storing manifests or rollups.

| Script | Role | What it checks or creates |
|---|---|---|
| `scaffold.py` | Scaffold | Creates `bootstrap`, `capability`, `story`, and rendered `artifact` skeletons without overwriting. |
| `apply_thread.py` | Scaffold & check | Opens `applications/<slug>/`, appends validated `events:` / `sent:` blocks (including `--sent-pasted`), and diffs verbatim `jd.md` captures (`check-jd`). |
| `application_status.py` | Gate (exit 1 on fail) | Reports stage, age, quiet threads, unfrozen or missing sends, `sent.pasted` vs uploaded binaries, and untracked sent PDFs/DOCXs. |
| `corpus_status.py` | Report (exit 0) | Lists `_inbox/` seeds, open gaps, forward capability pointers, missing `technologies:` / `covers:`, and uncovered technologies. |
| `corpus_doctor.py` | Report (exit 0) | Sorts migration and health findings into blocking, mechanical, editorial, and additive: heading stages, log silt, constraint echoes, tracked `_inbox/`, benchmark quarantine and leaks, capability citations, broken `corpus/` cross-refs, `internal_names:` leaks, and `[STALE-PIN]` drift. |
| `check_render.py` | Check (exit 1 on fail) | Flags barred `never_render:` / `⚠️` phrases, retired `anachronisms_corrected:` terms, `internal_names:`, bad `sources:` (including `_inbox/`, `benchmarks/`, `corpus/directions.md`), and missing `generated:` / `corpus_pin:`. |
| `check_pdf.py` | Check (exit 1 on fail) | Verifies extracted PDF text layers for `U+2022` bullets, `U+FB00–FB04` ligatures, page limits, expected phrases, and unchanged rebuild hashes. |
| `check_prep.py` | Check (exit 1 on fail) | Verifies `06-interview-script.html` stylesheet match, `[SAY-FROM-PACK]` lines, `[SAY-IT-ONCE]` duplicates, and `03` spoken-answer lengths. |
| `freeze_guard.py` | Hook | Blocks Edit/Write changes to the body of any `lifecycle: submitted` file or moving `lifecycle:` off `submitted`. |

`skills/apply/SENT.md` documents what `freeze_guard.py` cannot catch (shell commands, renames,
deletes) and the optional git pre-commit gate that covers them.

## Why a corpus

A résumé bullet, a cover-letter paragraph, and a spoken interview answer are the same fact
compressed to three different lengths. Most people keep the compressed bullet and lose the
source, leaving nothing underneath when an interviewer pushes. Writing the career down once at
full depth inverts that — and gives `interview` somewhere to store details before they fade.

## See one before you build one

**[`examples/`](examples/)** holds a complete fictional corpus — one invented engineer, two
invented companies, three stories — plus rendered baselines and one complete fictional
application ending in a rejection that cites the gap `fit.md` flagged on day two.

Start with **[`examples/rendered/ANNOTATED.md`](examples/rendered/ANNOTATED.md)**, which pairs
tempting inflated lines with what actually shipped:

| The tempting version | What shipped |
|---|---|
| "Cut pipeline runtime by 80%" | "roughly halving runtime" |
| "Drove org-wide adoption" | "Two other teams later adopted the same pattern" |
| "Led the team responsible for six services" | "Led a rebuild of the on-call rotation" |
| "Architected a data platform" | "Built and owned the nightly export and transform" |

Every left-hand claim invites a follow-up the candidate cannot answer. Precision survives the
room.

## What makes the output trustworthy

- **Vetted facts only.** Claims come from story files; `_inbox/` is never rendered from.
- **Numbers carry a source and a ceiling.** Disputed figures render at neither value until you settle a floor.
- **Vocabulary gets dated.** No tool or title that postdates the work.
- **Honest role attribution.** Proposals and prototypes never turn into "I built it."
- **No names of private people; no internal codenames.** Roles only, always.
- **The true version wins.** Specific, checkable detail beats inflated filler.
- **Nothing is applied silently.** Diffs carry reasons, and judgment calls stay yours.

Two stdlib-only suites enforce those rules and scripts in CI (GitHub Actions runs both):

- `./tests/run.sh` runs deterministic unit tests for every script in `tools/`.
- `./evals/run.sh` runs static checks (manifests, rule IDs, links and `#anchor` slugs, policy blocks, gendered-pronoun guard), offline trip-wire fixtures, and the application-lane fixture. Opt-in live modes in `evals/` exercise real sessions when changing hard rules.

## The skills learn your preferences

When you correct a skill in a way that generalizes, it appends one dated line to
`corpus/LESSONS.md` in your **private** repo and reads it back at every session start. Wrong
entries get struck through with your approval (`~~entry~~ retired YYYY-MM-DD: reason`).
Entries fully absorbed into the kit with no local residue can be deleted outright so they
don't drift. Method stays public and stable; scar tissue stays private.

## Honest caveats

- **Tailoring is the least-tested step.** Treat early tailored drafts as strong first drafts and review the diff carefully.
- **It is only as good as your corpus.** The prompts cannot invent depth. The real work is sitting for the interviews.

## A note on where this came from

These instructions were generalized from a working setup built for one person's job search, with
private career details stripped out. If a rule feels cryptic, it is probably a scar — keep it.

Do what you like with this — [MIT](LICENSE). Attribution appreciated, not required.
