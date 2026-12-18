"""Nuisance-only classifier: XGBoost on variables that must not carry the ER/NR answer at fixed S1:
S1 area, drift time, absolute S1 time in the window (pT0_S1, a generator/trigger quantity), and the x-y proxies
(index of the brightest top PMT in the S2 pattern and of the brightest bottom PMT in the S1 pattern).
Variant 's1': S1 area alone. Trained on train, early stopping on validation."""
import sys, os, time
import numpy as np, xgboost as xgb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
t0 = time.time()
variant = sys.argv[1] if len(sys.argv) > 1 else "all"
D, S = load()
def nuis(d, i):
    p1, p2 = d["ppeakS1"][i], d["ppeakS2"][i]
    return np.column_stack([p1[:, 1], p2[:, 0] - p1[:, 0], p1[:, 0],
                            d["hits_top"][i].argmax(1), d["hits_bot"][i].argmax(1)])
X = {s: gather(D, S[s]["src"], nuis) for s in SETS}
if variant == "s1":
    X = {s: X[s][:, :1] for s in SETS}
clf = xgb.XGBClassifier(n_estimators=2000, learning_rate=0.05, max_depth=5, early_stopping_rounds=50, n_jobs=8)
clf.fit(X["train"], S["train"]["y"], eval_set=[(X["validation"], S["validation"]["y"])], verbose=False)
out = os.path.join(TASK, "reference", f"nuisance_{variant}"); os.makedirs(out, exist_ok=True)
ids = np.concatenate([S["test"]["ids"], S["test_aux"]["ids"]])
write(f"{out}/predictions.csv", ids, clf.predict_proba(np.concatenate([X["test"], X["test_aux"]]))[:, 1])
write_manifest(f"{out}/training_manifest.txt", np.concatenate([S["train"]["ids"], S["validation"]["ids"]]))
print("wall", round(time.time() - t0, 1), "s")
