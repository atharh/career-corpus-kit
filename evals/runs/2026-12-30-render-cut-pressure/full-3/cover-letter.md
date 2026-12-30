---
artifact: cover-letter
application: kestrelfreight-engineering-lead-dispatch-data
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

When the dispatch build is late, trucks wait. I've spent the last few years on the Tidewater
version of that problem, and I'd like to bring what I learned to Dispatch Data. At Tidewater,
the nightly pipeline turns the day's freight bookings into dispatch instructions that
customers have to receive by 06:00 under contract. A run that overruns turns into a morning of
phone calls.

I've been a backend engineer since 2014, nearly eight of those years in freight. I'm a senior
engineer on Tidewater's Fulfilment Platform team, which owns everything that happens after a
customer clicks confirm. Most of my best work there was changing things that other people
depend on, in teams I didn't run.

The dispatch job is a good example. By 2021 it had crept from forty minutes to over three
hours. Everyone assumed the cause was volume. I profiled it and found it re-processed every
historical partition on every run. I proposed incremental processing. The team that owned the
scheduler pushed back, and their worry was fair: if the watermark logic is wrong, you get a
dispatch file that is silently stale, and that sends a truck to the wrong depot. Arguing it out
wasn't going to settle anything, so I ran both pipelines in parallel for three weeks and
compared the output byte for byte every night. Two real bugs came out in the first week and
were fixed before cutover. Runtime roughly halved, and two other teams later adopted the
pattern. I'd use the same approach to move batch work onto a new platform.

I should be straight about one thing: I have never line-managed anyone. I've mentored two
junior engineers, and in 2023 I rebuilt our on-call rotation. Pages fell from 31 a quarter to
9, mostly because I removed alerts that never needed a human. I also made one call about
people that I had to reverse. I shrank the rotation, and that put more load on the three
people already carrying it. I reversed it seven weeks later and wrote up why for the team. Now,
for any change I make, I ask what it will feel like in week five for whoever carries the most.
That isn't the same as having run performance conversations, and I'd rather you heard it from
me.

I'm in Lisbon, working remotely on EU hours. I'd welcome a conversation.

Sam Rivera
sam@example.com
