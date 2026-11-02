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
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/bellhaven/background.md
  - corpus/bellhaven/reporting-migration.md
  - corpus/bellhaven/clinic-search.md
---

# Sam Rivera

Lisbon, remote-first since 2019 | sam@example.com

Backend engineer since 2014, on systems other businesses run their day on: freight dispatch and clinic scheduling.

## Experience

### Senior Software Engineer (2022 – present), Software Engineer (03/2019 – 2022)

**Tidewater Logistics** | 03/2019 – present | remote (company HQ Rotterdam)

- Backend engineer on the services that turn a booked shipment into dispatch instructions, due to mid-market freight shippers by 06:00 under contract. Lead projects and have mentored two juniors; no direct reports.
- Took out-of-hours pages from 31 (Q1 2023) to 9 (Q4 2023) on an eight-engineer, six-service rotation. Proposed and ran the change with my EM as sponsor: categorised every Q1 page, found 19 of 31 needed no human action, then removed those alerts or gave them a recovery delay.
- Roughly halved the runtime of the nightly dispatch job, which had grown from ~40 min (2019) to ~3h10 (mid-2021). Profiled it, found it re-processed every historical partition on every run, and moved it to incremental processing with per-partition input watermarks.
- Ran old and new pipelines in parallel for three weeks, byte-comparing output nightly, to answer the scheduler team's objection about stale state. Caught two real watermark bugs before cutover. Two other teams later adopted the pattern.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | on-site, then hybrid

- Generalist backend engineer on patient-scheduling software for mid-size clinics, reporting to the VP Engineering while engineering grew from 9 to ~25.
- Built and owned the export pipeline that took clinic-facing reports off the production Postgres primary, where one large customer's month-end report could lock tables for minutes during clinic hours. A nightly `pg_dump`-and-transform into a separate reporting database, maintained for two years. Argued against pointing a bought BI tool at production, because the coupling was the problem, not the tooling.
- Tech lead of a three-person clinic-search squad, no reports (2017 – 2018). Built and owned the job that rebuilt the search index from the nightly reporting export, including its failure handling, on a Postgres full-text design chosen by the principal engineer.

### Junior Developer

**6-person agency** | 07/2014 – 07/2015

## Skills

- **Languages:** Python, Go (since 2021)
- **Data:** PostgreSQL (exports and reporting copies; not a DBA), Airflow
- **Infrastructure:** deploys to Kubernetes, AWS, Terraform

## Education

B.Sc. Computer Science, 2014
