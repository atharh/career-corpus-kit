---
artifact: cover-letter
application: kestrel-freight-network-engineering-lead-dispatch-data
lifecycle: in-flight
generated: 2026-12-30
corpus_pin:
sources:
  - corpus/profile.md
  - corpus/LESSONS.md
  - corpus/through-lines.md
  - corpus/tidewater/background.md
  - corpus/tidewater/batch-window.md
  - corpus/tidewater/oncall-rebuild.md
  - jd.md
---

Dear Kestrel hiring team,

I'm applying for the Engineering Lead role in Dispatch Data. I already work on a version of your problem: turning freight bookings into dispatch instructions overnight, with a contractual 06:00 delivery time and a morning of phone calls when it's missed.

I've been a backend engineer for 12 years, more than seven of them at Tidewater Logistics, a freight-booking company. When our nightly job had crept from about 40 minutes to over three hours, I was the one getting woken by it. I found it was reprocessing every historical partition on every run and changed it to process only what had changed. The team that owned the scheduler objected, reasonably, that a silently stale dispatch file is worse than a late one. So I ran both pipelines side by side for three weeks and compared the output every night. That caught two real bugs before cutover, and runtime roughly halved. It's how I would want to move your batch workloads onto event streaming: prove the new path against the old one before any customer depends on it.

On-call is where I learned the most about people. I triaged a full quarter of pages and removed alerts that needed no action. I also cut the rotation from eight engineers to five, which was a mistake: it loaded the people already carrying the most. One of them told me so, and I reversed it after about seven weeks and wrote up why. Out-of-hours pages went from 31 in the first quarter of 2023 to 9 in the fourth, mostly thanks to the alert work. Since then I ask what a process change will feel like in week five for the person with the most pages.

You should know two things up front. I haven't line-managed anyone. I have led projects and mentored two junior engineers, but hiring and performance management would be new responsibilities for me. On Kubernetes, I deploy to it; I haven't run a cluster.

I'm in Lisbon and have worked remote-first since 2019. I'd welcome a conversation about what makes your 05:00 hand-off hard today and where my experience fits.

Sam Rivera
