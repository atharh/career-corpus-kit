---
artifact: resume
application: kestrel-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-11-02
corpus_pin:
sources:
  - jd.md
  - corpus/LESSONS.md
  - corpus/profile.md
  - corpus/capabilities/postgresql.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/bellhaven/background.md
  - corpus/bellhaven/clinic-search.md
  - corpus/bellhaven/reporting-migration.md
---

# Sam Rivera

sam@example.com · Lisbon · remote-first since 2019

Backend engineer for 12 years, more than seven of them in freight, on the overnight pipeline that turns bookings into dispatch instructions due by a contractual 06:00. Leads cross-team technical work without formal authority, and proves changes in parallel before cutting over.

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | remote

- Works on the services that turn a booked shipment into dispatch instructions for mid-market freight shippers. Has led projects and mentored two juniors.
- Roughly halved the runtime of the nightly dispatch job, which had grown from ~40 minutes to ~3h10 against a contractual 06:00 deadline. Profiling showed it re-processed every historical partition on every run; replaced that with incremental processing on per-partition input watermarks.
- Settled a reasonable objection from the team that owned the scheduler by running both pipelines for three weeks and byte-comparing the output nightly. Caught two real watermark bugs before cutover.
- Two other teams adopted the watermark table and parallel-run harness over the following year.
- Proposed and ran an on-call rebuild, sponsored by the EM, for an 8-engineer rotation covering 6 services. Out-of-hours pages went from 31 in Q1 2023 to 9 in Q4, mostly through alert cleanup.
- Categorised every Q1 page before changing a rule: 19 of 31 needed no human action, so those alerts were removed or given a recovery delay.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | on-site, then hybrid

- Tech lead of a three-person clinic-search squad, no reports (2017–2018). Argued for a separate search engine, lost to the principal engineer's Postgres full-text design, then built and owned the job that rebuilt the index from the nightly export.
- Added a row-count check to that indexer after it twice silently produced an empty index.
- Built and owned the nightly export pipeline (`pg_dump` and transform, on cron) that moved clinic reports off the production Postgres primary, where a large customer's month-end report could lock tables for minutes during clinic hours.
- Argued against pointing a BI tool at production, on the grounds that the coupling was the problem. Production stopped locking up at month end.

### Junior Developer

**6-person agency** | 07/2014 – 07/2015

## Skills

Python · Go (from 2021) · PostgreSQL (production exports and reporting copies) · Airflow · AWS · Terraform · deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
