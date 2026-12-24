"""Small synthetic data set with the released layout, and a slow independent implementation of the counts for comparison."""
import json
import os
import sys
from fractions import Fraction

import h5py
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import scoring as S  # noqa: E402

DSID = {"ttbar": [410470, 410471, 601229, 601589], "Zprime": [800030, 800030, 426345], "qcd": [364703], "VHbb": [801471], "VHcc": [801472],
        "VHtautau": [802168], "Gammatautau": [801002]}
RANGE = {"ttbar": (15, 260), "Zprime": (200, 2700), "qcd": (200, 2700)}
JETS = np.dtype([("pt_btagJes", "<f4"), ("eta_btagJes", "<f4"), ("absEta_btagJes", "<f4"), ("eventNumber", "<i8"), ("flavour_label", "<i4"),
                 ("DSID", "<i4")] + [(f"{t}_{c}", "<f4") for t in ("GN2v01", "GN3EPCLV01") for c in ("pb", "pc", "pu", "ptau")])


def probs(rng, y, sep, dtype=np.float16):
    """Softmax scores with separation `sep`; float16 rounding gives many ties."""
    z = rng.normal(size=(len(y), 4))
    z[np.arange(len(y)), np.array([0, 1, 2, 2, 2, 3])[y]] += sep
    p = np.exp(1.5 * z)
    return (p / p.sum(1, keepdims=True)).astype(dtype).astype(np.float32)


def make(root, n=2000, seed=0, sep=(2.5, 2.2, 1.6)):
    rng = np.random.default_rng(seed)
    index = {"task": "jetset2-heavy-flavour", "sample": False, "train": [], "test": []}
    for proc in S.PROCESSES:
        for k in range(2 if proc == "ttbar" else 1):
            m = n + 7 * k
            name = f"test/{proc}/pp_output_test_{proc}_{k}.h5"
            j = np.zeros(m, JETS)
            lo, hi = RANGE.get(proc, (15, 400))
            y = rng.integers(0, 6, m)
            j["pt_btagJes"] = 1000 * (lo + (hi - lo) * rng.random(m) ** (1 + 0.2 * y))
            j["eta_btagJes"] = rng.uniform(-2.6, 2.6, m)
            j["absEta_btagJes"] = np.abs(j["eta_btagJes"])
            j["eventNumber"] = 10 * rng.integers(0, 10 ** 8, m) + 9
            j["flavour_label"] = y
            j["DSID"] = rng.choice(DSID[proc], m)
            for t, s in (("GN3EPCLV01", sep[1]), ("GN2v01", sep[2])):
                p = probs(rng, y, s)
                for i, c in enumerate(("pb", "pc", "pu", "ptau")):
                    j[f"{t}_{c}"] = p[:, i]
            os.makedirs(os.path.join(root, os.path.dirname(name)), exist_ok=True)
            p = probs(rng, y, sep[0])
            with h5py.File(os.path.join(root, name), "w") as f:
                f.create_dataset("jets", data=j, chunks=(64,), compression="gzip")
                for i, c in enumerate(("pb", "pc", "pu", "ptau")):
                    f.create_dataset(f"TN25-86M_{c}", data=p[:, i], chunks=(5000,) if m >= 5000 else True, compression="gzip")
            index["test"].append({"name": name, "process": proc, "rows": m})
    json.dump(index, open(os.path.join(root, "files.json"), "w"))
    return index


# ---- slow implementation with fractions: loops over cuts, no shared code with scoring.py

def slow_score(p, sig):
    b, c, l, t = [Fraction(float(x)) for x in p]
    num, den = (b, 2 * c + t + 7 * l) if sig == "b" else (c, 30 * b + t + 69 * l)
    return float("inf") if den == 0 else num / den


def slow_e(jets, ref, weight, leave=None):
    """jets, ref: lists of (score, class, group, weight index). Returns E of `jets` against the targets of `ref`."""
    J = [x for x in jets if x[2] != leave]
    Q = [x for x in ref if x[2] != leave]
    tot = {k: sum(weight(x) for x in J if x[1] == k) for k in "bcl"}
    eff = lambda s, k, t: sum(weight(x) for x in s if x[1] == k and x[0] >= t)
    cut = max(t for t in {x[0] for x in Q} if 100 * eff(Q, "b", t) >= 77 * tot["b"])
    lim = {k: eff(Q, k, cut) for k in "cl"}
    good = [t for t in {x[0] for x in J} if eff(J, "c", t) <= lim["c"] and eff(J, "l", t) <= lim["l"]]
    return Fraction(eff(J, "b", min(good)), tot["b"]) if good else Fraction(0)
