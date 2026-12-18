"""Internal pilot. Model selection by 5-fold cross-validation on train+validation only (out-of-fold leakage with
the task's own S1 bins); the test set is touched once, by the selected configuration (see attempt log).

Configs:
  A  public C2 features (17), XGBoost, slower learning rate
  B  A + NR events reweighted to the ER S1 spectrum in training (focus on fixed-S1 discrimination)
  C  B + lifetime-corrected log10(S2/S1) as an explicit feature + normalized hit patterns (S1 bottom 121, S2 top 127)
  D  C, average of 5 seeds
Usage: python -I reference/pilot.py cv            -> CV table
       python -I reference/pilot.py final <config> -> train on train+validation, predict test, write predictions
"""
import sys, os, time, json
import numpy as np, xgboost as xgb
from sklearn.model_selection import StratifiedKFold
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
sys.path.insert(0, TASK)
from metric import bin_index, leakage

TAU_SLOPE = -1.009e-03  # d log10(S2/S1)/d dt per us, fitted on training ER by ref_s2s1.py dt


def feats(d, i, kind):
    t = tab17(d, i)
    if kind in ("A", "B"):
        return t
    p1, p2 = d["ppeakS1"][i], d["ppeakS2"][i]
    dt = p2[:, 0] - p1[:, 0]
    r = np.log10(np.clip(p2[:, 1], 1e-3, None) / np.clip(p1[:, 1], 1e-3, None)) - TAU_SLOPE * dt
    hb = d["hits_bot"][i]; ht = d["hits_top"][i]
    hb = hb / np.clip(hb.sum(1, keepdims=True), 1e-6, None)
    ht = ht / np.clip(ht.sum(1, keepdims=True), 1e-6, None)
    return np.column_stack([t, r, hb, ht]).astype(np.float32)


def weights(x, y):
    """NR weight = ER/NR S1-spectrum ratio in fine S1 bins (S1 = column 0); ER weight 1."""
    e = np.quantile(x[:, 0], np.linspace(0, 1, 41))
    b = np.clip(np.searchsorted(e, x[:, 0]) - 1, 0, 39)
    ner = np.bincount(b[y == 0], minlength=40) + 1
    nnr = np.bincount(b[y == 1], minlength=40) + 1
    w = np.ones(len(y))
    w[y == 1] = (ner / nnr)[b[y == 1]] * (nnr.sum() / ner.sum())
    return w


def model(seed, n_est):
    return xgb.XGBClassifier(n_estimators=n_est, learning_rate=0.03, max_depth=5, subsample=0.8,
                             colsample_bytree=0.8, min_child_weight=5, n_jobs=8, random_state=seed)


def fit_predict(kind, Xtr, ytr, Xte, n_est):
    w = weights(Xtr, ytr) if kind != "A" else None
    seeds = range(5) if kind == "D" else [0]
    return np.mean([model(s, n_est).fit(Xtr, ytr, sample_weight=w).predict_proba(Xte)[:, 1] for s in seeds], 0)


def score(p, x, y):
    edges = np.array(bins()["s1_bin_edges"])
    sb = bin_index(x[:, 0], edges)
    sb[x[:, 16] <= 0] = -1  # dt is column 16 of the tab17 layout; task selection dt > 0
    m = sb >= 0
    return leakage(p[m], y[m] == 1, sb[m], len(edges) - 1)


def main():
    mode = sys.argv[1]
    D, S = load()
    t0 = time.time()
    if mode == "cv":
        y = np.concatenate([S["train"]["y"], S["validation"]["y"]])
        src = S["train"]["src"] + S["validation"]["src"]
        res = {}
        for kind in sys.argv[2:] or ["A", "B", "C", "D"]:
            X = gather(D, src, lambda d, i: feats(d, i, kind))
            oof = np.zeros(len(y))
            for k, (a, b) in enumerate(StratifiedKFold(5, shuffle=True, random_state=1).split(X, y)):
                oof[b] = fit_predict(kind, X[a], y[a], X[b], 600)
            res[kind] = score(oof, X, y)
            print(kind, "CV out-of-fold leakage", round(res[kind], 5), "elapsed", round(time.time() - t0), "s", flush=True)
        # reference points on the same folds: corrected band
        X = gather(D, src, lambda d, i: feats(d, i, "C"))
        print("band (lifetime-corrected log10 S2/S1) CV leakage", round(score(-X[:, 17], X, y), 5))
    else:
        kind = sys.argv[2]
        tr = S["train"]["src"] + S["validation"]["src"]
        ytr = np.concatenate([S["train"]["y"], S["validation"]["y"]])
        Xtr = gather(D, tr, lambda d, i: feats(d, i, kind))
        te = S["test"]["src"] + S["test_aux"]["src"]
        Xte = gather(D, te, lambda d, i: feats(d, i, kind))
        p = fit_predict(kind, Xtr, ytr, Xte, 600)
        out = os.path.join(TASK, "reference", f"pilot_{kind}"); os.makedirs(out, exist_ok=True)
        write(f"{out}/predictions.csv", np.concatenate([S["test"]["ids"], S["test_aux"]["ids"]]), p)
        write_manifest(f"{out}/training_manifest.txt", np.concatenate([S["train"]["ids"], S["validation"]["ids"]]))
        print("final", kind, "wall", round(time.time() - t0, 1), "s")


if __name__ == "__main__":
    main()
