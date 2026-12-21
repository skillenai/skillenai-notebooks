# 3 · Where data scientists went next

A job ad records what an employer asked for. A career history sometimes tells us who took a role and what they did before it. That gives us a way to test one possible explanation for the decline in Data Scientist ads. Are people with that title starting jobs in AI engineering?

We combined three snapshots of US technology professionals and retained the latest observation for each of 808,001 unique profiles. We used month-dated starts from January through July of each year. Late 2025 histories are incomplete, even though the profiles were collected in 2026. A person in this sample may have worked outside the US earlier in their career.

## The boom, the pullback and a new destination

| Year | Data Scientist | ML Engineer | AI Engineer | Data Analyst | Software Engineer or Developer |
|---|---:|---:|---:|---:|---:|
| 2019 | 871 | 156 | 13 | 1,796 | 8,058 |
| 2020 | 989 | 232 | 32 | 1,837 | 7,807 |
| 2021 | 1,373 | 296 | 55 | 2,396 | 10,762 |
| 2022 | 1,866 | 371 | 48 | 3,150 | 14,084 |
| 2023 | 1,650 | 383 | 111 | 2,913 | 10,966 |
| 2024 | 1,810 | 545 | 248 | 3,156 | 11,254 |
| 2025 | 1,692 | 500 | 481 | 2,552 | 10,224 |

Each person counts once per role per year. A promotion or employer change can start a new position in the same role. [Career start data](../data/careers/career-starts.csv).

Data Scientist starts fell 6.5% between 2024 and 2025. Software Engineer or Developer starts fell 9.2%. AI Engineer starts nearly doubled from a smaller base. The last year's reporting lag can depress the newest counts. Comparing these profiles with job ads from the following year as if they represented the same hiring decisions would overstate what we know.

## Follow the next recorded position

We looked for consecutive roles with distinct start months and a recorded end to the first job. The second had to start in the same month the first ended or within six months. We excluded ambiguous ties, internships and moves within a role family. We counted at most one qualifying departure per person, origin and year.

| Next role after Data Scientist | 2023 | 2024 | 2025 |
|---|---:|---:|---:|
| AI Engineer | 13 | 22 | 30 |
| ML Engineer | 20 | 38 | 26 |
| Data Engineer | 19 | 13 | 20 |
| Software Engineer | 14 | 22 | 9 |
| Data Analyst | 32 | 36 | 33 |
| Other destinations | 190 | 247 | 226 |
| **All qualifying moves** | **288** | **378** | **344** |
| **AI Engineer share** | **4.5%** | **5.8%** | **8.7%** |

![AI Engineer became a more frequent destination among recorded Data Scientist moves. Analytics Engineer remained a small destination for Data Analysts.](../figures/transitions.png)

The combined ML and AI engineering share rose from 11.5% to 16.3%. Almost all the increase between 2024 and 2025 came from a change in the balance of those two destinations. The combined count actually fell from 60 to 56.

What if the move was simply a new title inside the same company? Restricting to different recorded employer identifiers leaves 13 AI engineering moves out of 208 in 2023 and 26 out of 252 in 2025. The direction survives, although company aliases and reorganizations can introduce errors.

There is a second way to ask the question. Start with **AI Engineers** and look back. In an earlier [Skillenai analysis](https://github.com/skillenai/skillenai-notebooks/blob/7002b87c3ee82cc6a4357ca5c97a3ab6c5cedd03/ai-engineer-talent-flows/README.md), 42 of 333 incoming cross-role moves came from Data Scientist, compared with 73 from Software Engineer and 46 from ML Engineer. That earlier study used a broader AI family and different coverage. Its 13% is a share of arrivals. The 8.7% above is a share of departures with a recorded destination.

## The missing rows matter

A data scientist who lost a job, took a year off, entered a field outside our sample or never updated a profile can vanish from the transition table. We have no reliable way to assign those cases to employment states. The data establish that the route into AI engineering exists and became more visible. They cannot tell us what proportion of displaced workers found another job.

[All recorded transition groups, including employer changes](../data/careers/transitions.csv)

---

[Contents](../summary.md) · [Methods](../methods.md) · [Next chapter](04-specialties.md)
