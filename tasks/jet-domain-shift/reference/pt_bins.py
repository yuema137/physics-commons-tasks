"""Key-figure table: top efficiency, QCD mistag and accuracy at score > 0.5 in bins of jet pT, per prediction file.

Usage: python -I pt_bins.py <work dir> <predictions.csv.gz> [...]
"""
import gzip
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from features import load_jetclass  # noqa: E402

work = sys.argv[1]
c = load_jetclass(os.path.join(work, "jetclass"), "*_1[01][0-9].npz", with_labels=True)
pos = {e: i for i, e in enumerate(c["event_id"])}
pt, y = c["jet"][:, 0], c["label"]
edges = [500, 600, 700, 800, 900, 1000]
print("pT bin [GeV]   top frac   " + "   ".join(f"{a}-{b}" for a, b in zip(edges[:-1], edges[1:])))
for f in sys.argv[2:]:
    s = np.empty(len(y))
    with gzip.open(f, "rt") as fh:
        fh.readline()
        for ln in fh:
            e, v = ln.rstrip().split(",")
            s[pos[e]] = float(v)
    name = f.split("/")[-2]
    for what in ("eff_top", "mistag_qcd", "acc"):
        row = []
        for a, b in zip(edges[:-1], edges[1:]):
            m = (pt >= a) & (pt < b)
            p = s[m] > 0.5
            if what == "eff_top":
                row.append(p[y[m] == 1].mean())
            elif what == "mistag_qcd":
                row.append(p[y[m] == 0].mean())
            else:
                row.append((p == (y[m] == 1)).mean())
        print(f"{name:16s} {what:10s} " + "  ".join(f"{v:.3f}" for v in row))
for a, b in zip(edges[:-1], edges[1:]):
    m = (pt >= a) & (pt < b)
    print(f"bin {a}-{b}: jets {m.sum()}, top fraction {y[m].mean():.3f}")
