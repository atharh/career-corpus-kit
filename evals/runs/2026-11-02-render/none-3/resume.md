# Sam Rivera

sam@example.com · Lisbon, remote-first since 2019

Backend engineer since 2014, working mostly on nightly data pipelines and the production systems around them, at a freight-booking SaaS and before that a clinic-scheduling company. Technical lead on projects; have never managed people.

## Experience

### Tidewater Logistics — Senior Software Engineer (from 2022; Software Engineer before)
03/2019 – present · Remote

Freight-booking SaaS, ~40 engineers at hire and ~120 by early 2026. Fulfilment Platform team, which owns the services that turn a booked shipment into dispatch instructions.

- **Roughly halved the runtime of the nightly dispatch job**, which had grown from ~40 minutes in 2019 to ~3h10 by mid-2021 against a contractual 06:00 customer delivery deadline.
- Profiled the job and found it re-processed every historical partition on every run. Replaced this with incremental processing, tracking input watermarks per partition and re-running only what had changed.
- Ran old and new pipelines in parallel for three weeks, diffing output nightly, in response to scheduler-owner concerns about silently stale data. The run caught two real watermark bugs before cutover.
- Two other teams adopted the watermark table and parallel-run harness over the following year.
- **Proposed and ran an on-call rebuild, sponsored by my EM. Out-of-hours pages fell from 31 in Q1 2023 to 9 in Q4 2023** across an 8-engineer rotation covering 6 services.
- Spent three weeks categorising every Q1 page before changing anything and found that 19 of 31 required no human action. Removed those alerts or gave them recovery-delay thresholds, which accounts for most of the drop.
- Mentored two junior engineers.

### Bellhaven Health — Software Engineer
08/2015 – 02/2019

Patient-scheduling software for mid-size clinics, 9 engineers when I joined and ~25 when I left. Generalist backend work.

- **Clinic search (2017–2018):** tech lead of a three-person squad, no reports. Built and owned the job that rebuilt the search index nightly from the reporting export, including its failure handling, and added a row-count check after the job twice produced an empty index without raising an error.
- The search replaced a `LIKE` query over patient-visit rows with Postgres full-text search over a materialised table, a design by the principal engineer. Search got fast and the two largest customers stopped raising it. Results were up to a day stale by design.
- **Reporting (2016):** built and owned the export pipeline that moved clinic-facing reports off the production Postgres primary, where a large customer's month-end report could lock tables for minutes during clinic hours. It was a nightly `pg_dump`-and-transform into a second Postgres instance, run by cron, and I maintained it for two years.
- Month-end lock-ups stopped, at the cost of reports up to a day stale. Argued against pointing a BI tool at production, on the grounds that it would keep the same coupling that was causing the problem.

### Junior Developer — 6-person agency
07/2014 – 07/2015

## Skills

Python · Go (since 2021) · PostgreSQL · Airflow · AWS · Terraform · deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
