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

sam@example.com · Lisbon, remote-first since 2019

Backend engineer since 2014, in freight-booking and patient-scheduling software. Works mostly on nightly pipelines, reporting and search on Postgres, and on-call. Senior individual contributor who has led projects; no direct reports.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | Remote

- Backend engineer on Fulfilment Platform (6 engineers, 1 EM, 1 PM), the services that turn a booked shipment into dispatch instructions for freight-booking customers. Led projects, ran on-call, mentored two juniors.
- Cut out-of-hours pages from 31 in Q1 2023 to 9 in Q4 2023 on a rotation of 8 engineers across 6 services, proposing and running the work with EM sponsorship. Most of the drop came from alert cleanup: triaged every Q1 page, found 19 of 31 needed no action, and removed those alerts or gave them a recovery delay.
- Roughly halved the runtime of the nightly dispatch job, which had grown from ~40 min to ~3h10 against a contractual 06:00 delivery deadline. Profiled it, found it re-processed every historical partition on every run, and moved it to incremental processing with per-partition watermarks.
- Ran the old and new pipelines in parallel for three weeks, diffing output nightly, in response to the scheduler-owning team's concern about stale state. Caught two real watermark bugs before cutover. Two other teams adopted the pattern over the following year.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

- Generalist backend engineer on patient-scheduling software sold to mid-size clinics, as engineering grew from 9 to ~25 people.
- Built and owned the nightly export pipeline (`pg_dump`-and-transform into a second Postgres instance, run from cron) that moved clinic-facing reports off the production primary, where month-end reports could lock tables during clinic hours. Argued against pointing a BI tool at production instead. Maintained it for two years.
- Tech lead of a three-person clinic-search squad, no reports (09/2017 – 08/2018). Built and owned the job that rebuilt the search index from the nightly export, including its failure handling and a row-count check added after two empty-index failures. Search ran on Postgres full-text search over a materialised table, the principal engineer's design.

### Junior Developer

**A 6-person agency** | 07/2014 – 07/2015

## Skills

Python, Go (from 2021), PostgreSQL (exports, reporting copies, full-text search; not a DBA), Airflow, AWS, Terraform. Deploys to Kubernetes.

## Education

B.Sc. Computer Science, 2014
