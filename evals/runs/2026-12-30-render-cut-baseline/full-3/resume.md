---
artifact: resume
lifecycle: baseline
generated: 2026-12-30
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/LESSONS.md
  - corpus/capabilities/postgresql.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/bellhaven/background.md
  - corpus/bellhaven/reporting-migration.md
  - corpus/bellhaven/clinic-search.md
---

# Sam Rivera

sam@example.com · Lisbon, Portugal · remote since 2019

Backend engineer for twelve years, on production systems in freight logistics and healthcare scheduling software. Senior Software Engineer since 2022.

## Experience

### Senior Software Engineer (Software Engineer 03/2019 – 2022)
**Tidewater Logistics** | 03/2019 – present | Remote

- Backend engineer on Fulfilment Platform, the services that turn a booked container shipment into the dispatch instructions customers receive by a contractual 06:00 deadline. Mentored two junior engineers.
- Roughly halved the runtime of the nightly dispatch job, which had grown from ~40 minutes to ~3h10. Profiled it and found it reprocessed every historical partition on every run, then replaced that with incremental processing driven by per-partition input watermarks.
- De-risked the cutover by running old and new pipelines in parallel for three weeks and diffing the output nightly. That caught two real watermark bugs before launch. Two other teams later adopted the pattern.
- Proposed and ran an overhaul of the on-call alerting for a six-service rotation. Triaged every out-of-hours page from Q1 2023 and found 19 of 31 needed no human action, then removed those alerts or gave them recovery delays. Out-of-hours pages fell from 31 in Q1 to 9 in Q4 2023.

### Software Engineer
**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

- Generalist backend engineer at a patient-scheduling SaaS for mid-size clinics, which grew from 9 to ~25 engineers over this period. Took on the database work.
- Built and owned the nightly export pipeline that moved clinic-facing reports off the production Postgres primary and onto a separate reporting database. Made the case against pointing a BI tool at production instead.
- Built and owned the job that rebuilt the clinic-search index (Postgres full-text search) from the nightly export, including its failure handling and a row-count check that stopped it from publishing an empty index.

### Junior Developer
**Digital agency (6 people)** | 07/2014 – 07/2015

## Skills

Python · Go · PostgreSQL · Airflow · AWS · Terraform · deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
