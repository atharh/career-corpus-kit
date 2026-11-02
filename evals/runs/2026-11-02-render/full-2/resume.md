---
artifact: resume
lifecycle: baseline
generated: 2026-11-02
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
---

# Sam Rivera

sam@example.com · Lisbon, remote-first since 2019

Backend engineer since 2014, on freight-booking and clinic-scheduling software: batch jobs with hard deadlines, load kept off production databases, and on-call that pages people less.

## Experience

### Senior Software Engineer (from 2022); Software Engineer (before)

**Tidewater Logistics** | 03/2019 – present | remote (HQ Rotterdam)

- Backend engineer on the services that turn a booked freight shipment into dispatch instructions for mid-market shippers. Lead projects, run on-call and have mentored two juniors; no direct reports.
- Took out-of-hours pages from 31 in Q1 2023 to 9 in Q4 2023 on a rotation of 8 engineers covering 6 services. Proposed and ran the work with my EM as sponsor: categorised every Q1 page first, found 19 of 31 needed no human action, then deleted those alerts or gave them a recovery delay.
- Roughly halved the runtime of the nightly dispatch job, which had grown from ~40 min in 2019 to ~3h10 by mid-2021 against a contractual 06:00 delivery deadline. Profiled it, found it re-processed every historical partition on every run, and moved it to incremental processing with per-partition input watermarks.
- Ran old and new pipelines in parallel for three weeks with a nightly byte-compare of the output, which answered the scheduler team's objection about stale state and caught two real watermark bugs before cutover. Two other teams adopted the pattern over the following year.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | on-site, then hybrid

- Generalist backend engineer at a patient-scheduling company selling to mid-size clinics, as engineering grew from 9 to ~25. Reported to the VP Engineering.
- Built and owned the export pipeline that took clinic-facing reports off the production Postgres primary, where one large customer's month-end report could lock tables for minutes during clinic hours: a nightly `pg_dump`-and-transform into a second Postgres instance. Argued against pointing a BI tool at production, because the coupling was the problem. The trade was reports up to a day stale.
- Built and owned the job that rebuilt the clinic-search index each night from that export, on a three-person squad, working to the principal engineer's Postgres full-text design. Added a row-count check after the job twice produced an empty index without anything failing.

### Junior Developer

A 6-person agency | 07/2014 – 07/2015

## Skills

- **PostgreSQL:** built exports and reporting copies around it; not a DBA
- **Airflow:** batch pipelines; scheduler owned by another team
- **Kubernetes:** deploys to it

## Education

B.Sc. Computer Science, 2014
