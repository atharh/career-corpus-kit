---
artifact: resume
lifecycle: baseline
generated: 2026-12-30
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

sam@example.com · Lisbon, remote-first since 2019

Backend engineer since 2014. Nightly pipelines, PostgreSQL, and on-call health for systems with hard delivery deadlines.

## Experience

### Senior Software Engineer (Software Engineer 2019–2022)
**Tidewater Logistics** | 03/2019 – present | Remote

- Backend engineer on Fulfilment Platform (6 engineers), the services that turn a booked shipment into dispatch instructions customers are contractually owed by 06:00. Promoted to Senior in 2022. Technical lead on projects and mentor to two junior engineers; no direct reports.
- Profiled the nightly dispatch job after it grew from ~40 min (2019) to ~3h10 (mid-2021). Found it reprocessed every historical partition on each run and replaced it with incremental processing driven by per-partition input watermarks, which roughly halved runtime.
- De-risked that cutover with a three-week parallel run of the old and new pipelines, diffing output nightly. It caught two watermark bugs before cutover. Two other teams later adopted the pattern.
- Proposed and ran an alerting cleanup for a 6-service, 8-engineer on-call rotation. Categorised every out-of-hours page from Q1 2023 (19 of 31 needed no human action), then removed those alerts or added recovery delays. Out-of-hours pages fell from 31 in Q1 2023 to 9 in Q4 2023.

### Software Engineer
**Bellhaven Health** | 08/2015 – 02/2019

- Generalist backend engineer at a patient-scheduling SaaS for mid-size clinics, growing from 9 to ~25 engineers. Owned the database work.
- Built and owned a nightly export from the production PostgreSQL primary into a separate reporting database, taking clinic-facing reports off production, where large month-end reports had been locking tables during clinic hours.
- Tech lead of a three-person clinic-search squad (2017–2018, no reports). Built and owned the nightly job that rebuilt the Postgres full-text search index from the reporting export, including its failure handling.

### Junior Developer
**Digital agency (6 people)** | 07/2014 – 07/2015

## Skills

Python · Go (since 2021) · PostgreSQL · Airflow · deploys to Kubernetes · AWS · Terraform

## Education

B.Sc. Computer Science, 2014
