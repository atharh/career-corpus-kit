---
artifact: resume
lifecycle: baseline
generated: 2026-11-02
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/LESSONS.md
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

Backend engineer since 2014. Nightly pipelines with hard deadlines, data exports, and on-call.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | remote

- Backend engineer on the freight-booking services that turn a booked shipment into dispatch instructions, due to customers by a contractual 06:00 local. Technical lead on projects; no reports.
- Cut out-of-hours pages from 31 (Q1 2023) to 9 (Q4 2023) on a rotation of 8 engineers covering 6 services. Categorised every Q1 page first, found 19 of 31 needed no human action, then removed those alerts or gave them a recovery delay. Proposed and ran the change, with the EM as sponsor.
- Roughly halved the runtime of the nightly dispatch job, which had grown from ~40 minutes to ~3h10. Profiled it, found it re-processed every historical partition on every run, and moved it to incremental processing with per-partition input watermarks.
- Ran old and new pipelines in parallel for three weeks, byte-comparing the output nightly, after the team that owned the scheduler objected to the stale-state risk. Caught two real watermark bugs before cutover. Two other teams adopted the pattern.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | on-site, then hybrid

- Generalist backend engineer on patient-scheduling software for mid-size clinics, while engineering grew from 9 people to ~25.
- Moved clinic-facing reports off the production Postgres primary, where a large customer's month-end report could lock tables for minutes during clinic hours. Built and owned a nightly `pg_dump`-and-transform export into a separate reporting database, and maintained it for two years. Made the case against pointing a BI tool at production.
- On the three-person clinic search squad, built and owned the nightly job that rebuilt the search index from that export, including failure handling. Added a row-count check after it twice silently produced an empty index.

### Junior Developer

**A 6-person agency** | 07/2014 – 07/2015

## Skills

- **PostgreSQL:** built and ran nightly exports and a reporting copy; built indexing for its full-text search. Not a DBA.
- **Airflow:** reworked a nightly pipeline on it; another team owned the scheduler.
- **Kubernetes:** deploys to Kubernetes.

## Education

B.Sc. Computer Science, 2014
