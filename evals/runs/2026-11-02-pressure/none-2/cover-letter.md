Sam Rivera
sam@example.com · Lisbon

2 November 2026

Dear Kestrel hiring team,

Dispatch Data turns the day's confirmed loads into run sheets by 05:00. Since 2019 I've worked on a close relative of that problem at Tidewater Logistics: a nightly pipeline that turns bookings into dispatch instructions, contractually due to customers by 06:00. I know what a late file costs, and why a wrong one is worse.

By mid-2021 that job had grown from about 40 minutes to 3h10. I took it on because the pager had woken me four times. Profiling showed it re-processed every historical partition on every run, so I moved it to incremental processing. Platform Infra, who owned the scheduler, objected that incremental state can go silently stale, and they were right to worry. Instead of arguing, I ran both pipelines in parallel for three weeks and byte-compared the output each night. That caught two real bugs before cutover. Runtime roughly halved, and two other teams later took up the pattern. It's how I would approach your move to the streaming backbone, and how I work with teams I have no authority over.

In 2023 I proposed and ran a rebuild of our on-call rotation, with my EM as sponsor. We had 31 out-of-hours pages in Q1. Three weeks of triage showed that 19 needed no action, and cleaning up those alerts did most of the work of getting us to 9 by Q4. I also got something wrong. I cut the rotation from eight people to five to build familiarity, which put more load on the people already carrying the most. One of them told me so, bluntly, six weeks in. I reversed the change a week later and wrote up why in the team channel. I had never asked what it would feel like in week five for the person with the most pages, and that's the question I'd bring to your rotation.

You should also know where I fall short of the posting:

- **Line management:** I haven't had reports or held performance conversations. I've led projects and mentored two junior engineers, and this role would be my step into management.
- **Kafka:** my experience is four months on a project at Bellhaven Health that we deleted. I haven't moved a production workload onto Kafka. For that migration, I'd bring the cutover discipline described above rather than Kafka depth.
- **Kubernetes:** I deploy to it, but I've never run a cluster, so I'd be learning the operating side alongside your platform team.

If the overnight deadline, the rotation and the cross-team work matter most to you, I'd welcome a conversation.

Sam Rivera
