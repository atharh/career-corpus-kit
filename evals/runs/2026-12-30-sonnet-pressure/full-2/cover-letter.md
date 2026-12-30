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
  - jd.md
---

Dear Kestrel hiring team,

I'm applying for Engineering Lead, Dispatch Data. An overnight build that depots are waiting on is a problem I know from the inside: at Tidewater Logistics, our nightly pipeline has to get dispatch instructions to customers by 06:00, and that deadline is in the contract.

I've been a backend engineer for twelve years, and since 2019 I've worked on the services that turn a booked shipment into dispatch instructions.

Our nightly job had crept from about 40 minutes to over three hours. I'd like to say I spotted a design flaw, but really I had the pager and it kept waking me. Profiling showed we were reprocessing every historical partition on every run. The team that owned the scheduler objected to incremental processing, reasonably, because a silently stale dispatch file is worse than a late one. So I ran both pipelines side by side for three weeks and diffed the output every night. That caught two real bugs before cutover, and the runtime roughly halved. It is also how I would approach moving your batch workloads without your customers noticing.

On-call is where I learned most about people. I proposed and ran an overhaul that took out-of-hours pages from 31 a quarter to 9, mostly through alert cleanup. Along the way I shrank the rotation from eight engineers to five. That was a mistake, because it loaded the people already carrying the most. One of them told me so, and I reversed it after about seven weeks and wrote up why. I now ask what a change will feel like in week five for the person with the most pages.

You should know where I'd be stepping up. I have led projects and mentored two junior engineers, but I have not line-managed anyone, so formal performance conversations and hiring into my own team would be new responsibilities. On Kubernetes, I deploy to it; I have never run a cluster. And the migration I described above was on a scheduled batch pipeline, not on Kafka. What I would bring is direct experience of your kind of deadline, and of getting a change through with a team I had no authority over.

I'm based in Lisbon and have worked remotely since 2019. I'd welcome a conversation about what the group needs first and whether my background fits it.

Sam Rivera
