# From code to customers

[Boris Cherny estimates](https://borischerny.com/ai/2026/12/21/software-singularity.html) that one product engineer at Anthropic now produces as much as 10 to 100 engineers did a couple of years ago. How could one person get that much work through design, code review, security review and release?

In his December 21 essay, Cherny describes two changes that helped. His colleagues used Claude to improve the tools they rely on to merge and release code. Every time they removed a source of delay, the next change could move through the system faster. They also gave individuals room to propose experiments and take responsibility for whole products. An engineer who saw a promising idea could start pursuing it.

One change reduced the wait **after** the engineer wrote the code. The other reduced the wait **before** the engineer could start.

## How much faster does software reach users?

Cherny’s estimate comes from inside one company. A broader view comes from economists Mert Demirer, Leon Musolff and Liyuan Yang. They linked AI tool use to activity by more than 500,000 GitHub developers. In their [2026 working paper](https://www.nber.org/papers/w35275), they compared developers who adopted coding tools with similar developers to estimate how activity changed after adoption.

For autonomous coding agents, the size of the estimated gain depended on the measure.

| What the researchers counted | Estimated cumulative change |
| --- | ---: |
| Commits, each recording a change to the code | +240% |
| Projects developers worked on | +80% |
| Software releases | +30% |

Imagine a team that used to make 100 commits and publish 10 releases in a quarter. Applying those percentages would give it 340 commits and 13 releases. The example shows why an engineering dashboard can look spectacular while customers notice a more modest change in release frequency.

There’s no fixed exchange rate between commits and releases. Developers can split the same work into smaller commits. A team might pack more features into each release. Or a backlog of finished work might be waiting for review. The study’s authors point to human bottlenecks as one explanation. The percentages alone cannot tell us which explanation fits a particular team.

## First check whether coding got faster

In [a randomized experiment by METR](https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf), 16 experienced developers worked on 246 tasks in open-source repositories they knew well. On tasks where they could use early 2025 AI tools, they took 19% longer on average. The result applies to those tools and tasks. It illustrates why assuming a speedup can send a team looking for the wrong problem.

A team investigating its own results needs two clocks. Start one when an engineer begins implementation and stop it when the change is ready for review. Start the other when someone identifies the customer problem and stop it when customers can use the fix.

If the first clock speeds up and the second barely moves, look at the time on either side of implementation. Who can authorize the work? Who can let it ship?
