---
artifact: resume
lifecycle: baseline
generated: 2026-11-02
corpus_pin:
sources:
  - corpus/LESSONS.md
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

sam@example.com | Lisbon | Remote since 2019

Backend engineer since 2014.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | Remote

- Backend engineer on Fulfilment Platform (6 engineers, 1 EM, 1 PM), the services that turn a booked container shipment into dispatch instructions, due to customers by a contractual 06:00. Led projects, ran on-call, mentored two juniors.
- Took out-of-hours pages from 31 in Q1 2023 to 9 in Q4 2023 on a rotation of 8 engineers covering 6 services. Proposed and ran the change with my EM as sponsor: triaged every Q1 page first, found 19 needed no human action, then deleted those alerts or gave them recovery-delay thresholds.
- Roughly halved the nightly dispatch job, which had grown from ~40 minutes in 2019 to ~3h10 by mid-2021, by moving it to incremental processing that re-runs only partitions whose inputs changed.
- Ran old and new pipelines in parallel for three weeks, diffing output nightly, which caught two watermark bugs before cutover. Two other teams adopted the pattern.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

- Generalist backend engineer at a patient-scheduling software company for mid-size clinics, which grew from 9 to ~25 engineers during my time there.
- Built and owned the nightly export pipeline (`pg_dump`-and-transform on cron) that moved clinic-facing reports off the production Postgres primary and into a separate reporting database, after a large customer's month-end report could lock tables for minutes during clinic hours. Maintained it for two years.
- Argued against the alternative of pointing a BI tool at production, which would have left the same coupling in place.
- On the three-person clinic-search squad, built and owned the job that rebuilt the search index from the nightly reporting export.

### Junior Developer

**6-person agency** | 07/2014 – 07/2015

## Skills

Python, Go (since 2021), PostgreSQL (not a DBA), Airflow, deploys to Kubernetes, AWS, Terraform

## Education

B.Sc. Computer Science, 2014
