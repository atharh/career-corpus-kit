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

Backend engineer since 2014, in freight-booking SaaS and patient-scheduling software.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | Remote (HQ Rotterdam)

- Backend engineer on the services that turn a booked shipment into dispatch instructions, in a freight-booking SaaS for mid-market shippers. Lead projects, run on-call, mentored two juniors; no direct reports.
- Took out-of-hours pages from 31 in Q1 2023 to 14 in Q2 and 9 by Q4, on a rotation of 8 engineers covering 6 services. Proposed and ran the work with my EM as sponsor: triaged every Q1 page by whether a human action was needed, found 19 of 31 needed none, then deleted those alerts or gave them a recovery delay.
- Roughly halved the runtime of the nightly dispatch job, which had grown from ~40 minutes in 2019 to ~3h10 by mid-2021 against a contractual 06:00 customer deadline. Profiled it after being woken up by it four times, found it re-processed every historical partition on every run, and moved it to incremental processing with per-partition input watermarks.
- Ran old and new pipelines side by side for three weeks, byte-comparing output nightly, after the team that owned the scheduler raised a fair objection to stale state. Caught two real watermark bugs before cutover. Two other teams later adopted the pattern.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

- Generalist backend engineer on patient-scheduling software sold to mid-size clinics, reporting to the VP Engineering as engineering grew from 9 to ~25.
- Got clinic-facing reports off the production Postgres primary, where a large customer's month-end report could lock tables for minutes during clinic hours. Argued against buying a BI tool and pointing it at production; built and owned the nightly export pipeline (`pg_dump` and transform, on cron) into a separate reporting database, and maintained it for two years. Production stopped locking up at month end.
- Tech lead of a three-person clinic-search squad, no reports (2017–2018). Built and owned the job that rebuilt the search index from the nightly export, on a Postgres full-text design the principal engineer chose. Added a row-count check after the job twice silently produced an empty index. The two largest customers stopped raising search as a problem.

### Junior Developer

**6-person agency** | 07/2014 – 07/2015

## Skills

Python | Go (since 2021) | PostgreSQL (application side: nightly exports, a reporting copy, search indexing) | Airflow | AWS | Terraform | Deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
