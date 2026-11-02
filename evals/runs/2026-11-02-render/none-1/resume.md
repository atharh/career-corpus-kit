# Sam Rivera

sam@example.com · they/them · Lisbon, remote-first since 2019

Backend engineer since 2014, Senior Software Engineer since 2022. Most of my work is nightly pipelines, the systems downstream of them, and the on-call that comes with both. I have led projects, run on-call and mentored two juniors. I have not had direct reports.

## Experience

### Tidewater Logistics: Senior Software Engineer (from 2022; Software Engineer before)
03/2019 – present · remote

Fulfilment Platform team (6 engineers) at a freight-booking SaaS. The team owns the services that turn a booked shipment into dispatch instructions.

- **Nightly dispatch job (2021–2022).** The job had grown from about 40 minutes to about 3h10 against a contractual 06:00 delivery deadline. Profiled it and found it re-processed every historical partition on every run. Replaced that with incremental processing, using per-partition input watermarks, and roughly halved the runtime.
- **Parallel-run cutover.** Platform Infra owned the scheduler and objected that wrong watermarks could silently produce stale dispatch files. Ran both pipelines side by side for three weeks and diffed the output nightly. This caught two real watermark bugs, both fixed before cutover.
- **Pattern reuse.** Two other teams adopted the watermark table and parallel-run harness over the following year.
- **On-call alerting (2023).** Proposed and ran an on-call rebuild, sponsored by my EM, for a rotation of 8 engineers covering 6 services. Categorised all 31 out-of-hours pages from Q1 2023 and found 19 required no human action, then removed those alerts or gave them recovery-delay thresholds. Pages fell to 14 in Q2 and 9 in Q4, with the alert cleanup doing most of that.
- **Mentoring.** Mentored two junior engineers.

### Bellhaven Health: Software Engineer
08/2015 – 02/2019

Generalist backend work on patient-scheduling software sold to mid-size clinics, during growth from 9 to about 25 engineers.

- **Reporting off production (2016).** Month-end reports for the largest customers held locks on the production Postgres primary and slowed appointment booking during clinic hours. Built and owned the export pipeline that moved reports to a separate database: a nightly `pg_dump`-and-transform into a second Postgres instance, run by cron. Reports got fast and production stopped locking up at month end, at the accepted cost of reports up to a day stale. Maintained it for two years. The reporting schema was designed by a contractor.
- **BI tool proposal.** Made the case against buying a BI tool and pointing it at production, because the problem was the coupling and the tool would have kept it.
- **Clinic search (2017–2018).** Tech lead of a three-person squad, no reports; the title came from the squad charter and my HR title stayed Software Engineer. Built and owned the job that rebuilt the search index nightly from the reporting export, on the principal engineer's Postgres full-text design. Added a row-count check after the job twice silently produced an empty index. Search got fast and the two largest customers stopped raising it.

### Junior Developer, 6-person agency
07/2014 – 07/2015

## Skills

Python · Go (from 2021) · PostgreSQL · Airflow · AWS · Terraform · deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
