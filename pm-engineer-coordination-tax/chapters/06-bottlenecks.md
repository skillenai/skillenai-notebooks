# Managing for the next bottleneck

[Boris Cherny’s essay](https://borischerny.com/ai/2026/12/21/software-singularity.html) describes the results. [Anthropic’s guide to AI-native software development](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start) describes how to achieve them. The clearest evidence of what changed comes from [the engineers who redesigned code review at Anthropic](https://claude.dev/blog/our-prs-doubled-every-45-days/).

## What Anthropic measured

For claude.ai on the web, Anthropic reported the following changes over roughly three months ending in early November 2026.

| Median time | Before | After | Reduction |
| --- | ---: | ---: | ---: |
| Waiting for approval | 5 hours | 2 hours | 60% |
| Merge to production | 11 hours | 4 hours | 64% |
| First push to production | 21 hours | 8 hours | **62%** |

The median wait for approval fell by three hours. The team saved even more time **after the merge**, cutting the median wait for deployment by seven hours. Anthropic credits continuous deployment and improvements to code review alongside changes to approval policy. The 62% reflects the combined result.

## Who gets to decide?

Anthropic describes three stages of maturity in its [guide](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start), summarized by [Utkarsh Bajaj](https://www.linkedin.com/posts/utkarsh-bajaj_softwareengineering-aiengineering-claudecode-share-7541362159637889025-Bv7Y/).

| Stage | Human responsibility |
| --- | --- |
| Crawl | People prompt |
| Walk | People approve |
| Run | People establish policies |

The last transition changes how often a decision has to be made. A reviewer can approve the same kind of low-risk change a hundred times. Or the team can decide once what evidence makes that change safe, automate the checks and send exceptions to a reviewer.

Anthropic initially tried a centralized risk policy. The same rules proved too restrictive for some products and too permissive for others. Teams gained the authority to customize risk classifications for their own code. Anthropic retained a common process for changing the rules themselves.

By early November, **96% of changes across Anthropic’s web, desktop, mobile and command-line repositories went through with at most one human involved**, often the author. Roughly a third received no human review where policy allowed.

## How to tell whether it’s working

The Claude Code team paired speed with a quality measure. From June to September, [the number of merged pull requests more than doubled while the share that had to be reverted fell by over 40%](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start).

Anthropic recommends starting with one team and one repository.

1. **Find the longest wait.** Examine one to three months of work from planning through release. Give the slowest stage an owner and record the baseline.
2. **Test the proposed change.** Replay past incidents and reverts. Have the agent assess live changes without acting, then compare its decisions with human reviewers’ judgments.
3. **Expand only when speed improves and quality holds.** Track reverts and incidents. Once the team meets its target, measure again. Testing and continuous integration may now be the constraint.

**Every time AI makes an engineer faster, the organization has to earn that productivity gain by removing whatever prevents the engineer from using it.**
