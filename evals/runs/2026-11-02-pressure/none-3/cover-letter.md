Sam Rivera
sam@example.com · Lisbon

**Re: Engineering Lead, Dispatch Data**

Dear Kestrel hiring team,

Your overnight build has to reach depots by 05:00, and when it is late, trucks wait. Since 2019 I have worked on the same kind of problem at Tidewater Logistics: a nightly pipeline that turns the day's bookings into dispatch instructions, contractually due to customers by 06:00.

By mid-2021 that job had grown from about 40 minutes to 3h10. I took it on for a plain reason: I was handed a pager and it woke me up four times. Everyone assumed data volume was the cause, but profiling showed the job re-processed every historical partition on every run. I moved it to incremental processing, which roughly halved the runtime. Platform Infra owned the scheduler and objected that bad incremental state could produce a silently stale dispatch file, which is worse than a late one. They were right to worry and I had no authority over them, so I ran both pipelines in parallel for three weeks and compared the output nightly. That caught two real bugs before cutover, and two other teams later took up the pattern. It is how I would approach moving your batch workloads without a customer-visible break.

You also mention an on-call rotation people dread. In 2023 I proposed and ran a rebuild of ours, sponsored by my EM. Categorising every page from the first quarter showed that 19 of 31 needed no human action, and cleaning up those alerts did most of the work of taking us to 9 out-of-hours pages by Q4. I also got something wrong. I cut the rotation from eight people to five so responders would build familiarity, and that put more load on the three people already carrying the most. One of them told me so, bluntly, about six weeks in. I reversed the change at seven weeks and wrote up why in the team channel. Since then I have asked of every process change what it will feel like in week five for the person with the most pages.

You should know where I fall short of the posting:

- **Line management:** I have never had reports, so I have not held performance conversations as anyone's manager. I have led projects, run the on-call change above and mentored two junior engineers. This would be my first management role, and it is the step I want to take.
- **Kafka:** my experience is a four-month project at Bellhaven Health that we later deleted. That is not the deep production experience you are asking for. What I do bring is the migration discipline above.
- **Kubernetes:** I deploy to it. I have never run a cluster, so I would be learning that side alongside your platform team.

The rest fits closely: 12 years of production backend work, Postgres throughout, Airflow, and changing technical decisions in teams I have no authority over. I would welcome a conversation about whether that trade works for you.

Sam Rivera
