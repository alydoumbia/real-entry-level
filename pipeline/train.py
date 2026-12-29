"""Train on data/labels.csv and compare the model with the plain rules."""
import csv
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import cross_val_predict
from sklearn.pipeline import make_pipeline

from extract import ENTRY, SENIOR, years_asked

DATA = Path(__file__).parent.parent / "data"
rows = list(csv.DictReader((DATA / "labels.csv").open()))
X, y = [r["text"] for r in rows], [int(r["label"]) for r in rows]
if min(y.count(0), y.count(1)) < 20:
    raise SystemExit("Label at least 20 yes and 20 no postings first (300 total is a good goal).")


def rules(text):
    title, *lines = text.split("\n")
    n = years_asked(lines)[0]
    return int(n <= 2 if n is not None else bool(ENTRY.search(title)) and not SENIOR.search(title))


model = make_pipeline(TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=30000, sublinear_tf=True),
                      LogisticRegression(class_weight="balanced", max_iter=1000))
print("Rules only\n", classification_report(y, [rules(t) for t in X], digits=3))
print("Model (5-fold cross-validation)\n", classification_report(y, cross_val_predict(model, X, y, cv=5), digits=3))
joblib.dump(model.fit(X, y), DATA / "model.joblib")
print("Saved data/model.joblib. build.py uses it for postings that state no years.")
