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

sam@example.com | Lisbon, remote since 2019

Backend engineer since 2014, working on production batch pipelines, on-call and Postgres-backed systems in freight booking and clinic scheduling software.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | Remote

- Work on the services that turn a booked shipment into dispatch instructions for a freight-booking SaaS. Lead projects and mentor two juniors.
- Cut out-of-hours pages from 31 (Q1 2023) to 9 (Q4 2023) on an 8-engineer rotation covering 6 services, mostly by removing alerts: triaged every Q1 page by whether a human had to act, found 19 of 31 didn't, and deleted those alerts or gave them a recovery delay. Proposed and ran the work; my EM sponsored it.
- Roughly halved the runtime of a nightly dispatch job that had grown from ~40 min (2019) to ~3h10 (mid-2021) against a contractual 06:00 customer deadline. Profiled it, found it re-processed every historical partition on every run, and switched it to incremental processing with per-partition input watermarks.
- Ran the old and new pipelines in parallel for three weeks, byte-comparing output nightly, to answer a fair objection from the team that owned the scheduler. Caught two real watermark bugs before cutover. Two other teams adopted the pattern over the following year.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

- Generalist backend work on patient-scheduling software for mid-size clinics, as engineering grew from 9 to ~25. Left when the company was acquired and engineering moved abroad.
- Built and owned a nightly `pg_dump`-and-transform export into a separate reporting database, on a schema designed by a contractor, after a large customer's month-end report could lock production tables for minutes during clinic hours. Argued against pointing a BI tool at production instead. Maintained it for two years.
- Tech lead of a three-person clinic-search squad, no reports. Built and owned the job that rebuilt the search index from the nightly export, on a Postgres full-text design the principal engineer chose. Added a row-count check after the job twice produced an empty index.

### Junior Developer

A 6-person agency | 07/2014 – 07/2015

## Technical

- **PostgreSQL:** built exports and reporting copies around production systems. Not a DBA.
- **Airflow:** nightly batch pipelines, on a scheduler owned by another team.
- **Kubernetes:** deploys to Kubernetes.

## Education

B.Sc. Computer Science, 2014
