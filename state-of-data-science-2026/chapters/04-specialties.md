# 4 · What moved toward ML Engineering?

Imagine two Data Scientist openings. One asks for a model registry, inference pipelines and deployment experience. The other asks for causal inference and experiments to improve user retention. A search by title treats them as interchangeable. Losing one of each may have quite different implications for the people who do that work.

We searched descriptions for phrases associated with each specialty. We then compared where those descriptions appeared across titles. A posting could qualify for several specialties. A general reference to Python or machine learning qualified for none on its own.

## How we recognized the work

| Specialty | Examples of separate signals |
|---|---|
| Production ML | Model serving or deployment, monitoring or registries, training pipelines, production inference |
| Deep learning | Neural networks, frameworks such as PyTorch, computer vision, reinforcement learning |
| Prediction | Predictive models, forecasting, risk or churn, regression or gradient boosting |
| Business analytics | Dashboards, reporting, BI tools, performance indicators |
| Experimentation | A/B testing, causal methods, experimental design, experimentation language |
| Applied generative AI | Language models, retrieval, agents, prompt engineering or associated tools |

The primary posting test requires two distinct signal families within one specialty. We also track **product experimentation** independently. It requires an experimentation signal alongside product or user language. This can include working with a product manager. A narrower check requiring testing or causal methods with product or user language, excluding product manager references as a qualifying cue, gave 42 DS ads in spring and 25 in fall.

For text comparisons we used Greenhouse and Ashby, where essentially all sampled ads had descriptions throughout both windows. The sample contains 2,005 employers active in both periods. The denominator is 20,032 indexed ads in April–June and 15,424 in September–November. We counted 364 and 245 Data Scientist ads respectively. Seasonal effects remain possible.

## The Data Scientist openings that thinned out

| Work in DS ads | Ads, spring → fall | Per 10,000, spring → fall | Rate change |
|---|---:|---:|---:|
| Production ML | 50 → 19 | 25.0 → 12.3 | −51% |
| Deep learning | 45 → 18 | 22.5 → 11.7 | −48% |
| Product experimentation | 74 → 34 | 36.9 → 22.0 | −40% |
| Experimentation | 113 → 66 | 56.4 → 42.8 | −24% |
| Prediction | 82 → 57 | 40.9 → 37.0 | −10% |
| Business analytics | 74 → 54 | 36.9 → 35.0 | −5% |
| Applied generative AI | 58 → 46 | 29.0 → 29.8 | +3% |
| **All Data Scientist ads** | **364 → 245** | **181.7 → 158.8** | **−13%** |

The last specialty illustrates the distinction between counts and rates. Twelve fewer ads mentioned multiple applied AI signals. Because the denominator fell faster, their rate edged up. With these samples that small difference is inconclusive.

The first three declines have individual 95% employer bootstrap intervals below zero. The wider intervals allowing for a 20-comparison screen include zero for all three. These are clues about where to investigate, with weaker evidence for the exact ranking or magnitude. [Rates, counts and intervals](../data/work/rates.csv).

## Did another title pick up the work?

![Spring, summer and fall rates of production ML, deep learning and product experiments under three job titles](../figures/work-by-title.png)

**Production ML gives the clearest example.** Across Data Scientist, ML Engineer and AI Engineer, its rate was 84.4, 83.2 and 83.6 per 10,000. The total looks almost unchanged. Yet the Data Scientist share of these ads fell from 29.6% to 14.7%. ML Engineer went from 44.4 to 57.7 per 10,000 while its count stayed at 89. The AI Engineer count fell from 30 to 21.

Deep learning shows a similar spring-to-fall shift but a deeper summer dip. Its combined rate moved from 87.9 to 66.9 to 86.2. The DS share fell from 25.6% to 13.5%. Even the ML Engineer count declined, from 110 to 99. The work became more concentrated under ML Engineer without an increase in that title's raw count.

Product experiments tell a different story. The three titles together went from 106 to 51 ads. Their rate rose in summer before dropping sharply in fall. All three titles lost share of the indexed market for this work. The narrower definition, pairing testing or causal language with product or user terms and excluding generic product-manager mentions, reduced the DS decline from 40% to about 23%. The direction remained.

## Look for the switch at the same employer

| Specialty | Employers with fewer DS ads | More ML Engineer ads for the work | More AI Engineer ads for the work |
|---|---:|---:|---:|
| Production ML | 35 | 5 | 0 |
| Deep learning | 25 | 4 | 1 |
| Product experiments | 45 | 2 | 0 |
| Prediction | 51 | 2 | 1 |
| Applied generative AI | 39 | 2 | 4 |

Among the 35 employers with fewer production ML ads under Data Scientist, the gross reduction was 49 ads. Across those firms the net ML Engineer gain was seven. The pattern across the panel tells candidates where to search. It offers little evidence of routine one-for-one title changes at the same employer. [Employer results for all six titles](../data/work/employer-changes.csv).

## How much depends on the definition?

With one signal instead of two, the Data Scientist share of production ML ads fell from 30.1% to 25.6%. The direction persisted but the interval included zero. Under the two-signal rule it fell by 14.9 percentage points, with a pointwise interval of −26.3 to −2.9. Removing repeat descriptions gave a similar 14.4-point fall. Restricting each eligible ad to its first 3,000 characters also retained the direction.

The broader all-source panel gave a smaller production ML decline under DS and reversed the deep learning result. Some sources had little usable spring text. We give more weight to the consistent feeds for changes over time, while recognizing that those feeds miss important employers. [Definition and coverage checks](../data/work/sensitivity.csv) · [DS share tests](../data/work/ds-share.csv).

## Historical check

In shorter career descriptions we accepted one signal. The Data Scientist share of described production ML starts across the same three title families fell from 100 of 169 in 2022 to 94 of 215 in 2024 and 42 of 121 in 2025. Some of this follows mechanically from the growing number of engineering titles.

Coverage complicates the last year. In 2025, 388 of 1,694 DS starts carried usable descriptions, compared with 213 of 507 AI Engineer starts. Giving each title's described positions the weight of all its recorded starts moves the estimated DS share to roughly 45% in 2025, versus 67% in 2022. That adjustment assumes missing descriptions resemble observed ones within each title. The decline remains under that assumption, but the level changes materially.

[Historical task counts and denominators](../data/work/profile-counts.csv)

---

[Contents](../summary.md) · [Methods](../methods.md) · [Next chapter](05-experimentation.md)
