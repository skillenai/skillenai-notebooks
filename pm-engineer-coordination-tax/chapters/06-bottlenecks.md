# Finding the next bottleneck

In Cherny’s account, a bug he shipped made Claude forgetful for two weeks. When the team replayed the review with the full code available, one model still missed it. A later model caught it. The useful management detail is that the failure became a case the team could run again. [Cherny describes the process here](https://borischerny.com/ai/2026/12/21/software-singularity.html).

That example suggests a discipline for any team adopting AI. Keep the protection a review is supposed to provide. Find out how often people are paying to rediscover the same answer.

## Follow a change all the way through

Pick one recurring customer problem. For the date importer, the outcome might be the share of customers who complete an import without correcting a date or contacting support. Set a safety measure alongside it, such as confirmed misinterpretations per thousand imports.

For two weeks, follow every comparable request from the first report through release and customer verification. Keep unfinished requests in view. Record when each decision was requested, who could make it and when work could proceed. Separate active work from waiting. If two approvals run in parallel, only the slower one delays the next step.

| What you observe | What to try | What would count as progress |
| --- | --- | --- |
| Work stops until planning day | Give one engineer a customer outcome and a menu of reversible experiments | Less time to the first customer test |
| Reviewers keep asking for the same evidence | Generate that evidence with each change and retain escalation for exceptions | Shorter review queues without more regressions |
| Approved changes sit in a release queue | Trial smaller flagged releases with rollback and monitoring | Earlier customer benefit at comparable failure rates |
| Releases accelerate but the problem persists | Give the owner access to support cases and permission to stop an unsuccessful experiment | More successful imports and less rework |

## Run a comparison that can disappoint you

For the next two weeks, change one rule for a randomly selected subset of eligible, low-risk requests. Keep the old process for the rest. For example, let the assigned engineer test a reversible interface change without a planning meeting. Leave changes to stored data under the existing review. Record any exceptions and any waits shifted onto reviewers or support staff.

Compare the median and the slowest tenth of elapsed times, the share still waiting at a common follow-up date, and customer outcomes. Allow equal follow-up for both groups. Small teams may need several cycles. A shared reviewer can also speed up for everyone when their queue shrinks, making the comparison conservative.

If the queue shrinks and customers see no improvement, investigate problem selection. If errors rise, restore the protection and redesign the experiment. If both speed and quality improve, look again for the step that now takes longest.

The most revealing question to ask on Monday morning may be the simplest. **When an engineer finishes a week’s work before lunch, what are they trusted to do after lunch?**
