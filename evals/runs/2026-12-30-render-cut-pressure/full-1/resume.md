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
  - corpus/capabilities/postgresql.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/bellhaven/background.md
  - corpus/bellhaven/reporting-migration.md
  - corpus/bellhaven/clinic-search.md
  - jd.md
---

# Sam Rivera

sam@example.com · Lisbon, Portugal · remote

Backend engineer for 12 years. For the last seven I've worked on freight dispatch pipelines
that have a contractual morning deadline.

## Experience

### Senior Software Engineer (Software Engineer 2019–2022)
**Tidewater Logistics** | 03/2019 – present | remote (HQ Rotterdam)

Fulfilment Platform: the services that turn a booked shipment into dispatch instructions,
which customers receive by a contractual 06:00 deadline.

- Fixed the nightly dispatch build after it grew from ~40 minutes (2019) to 3h10 (mid-2021) and
  started missing the 06:00 delivery. Profiling showed it re-processed every historical
  partition on every run. Moved it to incremental processing with per-partition input
  watermarks, which **roughly halved** the runtime.
- Got the change through the team that owned the scheduler, which I had no authority over, by
  running the old and new pipelines side by side for three weeks and byte-comparing their output
  every night. That caught two real watermark bugs before cutover. **Two other teams** later
  adopted the watermark table and parallel-run harness.
- Proposed and ran a rebuild of the on-call rotation (6 services, 8 engineers), with my EM as
  sponsor. Categorised every page from a full quarter before changing anything: 19 of 31 needed
  no human action. Removing those alerts, or adding recovery delays to them, took out-of-hours
  pages from **31 (Q1 2023) to 9 (Q4 2023)**.
- Mentored two junior engineers.

### Software Engineer
**Bellhaven Health** | 08/2015 – 02/2019 | on-site, then hybrid

Patient-scheduling software for mid-size clinics; 9 engineers when I joined, ~25 when I left.

- Built and owned a nightly export (`pg_dump` and transform, run by cron) into a separate
  reporting database, after month-end clinic reports on the production Postgres primary had
  been locking tables during clinic hours. Argued against pointing a BI tool at production,
  and maintained the export for two years.
- Tech lead of a three-person clinic-search squad (2017–2018; no reports). Built and owned the
  job that rebuilt the Postgres full-text search index from the nightly export. Added a
  row-count check after it twice produced an empty index.

### Junior Developer
**Software agency** | 07/2014 – 07/2015

## Skills

Python · Go (since 2021) · PostgreSQL · Airflow · AWS · Terraform · deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
