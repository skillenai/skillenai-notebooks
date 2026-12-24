# Data guide

The job description dataset contains six rows. Sum the two title bands for a given employer group, then divide each phrase count by the group’s ad count. For example, Anthropic’s 14 and 1 high-agency matches give 15 out of 160 ads. Phrase counts overlap.

- [Staffing counts](staffing.csv) gives selected US profiles by employer and title source. Use Combined for the main results and Headline for a sensitivity check. Never sum the two sources. Blank cells represent fewer than ten people. Columns cover software engineers, product managers, technical program managers, engineering managers and product owners, respectively.
- [Title check](titles.csv) counts ads, distinct titles and titles with at least one zero-to-one or high-agency match. The last three columns count ads with both phrases, their distinct titles and the largest number of such ads sharing a single title.
- [Capacity scenarios](capacity.csv) gives weekly build capacity, capacity to clear work elsewhere in the process, changes shipped and the percentage of additional build capacity unused. Each row is a hypothetical scenario starting from one change per week.

See [Methods](../methods.md) for coverage, timing and definitions.
