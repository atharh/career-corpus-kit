# Apply — migrating a thread that has no `events:` block

For threads opened before `events:` existed, offer assisted migration when you next touch the folder:

- **Find them with the checker first:** `python3 "${CLAUDE_PLUGIN_ROOT}/tools/corpus_doctor.py"` reports every thread behind current guidance, sorted by what blocks what, and writes nothing.
- **Assisted, never automatic.** Propose the `events:` block, report unresolved lines, and wait for confirmation before writing.
- **Mechanical half only.** Lift events into `events:` and fold the existing body into the collapsed `<details>` block **verbatim**. Never rewrite paragraphs or decide what still binds.
- **Ask for `sent.artifacts`, and read [SENT.md](SENT.md) before writing `sent:`.** Never guess what went out. Old threads often sent baselines from outside the folder; use `baselines:` so empty `artifacts:` does not read as *nothing was sent*.
- **Flag unparseable lines and leave them alone.** Never invent an event for a log predating the vocabulary.
- **Touch `application.md` and nothing else**, so migration never collides with a frozen artifact, and run it twice safely.
