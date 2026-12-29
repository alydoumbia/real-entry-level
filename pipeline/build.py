"""Fetch postings, analyse them, and write web/jobs.json plus the README job table.

  python pipeline/build.py            real postings
  python pipeline/build.py --sample   invented postings, for previewing offline
"""
import csv
import json
import os
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

from extract import INTERN, in_scope, merge, process
from fetch import fetch_all
from sample import sample_jobs

ROOT = Path(__file__).parent.parent
MIN_POSTINGS = 10  # companies with fewer US tech jobs are not ranked


def leaderboard(raw, jobs):
    """For each company: how many of its US tech jobs are open to someone with 0-1 years."""
    tech, grad, interns = defaultdict(set), defaultdict(set), defaultdict(int)
    for j in raw:
        if in_scope(j) and not INTERN.search(j["title"]):
            tech[j["company"]].add(j["title"].strip())
    for j in jobs:
        if j["kind"] == "grad":
            grad[j["company"]].add(j["title"])
        interns[j["company"]] += j["kind"] == "intern"
    rows = [{"name": c, "tech": len(v), "grad": len(grad[c]), "interns": interns[c]} for c, v in tech.items() if len(v) >= MIN_POSTINGS]
    return sorted(rows, key=lambda r: (-r["grad"] / r["tech"], -r["grad"], r["name"]))


def readme_table(jobs, kind):
    cell = lambda s: s.replace("|", "/").replace("\n", " ")
    rows = ["| Company | Role | Location | Posted |", "|---|---|---|---|"]
    for j in [j for j in jobs if j["kind"] == kind][:100]:
        more = f" (+{len(j['places']) - 1} more)" if len(j["places"]) > 1 else ""
        rows.append(f"| {cell(j['company'])} | [{cell(j['title'])}]({j['places'][0]['url']}) | {cell(j['places'][0]['at'])}{more} | {j['posted']} |")
    return "\n".join(rows)


def main():
    sample = "--sample" in sys.argv
    if sample:
        raw, failed = sample_jobs(), []
    else:
        raw, failed = fetch_all(json.loads((ROOT / "pipeline/companies.json").read_text()))
        if not raw:
            sys.exit("No postings fetched, keeping the old data.")
        (ROOT / "data").mkdir(exist_ok=True)
        (ROOT / "data/raw.json").write_text(json.dumps(raw))
    model, path = None, ROOT / "data/model.joblib"
    if path.exists():
        import joblib
        model = joblib.load(path)
    labels, path = {}, ROOT / "data/labels.csv"
    if path.exists() and not sample:
        labels = {r["id"]: r["label"] for r in csv.DictReader(path.open(encoding="utf-8"))}
    jobs = sorted(merge(filter(None, (process(j, model, labels) for j in raw))), key=lambda j: j["posted"], reverse=True)
    ends = {"Winter": "04", "Spring": "06", "Summer": "09", "Fall": "12", "Autumn": "12"}
    over = lambda j: j.get("term") and f"{j['term'][-4:]}-{ends[j['term'].split()[0]]}" < date.today().isoformat()[:7]
    jobs = [j for j in jobs if not over(j)]  # drop internships whose season has passed
    out = {"sample": sample, "updated": date.today().isoformat(), "companies": leaderboard(raw, jobs)}
    body = ",\n".join(json.dumps(j, ensure_ascii=False) for j in jobs)
    (ROOT / "web/jobs.json").write_text(json.dumps(out, ensure_ascii=False)[:-1] + ', "jobs": [\n' + body + "\n]}\n")
    if not sample:
        readme = ROOT / "README.md"
        text = readme.read_text()
        table = f"<!-- jobs:start -->\n### New grad\n{readme_table(jobs, 'grad')}\n\n### Internships\n{readme_table(jobs, 'intern')}\n<!-- jobs:end -->"
        text = text.replace("YOUR-USERNAME", os.environ.get("GITHUB_REPOSITORY_OWNER", "YOUR-USERNAME"))
        readme.write_text(re.sub(r"<!-- jobs:start -->.*<!-- jobs:end -->", lambda _: table, text, flags=re.S))
    count = lambda k: sum(j["kind"] == k for j in jobs)
    print(f"{len(raw)} postings read. Kept {count('grad')} new grad jobs, {count('stretch')} asking for 2 years, {count('intern')} internships.")
    if failed:
        print("Could not read (remove or fix in companies.json):", ", ".join(failed))


if __name__ == "__main__":
    main()
