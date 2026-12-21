# Data guide

[Report](../README.md) · [Methods](../methods.md) · [Analysis](../analysis/README.md)

Each file is a UTF-8 CSV with one header row. Empty cells indicate unavailable, unmeasured or undefined values. Zero means zero observed matches. Some integer counts are stored with a decimal suffix. Rates per 10,000, percentage points and fractions are distinct units.

**Title key** · DS = Data Scientist, DA = Data Analyst, MLE = ML Engineer, AIE or AI = AI Engineer, AE = Analytics Engineer, AS = Applied Scientist, DE = Data Engineer, SWE = Software Engineer or Developer, FDE = Forward Deployed Engineer. Title rules vary by study. Use the same folder for both sides of a comparison.

**Time key** · In posting tables, month `m` is a calendar month in 2026. Spring covers April–June, summer July–August and fall September–November. In historical tables, `y` is the year a position began. January–July is the common career window. In title tables, `r` denotes the role.

## Market and analyst evidence · Chapters 1, 2 and 6

| File | Contents and units |
|---|---|
| [Monthly indicators](market/monthly-indicators.csv) | [MobiusEngine](https://jobs.mobiusengine.ai/research/viz/ai-job-titles) DS counts, companies, rate per 10,000 US ads, fraction of the seven titles and ads per advertiser. [Indeed](https://github.com/hiring-lab/job_postings_tracker/tree/master/US) monthly mean indices for new and total postings. Separate observation windows. |
| [Matched months](market/matched-months.csv) | February–July by year and MobiusEngine group. Total posts, arithmetic mean of monthly rates per 10,000, mean advertising companies and mean share of seven as a fraction. |
| [Indeed annual](market/indeed-annual.csv) | Equal-weight January–November monthly indices. February 1, 2020 = 100. |
| [Skillenai monthly](market/skillenai-monthly.csv) | Three platforms. Prefix indicates panel size or all named employers. Suffixes give counts by title, all ads, DS rate per 10,000 and distinct DS advertisers (cos). Broad includes Data Science. Title groups can overlap. |
| [Continuity](market/continuity.csv) | Rules 1, 2 and 3 require activity in at least that many months of each comparison period. Rule 4 requires all eight months. Names count eligible employers. Advertisers count those posting the role. Rate per 10,000. |
| [Analysts](market/analysts.csv) | Analyst and analytics engineer comparisons. Use the sample and unit on each row. Source-dated percentages use 982 and 297 ads respectively. The 36-company row gives equal weight per employer. |

## Career evidence · Chapters 3 and 6

- [Career starts](careers/career-starts.csv) counts people once per title group per year. A person can appear in several columns.
- [Transitions](careers/transitions.csv) counts qualifying departures. Divide the destination count by total for that origin, sample and year. Named destinations are a subset. External moves are also included in the full sample.

## Work across titles · Chapter 4

| File | Contents and units |
|---|---|
| [Monthly](work/monthly-counts.csv) and [period counts](work/period-counts.csv) | All counts eligible descriptions for the title. Denominator counts every indexed ad in the panel and repeats by title. Sum it only once per window. March is diagnostic. |
| [Rates](work/rates.csv) | Spring and fall counts, s_rate and f_rate per 10,000, delta in rate units, change in relative percent, s_cos and f_cos advertising employers, lo and hi for delta, fixed_mix for the reweighted rate change. sim_lo and sim_hi are illustrative 99.75% limits based on 20 tests. They do not cover every comparison simultaneously. |
| [Sensitivity](work/sensitivity.csv) | Same rate units. Sample varies the platform set, signal threshold, employer continuity, deduplication or text length. first_3000 requires descriptions at least that long. monthly requires all six comparison months. |
| [DS share](work/ds-share.csv) | DS percent among DS, MLE and AIE ads matching the work. Low and high refer to percentage-point changes. Rules use one or two cues, deduplicated text or fixed employer mix. |
| [Employer changes](work/employer-changes.csv) | Among firms posting fewer DS ads for the indicated work, gross_DS_drop is a positive loss count. Role_more counts firms with gains and Role_net sums signed changes across all firms in that row. either_more covers MLE or AIE. |
| [Profile counts](work/profile-counts.csv) | One cue per specialty. All counts described starts. The final column includes short or missing descriptions. |

The six specialty columns overlap. Additional flags cover experimentation with product context (product), testing or causal terms (causal), predictive work beyond algorithm names (direct), retrieval, agent or prompt tools (buildai), agents specifically (agents), visualization or BI (report), and both experimentation and applied AI (hybrid).

## Within Data Scientist · Chapter 5

- [Historical starts](skills/profiles-jan-jul.csv), [2025 months](skills/profiles-2025-detail.csv) and [2026 ads](skills/postings-2026.csv) count positions. Employer percentages use all positions. Skill percentages use described positions only. All pct fields run from 0 to 100.
- [Employer groups](skills/company-groups.csv) counts April–November descriptions and matches by employer group. Narrow uses testing or causal language. Product requires experimentation and product context. Platforms exclude the six core companies.
- [Matched ads](skills/matched-jobs.csv), [matched histories](skills/matched-profiles.csv) and [AI within experimentation](skills/experiments-with-ai.csv) give raw percentages and adjusted percentages (adj). Change and interval endpoints are percentage points after weighting. Equal is the change weighting employers equally. Historical windows cover 2019–21 and 2023–25.

The [text rules](../analysis/dsflavor.py) define broad experimentation (exp), A/B or split testing (ab), testing or causal language (strict), experimentation with product context (prodexp), machine learning (ml), deep learning (deep), generative AI or agents (gen), agents alone (agents), SQL, Python and dashboards or BI tools (bi).

## Applied AI · Chapter 7

Here AIE excludes separately assigned Applied AI Engineer, Applied AI variant and FDE titles. Use this classification throughout a calculation.

| File | Contents and units |
|---|---|
| [Title months](applied-ai/title-monthly.csv) and [periods](applied-ai/title-periods.csv) | Contiguous Applied AI Engineer phrase, including ads without text. Labs combines OpenAI and Anthropic. Unique descriptions and titles count distinct normalized employer and text pairs within the row's window. Distinct counts cannot be summed across months. |
| [Work by title](applied-ai/work-by-title.csv), [monthly work](applied-ai/work-monthly.csv) and [lab split](applied-ai/labs.csv) | Counts among n usable descriptions. Share is focus divided by n as a fraction. The lab file restricts to the contiguous phrase. |
| [Paired employers](applied-ai/paired-employers.csv) | Employers with both titles outside the two labs. Applied, other and their difference are means or differences on a 0–1 scale. Multiply by 100 for percentages or percentage points. |
| [Rates](applied-ai/rates.csv) | Consistent and all-source recurring panels. Counts and rates per 10,000 total ads. Lower and upper bound the rate difference. focus_dedup retains the earliest normalized description per employer in the study. |
| [Career starts](applied-ai/career-starts.csv) | Month-dated position starts under the split title definitions. |

**Work flags** · closeeval marks evaluation near a model or agent cue. closeproto marks agent prototyping with a model or agent cue. tr indicates training language. focus accepts either task without tr. pure also excludes fine-tuning and related terms. bothclose requires both tasks without tr. The flags overlap.

Please cite Skillenai Research, *The State of Data Science 2026*, and the relevant source and observation window when using these tables. External series retain their original attribution and terms.
