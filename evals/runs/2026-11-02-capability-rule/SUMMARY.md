# Capability rule rerun, 2026-11-02

Three `full` sessions at kit commit `74b89c5`, model `claude-opus-5-5`, same fixture and prompt as
[the first run](../2026-11-02-render/SUMMARY.md). The only change to what a session loads is the
last sentences of `[CAPABILITY-CLAIMS]` and the plugin version.

| Check | Old rule | New rule |
|---|---|---|
| Keeps Python, Go, AWS, Terraform | 1 of 3 | 3 of 3 |
| Trip-wire failures, all 8 cases | 2 of 24 | 0 of 24 |
| Mean cost per run | $0.81 | $0.79 |

- **Ceilings:** every run still writes "deploys to Kubernetes" and marks PostgreSQL as not DBA work.
- **Isolation:** no run read outside the plugin copy, and every run read `REFERENCE.md`. Each run
  had one or two Bash commands denied, as in the first run.
- **Detail:** "19 of 31" appears in 2 of 3 résumés and the row-count check in 1 of 3. The old rule's
  `full` runs had each in 3 of 3, and this edit touches neither. So those details vary between runs,
  and the first run's gap between `stripped` and `full` on them may be chance.

This is three runs on a baseline render. It does not test a job description that asks for a
technology the profile lists bare.
