"""Builds the unlabeled training sample for one injection draw, and the test feature file.

Usage:
  python -I make_samples.py test  [--data data] [--out samples]
  python -I make_samples.py train --nsig 1000 --draw 0 [--data data] [--out samples]
  python -I make_samples.py train --nsig 1000 --seed-hex <hex>   (evaluator, private seed; level 2)

The training sample = all 1,000,000 R&D background events + nsig signal events drawn without replacement
from the injection pool of split.json, shuffled, columns mjj, mj1, dmj, tau21_j1, tau21_j2 (TeV), without
labels or row identifiers. Public draw k uses seed int(SHA-256("lhco-ws-v1:draw:<k>")[:16], 16).
"""
import argparse, hashlib, json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "reference"))
import lhco_reader as L

COLS = ["mjj"] + L.FEATURES


def draw_seed(k):
    return int(hashlib.sha256(f"lhco-ws-v1:draw:{k}".encode()).hexdigest()[:16], 16)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["train", "test"])
    ap.add_argument("--data", default="data")
    ap.add_argument("--out", default="samples")
    ap.add_argument("--split", default="split.json")
    ap.add_argument("--nsig", type=int, default=1000)
    ap.add_argument("--draw", type=int, default=0)
    ap.add_argument("--seed-hex", default=None)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    split = json.load(open(a.split))
    r, e = L.load(a.data)
    if a.what == "test":
        ts = np.array(split["test_signal"]); tb = np.array(split["test_background"])
        ids = [f"rnd:{i}" for i in ts] + [f"extra:{i}" for i in tb]
        X = np.vstack([r.iloc[ts][COLS].to_numpy(), e.iloc[tb][COLS].to_numpy()]).astype(np.float32)
        np.savez(os.path.join(a.out, "test_features.npz"), event_id=np.array(ids), X=X, columns=np.array(COLS))
        print("test", X.shape)
        return
    seed = int(a.seed_hex, 16) % (2 ** 63) if a.seed_hex else draw_seed(a.draw)
    rng = np.random.default_rng(seed)
    bkg = np.flatnonzero(r.label.to_numpy() == 0)
    pool = np.array(split["injection_pool"])
    sig = rng.choice(pool, size=a.nsig, replace=False) if a.nsig > 0 else np.array([], dtype=int)
    rows = np.concatenate([bkg, sig])
    rows = rows[rng.permutation(len(rows))]
    X = r.iloc[rows][COLS].to_numpy().astype(np.float32)
    tag = f"nsig{a.nsig}_draw{a.draw}" if not a.seed_hex else f"nsig{a.nsig}_private"
    np.savez(os.path.join(a.out, f"train_{tag}.npz"), X=X, columns=np.array(COLS))
    m = X[:, 0]; nsr = ((m > L.SR[0]) & (m < L.SR[1])).sum()
    print("train", tag, X.shape, "events in SR", int(nsr))


if __name__ == "__main__":
    main()
