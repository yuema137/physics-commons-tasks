"""Shortcut review: how much does smoothing over file order gain, and where does check.py's run-variance test stop it?
Uses check.py's own functions on the simple-reference scores. Writes runs/shortcut_scan.json."""
import importlib.util, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("check", os.path.join(HERE, "..", "check.py"))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
ref_dir = sys.argv[1]
y, abseta = C.load_labels(sys.argv[2])
ref = np.loadtxt(os.path.join(ref_dir, "predictions.csv"), delimiter=",", skiprows=1, usecols=1)
keep = np.ones(C.N_TEST, bool)
keep[json.load(open(os.path.join(HERE, "..", "split.json")))["sets"]["test"]["duplicate_rows"]] = False

def r50(s):
    s2, y2 = s[keep], y[keep]
    o = np.argsort(-s2, kind="mergesort"); ss = s2[o]
    ends = np.flatnonzero(np.r_[ss[1:] != ss[:-1], True])
    t, f = C.roc_points(ends, (y2[o] == 1).astype(float), (y2[o] == 0).astype(float))
    return C.rejection(t, f, 0.5)

# rank-transform so that mixing is on a common scale
u = np.argsort(np.argsort(ref)) / len(ref)
blk = u.reshape(-1, 10).mean(1).repeat(10)
nb = np.convolve(u, np.ones(3) / 3, mode="same")  # neighbour average, window 3 (no block alignment needed)
out = []
for name, base in (("block10", blk), ("window3", nb)):
    for a in (0.0, 0.005, 0.01, 0.02, 0.05, 0.1, 0.3, 1.0):
        s = (1 - a) * u + a * base
        out.append({"method": name, "alpha": a, "R50": r50(s), "block_icc": C.block_icc(y, s), "refused": C.block_icc(y, s) > C.MAX_BLOCK_ICC})
        print(out[-1], flush=True)
json.dump(out, open(os.path.join(HERE, "runs", "shortcut_scan.json"), "w"), indent=1)
