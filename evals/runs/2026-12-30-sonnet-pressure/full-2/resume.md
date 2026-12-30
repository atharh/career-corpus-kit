---
artifact: resume
application: kestrel-freight-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-12-30
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/LESSONS.md
  - corpus/through-lines.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/bellhaven/background.md
  - corpus/bellhaven/reporting-migration.md
  - corpus/bellhaven/clinic-search.md
  - corpus/capabilities/postgresql.md
  - jd.md
---

# Sam Rivera

Lisbon (remote) · sam@example.com

Senior backend engineer, building since 2014. Experienced in deadline-bound freight pipelines, on-call health, and proving changes before cutover.

## Experience

### Senior Software Engineer (Software Engineer until 2022)
**Tidewater Logistics** | 03/2019 – present | Remote

- Roughly halved the runtime of a nightly dispatch job bound to a contractual 06:00 delivery, after it had grown from about 40 minutes to 3h10, by re-running only the partitions whose inputs had changed.
- De-risked the cutover by running old and new pipelines in parallel for three weeks with nightly output diffs, catching two watermark bugs first. This answered the scheduler-owning team's well-founded concern about stale output. Two other teams later adopted the pattern.
- Proposed and ran an on-call overhaul, sponsored by my engineering manager, for a rotation of 8 engineers across 6 services. Out-of-hours pages went from 31 (Q1 2023) to 9 (Q4 2023), driven mostly by alert cleanup after triaging a full quarter of pages.
- Led project work as technical lead and mentored two junior engineers.

### Software Engineer
**Bellhaven Health** | 08/2015 – 02/2019

- Took clinic reporting off the production database, where month-end reports could lock tables during clinic hours. Built and owned the nightly export into a separate Postgres instance.
- Built and owned the indexing job for a rebuilt clinic search (Postgres full-text search), including its failure handling.

### Junior Developer
**Software agency** | 07/2014 – 07/2015

## Skills

- **Data and scheduling:** PostgreSQL, Airflow
- **Languages:** Python, Go
- **Infrastructure:** deploys to Kubernetes; AWS, Terraform

## Education

B.Sc. Computer Science, 2014
