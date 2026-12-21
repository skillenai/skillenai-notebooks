# 7 · The Applied AI Engineer hiding in an ML Engineer search

An engineer spends Monday reproducing failures in a customer workflow. On Tuesday they change how an agent selects tools. The rest of the week goes into a test suite that decides whether the change is safe to release. The team might never train a model.

What title should that engineer search for?

**Applied AI Engineer is the most precise of the titles we tested. Searching for that phrase alone misses nine out of ten matching ads in our sample.** The apparent contradiction comes from the sheer number of other titles employers use for similar work.

## What the labs mean by applied AI

[OpenAI's Codex Core Agent team](https://openai.com/careers/applied-ai-engineer-codex-core-agent-san-francisco/) describes work on failure analysis, evaluation, prompting and tool selection. The engineer has to determine whether changes improve what users can accomplish. [Anthropic's commercial team](https://job-boards.greenhouse.io/anthropic/jobs/5483945008) describes building prototypes with customers, establishing evaluation criteria and helping teams operate applications reliably.

One job is inside a product. The other is close to a customer. Both involve deciding how to measure a system built on a model and improving the behavior that users experience.

The title has a longer history than the current wave of agents. [A 2019 interview with Samia Khalid at Microsoft](https://dev.to/educative/exploring-data-science-with-microsoft-s-applied-ai-engineer-153p) already used it. The public evidence establishes current usage at the two labs. Who popularized the phrase remains uncertain.

## Find the work without relying on the title

We selected US ads in seven mutually exclusive title groups from April through November 2026. Of these, 13,624 had enough text for this comparison. We looked for evaluation terms near language-model or agent terms, or prototyping terms near agents in a model or agent context. We then excluded ads that explicitly mentioned model training. This narrower test asks a different question from the multi-skill scan in Chapter 4.

![Applied AI Engineer has the highest match rate at 46.7%. Other AI Engineer titles provide the largest count at 786.](../figures/applied-ai.png)

| Advertised title | Descriptions | Explicit training | Matching work | Match rate |
|---|---:|---:|---:|---:|
| Applied AI Engineer | 478 | 7% | 223 | 46.7% |
| Other Applied AI engineering titles | 381 | 7% | 145 | 38.1% |
| Other AI Engineer | 2,444 | 13% | 786 | 32.2% |
| Forward Deployed Engineer | 1,855 | 5% | 461 | 24.9% |
| Applied Scientist | 383 | 32% | 42 | 11.0% |
| ML Engineer | 3,578 | 39% | 348 | 9.7% |
| Data Scientist | 4,505 | 6% | 264 | 5.9% |

**223 of 2,269** matching descriptions carried the exact phrase Applied AI Engineer, including seniority or team qualifiers. Another 145 used engineering titles such as Software Engineer, Applied AI. Even including those variants captures only 16.2% of the matches. Among the 348 ML Engineer matches, 205 lacked even an explicit AI, LLM, evaluation, agent or generative label in their title under our search rules.

An ad can omit daily responsibilities or list qualifications the hire rarely uses. Some mention both training and application work. Removing training references is a deliberate way to isolate a narrower job search. It excludes real practitioners who do both. If we also exclude fine-tuning and post-training terms, 178 of 478 Applied AI Engineer descriptions still qualify, compared with 176 of 3,578 ML Engineer descriptions.

## Compare jobs at the same company

Of 44 qualifying descriptions from OpenAI and Anthropic carrying the exact phrase, 39 matched the test. All 26 Anthropic descriptions and 13 of 18 OpenAI descriptions qualified. Outside those employers, the count was 184 of 434. Some ads repeat across locations or reuse the same template. Removing identical normalized descriptions within employer left 30 matches among 35 lab descriptions.

Would the result go away if we compared jobs at the same firms? We excluded the two labs, selected employers advertising both titles in each row, and counted each employer equally.

| Comparison title | Employers | Applied AI Engineer match rate | Comparison match rate | Difference, 95% interval in points |
|---|---:|---:|---:|---:|
| ML Engineer | 45 | 45.1% | 13.5% | +31.6 [+16.3, +47.2] |
| Data Scientist | 58 | 40.0% | 12.2% | +27.8 [+14.9, +40.7] |
| Other AI Engineer | 56 | 43.8% | 41.3% | +2.6 [−10.4, +16.0] |
| Forward Deployed Engineer | 60 | 50.6% | 37.5% | +13.1 [−1.7, +27.8] |

The Applied AI Engineer rate differs by row because the employers differ. In the first row, explicit training language ran in the opposite direction, 11.2% against 42.9%. In the third row the word *Applied* provided little extra information. A search that already includes AI Engineer is picking up much of this work.

[Paired employer data](../data/applied-ai/paired-employers.csv) · [Role totals](../data/applied-ai/work-by-title.csv)

## Did the title surge?

We counted every ad with the phrase for this question, including 35 with too little text for the skill test. The result was 513 postings across eight months.

| Months | Exact-phrase ads | Named employers | OpenAI and Anthropic | Distinct descriptions at named employers |
|---|---:|---:|---:|---:|
| April–June | 139 | 87 | 11 | 130 |
| July–August | 119 | 83 | 6 | 108 |
| September–November | 255 | 138 | 28 | 218 |

The middle row covers two months. The jump in the final period was concentrated in November, which supplied 146 ads. Excluding both labs still leaves a rise from 128 to 227. The increase in captured ads reached well beyond those employers.

The result changes when coverage is held more nearly constant. At the 2,005 employers on Greenhouse and Ashby in Chapter 4, exact-phrase ads went from **47 to 46**. Their rate rose from 23.5 to 29.8 per 10,000 as the overall denominator shrank. The employer interval for the change includes zero. Only two of these 93 ads were from the labs. This panel has limited visibility into the very employers that motivated the question.

The career series is suggestive but small. In matched January–July starts, the phrase appeared once in 2023, three times in 2024 and 16 times in 2025. Retrospectively edited titles and late reporting matter at this scale. [Monthly title data](../data/applied-ai/title-monthly.csv) · [Career counts](../data/applied-ai/career-starts.csv)

## Did this work leave Data Science?

Among the 2,005 employers, Applied AI Engineer ads meeting the evaluation or prototyping test rose from 16 to 23. Data Scientist matches also rose, from 14 to 19. After identical employer descriptions were removed across the window, Applied AI Engineer counted 15 in each period. None of the ten employers with fewer matching DS ads posted more matching Applied AI Engineer ads. With all sources included, two of 29 did.

There is little basis here for claiming that employers took evaluation responsibilities away from Data Scientists and gave them to one newly named occupation. A more useful interpretation is that teams are hiring for the same problem under several titles. In production ML, maintaining the model and its serving infrastructure often defines the job. In applied AI, the defining question can be whether a change to a prompt, retrieval system or tool makes the whole application more dependable. The person answering that question might sit in data science, engineering or a customer team.

[Matched posting rates](../data/applied-ai/rates.csv) · [Lab comparisons](../data/applied-ai/labs.csv)

---

[Contents](../summary.md) · [Methods](../methods.md) · [Next chapter](08-job-search.md)
