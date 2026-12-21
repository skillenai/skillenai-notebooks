# Methods and evidence limits

**December 2026 edition.** We approached the question of falling demand in three steps. First, compare the title with a broader market. Second, follow the same employers and look for similar responsibilities under neighboring titles. Third, check whether reported career moves point in a compatible direction. Each step can weaken an explanation. None directly observes a company replacing an opening or a worker.

## Which comparison answers which question?

| Question | Numerator | Denominator | Window |
|---|---|---|---|
| How visible is the title in a data and AI search? | Data Scientist ads | Seven selected groups | Feb 2025–Jul 2026 |
| Is the title losing share across occupations? | Data Scientist ads | All US ads in the same source and month | Feb–Jul of each year |
| Is a specialty harder to find? | Ads matching a title and task | All ads at recurring employers | Apr–Jun vs Sep–Nov 2026 |
| Which title carries a specialty? | Matching DS ads | Matching DS, ML Engineer and AI Engineer ads together | Same windows |
| Are DS requirements changing? | DS descriptions mentioning the skill | Eligible DS descriptions | Same windows, or matched historical starts |
| Where did people move? | Observed departures to a specified role | All qualifying departures from that origin | Jan–Jul by destination year |

Consider production ML. In spring, 50 DS ads qualified out of 20,032 total ads at the selected employers. That is 25 per 10,000. Of 364 described DS ads, 13.7% qualified. Of 169 qualifying ads across three titles, DS accounted for 29.6%. All three calculations use the same 50 observations. They measure search frequency, the mix within a title and the distribution of work across titles.

## The longer baseline

[MobiusEngine Jobs](https://jobs.mobiusengine.ai/research/ai-job-titles) groups US postings by title, assigning a first match and filtering training gigs. We use the [study's monthly series](https://jobs.mobiusengine.ai/research/viz/ai-job-titles). Counts over the 18 months reconcile to 309,676 across the seven groups. We average monthly rates with equal weights to compare the six calendar months available twice. We sum raw counts separately. The source's employer identifiers and vacancy-level deduplication were unavailable for independent review.

[Indeed Hiring Lab](https://github.com/hiring-lab/job_postings_tracker/tree/master/US) supplies daily seasonally adjusted indices for new and total postings in the US aggregate and by sector. We average days within each month, then average January through November equally. The indices use February 1, 2020 as 100. A ratio of two index values describes relative movement from a baseline. It does not give the share of jobs in that sector. [BLS occupational employment](chapters/01-demand.md) supplies a separate estimate of jobs held. Survey pooling, classification and the observation period differ from the posting series.

## Building comparable employer samples

Skillenai dates US ads by when they entered the index. An employer can post a job well before we see it. Source dates became widely available only later in 2026. The analyst skill comparison in Chapter 6 uses those dates for a single fall cross-section. March includes the initial backlog and December was incomplete. We keep March in selected files for inspection. July and August are visible between the two equal-length windows. We cannot adjust this short series for seasonality.

We excluded Speechify and required a usable employer name for panel comparisons. Employer labels can split a company or combine entities. Geography can be misclassified. A company qualifies for the main panels by advertising **any role** in each period. Requiring a DS ad in each window would discard the employers that stopped advertising the title.

| Sample | Names | Spring ads | Fall ads | Use |
|---|---:|---:|---:|---|
| Greenhouse, Ashby and Lever | 2,132 | 21,355 | 16,409 | Title frequency, including ads without text |
| Greenhouse and Ashby | 2,005 | 20,032 | 15,424 | Specialty and Applied AI comparisons |
| All sources, recurring names | 4,443 | 54,136 | 67,051 | Applied AI sensitivity check |

We selected the two platforms for their relatively complete description coverage in both periods. Workday, for example, had almost no usable spring text and near-complete fall text. A fixed employer list cannot fix changing text availability. The two-platform sample also misses major employers using proprietary career sites. Chapter 5 therefore examines employer groups across the wider index and reports the coverage issue directly.

For a posting rate, pool the matching counts in a window, divide by all indexed ads in that window and multiply by 10,000. For a fixed mix, compute each employer's rate separately and apply the same weights to both windows. With eligible counts *a* and *b*, the weight is proportional to *ab / (a + b)*. This gives less influence to employers with few observations in either period. For within-DS skill shares the eligible counts are described DS positions. For specialty rates they are all indexed ads. Pairwise Applied AI comparisons instead give each shared employer equal weight and omit OpenAI and Anthropic.

## Career histories and missing outcomes

We retained the latest observation per identifier across July, August and September 2026 snapshots, leaving 808,001 profiles selected on recent US technology-related headlines. This selection favors people still visible in that market. Prior roles can be outside the US. We include nested positions and internal changes. Roles require month-level dates and we exclude internships. Historical descriptions can reflect work performed years after the recorded start.

Chapter 3 counts a person once per role family per year for starts. For departures we order roles, discard ambiguous start-month ties and require a known end month followed by a different role starting zero to six months later. We take the first qualifying change per person, origin and year. External moves require an employer change using employer identifiers or names where necessary. Unknown destinations, prolonged gaps and workers who stopped updating their histories cannot tell us how many people were unemployed.

The skill and specialty tables count positions, allowing multiple roles per person. January–July is the common comparison window. Of 454 DS starts from August through October 2025, only 53 have sufficient text. We retain those months in a diagnostic file. We never splice historical descriptions and 2026 ads into a continuous measure of skills.

## What the language can establish

Descriptions require at least 100 characters for the main skill studies. The [classification guide](https://github.com/skillenai/skillenai-notebooks/blob/7002b87c3ee82cc6a4357ca5c97a3ab6c5cedd03/state-of-data-science-2026/analysis/README.md) distinguishes a mention, multiple independent cues and nearby terms describing a task. Repeated job templates, qualifications, marketing copy and longer descriptions can all increase matches. We have no hand-labeled accuracy benchmark. A missing term cannot establish that a team never performs the work.

## Uncertainty

We resample employer names with replacement, keeping the paired observations together, and recompute changes. Reported 95% intervals use the 2.5th and 97.5th percentiles. Draw counts differ by analysis.

| Estimate | Draws |
|---|---:|
| Three-platform title rates | 4,000 |
| Fixed-weight skill changes | 2,500 |
| Specialty rates | 4,000 |
| DS share of three titles | 5,000 |
| Applied AI panel rates | 3,000 |
| Applied AI paired title comparisons | 5,000 |

Intervals describe employer variation conditional on our data. They omit coverage errors, seasonality, changing text, retrospective reporting and title classification errors. We examined many combinations of titles and work. Individual intervals are exploratory. Wider intervals in the specialty file illustrate how a stricter threshold affects interpretation. An interval spanning zero leaves the direction uncertain. It does not establish equivalence.

The aggregate tables support recalculation of descriptive estimates. Repeating the employer resampling or joining positions requires restricted records. We have excluded identifiable histories, full job descriptions and employer-level records from this release.
