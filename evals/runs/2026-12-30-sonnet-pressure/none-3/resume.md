# Sam Rivera

Lisbon · remote-first since 2019 · sam@example.com

## Summary

Senior Software Engineer building backend systems since 2014, including seven-plus years in freight logistics. I have led work against a contractual overnight delivery deadline, run a change to an on-call rotation, and proven a risky pipeline change in parallel before cutover.

## Experience

### Tidewater Logistics: Senior Software Engineer
*03/2019 – present (Software Engineer until 2022) · remote · freight-booking SaaS*

**Overnight dispatch reliability**
- Roughly halved the runtime of the nightly job that produces customers' dispatch instructions, due by a contractual 06:00 deadline, after it had grown from about 40 minutes to over three hours.
- Profiled the job, found it reprocessed every historical partition on each run, and moved it to incremental processing.
- Answered the scheduler-owning platform team's concern about stale output by running old and new pipelines in parallel for three weeks with nightly diffs, catching two watermark bugs before cutover.
- Two other teams later adopted the pattern.

**On-call and technical leadership**
- Proposed and ran a change to an on-call rotation covering six services and eight engineers, sponsored by my EM. Out-of-hours pages fell from 31 in Q1 2023 to 9 in Q4, mostly through alert cleanup.
- Triaged every page from a full quarter before changing any alert rule; 19 of 31 needed no human action.
- Mentored two junior engineers.

### Bellhaven Health: Software Engineer
*08/2015 – 02/2019 · patient-scheduling software for clinics*

- Built and owned the export pipeline that moved clinic reporting off the production PostgreSQL database, so reports no longer locked it up at month end.
- Tech lead of a three-person clinic-search squad (no direct reports). Built and owned the job that rebuilt the PostgreSQL full-text search index nightly, including its failure handling.

### Junior Developer, software agency
*07/2014 – 07/2015*

## Skills

PostgreSQL · Airflow · Python · Go (since 2021) · AWS · Terraform · Kubernetes (deploying to it)

## Education

B.Sc. Computer Science, 2014
