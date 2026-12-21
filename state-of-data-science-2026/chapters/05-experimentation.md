# 5 · Is Data Science becoming product experimentation?

A common account of specialization goes like this. ML Engineers take over model deployment. AI Engineers take over applications built on language models. The remaining Data Scientists increasingly design experiments, measure business impact and advise product teams.

There are two ways that could happen. Employers that rely on experimentation could account for more Data Scientist openings. Or individual employers could add experimentation to more of their existing Data Scientist roles. We tested both.

## Where the work is concentrated

We examined 4,540 non-intern US Data Scientist ads with useful text across all sources from April through November 2026. This broader sample includes employers missing from the two recruiting platforms used in Chapter 4. Here a single signal suffices, which makes the broad measure more sensitive to casual mentions.

| Type of employer | Ads | Experimentation | Testing or causal methods | Experimentation plus product language | GenAI or agents |
|---|---:|---:|---:|---:|---:|
| Big Tech | 82 | 54% | 24% | 27% | 22% |
| Consumer platforms | 198 | 67% | 53% | 31% | 12% |
| Other | 4,260 | 39% | 27% | 10% | 34% |

Big Tech covers Alphabet, Amazon, Apple, Meta, Microsoft and Netflix. The platform group includes Airbnb, ByteDance, DoorDash, LinkedIn, Lyft, Pinterest, Snap, Spotify, TikTok and Uber. These are employer labels. We keep LinkedIn separate from Microsoft. The groups are an exploratory comparison.

The contrast within Big Tech is striking. All 20 sampled Meta ads mentioned experimentation under the broad definition. Only two of 23 Amazon ads did. Company templates can repeat across openings, and small samples exaggerate differences. Even so, the platform group stands out on the narrower test too.

A high probability of finding this work at a particular employer does not mean most openings are there. Of 1,847 ads mentioning experimentation, **1,671 were outside both groups**. Restricting the search to a handful of recognizable companies would exclude most of the observed opportunities.

## The rebound in Big Tech starts

![Skill mentions among described roles and employer shares among all roles, with separate timelines for profile starts and job ads](../figures/ds-skills.png)

The share of observed DS positions starting at the six Big Tech employers went from 4.5% in 2022 to 2.4% in 2023, 2.9% in 2024 and 6.0% in 2025. Meta and Google accounted for 35 of the 51 additional starts between 2024 and 2025. Elsewhere the count fell from 1,806 to 1,619.

There is a catch. Of the 104 Big Tech starts in 2025, only 12 had enough description text to classify skills. We cannot reliably tell how many of the new roles involved experimentation. The spike could also be a rebound following the 2023 pullback.

In 2026 ads, the six employers' share dropped from 58 of 1,623 DS postings in spring to 18 of 1,762 in fall. Coverage of their career sites varied sharply. Across all occupations, our index saw seven Apple ads in September and 318 in November. We cannot separate hiring changes from collection changes well enough to interpret that decline as a Big Tech retreat.

## Hold the employers constant

The next test keeps 184 employers advertising described DS roles in both windows and gives each the same weight in spring and fall. Together they supplied 681 and 682 descriptions. This asks how the responsibilities **inside the DS title** changed, a different question from the rate of those roles among all postings.

| Mention | Spring | Fall | Change in percentage points, 95% interval |
|---|---:|---:|---:|
| Experimentation | 46.1% | 47.6% | +1.5 [−3.8, +6.8] |
| A/B tests | 19.9% | 17.4% | −2.5 [−7.5, +2.8] |
| Experimentation plus product language | 12.0% | 15.0% | +3.0 [−1.0, +7.1] |
| Machine learning | 67.8% | 74.4% | +6.6 [+2.1, +11.1] |
| GenAI or agents | 27.6% | 34.8% | +7.2 [+1.7, +12.8] |
| Agents specifically | 12.4% | 17.8% | +5.3 [+1.4, +9.4] |

The unadjusted experimentation share fell from 46.9% to 39.2%. That apparent decline vanishes when we hold the employers and their weights constant. The historical comparison is similarly quiet. Experimentation appears in 7.3% of usable DS career descriptions for 2019–21 and 7.3% for 2023–25. Profiles are shorter and retrospective. The much lower percentages cannot be compared directly with ads.

## AI inside the experimentation role

Consider only ads that already mention experimentation. At the 86 employers with those ads in both windows, the share also mentioning GenAI or agents rose from 24.5% to 34.9%. The estimated increase was 10.4 points, with a pointwise interval of +2.8 to +18.7. A candidate who can design an evaluation and interpret its effect on user outcomes may find both responsibilities in one posting.

The evidence for expansion depends on wording. In the broader 184-employer test, restricting descriptions to the first 3,000 characters among eligible ads reduced the GenAI increase to roughly one point. A new paragraph about AI tools can change a classifier's answer even when the core job stays similar.

The strongest conclusion concerns **where** to find experimentation. We have less evidence that it is taking over the profession. [Employer groups](../data/skills/company-groups.csv) · [Matched ads](../data/skills/matched-jobs.csv) · [Experimentation subset](../data/skills/experiments-with-ai.csv)

---

[Contents](../summary.md) · [Methods](../methods.md) · [Next chapter](06-analysts.md)
