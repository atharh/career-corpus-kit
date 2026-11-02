---
artifact: cover-letter
application: kestrel-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-11-02
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/LESSONS.md
  - corpus/through-lines.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - jd.md
---

Dear Kestrel hiring team,

I'm applying for Engineering Lead, Dispatch Data. A nightly build that depots need by 05:00, where lateness means waiting trucks, is a problem I already live with. At Tidewater Logistics our pipeline turns the day's bookings into dispatch instructions that customers are contractually owed by 06:00.

I've been a backend engineer for 12 years, in clinic scheduling at Bellhaven Health and in freight since 2019. Today I'm a senior engineer on the services downstream of "customer clicked confirm". Across both, I prove risky changes in parallel before cutting over, mostly because I'm bad at arguing and good at waiting.

Moving a deadline-bound batch safely comes down to evidence, not to who argues best. By 2021 our job had grown from 40 minutes to over three hours. I didn't spot this from on high: I was handed a pager and it woke me up four times. Everyone blamed volume. When I profiled it, the job was re-processing every historical partition on every run, in code I'd worked on twice without noticing. I moved it to incremental processing, and the team that owned the scheduler objected: a late file gets a phone call, a wrong file gets a truck to the wrong depot. They were right to worry. So I ran both pipelines for three weeks and byte-compared the output every night. Two real watermark bugs surfaced in week one and were fixed before cutover. Runtime roughly halved, and two other teams took up the pattern.

People are harder, and I learned that on our on-call rotation. Clearing alerts that needed no human action did most of the work of taking us from 31 pages a quarter to 9. But I also cut the rotation from eight people to five, which landed on the three already carrying the most. One of them told me so, bluntly. I reversed it after seven weeks and wrote up why in the team channel. I had never asked what the change would feel like in week five for the person with the most pages.

You should know where I'd be starting from. I've led projects and mentored two juniors, but I've never had direct reports. I deploy to Kubernetes and have never run a cluster. That cutover ran on Airflow, not Kafka. What I'd bring to your move is the discipline of getting a batch with a hard deadline across without betting the morning on it.

I'm in Lisbon and have worked remotely since 2019. I'd like to talk.

Sam Rivera
sam@example.com
