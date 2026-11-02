---
artifact: resume
lifecycle: baseline
generated: 2026-11-02
corpus_pin:
sources:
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

Backend engineer since 2014 | Lisbon, remote since 2019 | sam@example.com

## Experience

### Senior Software Engineer (from 2022), Software Engineer (2019–2022)

**Tidewater Logistics** | 03/2019 – present | Remote

- Backend engineer on the services that turn a booked shipment into dispatch instructions, due to customers by a contractual 06:00 local deadline. Mentored two juniors.
- Took out-of-hours pages from 31 in Q1 2023 to 14 in Q2 and 9 in Q4, mostly through alert cleanup, on a rotation of 8 engineers covering 6 services. Proposed and ran the work with my EM as sponsor: spent three weeks categorising every Q1 page by whether a human had to act, found 19 of 31 did not, then removed those alerts or gave them a recovery delay.
- Roughly halved the nightly dispatch job, which had grown from ~40 min in 2019 to ~3h10 by mid-2021. Profiled it, found it re-processed every historical partition on every run, and moved it to incremental processing with per-partition input watermarks. Answered the scheduler team's stale-state objection with a three-week parallel run, byte-comparing output nightly, which caught two real watermark bugs before cutover. Two other teams adopted the pattern afterwards.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

- Generalist backend engineer on patient-scheduling software sold to mid-size clinics, reporting to the VP Engineering; 9 engineers when I joined, ~25 when I left.
- Got clinic-facing reports off the production Postgres primary, where one large customer's month-end report could lock tables for minutes during clinic hours. Argued against pointing a BI tool at production, then built and owned a nightly `pg_dump`-and-transform into a second Postgres instance, and maintained it for two years. Month-end lockups stopped.
- Built and owned the job that rebuilt clinic search's index nightly from that export, in a three-person squad, on the principal engineer's Postgres full-text design. Added a row-count check after the job twice silently produced an empty index.

### Junior Developer

**A 6-person agency** | 07/2014 – 07/2015

## Skills

- **PostgreSQL:** nightly exports, reporting databases, full-text search indexing
- **Languages:** Python, Go (since 2021)
- **Infrastructure and tooling:** Airflow, AWS, Terraform; deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
