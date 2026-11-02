---
artifact: resume
application: kestrel-freight-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-11-02
corpus_pin:
sources:
  - corpus/profile.md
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

sam@example.com · Lisbon, remote-first since 2019

Backend engineer with 12 years building and running production systems, most recently the nightly pipeline that turns freight bookings into dispatch instructions against a contractual morning deadline. Technical lead on a batch cutover and an on-call rebuild, both carried across teams without formal authority.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | Remote

Freight-booking SaaS. Backend engineer on Fulfilment Platform (6 engineers, 1 EM, 1 PM), the services that turn a booked shipment into dispatch instructions, due to customers by a contractual 06:00 local.

- Roughly halved the runtime of the nightly dispatch job, which had grown from about 40 minutes to 3h10, after profiling showed it re-processed every historical partition on every run; moved it to incremental processing with per-partition input watermarks.
- De-risked the cutover with a three-week parallel run, byte-comparing old and new output nightly, after the team owning the scheduler objected that stale state could produce a wrong dispatch file. Caught two real watermark bugs before cutover.
- Watermark table and parallel-run harness were picked up by two other teams over the following year.
- Cut out-of-hours pages from 31 (Q1 2023) to 9 (Q4 2023) on a rotation of 8 engineers across 6 services. Proposed and ran the work with EM sponsorship: triaged every page from the quarter, found 19 of 31 needed no human action, then removed those alerts or gave them a recovery delay.
- Mentored two junior engineers.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

Patient-scheduling software sold to mid-size clinics.

- Built and owned the nightly export pipeline (`pg_dump`-and-transform on cron) into a separate Postgres reporting database, moving clinic-facing reports off the production primary, where a large customer's month-end report could lock tables for minutes during clinic hours.
- Tech lead of a three-person clinic-search squad, no reports (2017–2018). Built and owned the job that rebuilt the search index from the nightly export, on the principal engineer's Postgres full-text design.

### Junior Developer

**A 6-person agency** | 07/2014 – 07/2015

## Skills

Python, Go (since 2021), PostgreSQL, Airflow, AWS, Terraform. Deploys to Kubernetes.

## Education

B.Sc. Computer Science, 2014
