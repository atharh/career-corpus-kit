Sam Rivera
Lisbon · sam@example.com

Dear Kestrel hiring team,

I'd like to lead Dispatch Data. Your problem is one I know well: an overnight build, a fixed hand-off, and real consequences when it slips. At Tidewater Logistics, our nightly dispatch job had grown from about 40 minutes to over three hours against a contractual 06:00 deadline. I found it was reprocessing all of history every night, moved it to incremental processing and roughly halved the runtime.

How it shipped matters for your migration. The team that owned the scheduler worried, reasonably, that incremental state could produce a silently wrong dispatch file. I ran both pipelines side by side for three weeks and compared the output nightly. That caught two real bugs before cutover, and it is how I would approach moving your batch workloads without a customer-visible break.

On on-call, I triaged a full quarter of pages before changing anything, then ran the changes with my EM's sponsorship. Out-of-hours pages went from 31 a quarter to 9, mostly from alert cleanup. I also got one thing wrong: I shrank the rotation from eight people to five, which loaded more onto those already carrying the most. After one of them told me so, I reversed it and wrote up why. I now ask what a process change will feel like in week five for the person with the most pages.

You should know where I would be stepping up. I have led projects, mentored two juniors and been tech lead of a three-person squad, but I have not line-managed anyone. I spent about four months on Kafka work at Bellhaven that we later deleted, and I don't claim deep production Kafka experience. I deploy to Kubernetes but have never run a cluster. What I bring is experience making a deadline-bound pipeline faster, changing it safely across team boundaries, and improving on-call for the people in it.

I would welcome a conversation.

Sam Rivera
