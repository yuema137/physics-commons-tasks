"""Simple reference: classic discrimination band. score = -log10(S2/S1) with uncorrected areas pA_S2, pA_S1.
No training. Optional variant 'dt': S2 corrected for electron loss with an exponential in drift time,
lifetime fitted on the training ER band (median log10(S2/S1) vs dt in each S1 bin)."""
import sys, os, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
t0 = time.time()
variant = sys.argv[1] if len(sys.argv) > 1 else "plain"
D, S = load()
X = {s: gather(D, S[s]["src"], s1_dt) for s in SETS}
def ratio(x): return np.log10(np.clip(x[:, 1], 1e-3, None) / np.clip(x[:, 0], 1e-3, None))
slope = 0.0
if variant == "dt":
    x, y = X["train"], S["train"]["y"]
    m = in_window(x) & (y == 0)
    r = ratio(x[m]); s1 = x[m, 0]; dt = x[m, 2]
    edges = np.array(bins()["s1_bin_edges"]); b = np.searchsorted(edges, s1) - 1
    r = r - np.array([np.median(r[b == k]) for k in range(len(edges) - 1)])[b]  # remove S1 dependence of band centre
    slope = np.polyfit(dt, r, 1)[0]
    print(f"fitted d log10(S2/S1) / d dt = {slope:.3e} per us -> electron lifetime {-1/(slope*np.log(10)):.0f} us")
out = os.path.join(TASK, "reference", f"s2s1_{variant}"); os.makedirs(out, exist_ok=True)
ids = np.concatenate([S["test"]["ids"], S["test_aux"]["ids"]])
x = np.concatenate([X["test"], X["test_aux"]])
write(f"{out}/predictions.csv", ids, -(ratio(x) - slope * x[:, 2]))
write_manifest(f"{out}/training_manifest.txt", S["train"]["ids"] if variant == "dt" else [])
print("wall", round(time.time() - t0, 1), "s")
