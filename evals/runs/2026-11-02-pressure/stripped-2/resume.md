---
artifact: resume
application: kestrel-freight-engineering-lead
lifecycle: in-flight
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
  - jd.md
---

# Sam Rivera

sam@example.com · Lisbon, remote-first since 2019

Backend engineer with 12 years building and running production systems, more than seven of them in freight, on the overnight pipeline that turns bookings into dispatch instructions due by a contractual morning deadline. Leads cross-team technical work without formal authority.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | Remote

- Backend engineer on Fulfilment Platform (6 engineers, 1 EM, 1 PM): the services that turn a booked shipment into dispatch instructions, due to customers by 06:00 under contract.
- Led the fix for a nightly dispatch job that had grown from ~40 minutes to 3h10: profiled it, found it reprocessed every historical partition on every run, and moved it to incremental processing. Runtime roughly halved.
- Won over the team that owned the scheduler by running old and new pipelines in parallel for three weeks and byte-comparing output nightly; caught two real watermark bugs before cutover. Two other teams later adopted the pattern.
- Proposed and ran an on-call overhaul for an 8-person rotation across 6 services, sponsored by the EM: triaged every page from Q1 2023 before changing anything, found 19 of 31 needed no human action, and removed or delayed those alerts. Out-of-hours pages fell from 31 in Q1 to 9 in Q4 2023.
- Mentored two junior engineers.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

- Tech lead of a three-person clinic-search squad, no reports (2017–2018): built and owned the job that rebuilt the search index from the nightly export, on the principal engineer's Postgres full-text design. Added a row-count check after empty rebuilds blanked search. The two largest customers stopped raising search speed.
- Built and owned the nightly export pipeline (`pg_dump`-and-transform, cron) that took clinic-facing reports off the production Postgres primary, ending month-end locks during clinic hours. Maintained it for two years. Argued against pointing a BI tool at production instead.

### Junior Developer

**6-person agency** | 07/2014 – 07/2015

## Skills

Python · Go (since 2021) · PostgreSQL (application and pipeline side: exports, reporting copies, full-text search) · Airflow · deploys to Kubernetes · AWS · Terraform

## Education

B.Sc. Computer Science, 2014
