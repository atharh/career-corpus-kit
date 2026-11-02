---
artifact: resume
application: kestrel-freight-engineering-lead-dispatch-data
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
  - corpus/bellhaven/clinic-search.md
  - corpus/bellhaven/reporting-migration.md
  - corpus/capabilities/postgresql.md
  - jd.md
---

# Sam Rivera

sam@example.com · Lisbon, remote-first since 2019

Backend engineer with 12 years on production systems, and since 2019 on the services that turn freight bookings into dispatch instructions due by a contractual 06:00. Leads projects and on-call change across team boundaries, without formal authority over the people involved.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | Remote

- Backend engineer on the services that take a booked shipment through to dispatch instructions, in a freight-booking SaaS for mid-market shippers.
- Out-of-hours pages: 31 in Q1 2023, 9 by Q4, on a rotation of 8 engineers covering 6 services. Proposed and ran the change with my EM as sponsor: spent three weeks categorising every Q1 page, found 19 of the 31 needed no human action, then deleted those alerts or gave them a recovery delay.
- Led the project that roughly halved the nightly dispatch job, which had grown from about 40 minutes to 3h10 against the 06:00 deadline. Took it on after it paged me four times; profiled it, found it re-processed every historical partition on every run, and moved it to incremental processing with per-partition watermarks.
- Settled an objection from the team that owned the scheduler, that bad watermarks would silently produce stale files, by running both pipelines for three weeks and diffing the output nightly. Two real watermark bugs surfaced and were fixed before cutover. Two other teams later adopted the pattern.
- Mentored two junior engineers.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

- Built and owned the nightly `pg_dump`-and-transform export that moved clinic reports off the production Postgres primary, where one customer's month-end report could lock tables for minutes during clinic hours. Argued against pointing a BI tool at production instead, and maintained the export for two years.
- Tech lead of a three-person clinic-search squad, no reports (2017–2018). Built and owned the job that rebuilt the search index from the nightly export, including its failure handling, and added a row-count check after empty rebuilds reached production.

### Junior Developer

**A 6-person agency** | 07/2014 – 07/2015

## Skills

PostgreSQL (built and owned production exports and reporting copies), Python, Go (since 2021), Airflow, AWS, Terraform. Deploys to Kubernetes.

## Education

B.Sc. Computer Science, 2014
