---
artifact: cover-letter
application: kestrel-freight-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-12-30
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/bellhaven/clinic-search.md
  - corpus/capabilities/postgresql.md
  - jd.md
---

Dear Kestrel hiring team,

I'm applying for the Engineering Lead role in Dispatch Data. An overnight build that depots are waiting on is a problem I know from the inside. At Tidewater Logistics I work on the services that turn a booked container shipment into dispatch instructions, which customers are contractually due by 06:00.

I've been a backend engineer for over twelve years, the last several in freight. The work I'd bring to you is making overnight systems dependable and changing them carefully while people rely on the output.

By mid-2021 our nightly dispatch job had stretched from about 40 minutes to over three hours. Everyone, reasonably, blamed volume. I profiled it and found it was reprocessing all of history on every run. The team that owned the scheduler worried that an incremental version could quietly send out stale files, and they were right to. So I ran both pipelines side by side for three weeks and compared the output every night. That caught two real bugs before cutover, and runtime roughly halved.

The pager from that pipeline led me to our on-call rotation. I sorted a quarter's worth of pages, found that 19 of 31 needed no human action, and cleaned up the alerts. I also cut the rotation from eight people to five, which was a mistake: it loaded more nights onto the people already carrying the most. I reversed it after about seven weeks and wrote up why. By the end of the year out-of-hours pages were down to 9, mostly thanks to the alert cleanup. I now ask what a change will feel like in week five for the person with the most pages.

You should know where I'd be stepping up. I haven't had direct reports, so hiring and performance conversations would be new to me. I have mentored two juniors, led a three-person squad technically, and led projects across a team boundary. On Kubernetes, I deploy to it but have never run a cluster.

I'm based in Lisbon and have worked remotely since 2019. I'd welcome a conversation about the 05:00 hand-off and what currently puts it at risk.

Sam Rivera
sam@example.com
