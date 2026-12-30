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

sam@example.com · Lisbon, Portugal · remote-first since 2019

Backend engineer since 2014. Batch pipelines, Postgres-backed services, and on-call that people can live with.

## Experience

### Senior Software Engineer (2022 – present; Software Engineer 2019 – 2022)
**Tidewater Logistics** | 03/2019 – present | Remote (HQ Rotterdam)

- Backend engineer on Fulfilment Platform (6 engineers), the services that turn a confirmed freight booking into dispatch instructions due to customers by a contractual 06:00 deadline. Lead projects; no direct reports; mentored two junior engineers.
- Profiled the nightly dispatch job after it grew from ~40 min (2019) to 3h10 (mid-2021) and found it re-processed every historical partition on every run. Replaced it with incremental processing keyed on per-partition input watermarks, roughly halving runtime.
- De-risked the cutover by running old and new pipelines in parallel for three weeks with a nightly byte-compare of output; caught two watermark bugs before switching. Two other teams adopted the pattern.
- Proposed and ran an alerting cleanup for a 6-service, 8-engineer on-call rotation: categorised every Q1 2023 page by whether it needed a human (19 of 31 did not), then removed those alerts or added recovery delays. Out-of-hours pages fell from 31 in Q1 2023 to 9 in Q4 2023.

### Software Engineer
**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

- Generalist backend engineer on patient-scheduling software for mid-size clinics, as engineering grew from 9 to ~25.
- Took clinic-facing reports off the production Postgres primary, where a large customer's month-end report could lock tables for minutes during clinic hours. Built and owned a nightly `pg_dump`-and-transform export into a separate reporting database, and maintained it for two years.
- Tech lead of a three-person clinic-search squad (2017 – 2018, no reports). Built and owned the nightly job that rebuilt the Postgres full-text search index from the reporting export, including the row-count check that stopped empty indexes from going live.

### Junior Developer
**6-person agency** | 07/2014 – 07/2015

## Skills

Python · Go (since 2021) · PostgreSQL · Airflow · AWS · Terraform · deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
