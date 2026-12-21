# 8 · Search for the work you want to own

A search for “Data Scientist” will find some jobs that involve forecasting demand, some that involve measuring the effect of an experiment and some that involve testing an AI agent. It will miss many jobs in each category. Start by naming a decision or a system you want to be responsible for.

The recommendations below are practical interpretations of the posting evidence. We did not test whether a particular query, project or credential raises interview rates.

## Build a second search

| Work you want | Titles worth testing | Terms to look for in the description |
|---|---|---|
| Design a product experiment | Data Scientist, Product Data Scientist, Product Analyst | A/B testing, causal inference, incrementality, guardrails, retention |
| Forecast demand or score risk | Data Scientist, Applied Scientist, ML Engineer | Forecasting, time series, calibration, propensity, fraud |
| Deploy and monitor models | ML Engineer, ML Platform Engineer, Data Scientist | Model serving, feature store, model registry, inference, monitoring |
| Build reusable business metrics | Data Analyst, Analytics Engineer, Data Engineer | Dimensional modeling, dbt, metric definitions, data tests |
| Evaluate LLMs and prototype agents | Applied AI Engineer, AI Engineer, ML Engineer, Forward Deployed Engineer, Data Scientist | Evals, evaluation harness, regression suite, tool use, agent workflow, prototype |

These are search suggestions. Some suggested titles extend beyond the measured groups. Start with a wide query, then read the responsibilities. Save separate searches for the narrow title and for the task across titles. Compare the new employers the second search turns up.

## Read past a familiar tool

Consider two ads that mention PyTorch. One asks the hire to choose model architectures and run training experiments. The other asks them to make an inference service meet a latency budget. A shared framework says little about which result the person will own.

An earlier [Skillenai comparison of frequently requested skills](https://skillenai.com/2026/05/05/ai-engineer-is-the-longest-jump-from-data-scientist-skill-stack-map) illustrates the distinction. Of the 30 leading Data Scientist skills, 14 also appeared in the Applied Scientist top 30, 13 in ML Engineer and eight in AI Engineer. Excluding Amazon moved the Applied Scientist overlap to 15. That snapshot measures overlap between lists, not a candidate's probability of being hired. The [underlying counts](https://github.com/skillenai/skillenai-notebooks/blob/7002b87c3ee82cc6a4357ca5c97a3ab6c5cedd03/ds-transition/role_skills.json) allow readers to inspect the individual skills.

For a model builder, Applied Scientist may therefore be worth a closer look even if AI Engineer is growing faster. For someone who enjoys evaluating unpredictable systems, a familiar title may hide the more interesting opening.

## Ask what success looks like

**For experimentation**, ask who chooses the metric, who controls the rollout and what happens when the primary metric improves but a guardrail deteriorates. A useful work sample lays out a decision, uncertainty and the conditions under which you would reverse it.

**For production ML**, ask who gets called when serving latency doubles or an input feature goes missing. Show how you detected a failure, compared remedies and rolled back safely. That is a different demonstration from reporting a better validation score.

**For analytics engineering**, ask whether the deliverable is a dashboard, a maintained data model or both. Show the grain of each table, how late data is handled and how another team can reproduce the business metric.

**For applied AI**, ask whether the team trains models, adapts existing ones or builds systems around a model API. Ask for a recent failure that blocked a release. A relevant project might include a small evaluation set, a baseline agent, examples of failed tool calls and the effect of one change on accuracy, latency and cost. Explain how you kept the test cases separate from the examples used to develop the fix.

## What would change the conclusions?

A second year of comparable employer coverage would let us separate recurring autumn hiring patterns from a longer decline in product experimentation. Vacancy identifiers or repeated descriptions across title changes would help test whether the same opening was relabeled. A refreshed longitudinal worker sample would help distinguish career moves, time out of work and incomplete profiles.

Until then, three observations are useful enough to act on.

1. The Data Scientist title lost share in a market that had already cooled. Comparing adjacent roles is worthwhile.
2. Production ML offers a particularly good reason to include ML Engineer. Product experimentation has no equally clear substitute in the titles tested.
3. For applied AI work, use the precise title to find relevant examples and the vocabulary from those examples to find the rest of the market.

---

[Contents](../summary.md) · [Methods](../methods.md) · [Data guide](../data/README.md)
