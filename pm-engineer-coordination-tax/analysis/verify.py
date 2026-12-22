"""Check the report's arithmetic, figure inputs and local links."""
import csv
import json
import math
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]

def rows(file):
    with (root / "data" / (file + ".csv")).open() as f:
        return list(csv.DictReader(f))

def wilson(k, n):
    z = 1.96
    p = k / n
    half = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n))
    return [(p + z*z/(2*n) + sign*half)/(1 + z*z/n) for sign in (-1, 1)]

ads = rows("postings")
assert sum(int(r["ads"]) for r in ads) == 54228
expected = {"Anthropic":[160,29,15,6,32], "OpenAI":[284,11,3,17,113],
            "Other employers":[53784,578,556,658,17765]}
for name, check in expected.items():
    group = [r for r in ads if r["employer"] == name]
    assert len(group) == 2
    assert [sum(int(r[key]) for r in group) for key in list(ads[0])[2:]] == check
    print(name, "zero-to-one interval", wilson(check[1], check[0]))
assert [[int(r[k]) for k in list(r)[1:]] for r in rows("titles")] == [
    [160,83,15,8,14,7,6], [284,149,8,1,0,0,0]]
for source in ("Combined", "Headline"):
    sample = [r for r in rows("staffing") if r["source"] == source]
    assert len(sample) == 7
    for r in sample:
        se, pm, tpm = (int(r[k]) for k in ["swe", "pm", "tpm"])
        assert min(se, pm, tpm) >= 10
        print(source, r["company"], round(se/pm,1), round(100*pm/se,1), round(100*tpm/se,1))
assert subprocess.check_output([sys.executable, root/"analysis/model.py"]) == (root/"data/capacity.csv").read_bytes()
for page in root.rglob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)", page.read_text()):
        assert link.startswith("https://") or (page.parent / link).is_file(), link
for image in json.loads((root/"report.json").read_text())["sources"]:
    assert (root/"figures"/image).is_file()
print("Checks passed")
