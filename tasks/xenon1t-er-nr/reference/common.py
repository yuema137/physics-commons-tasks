"""Shared loading for the reference scripts. Reads only data/derived/*.npz (made by convert.py),
split.json and reference/bins.json. Never reads answer_key.csv."""
import csv
import json
import os

import numpy as np

TASK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SETS = ["train", "validation", "test", "test_aux"]
NAMES7 = ["pA", "pH", "pHT", "pL", "pL90", "pRMSW", "pHTL"]


def load():
    split = json.load(open(os.path.join(TASK, "split.json")))
    D = {k: dict(np.load(os.path.join(TASK, "data", "derived", f"{k}.npz"))) for k in ["ER", "NR500", "RN"]}
    ev = {}
    for k, d in D.items():
        for i, e in enumerate(d["event_id"].astype(str)):
            ev[e] = (k, i)
    out = {}
    for s in SETS:
        ids = split[s]
        out[s] = {"ids": np.array(ids), "y": np.array([0 if ev[e][0] == "ER" else 1 for e in ids])}
        out[s]["src"] = [ev[e] for e in ids]
    return D, out


def gather(D, src, fn):
    """Apply fn(d, idx_array) per source and reassemble in the order of src."""
    src_arr = np.array([s for s, _ in src])
    idx = np.array([i for _, i in src])
    res = None
    for k in np.unique(src_arr):
        m = src_arr == k
        v = fn(D[k], idx[m])
        if res is None:
            res = np.zeros((len(src),) + v.shape[1:], v.dtype)
        res[m] = v
    return res


def tab17(d, i):
    """Dataset C2 of arXiv:2406.10372: 7 S1 + 7 S2 pulse features, pbot, ptop, dt."""
    p1, p2 = d["ppeakS1"][i], d["ppeakS2"][i]
    return np.column_stack([p1[:, 1:], p2[:, 1:], d["pbot"][i], d["ptop"][i], p2[:, 0] - p1[:, 0]])


def s1_dt(d, i):
    p1, p2 = d["ppeakS1"][i], d["ppeakS2"][i]
    return np.column_stack([p1[:, 1], p2[:, 1], p2[:, 0] - p1[:, 0]])


def bins():
    return json.load(open(os.path.join(TASK, "reference", "bins.json")))


def in_window(s1dt):
    b = bins()
    lo, hi = b["s1_window_pe"]
    return (s1dt[:, 0] >= lo) & (s1dt[:, 0] < hi) & (s1dt[:, 2] > 0)


def write(path, ids, score):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["event_id", "score"])
        for e, s in zip(ids, score):
            w.writerow([e, repr(float(s))])


def write_manifest(path, ids):
    with open(path, "w") as f:
        for e in ids:
            f.write(f"{e}\n")
