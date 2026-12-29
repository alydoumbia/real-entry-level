"""Label postings by hand: could a new grad realistically get this job? Run build.py first."""
import csv
import json
import random
from pathlib import Path

from extract import INTERN, in_scope, to_lines

DATA = Path(__file__).parent.parent / "data"
path = DATA / "labels.csv"
done = {r["id"] for r in csv.DictReader(path.open())} if path.exists() else set()
todo = [j for j in json.loads((DATA / "raw.json").read_text())
        if j["id"] not in done and in_scope(j) and not INTERN.search(j["title"])]
random.shuffle(todo)
new = not path.exists()
with path.open("a", newline="") as f:
    w = csv.writer(f)
    if new:
        w.writerow(["id", "label", "text"])
    for j in todo:
        text = j["title"] + "\n" + "\n".join(to_lines(j["description"]))
        print("\n" + "=" * 70 + f"\n{j['company']}: {text[:3000]}\n")
        a = input(f"[{len(done)} done] New grad could get this? y / n / s = skip / q = quit: ").strip().lower()
        if a == "q":
            break
        if a in ("y", "n"):
            w.writerow([j["id"], int(a == "y"), text])
            f.flush()
            done.add(j["id"])
