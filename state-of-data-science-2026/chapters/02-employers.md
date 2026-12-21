# 2 · Which employers pulled back?

Suppose a company runs a large hiring campaign in April and posts its next opening in November. A count of continuously advertising employers would miss that company entirely. A count of all employers could confuse the end of its campaign with a downturn across the market.

We ran both tests on Skillenai's index. The choice changes the direction of the result.

## Following the same employers

We selected US ads on Greenhouse, Ashby and Lever. We kept 2,132 employer names with at least one indexed ad of any kind in both April–June and September–November 2026. Employers could stop advertising Data Scientist roles and remain in the sample. We counted the month we first saw each ad. March brought a large initial backlog and December was incomplete.

| Month | All ads | Data Scientist ads | DS per 10,000 | Employers advertising DS |
|---|---:|---:|---:|---:|
| April | 7,479 | 139 | 186 | 99 |
| May | 7,113 | 128 | 180 | 87 |
| June | 6,763 | 130 | 192 | 87 |
| July | 7,086 | 139 | 196 | 88 |
| August | 6,357 | 115 | 181 | 89 |
| September | 4,370 | 66 | 151 | 46 |
| October | 5,895 | 88 | 149 | 56 |
| November | 6,144 | 105 | 171 | 76 |

September was weak across the index. By November the count had recovered to 105, still below every month from April to August. Across the spring and fall windows, Data Scientist ads fell from 397 to 259. All ads fell from 21,355 to 16,409. Relative to that smaller market, Data Scientist lost about 15% of its share.

The estimated change was −28 ads per 10,000, with a 95% employer bootstrap interval from −64 to +7. This sample is compatible with a meaningful decline and with little change. Including titles containing Data Science as well as Data Scientist gives a similar direction.

## The employers that never went quiet

| Minimum activity | Employers | Spring DS rate | Fall DS rate |
|---|---:|---:|---:|
| One month in each window | 2,132 | 185.9 | 157.8 |
| Two months in each window | 867 | 183.5 | 166.4 |
| All three months in each window | 186 | 143.1 | 172.6 |
| Every month from April through November | 168 | 146.0 | 175.5 |

![Posting rates by employer continuity](../figures/continuity.png)

The 168 employers advertising every month contributed **83 Data Scientist ads in spring and 102 in fall**. The other 1,964 contributed **314 and 157**. That second group accounts for the entire net decline and more. Its count of ads across all occupations also contracted sharply, from 15,672 to 10,596.

A separate cut asks who advertised the specific role. Of 224 spring Data Scientist advertisers, 66 also advertised it in fall. Those 66 went from 170 to 149 DS ads. Another 158 contributed 227 spring ads and none in fall. The 85 newcomers supplied 110 fall ads. The gap between companies entering and leaving that quarter's advertiser list mattered more than the decline at recurring DS advertisers.

These observations cannot distinguish completed hiring campaigns, pauses in hiring, changing collection coverage and eliminated positions. Requiring continuous activity also selects for larger or more persistent recruiters. The 168-company result has a wide interval too.

For a job seeker, the practical difference is a shorter list of employers with a visible opening in a given quarter. For an analyst, the key result is how sensitive the estimate is to the firms included. We retain both populations in the [monthly data](../data/market/skillenai-monthly.csv) and [continuity tests](../data/market/continuity.csv).

---

[Contents](../summary.md) · [Methods](../methods.md) · [Next chapter](03-careers.md)
