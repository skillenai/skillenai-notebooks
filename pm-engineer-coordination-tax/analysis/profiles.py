"""Count selected US profile titles. Pass JSONL snapshots newest first."""
import csv
import re
import sys
from collections import Counter, defaultdict
import orjson

companies = {"Meta":"meta", "Google":"google", "Apple":"apple", "Microsoft":"microsoft",
             "JPMorgan Chase":"jpmorganchase", "Amazon":"amazon", "Mastercard":"mastercard"}
patterns = {
    "tpm": "technical program manager", "po": "product owner", "pm": "product manager",
    "em": "engineering manager|manager.{0,18}engineering|software development manager",
    "research": "member of (the )?technical staff|research engineer",
    "swe": "software engineer|software development engineer|sde",
}

def role(title):
    for label, pat in patterns.items():
        if re.search(r"\b(" + pat + r")\b", title):
            return label
    return "other"

def month(s):
    months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    if s and s[:3] in months and s[-4:].isdigit():
        return int(s[-4:])*12 + months.index(s[:3])
    if s and re.fullmatch(r"\d{4}-\d{2}", s):
        return int(s[:4])*12 + int(s[-2:])-1
    return 0

def titles(profile, company):
    options = []
    for entry in profile.get("experience") or []:
        if entry.get("company_id") != company:
            continue
        for job in entry.get("positions") or [entry]:
            title = (job.get("title") or "").lower()
            end = job.get("end_date")
            if title and end in ("Present", None):
                options.append((end == "Present", month(job.get("start_date")), title))
    headline = re.split(r"\||@| at ", (profile.get("position") or "").lower())[0]
    return max(options)[2] if options else headline, headline

seen = set()
counts = defaultdict(Counter)
for path in sys.argv[1:]:
    with open(path, "rb") as stream:
        for line in stream:
            p = orjson.loads(line)
            key = p.get("linkedin_id") or p.get("id")
            if not key or key in seen:
                continue
            seen.add(key)
            co = (p.get("current_company") or {}).get("company_id")
            if co in companies.values():
                for source, title in zip(["Combined", "Headline"], titles(p, co)):
                    counts[co, source][role(title)] += 1
print(len(seen), "unique profiles", file=sys.stderr)
writer = csv.writer(sys.stdout, lineterminator="\n")
fields = ["swe", "pm", "tpm", "em", "po"]
writer.writerow(["company", "source", *fields])
for name, co in companies.items():
    for source in ["Combined", "Headline"]:
        row = counts[co, source]
        writer.writerow([name, source, *(row[k] if row[k] >= 10 else "" for k in fields)])
