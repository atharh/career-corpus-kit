---
artifact: resume
application: kestrelfreight-engineering-lead-dispatch-data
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

sam@example.com · Lisbon, Portugal · Remote (EU)

Backend engineer since 2014, nearly eight of those years in freight. I own overnight pipelines
that have a contractual morning deadline. When one has to change, I run the new path alongside the old
one until the output matches, and only then cut over. I have led cross-team
work and rebuilt an on-call rotation, all without line authority.

## Experience

### Senior Software Engineer (Software Engineer 2019–2022)
**Tidewater Logistics** | 03/2019 – present | Remote (HQ Rotterdam)

Fulfilment Platform: the services that turn a booked container shipment into dispatch
instructions, due to customers by 06:00 local under contract.

- **Roughly halved the runtime of the nightly dispatch job**, which had grown from ~40 min
  (2019) to 3h10 (2021) against the contractual 06:00 deadline. I profiled it and found it
  re-processed every historical partition on every run. I replaced that with incremental
  processing that tracks a watermark per partition (Airflow).
- **Got the change past the team that owned the scheduler, which I had no authority over.**
  Their objection was a real one: a stale dispatch file is worse than a late one. So I ran both
  pipelines side by side for three weeks and byte-compared the output every night. That caught
  two real watermark bugs, both fixed before cutover.
- **Two other teams took up the pattern** (the watermark table plus the parallel-run harness)
  over the following year.
- **Cut out-of-hours pages from 31 (Q1 2023) to 9 (Q4 2023)** on a 6-service, 8-engineer
  rotation. I proposed and ran the change, with my EM as sponsor. I triaged every page from a
  full quarter before changing anything and found 19 of the 31 needed no human action. Those
  alerts were removed or given recovery-delay thresholds.
- Mentored two junior engineers.

### Software Engineer
**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

Patient-scheduling software for mid-size clinics. The company grew from 9 to ~25 engineers
while I was there. It was acquired in 2018 and engineering moved to another country.

- **Tech lead of a three-person clinic-search squad (no reports), 2017–2018.** I built and
  owned the job that rebuilt the search index every night, including its failure handling. I
  added a row-count check after an empty index went live twice. The two largest customers
  stopped raising search as a problem.
- **Took clinic reporting off the production Postgres primary**, where month-end reports had
  been locking tables during clinic hours. I built and owned a nightly export-and-transform
  into a separate reporting database, and maintained it for two years. I argued against
  pointing a BI tool at production.

### Junior Developer
**Small software agency** | 07/2014 – 07/2015

## Skills

- **PostgreSQL:** production systems on it for a decade; exports, reporting copies, schema
  changes on live data. Not a DBA.
- **Airflow:** incremental processing, per-partition watermarks, parallel-run cutover
- **Kubernetes:** deploys to Kubernetes
- Python, Go (since 2021), AWS, Terraform

## Education

B.Sc. Computer Science, 2014
