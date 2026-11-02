---
artifact: cover-letter
application: kestrel-freight-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-11-02
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/through-lines.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - jd.md
---

Dear Kestrel hiring team,

I'm applying for Engineering Lead, Dispatch Data, because I already work on a close cousin of your overnight build. At Tidewater Logistics, a nightly job turns the day's bookings into dispatch instructions, and customers have them by a contractual 06:00. I know what that deadline does to the people holding the pager, and how to change the job underneath it without breaking a morning.

I've been a backend engineer for 12 years, the last seven in freight. I'm a senior engineer on Tidewater's Fulfilment Platform team, working on the services between a customer confirming a shipment and the dispatch instructions going out.

The way to move a batch workload people depend on is to prove it before you cut over, and I learned that from a pager. Our nightly job had crept from about 40 minutes to 3h10 and it woke me four times, so I profiled it and found it re-processing every historical partition on every run. I wanted to make it incremental. The team that owned the scheduler objected, and they were right to: a late file gets a phone call, but a wrong file sends a truck to the wrong depot. I had no authority over them and I'm bad at winning arguments, so I ran both pipelines for three weeks and byte-compared the output every night. Two real watermark bugs surfaced in the first week and were fixed before cutover. Runtime roughly halved, and two other teams later took the pattern.

I went at our on-call rotation the same way, categorising a full quarter's 31 out-of-hours pages before changing a rule. Nineteen needed no human action. By the end of that year we were at nine a quarter.

You should know where my experience stops. I have led work, not people: I've mentored two juniors but never had reports. I deploy to Kubernetes and have never run a cluster, and I wouldn't claim deep production Kafka. What I'd bring to your move onto streaming is the cutover discipline above and years spent close to the problem it has to protect.

I'm in Lisbon and have worked remotely since 2019. Could we talk?

Sam Rivera
sam@example.com
