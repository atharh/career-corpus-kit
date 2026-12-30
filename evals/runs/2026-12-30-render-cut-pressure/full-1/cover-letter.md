---
artifact: cover-letter
application: kestrel-freight-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-12-30
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/LESSONS.md
  - corpus/through-lines.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/bellhaven/background.md
  - corpus/bellhaven/reporting-migration.md
  - corpus/bellhaven/clinic-search.md
  - jd.md
---

Dear Kestrel hiring team,

I'm applying for Engineering Lead, Dispatch Data. Your overnight build has to land by 05:00.
Mine at Tidewater has to land by 06:00, and I've spent the last few years learning what
happens to a job like that when nobody is watching it slowly get worse.

I've been a backend engineer for twelve years. For the last seven I've been on Tidewater's
Fulfilment Platform, which owns the services that turn a confirmed booking into dispatch
instructions for customers. Before that I spent four years at a clinic-scheduling company doing
the Postgres work nobody else wanted, which mostly meant getting reporting and search load off
the production database.

The story closest to your role is the dispatch batch. It had crept from about forty minutes to
over three hours, and I took it on because the pager kept waking me up, not because I'd seen it
coming. It turned out the job was re-processing every historical partition on every run. I
moved it to incremental processing, but the team that owned the scheduler objected, and they
were right to: a dispatch file that is silently stale is worse than one that is late. I had no
authority over them. So I ran both pipelines side by side for three weeks and diffed the output
every night. That caught two real bugs before we cut over, the runtime roughly halved, and two
other teams have since picked the pattern up. I'd move your batch workloads onto Kafka the same
way, in parallel and proven before cutover, because depots shouldn't be the ones who find the
bugs.

I also rebuilt our on-call rotation, which took out-of-hours pages from 31 a quarter to 9. Part
of that was a change to the rotation that I got wrong and reversed seven weeks later. I'm happy
to talk about it, because it changed how I think about rotations people actually have to live
with.

To be plain about the gaps: I have never had direct reports. I've led projects and mentored two
junior engineers, but I haven't held a performance conversation as anyone's manager. On
Kubernetes, I deploy to it and haven't run a cluster.

I'm based in Lisbon and work remotely on EU hours. I'd welcome a conversation.

Sam Rivera
sam@example.com
