Sam Rivera
sam@example.com · Lisbon

Dear hiring manager,

I'm a backend engineer, and since 2019 I've worked at Tidewater Logistics on Fulfilment Platform, the services that turn a booked freight shipment into dispatch instructions due to customers by 06:00.

The work I'd point to first started because a pager kept waking me up. Our nightly dispatch job had drifted from about 40 minutes to over three hours, and I got woken by it four times. Profiling showed it re-processed every historical partition on every run, in a job I'd worked on twice before without noticing. I moved it to incremental processing. The team that owned our scheduler objected that a silently stale dispatch file is worse than a late one, and they were right to worry, so I ran both pipelines in parallel for three weeks and diffed the output every night. That caught two real bugs before cutover. Runtime roughly halved, and two other teams picked up the pattern. It also took six months of evenings and edges, when asking for planned time at the start would have got it done in about six weeks.

Later I proposed and ran a rebuild of our on-call rotation. Out-of-hours pages went from 31 in Q1 2023 to 9 in Q4, mostly because I categorised every page first and found that 19 of the 31 needed no action. I also cut the rotation from eight people to five, reasoning that people who saw it more often would respond better. I had thought about the quality of the response and not the load on the responders, and I'd put more of it on the three people already carrying the most. One of them told me so, bluntly. I reversed it after seven weeks and wrote up why in the team channel.

Before Tidewater I spent three and a half years at Bellhaven Health, a clinic-scheduling company, where I built the nightly export that got customer reports off the production database, and the indexing job behind clinic search.

I should be clear about the edges. I've led projects but never had reports. I deploy to Kubernetes and have never run a cluster. I've built a lot around Postgres and I'm not a DBA.

I'd be glad to talk through any of this in more detail.

Sam Rivera
