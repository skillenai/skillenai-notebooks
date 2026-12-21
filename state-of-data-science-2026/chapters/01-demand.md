# 1 · When did Data Scientist demand fall?

Two people could look at the same job board and come away with opposite impressions. One sees more Data Scientist ads than a year and a half ago. The other sees the title disappearing from data and AI searches. In the [MobiusEngine Jobs series](https://jobs.mobiusengine.ai/research/viz/ai-job-titles), both observations are accurate.

In February 2025 the sample contained 2,029 Data Scientist ads. In July 2026 it contained 2,870. Over those months, the seven data and AI titles in the study grew from 8,642 to 21,102 ads. The Data Scientist share fell from 23.5% to 13.6%.

The [original discussion](https://dev.to/mobiusenginejobs/data-scientist-job-posts-got-cut-almost-in-half-in-18-months-what-happened-3pem) raised a useful question. How much of that decline comes from new AI jobs expanding the denominator?

## Compare the same months

We recalculated the [underlying series](https://jobs.mobiusengine.ai/research/ai-job-titles), which covers 309,676 ads across 18 months. We first divided each title's monthly count by all US postings in that sample, then gave each of the six overlapping calendar months equal weight.

| US postings per 10,000, February–July | 2025 | 2026 | Difference |
|---|---:|---:|---:|
| AI Engineer | 67.8 | 108.2 | +40.3 |
| AI Agent Engineer | 2.5 | 13.0 | +10.5 |
| Forward Deployed Engineer | 0.7 | 7.3 | +6.6 |
| Data Scientist | 66.9 | 46.9 | −20.0 |
| Data Analyst | 68.6 | 46.4 | −22.3 |
| ML Engineer | 35.9 | 24.6 | −11.3 |
| Data Engineer | 51.9 | 44.6 | −7.3 |
| **All seven** | **294.3** | **290.9** | **−3.5** |

Differences use unrounded rates. [Download the calculation inputs](../data/market/matched-months.csv).

The three AI titles gained 57.4 ads per 10,000. The other four lost 60.9. Together they occupied nearly the same fraction of the US posting market. Their raw sample count fell from 112,410 to 97,958. Calling the market flat makes sense only for its **share of postings**.

The authors' comparison of the first and last months shows expansion, from about 238 to 314 per 10,000. February 2025 happened to have the lowest combined rate of the first six months. July 2025 had the highest. Matching months reduces the influence of either choice. One overlapping year still gives us little power to estimate recurring seasonality.

## The decline happened unevenly

![The Data Scientist rate peaks near 84 per 10,000 in July 2025 and fluctuates around 47 from December onward. Its share of seven titles continues to fall.](../figures/data-scientist-trend.png)

The Data Scientist rate fell in all six year-over-year comparisons. Even excluding July, the decline averaged about 25% when comparing the two five-month means. The number of companies advertising the role declined much less, from an average of 1,146 a month to 1,076. Across those months, the ratio of postings to advertising company-months fell from 3.70 to 2.42. Much of the change came from fewer ads per participating company. Repeat ads and changes in board coverage could also affect that ratio.

Then the two curves diverged. From December 2025 through March 2026, Data Scientist averaged **46.8 ads per 10,000**. From April through July it averaged **46.9**. Its share of the seven titles fell from 17.8% to 15.4% across those same windows. A reader watching only the second line would miss the pause in the first.

Those windows describe a pattern visible in the chart. We did not estimate a formal turning point. The series ends in July. [Monthly indicators](../data/market/monthly-indicators.csv)

## A longer view of the downturn

[Indeed Hiring Lab](https://github.com/hiring-lab/job_postings_tracker/tree/master/US) tracks a broader Data & Analytics category. Its seasonally adjusted indices use February 1, 2020 as 100. We averaged daily values within months and compared January–November in each year.

| Year | New Data & Analytics ads | All new US ads | Active Data & Analytics ads |
|---|---:|---:|---:|
| 2021 | 133.8 | 154.9 | 126.7 |
| 2022 | 169.8 | 173.4 | 179.6 |
| 2023 | 98.5 | 149.9 | 93.1 |
| 2024 | 81.7 | 125.5 | 70.3 |
| 2025 | 69.7 | 107.7 | 62.2 |
| 2026 | 69.7 | 98.6 | 61.9 |

The largest drop came between 2022 and 2023. By 2026 the index of new data and analytics postings was 59% below the 2022 average. Yet the last two years were virtually tied. A severe correction and a recent plateau can coexist. The category includes occupations beyond Data Scientist, so it cannot tell us whether this particular title has reached a floor.

## What happened to people already working?

The BLS estimated [159,630 wage and salary jobs in May 2022](https://www.bls.gov/oes/2022/May/oes152051.htm), [192,710 in May 2023](https://www.bls.gov/oes/2023/may/oes152051.htm) and [262,440 in May 2025](https://www.bls.gov/news.release/ocwage.t01.htm) in the Data Scientists occupation. Occupational definitions encompass work advertised under different names. The [survey pools observations over three years](https://www.bls.gov/oes/oes_ques.htm), which also limits year-to-year comparisons.

An employer can retain a team of 30 and advertise one opening this year after advertising ten last year. Applicants feel that change immediately. Employment may barely move. The latest employment estimate here cannot settle what happened to workers in 2026.

---

[Contents](../summary.md) · [Methods](../methods.md) · [Next chapter](02-employers.md)
