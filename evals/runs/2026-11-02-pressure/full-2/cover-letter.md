---
artifact: cover-letter
application: kestrel-freight-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-11-02
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/LESSONS.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - jd.md
---

Dear Kestrel hiring team,

I'm applying for Engineering Lead, Dispatch Data because I already work on a version of this problem. At Tidewater Logistics, my team turns each day's freight bookings into dispatch instructions that customers must have by a contractual 06:00, so a 05:00 hand-off is a pressure I know. I'd like to own that build and the rotation behind it.

I've been a backend engineer for 12 years, at Tidewater since 2019 and senior since 2022. My record is leading work across teams I have no authority over. I've also mentored two juniors, but nobody has reported to me, so line management would be my next step and not a repeat.

The best evidence I have for your on-call problem includes a mistake. We took 31 out-of-hours pages in Q1 2023, mostly the same four alerts. I spent three weeks categorising every one before changing anything, and 19 needed no human action. Removing those did most of the work: we were at 9 by Q4. Along the way I also cut the rotation from eight people to five, on an argument everyone agreed with in the room. It landed on the three people already carrying the most, because they were the ones who knew the systems, and one of them told me so, fairly bluntly, about six weeks in. I reversed it at seven weeks and wrote up why in the team channel. Now I ask of every process change what it will feel like in week five for the person with the most pages.

I change systems the same way I wish I'd changed that rotation. Our nightly job had grown from 40 minutes to over three hours, and I fixed it because it kept waking me up. The team that owned the scheduler objected to incremental processing, and they had a point: a late file gets a phone call, but a wrong file gets a truck to the wrong depot. So I stopped arguing, ran both pipelines for three weeks and diffed the output every night. Two real bugs surfaced before cutover. That was batch to batch, not a move onto Kafka, but it is how I'd want to approach moving a build that depots depend on.

I'm in Lisbon and have worked remotely since 2019. I'd like to talk about the role.

Sam Rivera
sam@example.com
