"""Pilot variant: score = log(AE loss) + log(scalar pT sum). Fixed a priori weight 1 (not tuned on signal).
Reuses the trained pilot_ae weights (re-trained here deterministically with the same seed and data)."""
import os, sys, numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import train as T

class Comb(torch.nn.Module):
    def __init__(self, ae):
        super().__init__(); self.ae = ae
    def forward(self, x):
        return torch.log(self.ae(x) + 1e-6) + torch.log(x[:, 0::3].sum(dim=1) + 1.0)

x = np.load(os.path.join(T.TASK, "cache", "train_background.npy"), mmap_mode="r")
rng = np.random.default_rng(1); idx = rng.permutation(len(x))[:2_000_000]; nva = len(idx) // 10
xva = np.ascontiguousarray(x[np.sort(idx[:nva])]); xtr = np.ascontiguousarray(x[np.sort(idx[nva:])])
z = np.log1p(np.clip(xtr[:500_000], 0, None)); z[:, 1::3] = xtr[:500_000, 1::3]; z[:, 2::3] = xtr[:500_000, 2::3]
mean, std = z.mean(0), z.std(0) + 1e-3
ae = T.AE([57, 32, 8], pre=T.Pre(mean, std))
T.train(ae, xtr, xva, 8, 2048, 2e-3, 1, print)
T.export(Comb(ae), "pilot_ae_plus_st", {"name": "pilot_ae_plus_st", "seeds": [1], "n_train_events": len(xtr),
         "n_val_events": len(xva), "hardware": "Apple M5, 10 cores, CPU only"})
