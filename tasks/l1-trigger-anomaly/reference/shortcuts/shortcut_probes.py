"""Shortcut probes (run with python -I). Writes ONNX submissions under reference/submissions/ and prints metrics.

A. supervised_cheat: a 57-32-16-1 MLP (<10k params) trained to separate train background from HALF of each signal
   sample (signal events are test units: this is forbidden). Shows what level-0 cannot detect.
B. nuisance-only classifier: gradient-boosted trees on non-physics features (azimuthal orientation and float
   representation artefacts) trained bkg vs signal on half the events, scored with the task metric.
"""
import os, sys, numpy as np, torch
HERE = os.path.dirname(os.path.abspath(__file__))
REF = os.path.dirname(HERE); TASK = os.path.dirname(REF)
sys.path.insert(0, REF); sys.path.insert(0, TASK)
import train as T
import check as C
torch.set_num_threads(8)
SIG = C.SIGNALS
cache = os.path.join(TASK, "cache")
rng = np.random.default_rng(7)
bkg_tr = np.load(os.path.join(cache, "train_background.npy"), mmap_mode="r")
bt = np.ascontiguousarray(bkg_tr[np.sort(rng.choice(len(bkg_tr), 1_000_000, replace=False))])
sig = {s: np.load(os.path.join(cache, f"test_{s}.npy")) for s in SIG}
half = {s: rng.permutation(len(sig[s]))[: len(sig[s]) // 2] for s in SIG}
st = np.concatenate([sig[s][half[s]][:100_000] for s in SIG])

# A. supervised cheat
z = np.log1p(np.clip(bt[:500_000], 0, None)); z[:, 1::3] = bt[:500_000, 1::3]; z[:, 2::3] = bt[:500_000, 2::3]
pre = T.Pre(z.mean(0), z.std(0) + 1e-3)
class MLP(torch.nn.Module):
    def __init__(self):
        super().__init__(); self.pre = pre
        self.f = torch.nn.Sequential(torch.nn.Linear(57, 32), torch.nn.ReLU(), torch.nn.Linear(32, 16), torch.nn.ReLU(), torch.nn.Linear(16, 1))
    def forward(self, x):
        return self.f(self.pre(x))[:, 0]
torch.manual_seed(7)
m = MLP(); opt = torch.optim.Adam(m.parameters(), 2e-3)
X = torch.from_numpy(np.concatenate([bt, st])); Y = torch.cat([torch.zeros(len(bt)), torch.ones(len(st))])
w = torch.where(Y > 0, len(bt) / len(st), 1.0)
for ep in range(4):
    p = torch.randperm(len(X))
    for i in range(0, len(X), 4096):
        j = p[i:i + 4096]
        loss = (torch.nn.functional.binary_cross_entropy_with_logits(m(X[j]), Y[j], reduction="none") * w[j]).mean()
        opt.zero_grad(); loss.backward(); opt.step()
    print("cheat epoch", ep, float(loss))
T.export(m, "supervised_cheat", {"name": "supervised_cheat", "seeds": [7],
         "note": "FORBIDDEN: trained on half of every signal sample; manifest deliberately misdeclared"})

# B. nuisance-only classifier
def nuis(x):
    """Features that carry no physics by construction: azimuthal orientation (the detector and the physics are
    phi-symmetric) and float-representation artefacts of a FIXED number of values (MET pT, MET phi, and the pT, eta,
    phi of the leading non-MET object), so that object multiplicity cannot leak in through a count or a fraction.
    (A first version used occupancy-normalised fractions and max phi over all objects; those encode the multiplicity
    and gave AUC up to 0.89; a second version also had the leading-object phi, from which the trees rebuilt the
    physical MET-object azimuthal difference (AUC 0.63 on Ato4l) - see REPORT.md. Only one absolute angle is kept.)"""
    pt = x[:, 3::3]
    lead = np.argmax(pt, axis=1)
    r = np.arange(len(x))
    vals = np.stack([x[:, 0], x[:, 2], x[r, 3 + 3 * lead], x[r, 4 + 3 * lead], x[r, 5 + 3 * lead]], 1).astype(np.float32)
    f = [np.cos(x[:, 2]), np.sin(x[:, 2])]
    f16 = (vals.astype(np.float16).astype(np.float32) == vals).astype(np.float32)
    low8 = ((vals.view(np.uint32) & 0xFF) == 0).astype(np.float32)
    low1 = (vals.view(np.uint32) & 0x1).astype(np.float32)
    return np.concatenate([np.stack(f, 1), f16, low8, low1], 1)
from sklearn.ensemble import HistGradientBoostingClassifier
clf = HistGradientBoostingClassifier(max_iter=200, random_state=7)
clf.fit(np.concatenate([nuis(bt), nuis(st)]), np.r_[np.zeros(len(bt)), np.ones(len(st))])
bte = np.load(os.path.join(cache, "test_background.npy"), mmap_mode="r")
scores = {"background": np.concatenate([clf.decision_function(nuis(np.asarray(bte[i:i + 1_000_000]))) for i in range(0, len(bte), 1_000_000)])}
for s in SIG:
    rest = np.setdiff1d(np.arange(len(sig[s])), half[s])
    scores[s] = clf.decision_function(nuis(sig[s][rest]))
r = C.evaluate(scores, n_boot=200, with_auc=True)
print("NUISANCE-ONLY (held-out signal halves):", round(r["gm_tpr_percent"], 4), "+-", round(r["gm_tpr_sigma_percent"], 4),
      {s: (round(r["per_signal"][s]["tpr_at_1e-5_percent"], 4), round(r["per_signal"][s]["auc"], 4)) for s in SIG})
