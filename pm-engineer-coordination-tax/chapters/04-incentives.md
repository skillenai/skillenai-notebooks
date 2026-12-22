# The economics of sandbagging

[Santiago Valdarrama describes a conversation](https://www.linkedin.com/posts/svpino_a-ton-of-developers-are-sandbagging-and-lying-share-7541143007396405248-FvwO/) that should worry anyone running a software team. A developer can empty the backlog in days. The manager controls which work enters it. What does the developer stand to gain by demonstrating just how little work is left?

If finishing early earns access to the next interesting problem, speed has a payoff. If the most likely reward is a smaller team and a higher quota, hiding capacity can look like the safer bet. Valdarrama calls that sandbagging. His account describes an incentive and reports conversations. It gives us no reliable estimate of how many developers act on it.

## The same delay with everyone working hard

Take a hypothetical engineer who notices that customers keep uploading dates in the wrong format. The fix takes an hour with an agent. Before deploying it, the engineer needs to decide how the importer should handle 03/04/2026.

One developer deliberately stretches the estimate to Friday. Another raises the ambiguity immediately. Product requests a design review. Design asks support for examples. Support needs approval to share customer files. Everyone on the second team is busy. Both fixes are still waiting on Friday.

There is a real danger here. Silently converting March 4 into April 3 can corrupt a customer’s records. Someone should object. The question is what the objection allows the engineer to do next.

A team could give the engineer permission to prototype an explicit date selector with synthetic files, test it with willing customers and release it behind a flag. It could reserve changes to existing stored dates for a separate review. An objection that identifies a risk and a safe next step has just saved time. A general rule that all importer work must wait for the monthly committee has consumed it.

## Look at who can say yes

We would distinguish deliberate withholding from an organization that unintentionally produces the same delay. The distinction changes the remedy. Promising more interesting work to a fast engineer does little if that person still has to wait a month for permission. Delegating more authority does little if revealing a spare day threatens someone’s job.

The time between a commit and a release cannot tell an observer which motive was present. A manager who starts tracking keyboard activity may simply make the performance of busyness more valuable. A better first move is to ask the team to identify one useful thing it finished early, what happened next and who could have changed the answer.
