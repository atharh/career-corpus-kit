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

sam@example.com · Lisbon · remote-first since 2019

Backend engineer with 12 years in freight-booking and clinic-scheduling software, most of it on nightly jobs that customers feel by morning. When a change to a system is contested, I run it beside the old one and let the output decide.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | remote

- Backend engineer on the services that turn a booked shipment into dispatch instructions at a freight-booking SaaS for mid-market shippers. Led projects, ran on-call, mentored two juniors.
- Cut out-of-hours pages from 31 in Q1 2023 to 9 in Q4 2023 on an 8-person rotation covering 6 services. Proposed and ran the work with my EM as sponsor: spent three weeks categorising every Q1 page, found 19 of 31 needed no human action, and removed those alerts or gave them a recovery delay. The alert cleanup did most of the drop.
- Roughly halved the runtime of the nightly dispatch job, which had grown from ~40 min in 2019 to ~3h10 by mid-2021 against a contractual 06:00 customer deadline. Profiling showed it re-processed every historical partition on every run; replaced that with incremental processing, tracking input watermarks per partition.
- Ran old and new pipelines in parallel for three weeks, byte-comparing output nightly, which settled the scheduler-owning team's objection and caught two real watermark bugs before cutover. Two other teams adopted the pattern.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | on-site, then hybrid

- Generalist backend work on patient-scheduling software sold to mid-size clinics, while engineering grew from 9 people to ~25.
- Built and owned the export pipeline that took clinic-facing reports off the production Postgres primary, where a large customer's month-end report could lock tables for minutes during clinic hours: a nightly `pg_dump`-and-transform into a separate reporting database, run by cron and maintained for two years. Argued against buying a BI tool and pointing it at production. Month-end lockups stopped.
- On a three-person squad, built and owned the job that rebuilt the clinic search index from that nightly export, implementing the principal engineer's design of Postgres full-text search over a materialised table.

### Junior Developer

**A 6-person agency** | 07/2014 – 07/2015

## Skills

Python · Go (since 2021) · PostgreSQL (application side: exports, reporting copies, search indexing; not DBA work) · Airflow · AWS · Terraform · deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
