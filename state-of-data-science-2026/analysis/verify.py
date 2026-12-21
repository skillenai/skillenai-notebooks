"""Check local references, tabular structure and cross-table reconciliations."""
import csv
import re
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
data = {}
for path in sorted((ROOT / "data").glob("*/*.csv")):
    with path.open(encoding="utf-8") as file:
        reader = csv.DictReader(file)
        fields = reader.fieldnames
        assert all(fields) and len(fields) == len(set(fields)), path
        rows = list(reader)
        assert rows and all(None not in r and None not in r.values() for r in rows), path
        data[path.relative_to(ROOT / "data").with_suffix("").as_posix()] = rows
    assert path.stat().st_size < 100_000, path

for page in ROOT.rglob("*.md"):
    for href in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
        if not href.startswith(("https://", "http://", "#")):
            assert (page.parent / href.split("#")[0]).is_file(), (page, href)
for key in data:
    assert (f"({key}.csv)" in (ROOT / "data/README.md").read_text(encoding="utf-8")
            or f"(data/{key}.csv)" in (ROOT / "README.md").read_text(encoding="utf-8")), key

indicators = data["market/monthly-indicators"]
for year, total in [(2025, 112410), (2026, 97958)]:
    groups = [r for r in data["market/matched-months"] if int(r["year"]) == year]
    assert sum(int(r["posts"]) for r in groups) == total
    ds = next(r for r in groups if r["bucket"] == "Data Scientist")
    months = [r for r in indicators if f"{year}-02" <= r["month"] <= f"{year}-07"]
    assert len(months) == 6
    assert sum(float(r["mobius_ds_posts"]) for r in months) == int(ds["posts"])
    assert abs(mean(float(r["mobius_ds_per10k_all_posts"]) for r in months)
               - float(ds["rate"])) < .0001

for r in data["market/continuity"]:
    assert abs(10000 * int(r["ads"]) / int(r["denominator"]) - float(r["rate"])) < .0001
for r in data["careers/transitions"]:
    assert sum(int(r[k]) for k in "MLE AI DS AE DE SWE DA".split()) <= int(r["total"])

periods = {"Apr–Jun": [4, 5, 6], "Jul–Aug": [7, 8], "Sep–Nov": [9, 10, 11]}
counts = {}
for r in data["work/period-counts"]:
    months = periods[r["period"]]
    part = [x for x in data["work/monthly-counts"]
            if int(x["m"]) in months and x["r"] == r["r"]]
    assert len(part) == len(months)
    for field in r.keys() - {"period", "r"}:
        assert sum(float(x[field]) for x in part) == float(r[field]), (r, field)
    counts[r["period"], r["r"]] = r

for r in data["work/rates"]:
    for period, season, rate in [("Apr–Jun", "spring", "s_rate"), ("Sep–Nov", "fall", "f_rate")]:
        row = counts[period, r["title"]]
        assert float(row[r["work"]]) == float(r[season])
        assert abs(float(r[rate]) - float(r[season])*10000/float(row["denominator"])) < .0001

for period, n in [("Apr–Jun", 169), ("Sep–Nov", 129)]:
    assert sum(int(counts[period, k]["ML production"]) for k in ["DS", "MLE", "AIE"]) == n
assert sum(int(r["n"]) for r in data["skills/company-groups"]) == 4540
titles = data["applied-ai/work-by-title"]
for field, total in [("n", 13624), ("focus", 2269)]:
    assert sum(int(r[field]) for r in titles) == total
for r in titles:
    part = [x for x in data["applied-ai/work-monthly"] if x["r"] == r["r"]]
    assert abs(int(r["focus"])/int(r["n"]) - float(r["share"])) < .00001
    for field in r.keys() - {"r", "share"}:
        assert sum(int(x[field]) for x in part) == int(r[field]), (r, field)
for r in data["applied-ai/rates"]:
    a, b = (20032, 15424) if r["panel"] == "consistent" else (54136, 67051)
    assert abs(int(r["spring"])*10000/a - float(r["early_rate"])) < .0001
    assert abs(int(r["fall"])*10000/b - float(r["late_rate"])) < .0001

print(f"Verified {len(data)} tables, local links and aggregate reconciliations.")
