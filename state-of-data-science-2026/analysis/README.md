# Classification and verification

[Report](../README.md) · [Methods](../methods.md) · [Data dictionary](../data/README.md)

Run from the report directory with Python 3.10 or later.

```sh
python3 -B analysis/verify.py
python3 -B analysis/figures.py
```

The first command uses only the standard library. The second requires Matplotlib and redraws continuity and transitions. The other four figures are saved renders. Their underlying observations appear in the monthly indicators, work, skills and Applied AI tables.

## Three questions, three text rules

1. [dsflavor.py](dsflavor.py) measures mentions within Data Scientist descriptions. Pass the description to `measure`. A/B testing alone qualifies for broad experimentation. The strict version accepts testing or causal terms. The product version requires an additional product cue.
2. [mixclass.py](mixclass.py) compares multiple titles. Apply `role` to the title, dropping empty and ambiguous results. Apply `score` to the description. The six named specialties count distinct groups of cues. Require two groups in ads or one in shorter career descriptions. The lower-case fields are already binary. Product experimentation combines one experiment cue and product context independently of the two-group rule. References to a product manager can qualify. A narrower testing or causal check with product or user terms gave 42 DS ads in spring and 25 in fall.
3. [aiflavor.py](aiflavor.py) separates Applied AI Engineer from the broader family. Use `label` on titles and keep only the seven rows in [work by title](../data/applied-ai/work-by-title.csv). Use `classify` on descriptions with at least 100 characters after `clean`. Evaluation language needs a model or agent cue within a window extending 160 normalized characters on each side. Prototype language needs a nearby agent reference and a model or agent cue anywhere. The main measure excludes training signals. Fine-tuning exclusions are a separate check.

The order of title matching matters. The contiguous Applied AI Engineer phrase wins first, then forward deployment, then DS or MLE, then other Applied AI engineering variants. Remaining eligible AI Engineers and Applied Scientists complete the sample. Chapter 4 instead retains Applied AI Engineer within AI Engineer. Combining counts across the chapters would double-count ads.

## Reconstruct a result

In [period counts](../data/work/period-counts.csv), select Apr–Jun, then DS, MLE and AIE. Sum ML production across those rows and take the denominator from just one row. Repeat for Sep–Nov. The two rates are 169 / 20,032 and 129 / 15,424, or 84.4 and 83.6 per 10,000. The DS share changes from 50 / 169 to 19 / 129. Compare with the two-signal rows in [DS share](../data/work/ds-share.csv).

The scripts expose the classification decisions and check published aggregates. They cannot regenerate employer panels or career sequences from the public files. Those operations need the underlying records.
