# Sam Rivera

sam@example.com · Lisbon · remote-first since 2019

Backend engineer with 12 years building and running production systems, and since 2019 working on freight dispatch at Tidewater Logistics, where the nightly pipeline delivers against a contractual 06:00 deadline. I de-risk changes to critical pipelines with parallel runs, win over teams I have no authority over with evidence, and have cut out-of-hours pages from 31 to 9 a quarter.

## Experience

### Tidewater Logistics: Senior Software Engineer (2022–present), Software Engineer (03/2019–2022)

Freight-booking SaaS for mid-market shippers. Fulfilment Platform team (6 engineers, 1 EM, 1 PM), which owns the services that turn a booked shipment into dispatch instructions. Remote.

**Nightly dispatch pipeline (2021–2022)**

- Led the project that roughly halved the runtime of the nightly dispatch job, which had grown from about 40 minutes in 2019 to 3h10 by mid-2021 against a contractual 06:00 delivery to customers.
- Profiled the job and found that it re-processed every historical partition on every run, which disproved the assumption that data volume was the root cause. Replaced this with incremental processing, using per-partition input watermarks.
- Ran the old and new pipelines in parallel for three weeks, byte-comparing the output nightly. This caught two real watermark bugs before cutover and answered the concerns of Platform Infra, the separate team that owned the scheduler.
- Two other teams adopted the watermark table and parallel-run harness over the following year.

**On-call rotation (2023)**

- Proposed and ran an on-call rebuild, sponsored by my EM, for a rotation of 8 engineers covering 6 services. Out-of-hours pages fell from 31 in Q1 2023 to 9 in Q4 2023.
- Categorised every page from a full quarter before changing any rule. 19 of 31 required no human action, and removing those alerts or adding recovery-delay thresholds drove most of the reduction.

**Mentoring**

- Mentored two junior engineers.

### Bellhaven Health: Software Engineer (08/2015–02/2019)

Patient-scheduling software for mid-size clinics; engineering grew from 9 to about 25 during my time there.

- Built and owned the export pipeline that moved clinic-facing reports off the production Postgres primary, where a large customer's month-end report could lock tables for minutes during clinic hours. It was a nightly `pg_dump`-and-transform into a second Postgres instance. Production stopped locking up at month end.
- Made the case against pointing a BI tool at production, on the grounds that the coupling between reports and production was the actual problem.
- Tech lead of a three-person clinic-search squad, no reports (09/2017–08/2018). Built and owned the job that rebuilt the Postgres full-text search index from the nightly export, including its failure handling and a row-count check to catch silently empty indexes.

### Earlier

Junior Developer, a 6-person agency (07/2014–07/2015)

## Skills

Python · Go (since 2021) · SQL and PostgreSQL · Airflow · AWS · Terraform · Deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
