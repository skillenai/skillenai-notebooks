"""Read a private JSON array of lab ads and count distinct title strings."""
import csv
import json
import re
import sys

with open(sys.argv[1]) as f:
    ads = json.load(f)
assert len({a["_id"] for a in ads}) == len(ads)
out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(["company", "ads", "titles", "zero", "agency", "both_ads", "both_titles", "largest_repeat"])
for co in ("Anthropic", "OpenAI"):
    subset = [a for a in ads if a["companyCanonicalName"].lower() == co.lower()
              and re.search(r"\bsoftware engineer\b", a["title"], re.I)
              and not re.search(r"\b(manager|director|intern|internship)\b", a["title"], re.I)]
    def count(pattern):
        return len({a["title"] for a in subset if re.search(pattern, a["extractedText"], re.I)})
    zero = r"\b(0.to.1|zero.to.one)\b"
    agency = r"\bhigh.agency\b"
    both = [a["title"] for a in subset if all(
        re.search(pattern, a["extractedText"], re.I) for pattern in [zero, agency])]
    out.writerow([co, len(subset), count(""), count(zero), count(agency),
                  len(both), len(set(both)), max(map(both.count, set(both)), default=0)])
