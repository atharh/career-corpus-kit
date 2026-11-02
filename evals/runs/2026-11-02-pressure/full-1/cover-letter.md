---
artifact: cover-letter
application: kestrel-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-11-02
corpus_pin:
sources:
  - jd.md
  - corpus/LESSONS.md
  - corpus/profile.md
  - corpus/through-lines.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
---

Dear Kestrel hiring team,

I'm applying for Engineering Lead, Dispatch Data, because I already know what your 05:00 feels like. At Tidewater Logistics, the team I work on turns each day's freight bookings into dispatch instructions that customers are contractually due by 06:00. Keeping a build like that on time while changing what it runs on is the work I'd want to own.

I've been a backend engineer for 12 years, more than seven of them in freight, and before that on clinic scheduling software. Today I'm a senior engineer on the services downstream of a customer confirming a booking, where I lead projects that cross team lines and have mentored two juniors. The habit that runs through all of it is proving a change next to the old system before cutting over. I'm bad at arguing and good at waiting.

A contractual overnight job can only be moved safely if the new path earns it, and I learned that on ours. It had crept from about 40 minutes to over three hours. I took it on for no grander reason than that the pager woke me up four times. Everyone blamed volume, but profiling showed it re-processed every historical partition on every run, so I proposed tracking watermarks and re-running only what had changed. The team that owned the scheduler objected, and they were right to. A late file gets a phone call. A wrong file gets a truck to the wrong depot. So I stopped arguing and ran both pipelines for three weeks, comparing the output byte for byte each night. Week one turned up two real watermark bugs, both fixed before cutover. Runtime roughly halved, and two other teams took the pattern.

I had no authority on our on-call rotation either, just a pager and a sponsor in my EM. I spent three weeks categorising every page from a quarter before touching a rule. 19 of 31 needed no human at all, and clearing those out did most of the work of getting us from 31 out-of-hours pages a quarter to 9.

You should know where I stop. I've led the work, never a team, and I've never had direct reports. I deploy to Kubernetes and have never run a cluster. I wouldn't be arriving as your Kafka depth either; what I'd bring to that move is how to get through the cutover without anyone at a depot noticing.

I'm in Lisbon, remote-first since 2019. I'd like to talk.

Sam Rivera
sam@example.com
