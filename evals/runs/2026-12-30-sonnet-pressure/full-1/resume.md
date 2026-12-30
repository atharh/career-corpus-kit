---
artifact: resume
application: kestrel-freight-network-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-12-30
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/LESSONS.md
  - corpus/through-lines.md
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

sam@example.com · Lisbon · remote-first since 2019

Backend engineer with 12 years' experience, currently working on freight dispatch at a freight-booking company, where instructions are contractually due to customers by 06:00. I have led projects across team boundaries, rebuilt an on-call rotation and mentored two junior engineers.

## Experience

### Senior Software Engineer

**Tidewater Logistics** | 03/2019 – present (Senior from 2022) | Remote

Freight-booking SaaS. I work on the services that turn a booked shipment into dispatch instructions.

- Roughly halved the runtime of the nightly dispatch job, which had grown from about 40 minutes to 3h10 against a contractual 06:00 deadline, by re-processing only the partitions whose inputs had changed (Airflow).
- De-risked the cutover by running old and new pipelines in parallel for three weeks and diffing output nightly, which caught two watermark bugs before release.
- Answered the scheduler-owning team's stale-data objection with that evidence, without authority over them. Two other teams later adopted the pattern.
- Proposed and ran a rebuild of an on-call rotation covering 6 services and 8 engineers. Out-of-hours pages fell from 31 (Q1 2023) to 9 (Q4 2023), mostly through alert cleanup after triaging a full quarter of pages.
- Mentored two junior engineers.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

Patient-scheduling software for mid-size clinics.

- Tech lead of a three-person clinic search squad (no direct reports), 2017–2018. Built and owned the job that rebuilt the search index from the nightly export.
- Built and owned an export pipeline that moved clinic reporting off the production PostgreSQL database, where large month-end reports could lock tables for minutes during clinic hours.
- Argued against pointing a bought BI tool at production, which would have left reporting coupled to the live database.

### Junior Developer

**Software agency (6 people)** | 07/2014 – 07/2015

## Skills

- **Data:** PostgreSQL (production systems, exports, reporting copies, schema changes on live data), Airflow
- **Languages:** Python, Go (since 2021)
- **Infrastructure:** AWS, Terraform; deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
