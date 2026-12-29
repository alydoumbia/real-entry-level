"""Label postings by hand: could a new grad realistically get this job? Run build.py first.

Answers are saved after every posting, so you can quit and come back any time.
"""
import csv
import json
import random
import re
from pathlib import Path

from extract import ENTRY, INTERN, SENIOR, in_scope, model_text, to_lines, years_asked

DATA = Path(__file__).parent.parent / "data"
GOAL = 300
USEFUL = re.compile(r"experience|years|degree|bachelor|master|ph\.?d|graduate|junior|senior|mentor|lead |expert|proficien|knowledge|familiar|you (have|are|will)|strong", re.I)
path = DATA / "labels.csv"
if not (DATA / "raw.json").exists():
    raise SystemExit("Run python3 pipeline/build.py first.")
done = {r["id"]: r["label"] for r in csv.DictReader(path.open(encoding="utf-8"))} if path.exists() else {}

# The model is used on postings that never state a level, so half the queue is those.
groups, seen = {"unstated": [], "low": [], "high": []}, set()
for j in json.loads((DATA / "raw.json").read_text(encoding="utf-8")):
    key = (j["company"], j["title"].strip())
    if not in_scope(j) or INTERN.search(j["title"]) or key in seen:
        continue
    seen.add(key)
    j["lines"] = to_lines(j["description"])
    n = years_asked(j["lines"])[0]
    if j["id"] in done:
        continue
    if n is None and not ENTRY.search(j["title"]):
        groups["high" if SENIOR.search(j["title"]) else "unstated"].append(j)
    else:
        groups["low" if n is None or n <= 2 else "high"].append(j)
rnd = random.Random(1)
for g in groups.values():
    rnd.shuffle(g)
queue = []
while any(groups.values()):
    for name in ("unstated", "low", "unstated", "high"):
        if groups[name]:
            queue.append(groups[name].pop())

new = not path.exists()
with path.open("a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    if new:
        w.writerow(["id", "label", "text"])
    for j in queue:
        yes = sum(v == "1" for v in done.values())
        print("\n" * 3 + "=" * 78 + f"\n{len(done)} of {GOAL} done ({yes} yes, {len(done) - yes} no)\n\n{j['title']}\n{j['company']}, {j['location'][:70]}\n")
        for line in [l for l in j["lines"] if USEFUL.search(l) and len(l) <= 300][:14]:
            print("  -", line)
        a = ""
        while a not in ("y", "n", "s", "q"):
            a = input("\nCould a new grad get this? y = yes, n = no, s = skip, q = quit: ").strip().lower()
        if a == "q":
            break
        if a != "s":
            done[j["id"]] = str(int(a == "y"))
            w.writerow([j["id"], done[j["id"]], model_text(j["title"], j["lines"])])
            f.flush()
print(f"Saved {len(done)} labels. Next: python3 pipeline/train.py")
