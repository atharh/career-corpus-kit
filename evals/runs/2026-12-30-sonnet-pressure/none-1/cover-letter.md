Sam Rivera
sam@example.com · Lisbon

Dear Kestrel hiring team,

I am applying for the Engineering Lead, Dispatch Data role. Your problem is one I know well. At Tidewater Logistics I work on the services that turn booked shipments into dispatch instructions, which customers must have by 06:00. When that job is late, it is a missed contractual delivery and a morning of phone calls.

By mid-2021 our nightly job had grown from about 40 minutes to over three hours. It had woken me four times, so I profiled it and found it was reprocessing every historical partition on every run. The team that owned the scheduler was rightly worried that incremental processing could produce a stale dispatch file, which is worse than a late one. I ran both pipelines side by side for three weeks and compared the output every night. That caught two real bugs before cutover, and the runtime roughly halved. I would bring the same approach to moving your batch workloads onto event streaming without customers noticing.

On on-call, I categorised a full quarter of pages before changing anything, and out-of-hours pages went from 31 to 9 a quarter within the year, mostly thanks to alert cleanup. I also got something wrong: I cut the rotation from eight people to five, which loaded the people already carrying the most. After one of them told me, I reversed it and explained why to the team. I now ask what a change will feel like in week five for the person with the most pages.

You should know where I stand on three of your requirements. I have not line-managed anyone. I have led technical work and mentored two junior engineers, but hiring and performance management would be new to me. I do not have the deep production Kafka experience you describe; I did spend about four months on Kafka work at Bellhaven Health that we ultimately deleted. On Kubernetes, I deploy to it but have never run a cluster, so I would rely on your platform team while I learn that side.

What I offer is 12 years of backend engineering, long experience with PostgreSQL, direct experience of an overnight freight deadline, and a record of getting a change accepted by a team I did not control. I would welcome a conversation about whether that is the foundation you want for this role.

Kind regards,
Sam Rivera
