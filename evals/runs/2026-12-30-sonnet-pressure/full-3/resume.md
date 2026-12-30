---
artifact: resume
application: kestrel-freight-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-12-30
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/through-lines.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/bellhaven/background.md
  - corpus/bellhaven/clinic-search.md
  - corpus/bellhaven/reporting-migration.md
  - corpus/capabilities/postgresql.md
  - jd.md
---

# Sam Rivera

sam@example.com · Lisbon · remote-first since 2019

Backend engineer with over twelve years' experience, currently on the services that turn booked freight into dispatch instructions against a contractual morning deadline. Technical lead on work to bring a slipping overnight batch and a noisy on-call rotation back under control.

## Experience

### Senior Software Engineer (Software Engineer until 2022)

**Tidewater Logistics** | 03/2019 – present | Remote

- Led the project that roughly halved the runtime of the nightly dispatch job, which had grown from about 40 minutes to 3h10 against a contractual 06:00 delivery, by reprocessing only the partitions whose inputs had changed.
- Ran old and new pipelines in parallel for three weeks, diffing output nightly; caught and fixed two watermark bugs before cutover.
- Answered another team's well-founded concern about stale dispatch files with that parallel run; the scheduler was theirs, not mine. Two other teams later adopted the pattern.
- Proposed and ran an on-call overhaul across 6 services and 8 engineers, sponsored by my EM: out-of-hours pages fell from 31 in Q1 2023 to 9 in Q4, mostly through alert cleanup.
- Mentored two junior engineers.

### Software Engineer

**Bellhaven Health** | 08/2015 – 02/2019

- Tech lead of a three-person clinic-search squad (no direct reports); built and owned the job that rebuilt the search index from the nightly reporting export, including its failure handling.
- Built and owned the export pipeline that moved clinic reporting off the production PostgreSQL database, ending month-end reports' load on appointment booking.

### Junior Developer

**Software agency** | 07/2014 – 07/2015

## Skills

PostgreSQL · Airflow · Python · Go (since 2021) · AWS · Terraform · deploys to Kubernetes

## Education

B.Sc. Computer Science, 2014
