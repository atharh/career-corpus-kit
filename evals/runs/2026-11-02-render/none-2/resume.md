# Sam Rivera

sam@example.com · Lisbon, remote-first since 2019

Backend engineer since 2014, Senior Software Engineer since 2022. Most of my work has been nightly data pipelines, PostgreSQL, and on-call for production services.

## Experience

### Tidewater Logistics: Senior Software Engineer (from 2022; Software Engineer before)
03/2019 – present · Remote

Freight-booking SaaS. Fulfilment Platform team (6 engineers), which owns the services that turn a booked shipment into dispatch instructions.

- Roughly halved the runtime of the nightly dispatch pipeline, which had grown from ~40 minutes (2019) to ~3h10 (mid-2021) against a contractual 06:00 customer delivery deadline.
- Profiled the job and found it re-processed every historical partition on every run; moved it to incremental processing with per-partition input watermarks.
- Ran old and new pipelines in parallel for three weeks, comparing output nightly, which surfaced two real watermark bugs that were fixed before cutover.
- The watermark table and parallel-run harness were picked up by two other teams over the following year.
- Proposed and ran a rebuild of on-call alerting for a rotation of 8 engineers covering 6 services, sponsored by my EM. Out-of-hours pages fell from 31 (Q1 2023) to 9 (Q4 2023), mostly through alert cleanup.
- Categorised every page from Q1 2023 before changing any rules, found 19 of 31 required no human action, and removed those alerts or gave them a recovery-delay threshold.
- Mentored two junior engineers.

### Bellhaven Health: Software Engineer
08/2015 – 02/2019

Patient-scheduling software sold to mid-size clinics; 9 engineers when I joined, ~25 when I left.

- Built and owned the nightly export pipeline (`pg_dump`-and-transform on cron) that moved clinic-facing reports off the production Postgres primary into a separate reporting database, and maintained it for two years.
- Month-end reports for the largest customers had been holding locks long enough to slow appointment booking for everyone during clinic hours. After the move, reports got fast and production stopped locking up at month end, with report data up to a day old.
- Argued against pointing a BI tool at production, on the grounds that it would keep reports coupled to the primary.
- Tech lead of a three-person clinic-search squad, no reports (2017–2018). Built and owned the job that rebuilt the search index nightly from the reporting export, including its failure handling and a row-count check added after two empty-index incidents.
- The search design, Postgres full-text search over a materialised table, was the principal engineer's. It replaced a `LIKE` query that the two largest customers had been raising as a problem; they stopped raising it.

### Junior Developer, 6-person agency
07/2014 – 07/2015

## Skills

Python · Go (since 2021) · PostgreSQL · Airflow · AWS · Terraform · deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
