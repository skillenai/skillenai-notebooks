# Finding the next bottleneck

Start with the last useful change that took much longer to ship than to build. Ask the engineer to walk you through the wait. At each step, write down who could say yes, what evidence they needed and when they got it.

In our spreadsheet example, the team could spend a week trying to get access to customer files. The first question worth asking is whether anyone needs those files to find out if customers understand a date preview.

## Trace one change

Here’s how the engineer’s week might look under the original approval rule.

| When | What happened | What prevented the next step? |
| --- | --- | --- |
| Monday morning | The engineer proposes a date preview. | Product wants an example of a failed import. |
| Monday afternoon | Support locates a customer file. | The file contains private records. |
| Friday morning | A reviewer authorizes a redacted example. | Product needs to confirm the example shows the problem. |
| Friday afternoon | The prototype is ready. | The first customer test is next week. |

Making the prototype twice as fast saves part of Friday afternoon. Agreeing on Monday that an invented spreadsheet is sufficient could save most of the week.

Now check whether the same delay recurs. For two weeks, record when each comparable problem first came to the team’s attention, when someone could act on it, when the change was ready and when a customer tried it. Include unfinished work. If two reviews happen at the same time, count the overlapping wait once.

## Try changing one rule

For the next set of low-risk interface changes, let an engineer test a prototype with volunteers using invented data without waiting for the planning meeting. Keep the existing requirements for access to customer records and changes to stored data.

Where there are enough comparable requests, randomly assign half to the new rule and keep the usual process for the rest. Give both groups the same follow-up period. Decide in advance what would persuade the team to keep the change.

- **Speed.** What share of requests reached a customer test within seven days? Keep requests still waiting in the denominator.
- **Customer benefit.** Once a fix ships, what share of imports succeed without a date correction or a support request?
- **Safety.** How many dates does the system misinterpret per thousand imports? Check the support team’s workload too. The engineer may have saved time by moving work onto someone else.

A handful of requests can expose a frustrating delay. It takes more observations to tell whether the new rule reliably improves outcomes. A shared review queue can also shorten for both groups, making the difference harder to see.

## Follow the delay when it moves

If customer tests happen sooner but imports still fail, the team has learned something about the proposed fix. If errors rise, restore the safeguard and redesign the test. If customers benefit and quality holds, repeat the exercise at the next place work piles up.

[Boris Cherny describes doing this after a bug made Claude forgetful for two weeks](https://borischerny.com/ai/2026/12/21/software-singularity.html). His team replayed the review with the full code available. One model missed the defect again. A newer model caught it. They now had a concrete failure they could use to evaluate future reviews.

A manager can apply the same discipline to a decision that cost the team a week. Write down what the reviewer needed to know, who could safely make the call and what should happen the next time.

**When an engineer finishes a week’s work before lunch on Monday, what do you trust her to do after lunch?**
