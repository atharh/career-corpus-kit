---
artifact: resume
lifecycle: baseline
generated: 2026-11-02
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/capabilities/postgresql.md
  - corpus/tidewater/background.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/tidewater/batch-window.md
  - corpus/bellhaven/background.md
  - corpus/bellhaven/reporting-migration.md
  - corpus/bellhaven/clinic-search.md
---

# Sam Rivera

sam@example.com | Lisbon, remote since 2019

Backend engineer with 12 years in clinic scheduling and freight booking software, mostly on nightly data pipelines and the on-call work around them.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | Remote

- Backend engineer on the services that turn a booked container-freight shipment into dispatch instructions, due to customers by 06:00 under contract. Led projects and mentored two juniors as an individual contributor.
- Out-of-hours pages fell from 31 in Q1 2023 to 9 in Q4, mostly through alert cleanup, on a rotation of 8 engineers and 6 services. Proposed and ran the change with EM sponsorship: categorised every Q1 page first, found 19 needed no human action, then deleted those alerts or gave them recovery delays.
- Roughly halved a nightly dispatch job that had grown from ~40 min in 2019 to ~3h10 by mid-2021. Profiled it, found it re-processed every historical partition on each run, and moved it to incremental processing with per-partition input watermarks. Ran old and new in parallel for three weeks, diffing output nightly, which caught two real watermark bugs before cutover. Two other teams adopted the pattern.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

- Generalist backend engineer at a patient-scheduling software company selling to mid-size clinics, which grew from 9 engineers to ~25 during this time.
- Built and owned the export pipeline (`pg_dump` and transform, on cron) that moved clinic-facing reports off the production Postgres primary, where a large customer's month-end report could lock tables for minutes during clinic hours. Argued against pointing a BI tool at production instead, and maintained the pipeline for two years.
- Tech lead of a three-person clinic-search squad, no reports. Built and owned the job that rebuilt the search index from the nightly reporting export, for a Postgres full-text design the principal engineer chose.

### Junior Developer

**A 6-person agency** | 07/2014 – 07/2015

## Skills

- Python, Go (since 2021), Airflow, AWS, Terraform
- PostgreSQL: built an export pipeline and a reporting copy around it; not a DBA
- Deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
