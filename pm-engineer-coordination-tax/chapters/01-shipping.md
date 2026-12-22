# Writing more code and releasing more software

An engineer changes how a spreadsheet importer reads dates. She saves the new code, adds a warning for ambiguous dates and writes a test to catch mistakes. She records each of those three changes separately in the team’s code history. Each record is called a **commit**.

Later, the team makes a new version of the software available to customers. That’s a **release**. All three commits went into one release. The customer sees one improvement.

That distinction matters when someone says AI has made developers more productive. What did they count?

## What changed for half a million developers

Mert Demirer, Leon Musolff and Liyuan Yang studied more than 500,000 developers who use GitHub to manage their code. They linked developers’ activity on GitHub to their use of AI tools. By comparing people who adopted the tools with similar developers, they estimated how much activity changed as a result.

Their [2026 working paper](https://www.nber.org/papers/w35275) reports the following estimates for autonomous coding agents, tools that can carry out a programming task on a developer’s behalf.

| What the researchers counted | Estimated cumulative increase |
| --- | ---: |
| Commits | 240% |
| Projects developers worked on | 80% |
| Releases | 30% |

To put those percentages in familiar terms, imagine a team that used to make 100 commits and publish 10 releases in a quarter. Applying the study’s estimates would bring it to **340 commits and 13 releases**.

Why did the number of commits grow so much faster? Perhaps the developers split each task into more commits. Perhaps they put more features into each release. The authors offer another possibility. People still have to review and approve changes, and finished code can pile up while it waits for them.

Counting releases alone can’t distinguish those explanations. It also can’t tell us how long the customer waited for the date fix.

## What Anthropic changed besides the coding tools

[Boris Cherny, the creator of Claude Code](https://borischerny.com/ai/2026/12/21/software-singularity.html), estimates that one product engineer at Anthropic now produces as much as 10 to 100 engineers did a couple of years ago. That’s his assessment of the work his colleagues accomplish. He doesn’t express it in commits or releases, so we can’t use the GitHub study to calculate how far ahead Anthropic is.

His account is useful because he describes specific decisions the company made. Engineers can propose a new product and take responsibility for developing it. That gives them a way to start useful work without waiting for an assignment. When completed changes take too long to reach users, the team examines each step, including security review and release. They use Claude to improve the very tools that move a change into production.

A team that wants to try this approach should first establish where it spends its time.

## How to tell whether the delay is in coding

AI can make the coding itself take longer. In [a randomized experiment by METR](https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf), 16 experienced developers completed 246 tasks in open-source projects they knew well. They took 19% longer on average on tasks where they could use the AI tools available in early 2025. The result is specific to those tools and tasks.

For comparable fixes on your own team, measure how long it takes to write and test the code. Then measure the whole interval from the first customer complaint to the day customers can use the fix.

Suppose coding now takes one day instead of five, but customers still wait three weeks. Where did the other four days go? Start with the first decision in the process. Who can give the engineer permission to begin?
