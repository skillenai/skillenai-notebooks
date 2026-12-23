# Managing for the next bottleneck

[Boris Cherny describes a defect that made Claude forgetful for two weeks](https://borischerny.com/ai/2026/12/21/software-singularity.html). It passed every human and automated check. When the team replayed the review, Opus 4.6 missed the bug again. Opus 4.7, released ten weeks later, caught it.

The failure gave the team a test it could run against every subsequent model. That’s a concrete way to decide when a review can be automated.

## Where to look for the next constraint

| Where work waits | What to measure | What to change |
| --- | --- | --- |
| An engineer finishes the backlog | Time until the next useful project starts | Give the engineer a customer outcome to own and authority to choose the next experiment. |
| An experiment needs approval | Time from proposal to first customer test | Preapprove reversible experiments within explicit limits on data, cost and exposure. |
| Code waits for review | Time waiting for a reviewer versus time spent reviewing | Automate recurring checks. Send exceptions to the people qualified to judge them. |
| Reviewed code waits for release | Time from approval to customer availability | Let teams release small changes independently with monitoring and rollback. |

Test one change at a time on comparable work. Track customer outcomes, defects and time spent by other teams. A shorter review queue is worth little if it creates a longer support queue.

**Every time AI makes one step faster, ask which decision now sets the pace and who has the authority to make it.**
