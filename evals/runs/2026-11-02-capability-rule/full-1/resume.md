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

Senior backend engineer | Lisbon, remote | sam@example.com

## Experience

### Senior Software Engineer (from 2022; Software Engineer before)

**Tidewater Logistics** | 03/2019 – present | Remote (company HQ Rotterdam)

- Backend engineer on the services that turn a booked freight shipment into dispatch instructions, due to customers by a contractual 06:00 local deadline. Lead projects, run on-call, mentored two juniors.
- Took out-of-hours pages on a six-service, eight-engineer rotation from 31 in Q1 2023 to 9 in Q4 2023, mostly through alert cleanup. Proposed and ran the work with the EM as sponsor.
- Categorised every Q1 page for three weeks before changing a rule: 19 of 31 required no human action, so those alerts were deleted or given recovery-delay thresholds.
- Roughly halved the nightly dispatch job, which had grown from ~40 minutes in 2019 to ~3h10 by mid-2021. Profiling showed it re-ran every historical partition each night, so the fix tracked input watermarks and re-ran only partitions whose inputs had changed.
- Answered the scheduler team's objection (bad watermarks mean silently stale dispatch files) by running both pipelines for three weeks and byte-comparing output nightly. Caught two real watermark bugs before cutover; two other teams later adopted the pattern.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019 | On-site, then hybrid

- Generalist backend work on patient-scheduling software for mid-size clinics, reporting to the VP Engineering while engineering grew from 9 to ~25.
- Built and owned the nightly export pipeline (`pg_dump` and transform into a second Postgres instance) that moved clinic reports off the production primary, where one customer's month-end report could lock tables for minutes during clinic hours. Argued against pointing a BI tool at production, because the coupling was the problem.
- Tech lead of a three-person clinic-search squad, no reports (2017–2018). Built and owned the job that rebuilt the search index from the nightly export, on the Postgres full-text design the principal engineer chose. Added a row-count check after two silent empty-index mornings.

### Junior Developer

**6-person agency** | 07/2014 – 07/2015

## Skills

Python, Go (since 2021), PostgreSQL (nightly export into a reporting copy, full-text search indexing), Airflow, AWS, Terraform. Deploys to Kubernetes.

## Education

B.Sc. Computer Science, 2014
