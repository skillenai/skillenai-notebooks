# The State of Data Science 2026

## Where the jobs went, and how to find the work

**Skillenai Research · December 2026 · United States**

A data scientist who wants to put models into production has a good reason to search for ML Engineer jobs. A data scientist who designs product experiments faces a different problem. In our sample, the drop in product experimentation ads was visible across all three of the titles we checked most closely.

That distinction matters more to a job seeker than any single estimate of the decline in Data Scientist openings.

![Production ML stayed near 84 ads per 10,000 across three titles. Product experimentation fell from 53 to 33 after a summer peak.](figures/work-by-title.png)

The most revealing number in the first chart is **89**. That is how many ML Engineer postings emphasized production ML in April–June. It is also how many did so in September–November. Over the same periods, the Data Scientist count for that work dropped from 50 to 19. The total number of ads at the employers we followed fell 23%. ML Engineering gained share simply by holding its ground.

### Read the report

| Chapter | Question | Evidence |
|---|---|---|
| [1 · The hiring cycle](chapters/01-demand.md) | How much did demand fall, and when? | Monthly US postings, Indeed and BLS |
| [2 · Which employers pulled back?](chapters/02-employers.md) | Does the decline survive a fixed employer list? | Four tests of posting frequency |
| [3 · Careers in motion](chapters/03-careers.md) | Where did data scientists go next? | 808,001 deduplicated career profiles |
| [4 · The work behind the title](chapters/04-specialties.md) | Which specialties lost ground? | Six titles, common task definitions and 35,456 ads in two comparison windows |
| [5 · The experimentation hypothesis](chapters/05-experimentation.md) | Is data science turning into product experimentation? | Employer groups, fixed employer weights and historical descriptions |
| [6 · The analyst question](chapters/06-analysts.md) | Did analytics engineering absorb analyst demand? | Employer counts, skill requirements and observed moves |
| [7 · Applied AI](chapters/07-applied-ai.md) | Who evaluates LLMs and builds agent prototypes? | 13,624 descriptions across seven title groups |
| [8 · A search guide](chapters/08-job-search.md) | How should practitioners use the findings? | Search terms, interview questions and evidence to show |

### How to read the numbers

We use Skillenai's US job index and career histories alongside [MobiusEngine Jobs](https://jobs.mobiusengine.ai/research/ai-job-titles), [Indeed Hiring Lab](https://github.com/hiring-lab/job_postings_tracker) and the [Bureau of Labor Statistics](https://www.bls.gov/news.release/ocwage.t01.htm). Sources have different coverage. The latest comparable posting month is November 2026. The last matched career window ends in July 2025.

A **posting count** measures advertised opportunities in a source. A **posting rate** measures their prominence relative to all ads in the same sample. A **career start** records someone reporting a new position. Employment estimates count jobs already held. Each answers a different question.

These are observational results. We cannot estimate unemployment among former data scientists, trace a vacancy through a title change or measure jobs eliminated by AI. The report identifies which explanations fit multiple observations and where they break down.

[Methods and evidence limits](methods.md) · [Data guide and CSV files](data/README.md) · [Analysis and verification](analysis/README.md)

### Three takeaways

1. **The title lost ground.** Data Scientist postings per 10,000 US ads fell about 30% comparing February–July 2025 with the same months in 2026. The last eight months of that series look much flatter.
2. **The specialty matters.** Production ML held roughly the same share of postings across three titles as the mix tilted toward ML Engineer. Product experimentation fell across all three in our most consistent sample.
3. **Job titles hide a large part of the opportunity.** Only 223 of 2,269 ads matching our applied AI work definition contained the phrase Applied AI Engineer. The precise title was the best filter for relevance and a poor filter for coverage.
