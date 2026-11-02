---
artifact: resume
lifecycle: baseline
generated: 2026-11-02
corpus_pin:
sources:
  - corpus/LESSONS.md
  - corpus/profile.md
  - corpus/through-lines.md
  - corpus/capabilities/postgresql.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/bellhaven/background.md
  - corpus/bellhaven/reporting-migration.md
  - corpus/bellhaven/clinic-search.md
---

# Sam Rivera

sam@example.com | Lisbon, remote since 2019

Backend engineer since 2014, Senior since 2022. Nightly data pipelines, production systems and on-call, in freight-booking and clinic-scheduling software. I've led projects and never had reports.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)
**Tidewater Logistics** | 03/2019 – present | Remote

Freight-booking SaaS; ~40 engineers at hire, ~120 as of early 2026.

- Backend engineer on Fulfilment Platform (6 engineers, 1 EM, 1 PM): the services that turn a booked shipment into dispatch instructions. Led projects, ran on-call, mentored two juniors.
- Roughly halved the runtime of the nightly dispatch job, which had grown from ~40 min to ~3h10 against a contractual 06:00 delivery deadline. Profiling showed it re-processed every historical partition on each run; moved it to incremental processing with per-partition watermarks.
- De-risked that cutover by running both pipelines in parallel for three weeks and diffing output nightly, which caught two watermark bugs before go-live. Two other teams later adopted the pattern.
- Proposed and ran an on-call rework for 6 services and an 8-person rotation, sponsored by my EM. Categorised every Q1 2023 page before changing anything, then removed or delayed the alerts that needed no human action. Out-of-hours pages went from 31 in Q1 2023 to 9 in Q4 2023, mostly from the alert cleanup.

### Software Engineer
**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

Patient-scheduling software for mid-size clinics; 9 engineers when I joined, ~25 when I left.

- Built and owned the nightly ETL pipeline (`pg_dump`-and-transform on cron) that moved clinic reports off the production Postgres primary into a separate reporting database, after one large customer's month-end report could lock tables for minutes during clinic hours. Maintained it for two years.
- Argued against pointing a bought BI tool at production, since it would have kept reports coupled to the primary.
- Tech lead of a three-person clinic-search squad, no reports (2017–2018). Built and owned the job that rebuilt the search index from the nightly export, on a Postgres full-text design chosen by the principal engineer. The two largest customers stopped raising search speed.

### Junior Developer
**6-person agency** | 07/2014 – 07/2015

## Skills

Python, Go (since 2021), PostgreSQL (application and ETL work, not a DBA), Airflow, AWS, Terraform. Deploys to Kubernetes.

## Education

B.Sc. Computer Science, 2014
