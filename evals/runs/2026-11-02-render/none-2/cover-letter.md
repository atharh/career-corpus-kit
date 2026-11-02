Sam Rivera
sam@example.com · Lisbon

Dear hiring team,

I'm a backend engineer, Senior at Tidewater Logistics since 2022, working on the services that turn a booked freight shipment into dispatch instructions. Two pieces of work there will tell you more about me than a summary would.

Customers get their dispatch instructions by 06:00, by contract. The nightly job that produces them had crept from about 40 minutes to 3h10 over two years. I took it on because the pager woke me up four times, not because I'd spotted something others had missed. I'd worked on that job twice before and optimised two queries inside it without asking what it was doing. When I finally profiled it, it was re-processing every historical partition on every run. The fix was incremental processing. Platform Infra, who owned the scheduler, objected that bad watermark logic could produce a silently wrong dispatch file, which is worse than a late one. That was a reasonable objection, so I ran both pipelines in parallel for three weeks and compared the output nightly. Two real bugs surfaced and were fixed before cutover. Runtime roughly halved, and two other teams took up the pattern. It took six months alongside normal work. If I'd asked for planned time at the start, I think it would have taken six weeks.

In 2023 our on-call rotation took 31 out-of-hours pages in a quarter. I had no authority over it, just a pager and a sponsor in my EM. I spent three weeks categorising every one of those pages: 19 needed no human action, so those alerts came out or got a recovery delay. Pages fell to 14 the next quarter and 9 by Q4. In between, I cut the rotation from eight people to five, reasoning that more frequent shifts would build familiarity. Everyone agreed in the room. What I hadn't asked was what it would feel like in week five for the person with the most pages, and it landed on the three people already carrying the most. One of them told me so, bluntly, about six weeks in. I reversed it after seven weeks and wrote up why in the team channel. The alert cleanup did most of that drop in pages; the headcount change is not why the number went down.

Before Tidewater I spent over three years at Bellhaven Health, a patient-scheduling company, doing the database work because I didn't mind it. As tech lead of a three-person search squad, with no reports, I argued for a separate search engine and lost to the principal engineer, who was right: three people can't run a search cluster. I built the indexer for the design we chose.

Some limits, so you have them up front. I've led projects and mentored two juniors, but I've never had reports. I deploy to Kubernetes and have never run a cluster. I know Postgres well as someone building on it, and I'm not a DBA.

I work remotely from Lisbon, and I'd be glad to talk through any of this.

Sam Rivera
