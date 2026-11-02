# Sam Rivera

sam@example.com · Lisbon · Remote-first since 2019

**Senior backend engineer with 12 years building and running production systems, and since 2019 working on freight dispatch against a contractual morning deadline.** Leads reliability projects across teams without formal authority, and proves risky changes in parallel before cutting over.

## Experience

### Tidewater Logistics: Senior Software Engineer
**03/2019 – present** (Senior from 2022; Software Engineer before) · Remote

Freight-booking SaaS for mid-market shippers, ~40 to ~120 engineers during my time there. Fulfilment Platform team (6 engineers, 1 EM, 1 PM): the services that turn a booked shipment into dispatch instructions.

- **Led the project to fix the nightly dispatch job**, due to customers by a contractual 06:00. Runtime had grown from ~40 minutes in 2019 to 3h10 by mid-2021. Profiling showed it re-processed every historical partition on every run. Moved it to incremental processing with per-partition input watermarks and **roughly halved the runtime**.
- **Won over the team that owned the scheduler with evidence, not authority.** Platform Infra objected that bad incremental state could produce a silently stale dispatch file. Ran both pipelines in parallel for three weeks, byte-comparing output nightly, and caught and fixed two real watermark bugs before cutover.
- **Two other teams adopted the pattern** (watermark table and parallel-run harness) over the following year.
- **Proposed and ran the rebuild of the team's on-call rotation** (6 services, 8 engineers), sponsored by my EM. Categorised every Q1 2023 page and found 19 of 31 needed no human action, then removed those alerts or gave them recovery-delay thresholds. **Out-of-hours pages fell from 31 in Q1 2023 to 9 in Q4 2023**, with the alert cleanup driving most of the drop.
- Mentored two junior engineers.

### Bellhaven Health: Software Engineer
**08/2015 – 02/2019**

Patient-scheduling software for mid-size clinics, 9 to ~25 engineers during my time there.

- **Built and owned the nightly export pipeline** that moved clinic reporting off the production Postgres primary, where a large customer's month-end report could lock tables for minutes during clinic hours. Argued against pointing a BI tool at production, because the coupling was the problem. Reports got fast and production stopped locking up at month end. Maintained the pipeline for two years.
- **Tech lead of a three-person clinic-search squad, no reports** (2017–2018). Built and owned the indexing job behind the principal engineer's Postgres full-text search design, including its failure handling, and added a row-count check after two empty-index incidents. The two largest customers stopped raising search as a problem.

### Six-person agency: Junior Developer
**07/2014 – 07/2015**

## Skills

Python · Go · PostgreSQL and SQL · Airflow · AWS · Terraform · Deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
