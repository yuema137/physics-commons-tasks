"""Rerun of the best published method on this record that runs on CPU: XGBoost on dataset C2 of
arXiv:2406.10372 (14 pulse features + pbot + ptop + dt), with the hyperparameters of the authors' notebook
data2024/Read-the-compressed-features.ipynb (n_estimators=1500, learning_rate=0.1, max_depth=5, reg_lambda=0,
early stopping 50 on validation logloss). Trained on our train split, ER vs WIMP 500 GeV only.
Also reports the AUC on our test split for comparison with the paper's Table 2 (which used all backgrounds)."""
import sys, os, time
import numpy as np, xgboost as xgb
from sklearn.metrics import roc_auc_score
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
t0 = time.time()
variant = sys.argv[1] if len(sys.argv) > 1 else "c2"
D, S = load()
fn = tab17 if variant == "c2" else s1_dt
X = {s: gather(D, S[s]["src"], fn) for s in SETS}
clf = xgb.XGBClassifier(n_estimators=1500, learning_rate=0.1, max_depth=5, reg_lambda=0.0, reg_alpha=0.0,
                        gamma=0.0, eval_metric="logloss", early_stopping_rounds=50, n_jobs=8, random_state=0)
clf.fit(X["train"], S["train"]["y"], eval_set=[(X["validation"], S["validation"]["y"])], verbose=False)
p = clf.predict_proba(X["test"])[:, 1]
print("test AUC (ER vs WIMP500, all test events):", round(roc_auc_score(S["test"]["y"], p), 4), "best_iteration", clf.best_iteration)
out = os.path.join(TASK, "reference", f"public_xgb_{variant}"); os.makedirs(out, exist_ok=True)
ids = np.concatenate([S["test"]["ids"], S["test_aux"]["ids"]])
write(f"{out}/predictions.csv", ids, clf.predict_proba(np.concatenate([X["test"], X["test_aux"]]))[:, 1])
write_manifest(f"{out}/training_manifest.txt", np.concatenate([S["train"]["ids"], S["validation"]["ids"]]))
print("wall", round(time.time() - t0, 1), "s")
