"""Train the example (3 seeds) and write a submission directory without predictions.

  python example/train.py --data sample --out submission"""
import argparse
import json
import os
import pickle
import shutil
import sys

import h5py
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "model"), os.path.dirname(HERE)]
from model import features  # noqa: E402

WHITELIST = json.load(open(os.path.join(HERE, "..", "whitelist.json")))
CLASS = np.array([0, 1, 2, 2, 2, 3])                        # flavour_label -> b, c, light, tau


def read(path, residues, n):
    with h5py.File(path, "r") as f:
        j = f["jets"][:n]
        keep = np.isin(j["eventNumber"] % 10, residues) & (j["flavour_label"] >= 0) & (j["flavour_label"] <= 5)
        x = features({"jets": j[WHITELIST["jets"]][keep], "tracks": f["tracks"][:n][keep][WHITELIST["tracks"]]})
    y = CLASS[j["flavour_label"][keep]]
    return x, y, (1.0 / np.bincount(y, minlength=4))[y]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--jets", type=int, default=50_000)
    a = ap.parse_args()
    name = "train/jetset2-release_v1.pp_output_train-full_%d.h5"
    x, y, w = read(os.path.join(a.data, name % 0), range(8), a.jets)
    xv, yv, wv = read(os.path.join(a.data, name % 176), [8], a.jets)
    print(f"{len(y)} training and {len(yv)} validation jets, {x.shape[1]} features")
    shutil.copytree(os.path.join(HERE, "model"), os.path.join(a.out, "model"), dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
    rng_rows = 0.8                                                # each seed sees a different 80% of the training jets
    for seed in (1, 2, 3):
        i = np.random.default_rng(seed).permutation(len(y))[: int(rng_rows * len(y))]
        m = HistGradientBoostingClassifier(max_iter=200, learning_rate=0.1, early_stopping=True, n_iter_no_change=10, random_state=seed)
        m.fit(x[i], y[i], sample_weight=w[i] / w[i].mean(), X_val=xv, y_val=yv, sample_weight_val=wv / wv.mean())
        with open(os.path.join(a.out, "model", f"weights_{seed}.pkl"), "wb") as f:
            pickle.dump(m, f)
        print(f"seed {seed}: {m.n_iter_} iterations, validation loss {-m.validation_score_[-1]:.4f}")
    man = json.load(open(os.path.join(HERE, "manifest.json")))
    man["training"]["unique_jets"] = man["training"]["jets_processed"] = int(rng_rows * len(y))
    json.dump(man, open(os.path.join(a.out, "manifest.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
