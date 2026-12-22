# From code to customers

On December 21, 2026, [Boris Cherny described what had changed at Anthropic](https://borischerny.com/ai/2026/12/21/software-singularity.html). In his account, one product engineer can now produce what took 10 to 100 engineers a couple of years earlier. That’s an extraordinary internal estimate. He gives us neither a common unit of output nor a comparison group. The most useful part of his account is what his team did after writing code became cheap.

They followed the work into design, permission prompts, code review, merging, security review and release. When a step slowed them down, they looked for ways to change it. Engineers could propose experiments and take responsibility for entire products. In that environment, finishing an assignment early gives an engineer time to try something the team hasn’t thought to ask for yet.

## A wider view of the distance to production

Mert Demirer, Leon Musolff and Liyuan Yang linked AI tool usage to activity by more than 500,000 GitHub developers. Their [September revision of a 2026 NBER working paper](https://www.nber.org/papers/w35275) estimates what happened around adoption using matched comparisons. For autonomous coding agents, their estimated cumulative effects depend heavily on what they count.

| Measure | Estimated change |
| --- | ---: |
| Commits | +240% |
| Projects | +80% |
| Releases | +30% |

One release might contain a new product. Another might repair a typo. A team can ship more often by changing release policy alone. Each row has its own baseline, so dividing 30 by 240 cannot tell us how much engineering value was lost.

Still, the choice of metric changes the story a manager would take home. Counting commits suggests more than a tripling of activity. Counting releases suggests a substantial but much smaller gain. The study’s authors point to human bottlenecks as one explanation. The estimates leave room for larger releases, different work and other changes in how developers use GitHub.

## Sometimes the tool itself is the constraint

In [METR’s early 2025 randomized study](https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf), 16 experienced open-source developers tackled 246 tasks in repositories they knew well. With access to the AI tools of that period, they took 19% longer on average. Those developers, tools and tasks differ from Cherny’s. The experiment is a good reason to measure the original coding gain before going looking for its disappearance.

These three accounts measure different things. They cannot tell us that the typical company lags Anthropic by a particular multiple. They suggest a sequence of questions any team can answer. Did implementation get faster? Did customers get the improvement sooner? If the answers differ, who had the authority to move the work along?
