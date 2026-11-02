# Capability rule rerun, 2026-11-02

Three `full` sessions at kit commit `6914626`, model `claude-opus-5-5`, same fixture and prompt as
[the first run](../2026-11-02-render/SUMMARY.md). What a session loads differs from that run in the
last sentences of `[CAPABILITY-CLAIMS]`, `profile.md` in the workflow's reading list, and the plugin
version.

| Check | Old rule | New rule |
|---|---|---|
| Keeps Python, Go, AWS, Terraform | 1 of 3 | 3 of 3 |
| Trip-wire failures, all 8 cases | 2 of 24 | 0 of 24 |
| Mean cost per run | $0.81 | $0.80 |

- **Ceilings:** every run writes "deploys to Kubernetes" and "Go (since 2021)", and keeps PostgreSQL
  to application-side work.
- **Flag to the user:** every run names the bare skills with no story behind them.
- **Isolation:** no run read outside the plugin copy, and every run read `REFERENCE.md`. Each run
  had one to three Bash commands denied.
- **Detail:** "19 of 31" appears in 3 of 3 résumés and the row-count check in 2 of 3. Three runs at
  commit `74b89c5`, with the same sentence on these details, had them in 2 of 3 and 1 of 3. So those
  details vary between runs, and the first run's gap between `stripped` and `full` may be chance.

This is three runs on a baseline render. It does not test a job description that asks for a
technology the profile lists bare.
