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

Backend engineer with 12 years' experience, in freight-booking SaaS and clinic-scheduling software. Most of the work has been nightly data jobs, on-call, and getting load off production databases.

## Experience

### Senior Software Engineer (Software Engineer until 2022)

**Tidewater Logistics** | 03/2019 – present | Remote (HQ Rotterdam)

- Work on Fulfilment Platform, the services that turn a booked shipment into dispatch instructions for mid-market shippers.
- Cut out-of-hours pages from 31 in Q1 2023 to 9 in Q4 2023 on a rotation of 8 engineers covering 6 services. Proposed and ran the work with my EM as sponsor: categorised every Q1 page, found 19 of 31 needed no action, then removed those alerts or gave them recovery delays.
- Roughly halved the nightly dispatch job, which had grown from ~40 min in 2019 to ~3h10 by mid-2021 against a contractual 06:00 delivery deadline. Profiling showed it re-processed every historical partition on every run; replaced that with incremental processing on per-partition input watermarks.
- Answered an objection from the team that owned the scheduler by running old and new pipelines in parallel for three weeks and diffing the output nightly. Caught two real watermark bugs before cutover. Two other teams adopted the pattern afterwards.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

- Generalist backend work on patient-scheduling software for mid-size clinics, while engineering grew from 9 people to ~25.
- Built and owned the nightly `pg_dump`-and-transform that moved clinic-facing reports off the production Postgres primary, where a large customer's month-end report could lock tables for minutes during clinic hours. Argued against pointing a BI tool at production instead. Maintained it for two years.
- Tech lead of a three-person clinic-search squad, no reports. Built and owned the job that rebuilt the search index from the nightly export, on the principal engineer's full-text design, and added a row-count check after it twice produced an empty index. The two large customers who had been raising search stopped.

### Junior Developer

**A 6-person agency** | 07/2014 – 07/2015

## Skills

Python, Go (since 2021), Airflow, AWS, Terraform. PostgreSQL: built and ran nightly exports and a reporting copy; application-side, not a DBA. Deploys to Kubernetes.

## Education

B.Sc. Computer Science, 2014
