Sam Rivera
Lisbon · sam@example.com

**Re: Engineering Lead, Dispatch Data**

Dear Kestrel hiring team,

Your overnight build has to reach depots by 05:00. For the past several years I have worked on a freight pipeline with the same kind of promise: dispatch instructions due to customers by 06:00, under contract.

By mid-2021 that job had crept from about 40 minutes to over three hours. The assumption was data volume. I profiled it and found that every run reprocessed every historical partition. The team that owned the scheduler was rightly worried that incremental processing could produce a stale dispatch file, which is worse than a late one. So I ran the old and new pipelines side by side for three weeks and compared the output every night. That caught two real bugs before cutover, the runtime roughly halved, and two other teams later took up the pattern. It is how I would approach moving your batch workloads onto event streaming without your customers noticing.

On-call is the other part of your role I know well. I went through a full quarter of pages before changing anything, found that 19 of 31 needed no action, and cleaned up the alerts. By the end of the year we were at 9 a quarter. I also got one thing wrong: I shrank the rotation from eight people to five, which put more load on the people already carrying the most. One of them told me, and I reversed it after about seven weeks and wrote up why. Since then I have asked of every process change what it will feel like in week five for the person with the most pages.

You should know where I would be stepping up. I have led projects, been tech lead of a small squad and mentored two junior engineers, but I have not line-managed: no one has reported to me, and I have not held formal performance conversations. My Kafka experience is limited to four months of work at Bellhaven on something we later deleted, so I cannot offer the deep production experience you describe. On Kubernetes, I deploy services to it; I have not run a cluster.

What I do bring is 12 years in software, Postgres and Airflow, direct experience of a freight deadline that matters, and a record of getting changes through with people I had no authority over. If that is a foundation you would build a lead on, I would very much like to talk.

Kind regards,
Sam Rivera
