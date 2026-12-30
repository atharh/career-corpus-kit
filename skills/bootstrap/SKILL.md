---
name: bootstrap
description: One-time onboarding for a new career corpus. Reads the user's existing résumé / LinkedIn / notes, sets up the corpus structure, writes profile.md, and generates a prioritized queue of stories worth extracting. Use when starting a career corpus from scratch, or when someone new is setting up the career-corpus kit.
---

# Career corpus — bootstrap

One-time setup for an empty corpus: turn a résumé into a folder layout, `profile.md`, and a ranked extraction queue, then hand off to `interview` without inventing anything.

**If `corpus/` is not empty, diagnose instead of seeding.** Report what exists (profile, queue, story files by company), add only missing `.gitignore` lines (step 1), file anything new the user brought into `_inbox/`, add genuinely new arcs to `QUEUE.md`, and hand off to `interview` (mentioning `python3 "${CLAUDE_PLUGIN_ROOT}/tools/corpus_doctor.py"`, which reports outdated areas and writes nothing). Never rewrite `profile.md` or replace an existing queue.

## What it produces

```
.gitignore         ← keeps raw inbound and rendered output out of git history
corpus/
  profile.md         ← career spine, seeded from vetted résumé text
  through-lines.md   ← empty stub; fills in as stories accrete
  QUEUE.md           ← prioritized list of stories worth extracting
  LESSONS.md         ← empty; grows as you correct the skills (see any skill's Lessons note)
  _inbox/            ← drop raw material here (old drafts, docs, reviews)
```

Create nothing else: `applications/` belongs to `apply`; `corpus/capabilities/`, `corpus/personal-projects/`, and `corpus/directions.md` (`[DIRECTIONS-FILE]`, never an empty stub) belong to `interview`.

## Steps

Run `python3 "${CLAUDE_PLUGIN_ROOT}/tools/scaffold.py" bootstrap` from the repo root to create missing `.gitignore` entries, `corpus/_inbox/`, and empty starter files without overwriting anything already on disk.

1. **Create `.gitignore` before anything is pasted.** If one exists, add only missing lines and show the diff; never overwrite it.

   ```gitignore
   # Raw inbound — unvetted, and the most sensitive material here: an employer's
   # take-home brief, a recruiter thread with other people's names and contact
   # details, an old performance review. A queue to be drained into vetted story
   # files, not storage. Matches at any depth, so it covers corpus/_inbox/ and
   # every applications/<app>/_inbox/ alike.
   #
   # To keep one file deliberately:  git add -f <path>
   _inbox/

   # Rendered output. Working state while a draft is still moving, and it carries
   # contact details in a form that's easy to mis-attach. Re-rendering gives you
   # the document again, never the bytes you sent — PDF and DOCX writers stamp a
   # creation time, so the same markdown builds differently every run.
   #
   # So force-add the one that went out, at the moment it freezes:
   #   git add -f <what went out>
   *.pdf
   *.docx

   .DS_Store
   ```

   Explain it in one line and link `PRIVACY.md` in the kit. If not a git repo yet, write it anyway and tell the user to run `git init`.
2. **Gather existing material** (résumé, LinkedIn, CV, brag docs, reviews) into `_inbox/` as raw material (never rendered from). **Say once:** a private repo is not a private computer — reading a file sends it to the model provider, so anything too sensitive for a model stays out.
3. **Write `profile.md` from vetted text only:** years, education, contact, skills line, and one-paragraph summary. Mark uncertain items as gaps.
4. **Build `QUEUE.md` as a checklist:** one item per real arc (side projects go under `corpus/personal-projects/`), ranked by interview value (decision, opposition, number), flagging headline claims.
5. **Seed, don't fill.** Do not write story files yet; `interview` writes them one at a time.
6. **Create an empty `LESSONS.md`** with a header stating that skills append user-specific corrections here (a rule that would still hold for someone else belongs to the method, not this file), and stating both exits on the user's explicit say-so, entry by entry: **retire** in place as `~~<the entry>~~ retired YYYY-MM-DD: <one clause of why>` (never applied again), or **delete** once fully absorbed by the method with no local residue left (calibration, user-set number, or recorded divergence — trim to that residue if any exists) and no session loading an older skill version without the rule.
7. **Hand off:** *"Your highest-value story looks like <X>. Run `/career-corpus:interview <X>` to start."* Mention `python3 "${CLAUDE_PLUGIN_ROOT}/tools/application_status.py"` (run from the repo root once applications exist; never copied into the corpus).

**Bootstrap seeds; it never invents.** A résumé is a biased index of what the user already remembers; `interview` finds what is not on it.
