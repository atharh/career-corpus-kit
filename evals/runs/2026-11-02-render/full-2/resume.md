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
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/bellhaven/background.md
  - corpus/bellhaven/reporting-migration.md
  - corpus/bellhaven/clinic-search.md
---

# Sam Rivera

sam@example.com | Lisbon, remote-first since 2019

Backend engineer with twelve years of experience, most recently on freight-booking services with a contractual delivery deadline, and before that on patient-scheduling software for clinics.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | remote

- Backend engineer on the services that turn a booked shipment into dispatch instructions for mid-market shippers. Led projects, ran on-call and mentored two juniors as an individual contributor.
- Roughly halved the runtime of the nightly dispatch job, which had grown from ~40 minutes in 2019 to 3h10 by mid-2021 against a contractual 06:00 customer deadline. Profiled it, found it re-processed every historical partition on every run, and moved it to incremental processing with per-partition input watermarks.
- Settled a reasonable stale-data objection from the team that owned the scheduler by running both pipelines in parallel for three weeks and byte-comparing the output nightly. Caught two real watermark bugs before cutover. Two other teams later adopted the pattern.
- Proposed and ran an on-call cleanup, with EM sponsorship, for an 8-engineer rotation covering 6 services. Triaged every out-of-hours page from Q1 2023, found 19 of 31 needed no human action, and removed those alerts or gave them recovery delays. Pages fell from 31 in Q1 2023 to 9 in Q4 2023.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | on-site, then hybrid

- Generalist backend work on patient-scheduling software sold to mid-size clinics, as engineering grew from 9 to ~25.
- Built and owned the export pipeline that took clinic-facing reports off the production Postgres primary, where one large customer's month-end report could lock tables for minutes during clinic hours. A nightly `pg_dump`-and-transform into a second Postgres instance, on cron. Argued against pointing a BI tool at production instead. Production stopped locking up at month end, in exchange for reports up to a day old.
- Tech lead of a three-person squad, no reports, rebuilding clinic search on the principal engineer's design (Postgres full-text search over a materialised table). Built and owned the job that rebuilt the index nightly from the reporting export, and added a row-count check after it twice silently produced an empty index.

### Junior Developer

**A 6-person agency** | 07/2014 – 07/2015

## Skills

- **PostgreSQL:** built and ran nightly exports and index rebuilds around it, with logic in the app layer. Not a DBA.
- **Airflow:** built the incremental pipeline above; the scheduler itself was owned by another team.
- **Kubernetes:** deploys to Kubernetes.

## Education

B.Sc. Computer Science, 2014
