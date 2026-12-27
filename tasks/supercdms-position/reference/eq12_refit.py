"""Eq. (12) of arXiv:2404.10971v1 with its constants refitted on the 10 training (MLS) positions, for features
standardized over all 7,151 events and over the training events only. Usage: python -I reference/eq12_refit.py

    y = (cC C + k1) (cS sin(cos(cD D)) - k2) + a sin(b B + w W) - k3 + cB B     (B, C, D start times, W = PFwidth)

Printed: k1 = 1.605, k2 = 14.086, k3 = 0.299 and all seven multipliers 1. Least squares on the training events, started
from the printed values. HOS events are used only to evaluate."""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import least_squares
from common import load, split_sets
MULT = ("cC", "cS", "cD", "a", "b", "w", "cB")
COLS = {"B": "PBstart", "C": "PCstart", "D": "PDstart", "W": "PFwidth"}
P0 = [1.605, 14.086, 0.299]
d = load(); tr, te = split_sets(d)
ytr, yte = tr.y.to_numpy(float), te.y.to_numpy(float)


def feats(df, ref):
    return {k: ((df[c] - ref[c].mean()) / ref[c].std(ddof=0)).to_numpy(float) for k, c in COLS.items()}


def eq12(q, free, f):
    m = dict.fromkeys(MULT, 1.0) | dict(zip(free, q[3:]))
    return ((m["cC"] * f["C"] + q[0]) * (m["cS"] * np.sin(np.cos(m["cD"] * f["D"])) - q[1])
            + m["a"] * np.sin(m["b"] * f["B"] + m["w"] * f["W"]) - q[2] + m["cB"] * f["B"])


def rmse(p, y):
    return float(np.sqrt(np.mean((p - y) ** 2)))


def refit(free, ref):
    ftr, fte = feats(tr, ref), feats(te, ref)
    q = least_squares(lambda q: eq12(q, free, ftr) - ytr, np.r_[P0, np.ones(len(free))], x_scale="jac", max_nfev=3000).x
    return rmse(eq12(q, free, ftr), ytr), rmse(eq12(q, free, fte), yte), q


SCALERS = {"all events": d, "training events": tr}
for name, ref in SCALERS.items():
    print(f"scaler on {name}")
    print(f"  printed constants                 train {rmse(eq12(P0, (), feats(tr, ref)), ytr):.3f}  HOS {rmse(eq12(P0, (), feats(te, ref)), yte):.3f}")
    for label, free in (("3 constants k1 k2 k3", ()), ("6 constants k1 k2 k3 a b w", ("a", "b", "w"))):
        a, b, q = refit(free, ref)
        print(f"  refit {label:27s} train {a:.3f}  HOS {b:.3f}  constants {np.round(q, 3).tolist()}")
print("all 35 choices of 6 constants (k1 k2 k3 and three multipliers), scaler on training events")
scan = sorted((*refit(free, tr)[:2], " ".join(free)) for free in itertools.combinations(MULT, 3))
hos = [s[1] for s in scan]
print(f"  HOS from {min(hos):.3f} to {max(hos):.3f}, median {np.median(hos):.3f}; below 1.393: {sum(h < 1.393 for h in hos)}")
print(f"  lowest training error {scan[0][0]:.3f} ({scan[0][2]}): HOS {scan[0][1]:.3f}")
