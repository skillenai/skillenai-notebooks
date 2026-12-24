"""Print the OpenSearch request, or convert its saved response to CSV."""
import csv
import json
import sys

def phrase(field, text):
    return {"match_phrase": {field: text}}

def either(*clauses):
    return {"bool": {"should": clauses, "minimum_should_match": 1}}

def select(include, *exclude):
    return {"bool": {"filter": [include], "must_not": exclude}}

def filters(items):
    return {"filters": {"filters": items}}

def company(name):
    return {"terms": {"companyCanonicalName.keyword": [name, name.lower()]}}

a, o = company("Anthropic"), company("OpenAI")
groups = {"Anthropic": a, "OpenAI": o, "Other employers": select({"match_all": {}}, a, o)}
level = either(*(phrase("title", s) for s in ["staff", "principal", "lead"]))
bands = {"Staff, principal or lead": level, "Remaining titles": select({"match_all": {}}, level)}
words = {"zero": ["0 to 1", "zero to one"], "agency": ["high agency"],
         "ambiguity": ["navigate ambiguity", "navigating ambiguity"], "ownership": ["ownership"]}
title = select(phrase("title", "software engineer"),
               *(phrase("title", s) for s in ["manager", "director", "intern", "internship"]))
cells = {name + "|" + band: {"bool": {"filter": [group, test]}}
         for name, group in groups.items() for band, test in bands.items()}
query = {"size": 0, "query": {"bool": {"filter": [
    {"range": {"ingestedAt": {"gte": "2026-09-01", "lt": "2026-12-22"}}},
    title, {"exists": {"field": "extractedText"}}]}},
    "aggs": {"cells": {**filters(cells), "aggs": {"matches": filters({
        key: either(*(phrase("extractedText", term) for term in terms))
        for key, terms in words.items()})}}}}

if len(sys.argv) == 1:
    print(json.dumps({"indices": ["prod-enriched-jobs"], "query": query}))
else:
    with open(sys.argv[1]) as stream:
        result = json.load(stream)
    assert not result["timed_out"]
    rows = result["aggregations"]["cells"]["buckets"]
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["employer", "title_band", "ads", *words])
    for key in cells:
        row = rows[key]
        hits = row["matches"]["buckets"]
        writer.writerow([*key.split("|"), row["doc_count"], *(hits[w]["doc_count"] for w in words)])
