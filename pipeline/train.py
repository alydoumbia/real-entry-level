"""Train on data/labels.csv, show how well it does, and save the model for build.py."""
import csv
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline

from extract import ENTRY, SENIOR, years_asked

DATA = Path(__file__).parent.parent / "data"


def make_model():
    return make_pipeline(TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=30000, sublinear_tf=True),
                         LogisticRegression(class_weight="balanced", max_iter=1000))


def main():
    if not (DATA / "labels.csv").exists():
        raise SystemExit("Run python3 pipeline/label.py first.")
    rows = list(csv.DictReader((DATA / "labels.csv").open(encoding="utf-8")))
    X, y = [r["text"] for r in rows], [int(r["label"]) for r in rows]
    if min(y.count(0), y.count(1)) < 20:
        print("Not trained yet. Label at least 20 yes and 20 no postings first (300 total is a good goal).")
        return
    folds = StratifiedKFold(5, shuffle=True, random_state=0)
    p = cross_val_predict(make_model(), X, y, cv=folds, method="predict_proba")[:, 1]
    # The site only uses the model on postings that never state a level, so score those.
    hard = [i for i, t in enumerate(X) if years_asked(t.split("\n")[1:])[0] is None
            and not ENTRY.search(t.split("\n")[0]) and not SENIOR.search(t.split("\n")[0])]
    yes = sum(y[i] for i in hard)
    print(f"{len(X)} labels. {len(hard)} postings state no level, and {yes} of those are open to new grads.")
    if hard:
        print(f"Always saying no:        {1 - yes / len(hard):.1%} accurate, finds 0 of {yes}")
        for cut in (0.5, 0.8):
            pick = [i for i in hard if p[i] > cut]
            good = sum(y[i] for i in pick)
            acc = sum((p[i] > cut) == bool(y[i]) for i in hard) / len(hard)
            print(f"Model, at least {cut:.0%} sure: {acc:.1%} accurate, picks {len(pick)}, {good} of them right, finds {good} of {yes}")
    joblib.dump(make_model().fit(X, y), DATA / "model.joblib")
    print("Saved data/model.joblib. The site uses it when it is at least 80% sure.")


if __name__ == "__main__":
    main()
