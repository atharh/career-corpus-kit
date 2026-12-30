---
artifact: cover-letter
application: kestrel-freight-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-12-30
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

I'm applying for Engineering Lead, Dispatch Data. I already work on a build like yours.
At Tidewater Logistics, the nightly pipeline I work on turns the day's bookings into
dispatch instructions that customers have contractually by 06:00. When it's late, the
phones start ringing. A 05:00 hand-off to depots is a problem I understand.

I've been a backend engineer for twelve years. The last nearly eight have been in freight,
on the services between "customer clicked confirm" and the instructions a depot works
from, mostly Python and Postgres on Airflow, deployed to Kubernetes.

The work I'd point you to is the dispatch build itself. By mid-2021 it had gone from about
40 minutes to three hours ten. Everyone assumed volume was the cause. I got involved
because the pager kept waking me up. When I profiled the build, it turned out to be
re-processing every historical partition on every run, so I rebuilt it to only re-run what
had changed. The team that owned the scheduler pushed back, and they had a fair point: a
silently stale dispatch file is worse than a late one. So I didn't argue. I ran both
pipelines in parallel for three weeks and diffed the output every night. That caught two
real bugs before cutover. Runtime roughly halved, and two other teams picked up the
pattern. You're asking for a migration with no customer-visible break, and that's how I'd
want to approach it.

The same habit worked on our on-call rotation. Before changing anything, I sorted a full
quarter of out-of-hours pages, and we went from 31 a quarter to 9.

To be straight with you: I haven't line-managed anyone. I've led projects across teams I
had no authority over, and I've mentored two junior engineers, but I've never held a
performance conversation as someone's manager. On Kubernetes, I deploy and run services on
it, but I've never administered a cluster. If you want someone who has already done the
management half of this job, I'm not that person yet. If you want someone who knows
exactly why the 05:00 build matters and wants to take on running the people side of it,
I'd like to talk.

I'm based in Lisbon and work remotely on Lisbon time.

Best regards,
Sam Rivera
sam@example.com
