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

sam@example.com | Lisbon | remote since 2019

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | remote

- Backend engineer on the services that turn a booked container shipment into dispatch instructions, due to customers by a contractual 06:00 local. Have led projects, run on-call and mentored two juniors.
- Roughly halved the runtime of a nightly dispatch job that had grown from ~40 min to ~3h10. Profiled it, found it re-processed every historical partition on every run, and replaced that with incremental processing on per-partition input watermarks.
- Settled the scheduler-owning team's objection about silently stale state by running both pipelines for three weeks and diffing the output nightly; two real watermark bugs surfaced and were fixed before cutover. Two other teams adopted the pattern.
- Proposed and ran an on-call alert cleanup, sponsored by my EM, for an eight-person rotation across 6 services. Categorised every Q1 2023 page before changing a rule, found 19 of 31 required no action, then deleted those alerts or gave them recovery-delay thresholds. Out-of-hours pages: 31 in Q1 2023, 9 in Q4 2023.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | on-site, then hybrid

- Generalist backend work on patient-scheduling software sold to mid-size clinics; 9 engineers when I joined, ~25 when I left.
- Built and owned a nightly `pg_dump`-and-transform export into a separate Postgres reporting database, and maintained it for two years. Month-end reports had been locking production tables for minutes during clinic hours; they stopped. Argued against a proposed BI tool on production credentials: same outage, nicer dashboard.
- As tech lead of a three-person squad, no reports, built and owned the job that rebuilt the clinic search index nightly, for a Postgres full-text design chosen by the principal engineer. Added a row-count check after it twice silently produced an empty index.

### Junior Developer

**6-person agency** | 07/2014 – 07/2015

## Skills

Python; Go (since 2021); Airflow; AWS; Terraform; deploys to Kubernetes; PostgreSQL (nightly exports, reporting copies, full-text indexing; application side, not a DBA)

## Education

B.Sc. Computer Science, 2014
