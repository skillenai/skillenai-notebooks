# 6 · Where did the analyst openings go?

A plausible explanation for declining Data Analyst demand is sitting one search result away. Analytics Engineers write SQL, understand the business and build data products that other people use. Could the same jobs be appearing under a new name?

In the [matched February–July comparison](01-demand.md), Data Analyst lost 22.3 postings per 10,000, a slightly larger drop than Data Scientist. Analytics Engineer was outside the seven named groups. We need a different sample to test substitution.

## A shared language and a different deliverable

We examined September–November 2026 US ads with employer-supplied dates and description text. An ad qualified on the title phrase. We searched the description for the indicated skills.

| Mention | Data Analyst, 982 ads | Analytics Engineer, 297 ads |
|---|---:|---:|
| SQL | 74% | 93% |
| Python | 56% | 73% |
| Dashboards | 60% | 53% |
| Tableau or Power BI | 50% | 37% |
| Data or dimensional modeling | 15% | 62% |
| dbt | 11% | 65% |
| AI agents or agentic systems | 7% | 27% |

The SQL overlap is real. The sharpest separation is in building the tables and transformations that other analysts depend on. The dbt contrast also held at the 36 employer names advertising both jobs. Giving each employer equal weight, the means were 22% for Data Analyst and 51% for Analytics Engineer.

For someone making that move, a useful project would start with a business metric and end with a tested, documented model that another analyst can query. A dashboard alone would miss the most distinctive part of the adjacent role.

## Did the same firms increase analytics engineering?

Across the [2,132-employer panel](02-employers.md), employers advertised 252 Data Analyst roles in spring and 143 in fall. Analytics Engineer ads fell from 117 to 79. The Data Analyst rate fell from 118 to 87 per 10,000. The estimated change was −31, with a 95% employer bootstrap interval of −55 to −7. The Analytics Engineer change was smaller and its interval included zero.

Of the **143 employers with fewer Data Analyst ads, nine posted more Analytics Engineer ads**. Those nine added nine in total. The 143 employers collectively lost 202 Data Analyst ads before accounting for gains at other companies. They also posted 22 fewer Analytics Engineer ads on net.

The distinction between gross and net matters. The 202 ads are the sum of losses at firms that cut back. Firms that expanded contributed 93 additional analyst ads, leaving a panel-wide decline of 109.

The two-platform specialty study points in the same direction. Data Analyst ads with at least two business analytics signals fell from 169 to 78. Analytics Engineer ads with that work fell from 66 to 43. These counts offer little support for a general transfer of reporting work between the titles.

## Follow the analysts

| Recorded destination | Jan–Jul 2023 | Jan–Jul 2024 | Jan–Jul 2025 |
|---|---:|---:|---:|
| Data Scientist | 60 | 82 | 78 |
| Data Engineer | 47 | 70 | 50 |
| Analytics Engineer | 16 | 22 | 19 |
| All qualifying changes | 558 | 706 | 677 |
| Analytics Engineer share | 2.9% | 3.1% | 2.8% |

The route exists. In all three years, more people in the sample went to Data Scientist or Data Engineer. Some companies may still label analytics engineering work Data Engineer, and the histories end before the latest posting decline. [Transition counts](../data/careers/transitions.csv)

## Could AI have reduced demand?

On the three platforms, Data Analyst ads with agent-related language increased from 22 to 26. Their share rose from 8.7% to 18.2% because the denominator fell sharply. The most defensible reading is that a shrinking pool of advertised jobs mentioned agents more often.

That observation cannot show that four additional ads mentioning agents explain 109 fewer openings. We would need independently measured adoption dates, comparable employers that had yet to adopt, and information about analyst headcount, output and vacancies before and after adoption. A hiring freeze, consolidated reporting teams or self-service dashboards could produce similar evidence. The cause remains open.

[Analyst checks](../data/market/analysts.csv) · [Specialty rates](../data/work/rates.csv)

---

[Contents](../summary.md) · [Methods](../methods.md) · [Next chapter](07-applied-ai.md)
