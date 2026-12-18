"""Recomputes every reference result from the saved prediction files (reference/preds/*.npy) with the task metric.

Usage: python -I reference/summarize.py   -> prints a table and writes reference/results/summary.json
"""
import glob, json, math, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import metric

te = np.load(os.path.join(ROOT, "samples", "test_features.npz"))
y = np.array([e.startswith("rnd:") for e in te["event_id"].tolist()]).astype(int)
groups = {}
for f in sorted(glob.glob(os.path.join(HERE, "preds", "*.npy"))):
    m = re.match(r"(.+)_nsig(\d+)_draw(\d+)\.npy", os.path.basename(f))
    name, nsig, d = m.group(1), int(m.group(2)), int(m.group(3))
    groups.setdefault((name, nsig), {})[d] = metric.max_sic(np.load(f).astype(float), y)
out = []
for (name, nsig), r in sorted(groups.items()):
    v = np.array([r[k] for k in sorted(r)])
    se = float(v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 1 else None
    out.append(dict(method=name, nsig=nsig, draws={int(k): round(r[k], 3) for k in sorted(r)},
                    mean_max_sic=round(float(v.mean()), 3), se=None if se is None else round(se, 3)))
    print(f"{name:22s} nsig={nsig:5d} mean={v.mean():6.2f} se={'-' if se is None else f'{se:.2f}'} draws={[round(x, 2) for x in v]}")
json.dump(out, open(os.path.join(HERE, "results", "summary.json"), "w"), indent=1)
