# The Coordination Tax

[Boris Cherny](https://borischerny.com/ai/2026/12/21/software-singularity.html) describes a product engineer at Anthropic producing what previously required 10–100 engineers. Crucially, he attributes much of that acceleration to two things working together.

- Systematically identifying and eliminating bottlenecks throughout the software development lifecycle.
- Giving individuals the authority to experiment, make decisions and own substantial areas of the business.

[Santiago Valdarrama](https://www.linkedin.com/posts/svpino_a-ton-of-developers-are-sandbagging-and-lying-share-7541143007396405248-FvwO/) describes the opposite organizational environment. Engineers can finish their assigned work dramatically faster, but depend on someone else to decide what they should do next. They have an economic incentive to conceal their newfound capacity.

An organization can produce the same outcome without anyone deliberately sandbagging. Every participant can be conscientiously following procedures while collectively preventing the organization from realizing its productivity gains.

**An engineer who can build ten times faster with AI but has no authority to decide what to build next can deliver exactly zero additional value.**

## There’s independent evidence for the gap

A [2026 NBER working paper](https://www.nber.org/papers/w35275) studying more than 500,000 GitHub developers found that the estimated gains from autonomous coding agents diminished sharply as the researchers followed the work from coding to release.

| Measure | Estimated increase |
| --- | ---: |
| Commits | +240% |
| Projects | +80% |
| Releases | +30% |

The study leaves open how much of that difference comes from bureaucracy, intentional sandbagging or other constraints.

## How Anthropic reduced the coordination tax

Anthropic is explicitly treating the coordination tax as an engineering optimization problem. On the web version of Claude, [its engineers cut the median time from first push to production](https://claude.dev/blog/our-prs-doubled-every-45-days/) from **21 hours to 8 hours** in roughly three months. The wait for approval alone fell from five hours to two.

The most consequential change was who got to decide. Anthropic gave teams authority to write rules for which changes could proceed automatically and which needed a human reviewer.

**The traditional organization coordinates work by requiring people to make individual decisions. The AI-native organization coordinates work by empowering people to establish the rules under which decisions can be made autonomously.**

## What Anthropic hires for

In 54,228 software engineer ads Skillenai indexed from September 1 through December 21, 2026, Anthropic mentioned building something from zero to one **about 17 times as often** as employers outside Anthropic and OpenAI. Yet Anthropic used the word “ownership” less often than either comparison group.

| Language in job descriptions | Anthropic | OpenAI | Other employers |
| --- | ---: | ---: | ---: |
| Zero-to-one building | 18.1% | 3.9% | 1.1% |
| High agency | 9.4% | 1.1% | 1.0% |
| Navigating ambiguity | 3.8% | 6.0% | 1.2% |
| Ownership | 20.0% | 39.8% | 33.0% |
| Postings | 160 | 284 | 53,784 |

The distinction matters. An engineer can own a system for years without ever getting to decide what to build. Anthropic stands out for how often it asks about experience starting something from scratch.

**AI dramatically raises the cost of withholding agency.**

## Read the report

1. [The software singularity is unevenly distributed](chapters/01-shipping.md) — Cherny, Valdarrama and the empirical gap between writing and shipping software.
2. [Who decides what gets built?](chapters/02-staffing.md) — What staffing ratios reveal about product managers, engineering managers, technical program managers and adjacent roles.
3. [What Anthropic hires engineers to do](chapters/03-agency.md) — The job-description evidence on agency, ambiguity and zero-to-one work.
4. [The economics of sandbagging](chapters/04-incentives.md) — Intentional withholding, procedural gatekeeping and the incentives created by organizations that separate decision-making from execution.
5. [The coordination tax approaches 100%](chapters/05-capacity.md) — How an unchanged decision-making bottleneck can consume nearly all additional engineering capacity as coding accelerates.
6. [Managing for the next bottleneck](chapters/06-bottlenecks.md) — How Anthropic reduced approval delays, delegated review policy to teams and tracked quality as the volume of changes grew.
