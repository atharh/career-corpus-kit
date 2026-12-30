# Sam Rivera

sam@example.com · Lisbon · Remote since 2019

Backend engineer with 12 years' experience, currently in freight-booking software. I have led work on a contractual overnight delivery deadline, rebuilt an on-call process, and taken a fix that another team had doubts about through to production by running it in parallel first.

## Experience

### Senior Software Engineer, Tidewater Logistics
*03/2019 – present (Software Engineer until 2022) · Remote*

Fulfilment Platform: the services that turn booked shipments into dispatch instructions, due to customers by 06:00.

- **Overnight reliability:** roughly halved the runtime of the nightly dispatch job, which had grown from about 40 minutes to over three hours against a contractual 06:00 deadline, by reprocessing only the partitions whose inputs had changed.
- **Safe cutover:** ran the old and new pipelines in parallel for three weeks, diffing output nightly; found and fixed two watermark bugs before switching over.
- **Cross-team direction:** addressed the scheduler-owning team's concern about stale data with evidence from the parallel run. Two other teams later adopted the pattern.
- **On-call:** proposed and ran changes to a rotation of eight engineers across six services. Out-of-hours pages fell from 31 to 9 a quarter (Q1 to Q4 2023), mostly through alert cleanup.
- **Mentoring:** mentored two junior engineers.

### Software Engineer, Bellhaven Health
*08/2015 – 02/2019 · Patient-scheduling software for clinics*

- Built and owned the export pipeline that moved clinic reporting off the production PostgreSQL database, ending month-end report lock-ups that slowed appointment booking.
- Named tech lead of a three-person clinic-search squad (no direct reports). Built and owned the indexing job behind PostgreSQL full-text search, including its failure handling.

### Junior Developer, software agency
*07/2014 – 07/2015*

## Skills

- **Data:** PostgreSQL, SQL, Airflow
- **Languages:** Python, Go (since 2021)
- **Infrastructure:** deploys to Kubernetes; AWS, Terraform

## Education

B.Sc. Computer Science, 2014
