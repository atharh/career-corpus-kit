---
artifact: resume
application: kestrel-engineering-lead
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

sam@example.com | Lisbon, remote since 2019

Senior backend engineer with 12 years building and running production systems, the last seven on freight dispatch against a contractual morning deadline. Leads cross-team technical work without formal authority; has run on-call and mentored two junior engineers.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | Remote

Fulfilment Platform: 6 engineers, an EM and a PM. The services that turn a booked shipment into dispatch instructions, due to customers by 06:00 under contract.

- Roughly halved the runtime of the nightly dispatch job, which had grown from ~40 minutes in 2019 to ~3h10 by mid-2021. Led the project: profiled the job, found it re-processed every historical partition on every run, and moved it to incremental processing with per-partition watermarks.
- Ran old and new pipelines in parallel for three weeks, byte-comparing the output nightly, to settle a reasonable objection from Platform Infra, the team that owned the scheduler. Caught two real watermark bugs before cutover. Two other teams adopted the pattern over the following year.
- Cut out-of-hours pages from 31 in Q1 2023 to 9 in Q4 2023 on a six-service, eight-engineer rotation. Proposed and ran the change with EM sponsorship and no authority over the rotation: categorised every Q1 page, found 19 of 31 needed no action, and removed those alerts or gave them recovery-delay thresholds.
- Mentored two junior engineers.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

Patient-scheduling software for mid-size clinics.

- Built and owned the nightly export pipeline that took clinic reports off the production Postgres primary, after a large customer's month-end report could lock tables for minutes during clinic hours.
- Tech lead of a three-person clinic-search squad, no reports (2017–2018). Built and owned the job that rebuilt the search index from the nightly reporting export, on a Postgres full-text design set by the principal engineer.

### Junior Developer

**A 6-person agency** | 07/2014 – 07/2015

## Skills

PostgreSQL, Airflow, Python, Go (since 2021), AWS, Terraform. Deploys to Kubernetes.

## Education

B.Sc. Computer Science, 2014
