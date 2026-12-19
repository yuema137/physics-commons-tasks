"""Internal pilot: runs reference methods on the public draws and scores them with the task metric.

Usage: python -I reference/pilot.py <method> <nsig> <draws> [--ncomp 40]
Writes reference/results/<method>_nsig<N>.json and predictions columns to reference/preds/.
"""
import json, os, sys, time, resource
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(0, ROOT)
import methods as M
import metric
import lhco_reader as L

method, nsig, draws = sys.argv[1], int(sys.argv[2]), [int(x) for x in sys.argv[3].split(",")]
kw = {}
if "--ncomp" in sys.argv: kw["ncomp"] = int(sys.argv[sys.argv.index("--ncomp") + 1])
te = np.load(os.path.join(ROOT, "samples/test_features.npz"))
Xt, ids = te["X"].astype(np.float64), te["event_id"]
y = np.array([1 if s.startswith("rnd:") else 0 for s in ids])  # test signal comes from the R&D file
os.makedirs(os.path.join(HERE, "results"), exist_ok=True); os.makedirs(os.path.join(HERE, "preds"), exist_ok=True)
extra = None
if method in ("iad", "sup"):
    split = json.load(open(os.path.join(ROOT, "split.json")))
    r, e = L.load(os.path.join(ROOT, "data"))
    cols = ["mjj"] + L.FEATURES
    extra = e.iloc[np.array(split["reserved_extra"])][cols].to_numpy()
    rs = r.iloc[np.array(split["reserved_signal"])][cols].to_numpy()
    rs = rs[(rs[:, 0] > 3.3) & (rs[:, 0] < 3.7)]
res = []
for d in draws:
    t0 = time.time()
    Xtr = np.load(os.path.join(ROOT, f"samples/train_nsig{nsig}_draw{d}.npz"))["X"].astype(np.float64)
    if method == "cwola": s = M.cwola(Xtr, Xt, seed=d)
    elif method == "gmmcath": s = M.gmmcath(Xtr, Xt, seed=d, **kw)
    elif method == "cathode": s = M.cathode(Xtr, Xt, seed=d)
    elif method == "ranode":
        import ranode as RA
        s = RA.ranode(Xtr, Xt, seed=d, log=lambda m: print(m, flush=True))
    elif method == "iad": s = M.iad(Xtr, extra, Xt, seed=d)
    elif method == "sup": s = M.supervised(rs, extra, Xt, seed=d)
    np.save(os.path.join(HERE, f"preds/{method}{kw.get('ncomp','')}{os.environ.get('LHCO_TAG','')}_nsig{nsig}_draw{d}.npy"), s.astype(np.float32))
    row = dict(draw=d, max_sic=metric.max_sic(s, y), rej_at_0p2=metric.rejection_at(s, y, 0.2),
               sic_at_eb_1e3=metric.sic_at_eb(s, y, 1e-3), seconds=round(time.time() - t0, 1),
               peak_rss_gb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e9, 2))
    print(method, nsig, row, flush=True); res.append(row)
ms = np.array([r["max_sic"] for r in res])
summary = dict(method=method, nsig=nsig, kw=kw, draws=res, mean_max_sic=float(ms.mean()),
               se=float(ms.std(ddof=1) / np.sqrt(len(ms))) if len(ms) > 1 else None)
print("SUMMARY", json.dumps({k: v for k, v in summary.items() if k != "draws"}))
json.dump(summary, open(os.path.join(HERE, f"results/{method}{kw.get('ncomp','')}{os.environ.get('LHCO_TAG','')}_nsig{nsig}.json"), "w"), indent=1)
