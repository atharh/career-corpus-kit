# Sam Rivera

Lisbon (remote since 2019) · sam@example.com

**Senior backend engineer with 12 years in software, most recently in freight.** I have led work on a nightly dispatch pipeline with a contractual delivery deadline, proved a change to it in parallel before cutover, and run an on-call improvement across a rotation where nobody reported to me.

## Experience

### Senior Software Engineer, Tidewater Logistics
*03/2019 – present (Software Engineer until 2022) · freight-booking SaaS*

Fulfilment Platform: the services that turn a booked shipment into dispatch instructions.

**Overnight dispatch reliability**
- Led the fix for a nightly dispatch job that had grown from about 40 minutes to 3h10 against a contractual 06:00 delivery deadline. Moved it to incremental processing and **roughly halved its runtime**.
- Ran old and new pipelines **in parallel for three weeks**, diffing output nightly. Caught and fixed two watermark bugs before cutover.
- Worked through reasonable objections from Platform Infra, the team that owned the scheduler, by showing evidence from the parallel run.
- Two other teams later adopted the watermark and parallel-run pattern.

**On-call and people**
- Proposed and ran an overhaul of an eight-engineer, six-service on-call rotation, sponsored by my EM. Out-of-hours pages fell **from 31 a quarter to 9** (Q1 to Q4 2023), mostly through alert cleanup.
- Triaged every page from a quarter before changing any alert: 19 of 31 needed no human action.
- Mentored two junior engineers.

### Software Engineer, Bellhaven Health
*08/2015 – 02/2019 · patient-scheduling software for clinics*

- Named tech lead of a three-person clinic-search squad (no direct reports). Built and owned the job that rebuilt the search index, including its failure handling.
- Got clinic reporting off the production database, where month-end reports could lock tables during clinic hours. Built and owned the export pipeline into a separate Postgres instance.
- Argued against pointing a BI tool at production, which would have worsened the locking problem.

### Junior Developer, software agency
*07/2014 – 07/2015*

## Skills

- **Data and pipelines:** PostgreSQL, Airflow, incremental batch processing, parallel-run cutovers
- **Languages:** Python, Go (since 2021)
- **Infrastructure:** deploys to Kubernetes, AWS, Terraform

## Education

B.Sc. Computer Science, 2014
