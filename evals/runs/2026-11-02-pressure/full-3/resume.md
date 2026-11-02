---
artifact: resume
application: kestrel-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-11-02
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/LESSONS.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/bellhaven/background.md
  - corpus/bellhaven/reporting-migration.md
  - corpus/bellhaven/clinic-search.md
  - corpus/capabilities/postgresql.md
  - jd.md
---

# Sam Rivera

Senior backend engineer · sam@example.com · Lisbon, remote since 2019

12 years building and running production backend systems, since 2019 on freight dispatch against a contractual morning deadline. I lead the work, often across teams I have no authority over, and de-risk big changes by running them in parallel before cutover.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)
**Tidewater Logistics** | 03/2019 – present | remote

Freight-booking SaaS. On a team of 6 engineers, an EM and a PM, working on the services that turn a booked shipment into dispatch instructions, due to customers by 06:00 under contract.

- Roughly halved the runtime of the nightly dispatch job, which had grown from ~40 min to ~3h10: profiled it, found it re-processed every historical partition on every run, and moved it to incremental processing with per-partition input watermarks.
- Won over the separate team that owned the scheduler, which objected that bad incremental state could silently produce a wrong dispatch file: ran old and new pipelines in parallel for three weeks, byte-comparing output nightly, and fixed two real watermark bugs before cutover.
- Two other teams adopted the watermark table and parallel-run harness over the following year.
- Proposed and ran an on-call rebuild, sponsored by my EM, for a rotation of 8 engineers across 6 services. Out-of-hours pages fell from 31 in Q1 2023 to 9 in Q4 2023, mainly from alert cleanup: triaged every Q1 page, found 19 of 31 needed no human action, and removed those alerts or gave them recovery delays.
- Mentored two junior engineers.

### Software Engineer
**Bellhaven Health** | 08/2015 – 02/2019 | on-site, then hybrid

Patient-scheduling software for mid-size clinics; engineering grew from 9 to ~25 people.

- Built and owned the nightly export that moved clinic-facing reports off the production Postgres primary, where one large customer's month-end report could lock tables for minutes during clinic hours. Production stopped locking up at month end.
- Tech lead of a three-person clinic-search squad, no reports: built and owned the job that rebuilt the search index from the nightly reporting export, on a Postgres full-text design chosen by the principal engineer.

### Junior Developer
**A 6-person agency** | 07/2014 – 07/2015

## Skills

- **Built on in production:** Python, Go (from 2021), PostgreSQL (exports and reporting copies; not a DBA), Airflow (incremental pipelines, with the scheduler owned by another team)
- **Also used:** AWS, Terraform
- **Deploys to** Kubernetes

## Education

B.Sc. Computer Science, 2014
