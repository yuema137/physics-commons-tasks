"""Simple references and the nuisance-only classifier.

Writes three submissions (predictions.csv + manifest.json) under OUT/:
  mass_only/      gradient-boosted trees on the jet mass alone (best 1D mass-window tagger)
  hl_bdt/         gradient-boosted trees on 10 standard jet observables (mass, multiplicity, girth, pT_D, leading
                  fraction, e2, e3, C2, D2, jet pT): the simple reference of task.md section 10
  nuisance_only/  gradient-boosted trees on jet pT, eta, phi only (task.md sections 6 and 13)
Training: the first NTRAIN rows of train.h5. Early stopping uses an internal 10 % split of those rows.

Usage: python simple_reference.py --data DATA_DIR --out OUT_DIR [--ntrain 400000]
"""
import argparse
import json
import os
import sys
import time

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from features import high_level_features, nuisance_features  # noqa: E402
from reader import load  # noqa: E402


def feats(path, n=None, chunk=50000):
    total = n if n is not None else None
    hl, nu, y = [], [], []
    s = 0
    while True:
        e = s + chunk if total is None else min(total, s + chunk)
        d = load(path, s, e, n_const=200)
        if len(d["label"]) == 0:
            break
        hl.append(high_level_features(d["p4"], n_ecf=30))
        nu.append(nuisance_features(d["p4"]))
        y.append(d["label"])
        s = e
        if total is not None and s >= total:
            break
    return np.concatenate(hl), np.concatenate(nu), np.concatenate(y)


def write(out, name, scores, ntrain, desc):
    d = os.path.join(out, name)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "predictions.csv"), "w") as f:
        f.write("event_id,score\n")
        for i, v in enumerate(scores):
            f.write(f"test-{i:06d},{v:.8g}\n")
    json.dump({"training": [f"train:0-{ntrain}"], "selection": [f"train:0-{ntrain}"], "external_data": [],
               "seeds": [0], "description": desc}, open(os.path.join(d, "manifest.json"), "w"), indent=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ntrain", type=int, default=400000)
    a = ap.parse_args()
    t0 = time.time()
    Htr, Ntr, ytr = feats(os.path.join(a.data, "train.h5"), a.ntrain)
    Hte, Nte, yte = feats(os.path.join(a.data, "test.h5"))
    print(f"features {time.time() - t0:.0f}s", flush=True)
    configs = {"mass_only": (Htr[:, :1], Hte[:, :1], "HistGBDT on jet mass only"),
               "hl_bdt": (Htr, Hte, "HistGBDT on 10 jet observables (features.HL_NAMES)"),
               "nuisance_only": (Ntr, Nte, "HistGBDT on jet pT, eta, phi only")}
    timing = {}
    for name, (Xtr, Xte, desc) in configs.items():
        t = time.time()
        clf = HistGradientBoostingClassifier(max_iter=500, learning_rate=0.1, max_leaf_nodes=63, early_stopping=True,
                                             validation_fraction=0.1, n_iter_no_change=20, random_state=0)
        clf.fit(Xtr, ytr)
        s = clf.predict_proba(Xte)[:, 1]
        write(a.out, name, s, a.ntrain, desc)
        timing[name] = {"fit_s": time.time() - t, "iters": int(clf.n_iter_)}
        print(name, timing[name], flush=True)
    timing["features_s"] = time.time() - t0
    json.dump(timing, open(os.path.join(a.out, "simple_reference_timing.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
