# Reproduce the report

Run from the report directory with Python 3.12. The checks need only the standard library. Figures use Matplotlib, fontTools, the included Skillenai stamp and the [Quicksand variable font](https://fonts.google.com/specimen/Quicksand).

```sh
python3 analysis/verify.py
python3 analysis/figures.py /path/to/Quicksand.ttf
python3 analysis/model.py > /tmp/capacity.csv
diff data/capacity.csv /tmp/capacity.csv
```

The public tables support all figures. Recreating the inputs requires source access. Keep responses and profile files outside this repository.

- Run `python3 analysis/postings.py` to emit the JSON body for Skillenai POST /v1/query/search. Save the response privately and pass its path to the same script to print the six CSV rows. An index can change after extraction.
- For the title audit, retrieve all pages of the same period and lab names with engineer or member of technical staff in the title. Save the flattened hits as one private JSON array containing _id, companyCanonicalName, title and extractedText. Pass that path to `analysis/titles.py` to print aggregate counts.
- With orjson installed, pass the three licensed US profile JSONL snapshots to `analysis/profiles.py` in September, August, July order. It prints only selected aggregate counts with small cells suppressed.

The capacity calculation is a scenario analysis. The two empirical tables cannot identify its parameters.
