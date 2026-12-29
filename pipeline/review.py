"""Answer 50 postings yourself, then see how often the model agrees with you.

The first labels were made with an AI's help, so this is the fair test. The model is retrained
without these 50 postings before it is scored. Answers are saved as you go.
"""
import csv
import random
import re
from pathlib import Path

from sklearn.base import clone

from extract import ENTRY, SENIOR, years_asked
from train import make_model

DATA = Path(__file__).parent.parent / "data"
USEFUL = re.compile(r"experience|years|degree|bachelor|master|ph\.?d|graduate|mentor|lead |expert|proficien|knowledge|familiar|you (have|are)|strong|ability", re.I)
body = lambda t: t.split("\n", 1)[-1]

rows = list(csv.DictReader((DATA / "labels.csv").open(encoding="utf-8")))
hard, seen = [], set()
for r in rows:
    title, *lines = r["text"].split("\n")
    if years_asked(lines)[0] is None and not ENTRY.search(title) and not SENIOR.search(title) and body(r["text"]) not in seen:
        seen.add(body(r["text"]))
        hard.append(r)
rnd = random.Random(7)
yes, no = [r for r in hard if r["label"] == "1"], [r for r in hard if r["label"] == "0"]
test = rnd.sample(yes, min(25, len(yes)))
test += rnd.sample(no, 50 - len(test))
rnd.shuffle(test)

path = DATA / "my_answers.csv"
mine = {r["id"]: r["label"] for r in csv.DictReader(path.open())} if path.exists() else {}
with path.open("a", newline="") as f:
    w = csv.writer(f)
    if not mine and path.stat().st_size == 0:
        w.writerow(["id", "label"])
    for r in test:
        if r["id"] in mine:
            continue
        title, *lines = r["text"].split("\n")
        print("\n" * 3 + "=" * 78 + f"\n{len(mine)} of {len(test)} done\n\n{title}\n")
        for line in [l for l in lines if USEFUL.search(l)][:12]:
            print("  -", line)
        a = ""
        while a not in ("y", "n", "q"):
            a = input("\nCould a new grad get this? y = yes, n = no, q = quit: ").strip().lower()
        if a == "q":
            raise SystemExit("Saved. Run it again to continue.")
        mine[r["id"]] = str(int(a == "y"))
        w.writerow([r["id"], mine[r["id"]]])
        f.flush()

held = {body(r["text"]) for r in test}
train = [r for r in rows if body(r["text"]) not in held]
model = clone(make_model()).fit([r["text"] for r in train], [int(r["label"]) for r in train])
truth = [int(mine[r["id"]]) for r in test]
guess = [int(p > 0.5) for p in model.predict_proba([r["text"] for r in test])[:, 1]]
n, right = len(test), sum(g == t for g, t in zip(guess, truth))
picked, good = sum(guess), sum(g and t for g, t in zip(guess, truth))
print(f"\nYour answers: {sum(truth)} yes, {n - sum(truth)} no")
print(f"Model agrees with you:     {right} of {n} ({right / n:.0%})")
print(f"Always guessing the same:  {max(sum(truth), n - sum(truth)) / n:.0%}")
print(f"Jobs the model picked:     {picked}, and you agreed with {good}")
print(f"Good jobs it found:        {good} of {sum(truth)}")
print(f"AI labels agree with you:  {sum(int(r['label']) == t for r, t in zip(test, truth)) / n:.0%}")
