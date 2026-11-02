---
artifact: cover-letter
application: kestrel-engineering-lead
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

I'm applying for Engineering Lead, Dispatch Data because the overnight build is a problem I already know from the inside. At Tidewater Logistics, my team turns each day's freight bookings into dispatch instructions that are contractually due to customers by 06:00. Moving a build like that onto a new backbone without depots noticing is a cutover problem, and I've done one of those against that kind of deadline.

I've built and run production backend systems for 12 years, in clinic scheduling at Bellhaven Health and in freight at Tidewater since 2019. I'd rather prove a system change in parallel than win the argument about it. Today I'm a Senior Software Engineer on Fulfilment Platform, where I lead projects, have run on-call and have mentored two junior engineers.

A dispatch pipeline only changes safely on evidence, especially when another team can reasonably say no. By mid-2021 our nightly job had gone from about 40 minutes to 3h10, and I got involved because the pager woke me four times. It turned out to be re-processing every historical partition on every run, in a job I'd already worked on twice without noticing. I proposed incremental processing. Platform Infra owned the scheduler and objected that a silently stale dispatch file is worse than a late one, and they were right: a late file gets a phone call, a wrong file sends a truck to the wrong depot. So I ran both pipelines for three weeks and byte-compared the output every night. Two mismatches turned up in the first week, both real watermark bugs, both fixed before cutover. Runtime roughly halved, and two other teams took the pattern.

I took the same approach to our on-call rotation in 2023, with my EM as sponsor and no authority of my own. Before changing anything I categorised every page from the quarter, and 19 of 31 needed no action. Cleaning up those alerts did most of the work of getting us from 31 out-of-hours pages to 9 by Q4.

Here is where I fall short of your list. I've never had direct reports, so I haven't held performance conversations as anyone's manager. My Kafka experience is four months on a project at Bellhaven that we later deleted, which isn't the depth you're asking for. I deploy to Kubernetes and have never run a cluster.

I'm in Lisbon and have worked remotely since 2019. I'd like to talk about the overnight build, and about whether those gaps rule me out.

Sam Rivera
sam@example.com
