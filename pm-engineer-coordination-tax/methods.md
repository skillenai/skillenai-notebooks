# Methods and limitations

This December 22, 2026 edition uses two Skillenai analyses with different populations and dates. We make no individual links between people and ads. The [tables and definitions](data/README.md) describe the units for each result.

## Workforce sample

We combined three 300,000-record US tech and AI profile samples supplied by Bright Data in July, August and September 2026. We kept the newest observation per profile identifier, leaving 808,001 unique profiles. The source selects on headline keywords, which can favor particular occupations and title conventions. Recorded job histories become sparse around October 2025, even in the later files. We therefore use these records for a cross-section of listed titles only. We cannot update the original draft’s 2026 hiring trend with comparable data.

We retained seven employer identifiers from the initial comparison with at least 40 observed product managers each in the main classification. Subsidiaries and historical brand identifiers remain separate. For the employer listed as current, we searched matching experience entries including nested positions, preferred an explicit present designation over an undated end, then the latest start. If no title qualified we used the headline before a separator. The alternate classification relies entirely on the headline.

We assigned each person once in priority order. Technical program manager, product owner and product manager take precedence over engineering management. We then set aside research engineers and members of technical staff before matching software engineer, software development engineer or SDE. Engineering management includes engineering manager, software development manager and manager followed within 18 characters by engineering. These English patterns miss synonyms and can include compound titles. We suppress counts below ten.

The original July comparison used another provider and different role definitions. This edition replaces that analysis. Neither the two sources nor their dates form a trend. We report sample ratios without workforce expansion or direct-report estimates.

## Job descriptions

The final aggregate query used UTC index entry dates from September 1 through December 21, 2026, inclusive. We applied no location filter. The index covers selected tech hiring sources, with uneven coverage by country, role and employer. We required indexed description text and the analyzed title phrase “software engineer” and excluded titles with manager, director, intern or internship. This misses many engineers, including those advertised solely as software development engineers. The sample is a count of indexed records, including repeat listings. It measures neither unique openings nor hires.

We matched Anthropic and OpenAI by canonical employer name in their standard or lower-case forms. All remaining records form the comparison group, including any unresolved names. We split titles on the presence of staff, principal or lead. The remaining band includes senior engineers. All comparisons weight each ad equally.

We counted analyzed phrase matches once per ad for each family, allowing overlap. Punctuation can separate tokens. “0 to 1” and “zero to one” form one family. “Navigate ambiguity” and “navigating ambiguity” form another. The other tests use “high agency” and “ownership.” These are mentions. We examined additional wording during exploration, including alignment and roadmaps. The reported contrasts are exploratory and selected after inspecting results.

For a repetition check we reviewed a separate extract of 1,010 engineering records from the two labs over the same window. After the software title restrictions it yielded the same 160 and 284 ads. We grouped exact title strings within employer and counted any matching version using case-insensitive text patterns. For co-occurrence we required both phrases in the same version. A title can represent multiple teams. Template reuse can survive grouping.

## How much precision is justified?

For zero-to-one mentions, nominal 95% Wilson intervals are 12.9–24.8% at Anthropic, 2.2–6.8% at OpenAI and 0.99–1.17% elsewhere. These summarize the scale of counting uncertainty under independent sampling. Repeated ads, common templates and incomplete index coverage violate that assumption. They cannot be used as confidence bounds on a company’s culture. The title and level checks in [Chapter 3](chapters/03-agency.md) address some of these concerns. Two employers cannot represent all AI labs.

## External evidence and model

[Chapter 1](chapters/01-shipping.md) distinguishes a first-person productivity estimate, a matched observational study and a randomized task experiment. [Chapter 4](chapters/04-incentives.md) uses a practitioner’s account to motivate hypotheses. We do not pool their results. The importer example and [capacity scenarios](chapters/05-capacity.md) are hypothetical. We have no company-level measures of employee intent, approval times, decision rights or foregone customer value.
