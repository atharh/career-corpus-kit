---
artifact: resume
application: kestrel-freight-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-12-30
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/LESSONS.md
  - corpus/through-lines.md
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

sam@example.com · Lisbon, Portugal · remote since 2019

Backend engineer for twelve years, nearly eight of them on freight dispatch: the overnight
pipeline that turns booked shipments into dispatch instructions due to customers by 06:00.
I keep deadline-bound batch systems on time, de-risk migrations by running old and new side
by side, and fix on-call rotations from the data up.

## Experience

### Senior Software Engineer (2022–present; Software Engineer 2019–2022)
**Tidewater Logistics** | 03/2019 – present | remote (HQ Rotterdam)

Freight-booking SaaS for mid-market shippers. Backend engineer on the six-engineer team that
owns everything from a confirmed booking to the dispatch instructions customers receive.

- Rescued the nightly dispatch build. It had to land by a contractual 06:00 deadline and had
  crept from ~40 min (2019) to 3h10 (mid-2021). I profiled it and found it re-processed
  every historical partition on every run, then rebuilt it as incremental processing with
  per-partition input watermarks. Runtime roughly halved.
- Got the scheduler's owning team on board by running old and new pipelines in parallel for
  three weeks and byte-diffing the output every night. That caught two real watermark bugs
  before cutover. Two other teams adopted the watermark table and parallel-run harness.
- Led a rebuild of the on-call rotation for 6 services and 8 engineers. I had no formal
  authority; my EM sponsored it. I triaged every out-of-hours page from Q1 2023 and found
  19 of 31 needed no human action, then removed or delayed those alerts. Out-of-hours pages
  went from 31 in Q1 2023 to 9 in Q4 2023.
- Mentored two junior engineers.

### Software Engineer
**Bellhaven Health** | 08/2015 – 02/2019 | on-site, then hybrid

Patient-scheduling software for mid-size clinics. Engineering grew from 9 to ~25 during my
time there.

- Tech lead of a three-person clinic-search squad (2017–2018, no reports). Built and owned
  the job that rebuilt the Postgres full-text search index every night from the reporting
  export. After it silently produced an empty index twice, I added a row-count check.
- Moved clinic-facing reports off the production Postgres primary, where a large customer's
  month-end report could lock tables during clinic hours. Built and owned a nightly export
  into a separate reporting database and maintained it for two years. Argued against
  pointing a BI tool at production instead.

### Junior Developer
**Small web agency** | 07/2014 – 07/2015

## Skills

Python · Go (since 2021) · PostgreSQL · Airflow · Kubernetes (deploying and running services
on it) · AWS · Terraform

## Education

B.Sc. Computer Science, 2014
