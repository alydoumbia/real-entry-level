"""Save a sample of postings to check.zip, for reviewing how well the rules work. Run build.py first."""
import json
import random
import zipfile
from pathlib import Path

from extract import ENTRY, INTERN, in_scope

ROOT = Path(__file__).parent.parent
tech = [j for j in json.loads((ROOT / "data/raw.json").read_text()) if in_scope(j)]
interns = [j for j in tech if INTERN.search(j["title"])]
entry = [j for j in tech if ENTRY.search(j["title"]) and j not in interns]
rest = [j for j in tech if not ENTRY.search(j["title"]) and not INTERN.search(j["title"])]
pick = [j for group, n in ((interns, 400), (entry, 300), (rest, 300)) for j in random.sample(group, min(n, len(group)))]
with zipfile.ZipFile(ROOT / "check.zip", "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("check.json", json.dumps(pick))
    z.write(ROOT / "web/jobs.json", "jobs.json")
print(f"{len(tech)} US tech postings, {len(interns)} internships. Saved check.zip")
