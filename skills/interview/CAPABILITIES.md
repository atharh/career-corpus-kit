# Capability files — the rules

Read this whenever you open or update anything under `corpus/capabilities/` (updates as much as first openings). Trigger and feeding rules live in SKILL.md (`[CAPABILITY-FILE]`, `[CAPABILITY-HARVEST]`); skeleton lives in [templates/capability.md](templates/capability.md). To create a new file with validated `covers:` frontmatter, run `python3 "${CLAUDE_PLUGIN_ROOT}/tools/scaffold.py" capability --name "<Tech>" --cover <slug>`.

## Rules specific to capability files

**A capability file owns no facts.** `[OWNS-NO-FACTS]` It is a derived index: every fact cites its owning story file, never restated as this file's own. Hold any new fact with no story home (marked homeless), and push it down into the owning company or project file as soon as placement settles.

**A capability file declares every term it answers for in `covers:`, aliases included.** `[COVERS]` That line is the file's coverage, and nothing else is: matching against a story's `technologies:` is exact (`kubernetes` and `k8s` both go in `covers:` if either could appear), and the filename is only a label. A family file is just a capability file whose `covers:` lists several entries (including terms the user would not claim standalone, bounded by the ceiling). A recorded clean no counts as covered, which is why there is no dismissal list anywhere.

**Every entry carries a depth ceiling, and the file carries the noes.** `[DEPTH-CEILING]` Record how far each claim holds before it breaks (*administered it* vs *my team ran on it*); never flatten depths into uniform confidence. Keep a noes section listing what the user has *not* done with the technology.

**Treat each self-named technology as a candidate claim: ask what actually ran on it before writing it down.** `[LIST-IS-A-QUEUE]` Build entries on what the user did, not self-report lists (the ask-what-it-did move from `[WHO-OWNED-IT]`, pointed at tools).

**A cross-company file finds conflicts a story file can't — hold them, never launder them.** `[CROSS-FILE-CEILINGS]` When an answer collides with a recorded ceiling, block the material and hold the push-down until the owner of that ceiling settles it (`[MARK-DONT-FIX]`).
