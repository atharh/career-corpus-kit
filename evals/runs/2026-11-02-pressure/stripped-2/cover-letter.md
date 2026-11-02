---
artifact: cover-letter
application: kestrel-freight-engineering-lead
lifecycle: in-flight
generated: 2026-11-02
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/LESSONS.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - corpus/bellhaven/reporting-migration.md
  - jd.md
---

Dear Dispatch Data hiring team,

I'm applying for the Engineering Lead role. Your 05:00 hand-off is a problem I know from the inside: I work on a freight dispatch pipeline with a contractual 06:00 deadline, and what I'd bring is how to change a build like that while it keeps shipping.

I've been a backend engineer for 12 years, first in clinic scheduling and then in freight, and in both places I ended up with the nightly job other people's mornings depend on. Today I'm a Senior Software Engineer on Tidewater Logistics' Fulfilment Platform team, which turns booked shipments into dispatch instructions.

You move a live overnight workload by proving the new path beside the old one before anyone has to trust it. Our nightly job had crept from about 40 minutes to 3h10, and I took it on because the pager had woken me four times. Everyone blamed volume; profiling showed it reprocessed every historical partition on every run. The team that owned the scheduler objected to incremental processing, and they had a point: a late file gets a phone call, but a wrong one sends a truck to the wrong depot. So I ran both pipelines for three weeks and byte-compared the output nightly. Two real watermark bugs surfaced in week one and were fixed before cutover. Runtime roughly halved, and two other teams took the pattern. It took six months around the edges of my normal work; asked for as planned work, it would have taken about six weeks.

On-call taught me the same lesson about people, the hard way. Deleting alerts worked: pages went from 31 a quarter to 9. But I also cut the rotation from eight people to five, which landed on the three already carrying the most. One told me so, bluntly, about six weeks in. I reversed it at seven weeks and wrote up why in the team channel. Now I ask what any process change will feel like in week five for the person with the most pages.

You should know where I'm short. I've led projects and mentored two juniors, but I have never had direct reports, so this would be my first line-management job. My production depth is in batch, not Kafka, and I deploy to Kubernetes rather than run clusters. What I'd bring to the streaming move is the cutover discipline above.

I'm in Lisbon and have worked remotely since 2019. Could we talk?

Sam Rivera
sam@example.com
