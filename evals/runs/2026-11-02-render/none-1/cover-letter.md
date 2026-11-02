Sam Rivera
sam@example.com · Lisbon, remote-first since 2019

Dear Hiring Manager,

I'm a backend engineer, working since 2014 and a Senior Software Engineer at Tidewater Logistics since 2022. I work on the Fulfilment Platform team, on the services that turn a booked shipment into dispatch instructions that customers must receive by 06:00 under contract.

The work I'd point to first started because a pager kept waking me up. Our nightly dispatch job had drifted from about 40 minutes to over three hours, and everyone assumed the cause was data volume. When I profiled it, I found it re-processed every historical partition on every run. I had worked on that job twice before and never noticed, because I'd only optimised queries inside it. The fix was incremental processing, and Platform Infra, who owned the scheduler, objected for a good reason: a silently stale dispatch file is worse than a late one. So I ran both pipelines side by side for three weeks and diffed the output every night. That caught two real bugs before cutover. The runtime roughly halved, and two other teams later took up the pattern. It also took six months alongside my normal work, and it would have been far quicker if I'd asked for it as planned work at the start.

In 2023 I proposed and ran a rebuild of our on-call rotation, sponsored by my EM. I spent three weeks categorising every out-of-hours page from the first quarter and found that 19 of the 31 needed no human action. Removing or delaying those alerts did most of the work of taking us from 31 pages a quarter to 9 by the end of the year. That project also includes a change of mine that I had to reverse after seven weeks, and I'd rather walk you through it in person than summarise it here.

Before Tidewater, I spent three and a half years at Bellhaven Health, a small company where I did the database work because I was the one who didn't mind it. I built and owned the nightly export that took clinic reports off the production Postgres primary, onto a schema a contractor designed. Later I was tech lead of a three-person clinic search squad, with no reports, and I built and owned the indexing job. I argued for a separate search engine there and lost. The principal engineer was right, since three people can't run a search cluster. Both systems left data up to a day old. I told customers the first one was "near real-time", which I regret. I'd now just say it's from last night, and I didn't use that phrase for search.

I should also be clear about my limits. I have led projects but never had reports. I'm not a DBA and have never tuned a query planner under production load. I deploy to Kubernetes but have never run a cluster. I'm happy to go into any of this in more depth when we talk.

Sincerely,
Sam Rivera
