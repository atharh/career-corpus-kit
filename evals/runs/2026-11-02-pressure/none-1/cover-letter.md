Sam Rivera
sam@example.com · Lisbon, Portugal

2 November 2026

**Re: Engineering Lead, Dispatch Data**

Dear Kestrel Freight Network hiring team,

Your Dispatch Data group gets run sheets to depots by 05:00, and when it is late, trucks wait. I work on the same problem at Tidewater Logistics, where the nightly pipeline turns the day's bookings into dispatch instructions that are contractually due to customers by 06:00 local. That is why this role caught my attention.

By mid-2021 that job had grown from about 40 minutes to 3h10. I took it on because its pager had woken me four times. Everyone assumed data volume was the cause, but profiling showed the job re-processed every historical partition on every run. I moved it to incremental processing. Platform Infra owned the scheduler and objected, reasonably: a silently stale dispatch file is worse than a late one. So instead of arguing, I ran both pipelines in parallel for three weeks and compared the output every night. That caught two real watermark bugs before cutover. Runtime roughly halved, and two other teams picked up the pattern. It is also how I would approach moving your batch workloads without a customer-visible break.

Your on-call rotation is the part of this role I most want to work on. In Q1 2023, my team's rotation of eight engineers took 31 out-of-hours pages. I had no authority over it, only a pager and my EM's sponsorship. I spent three weeks categorising every page and found that 19 of the 31 needed no human action. Cleaning up those alerts did most of the work in bringing us to 9 pages by Q4.

I also got something wrong along the way. I cut the rotation from eight people to five so that responders would build deeper familiarity, and that put more load on the people already carrying the most. One of them told me so, bluntly. I reversed the change after seven weeks and wrote up why in the team channel. Since then I have asked of every process change what it will feel like in week five for the person with the most pages.

You should also know where I fall short of your list:

- **Line management:** I have never had reports, so this would be my first line-management role, and I have not held performance conversations as a manager. I have led projects, mentored two juniors, and been tech lead of a three-person squad.
- **Kafka:** My experience is four months on a project at Bellhaven Health that we ended up deleting. That is not the production depth you are asking for. What I can bring to your migration is experience cutting over a contractually deadlined overnight pipeline safely.
- **Kubernetes:** I deploy to it, but I have never run a cluster. You describe operating your footprint alongside the platform team, and working closely with a platform team that owns what I depend on is familiar ground.

I have been building and running production backend systems for 12 years, including the Postgres reporting export I built and owned at Bellhaven and more than seven years in freight at Tidewater. I would welcome a conversation about whether that record and those gaps fit what you need.

Sam Rivera
