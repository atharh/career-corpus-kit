# Sam Rivera

sam@example.com · Lisbon, Portugal · remote-first since 2019

Backend engineer with 12 years building and running production systems, most recently the overnight pipeline that turns freight bookings into dispatch instructions against a contractual 06:00 deadline. Led the project that roughly halved that job's runtime, winning over the team that owned its scheduler without any authority over them, and ran the on-call rebuild that took out-of-hours pages from 31 to 9 a quarter.

## Experience

### Tidewater Logistics — remote (HQ Rotterdam)

**Senior Software Engineer**, 2022 – present · **Software Engineer**, 03/2019 – 2022

Fulfilment Platform team: the services that turn a booked shipment into dispatch instructions for mid-market freight shippers.

**Overnight dispatch pipeline**

- Led the project to fix the nightly dispatch job, which had grown from about 40 minutes to 3h10 against a contractual 06:00 delivery deadline; roughly halved its runtime.
- Took on the job after its pager woke me four times, then profiled it and found the real cause: it re-processed every historical partition on every run, with volume only multiplying the cost.
- Built incremental processing using per-partition input watermarks, so only partitions with changed inputs re-run.
- Won over Platform Infra, the team that owned the scheduler and had objected to the stale-state risk, by running old and new pipelines in parallel for three weeks and byte-comparing output nightly. This caught two real watermark bugs before cutover.
- Two other teams adopted the watermark table and parallel-run harness over the following year.

**On-call rotation**

- Proposed and ran an on-call rebuild, sponsored by my EM, for a rotation of 8 engineers covering 6 services; out-of-hours pages fell from 31 in Q1 2023 to 9 in Q4 2023.
- Categorised every page from a full quarter before changing any rule; 19 of 31 required no human action. Removing those alerts or adding recovery delays did most of the work, taking Q2 to 14 pages.

**Mentoring**

- Mentored two junior engineers.

### Bellhaven Health — patient-scheduling software for mid-size clinics

**Software Engineer**, 08/2015 – 02/2019

Generalist backend engineer as the company grew from 9 to about 25 engineers.

- Built and owned the nightly export pipeline (`pg_dump`-and-transform, cron) that moved clinic-facing reports off the production Postgres primary into a separate reporting database, and maintained it for two years. Reports got fast and month-end reports stopped locking up production during clinic hours.
- Argued against the VP Engineering's proposal to point a BI tool directly at production, on the grounds that the coupling, not the tooling, was the problem.
- Tech lead of a three-person clinic-search squad (no reports), 2017–2018. Built and owned the job that rebuilt the Postgres full-text search index from the nightly export, including failure handling and a row-count check that guards against empty indexes. The two largest customers stopped raising search speed as a problem.

### A 6-person agency

**Junior Developer**, 07/2014 – 07/2015

## Skills

- **Languages and tools:** Python, Go (since 2021), PostgreSQL, Airflow, AWS, Terraform
- **Deploys to:** Kubernetes
- **Limited:** Kafka (four months on a Bellhaven project that was later deleted)

## Education

B.Sc. Computer Science, 2014
