"""Rerun of the public LorentzNet top tagger (Gong et al., arXiv:2201.08187) on the official test set.

Weights: sdogsq/LorentzNet-release, commit 14bbe783767a7ff73c4afc15e3e9557414088439,
logs/top/pretrained/best-val-model.pt (GPL-3.0), loaded with torch.load(weights_only=True) so no pickled code runs.
The forward pass below is our own dense re-implementation of the released models.py and top/collate.py
(read as text, not executed), including two behaviours of the original that matter for reproduction:
  * two beam particles (E = sqrt(2), pz = +-1) are prepended; node scalars are psi(one-hot(beam/particle) x |m|);
  * edges connect real nodes only, but the final mean over nodes divides by the padded node count of the batch
    (2 + the largest multiplicity in the batch), so a jet's score depends weakly on its batch-mates.
We therefore evaluate in batches of 32 jets (the released batch size) drawn in a fixed random order (seed 0), never
in file order (file order has same-class runs, which would make batch composition label-dependent).

Usage: python lorentznet_rerun.py --data DATA_DIR --weights PT --out predictions.csv [--threads 10] [--limit N]
"""
import argparse
import math
import os
import sys
import time

import numpy as np
import torch
from torch import nn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reader import load  # noqa: E402


def psi(p):
    return torch.sign(p) * torch.log(torch.abs(p) + 1)


def mdot(p, q):
    s = p * q
    return 2 * s[..., 0] - s.sum(-1)


class LGEB(nn.Module):
    def __init__(self, n_hidden=72, n_scalar=2, last=False):
        super().__init__()
        self.phi_e = nn.Sequential(nn.Linear(2 * n_hidden + 2, n_hidden, bias=False), nn.BatchNorm1d(n_hidden), nn.ReLU(),
                                   nn.Linear(n_hidden, n_hidden), nn.ReLU())
        self.phi_h = nn.Sequential(nn.Linear(2 * n_hidden + n_scalar, n_hidden), nn.BatchNorm1d(n_hidden), nn.ReLU(),
                                   nn.Linear(n_hidden, n_hidden))
        if not last:
            self.phi_x = nn.Sequential(nn.Linear(n_hidden, n_hidden), nn.ReLU(), nn.Linear(n_hidden, 1, bias=False))
        self.phi_m = nn.Sequential(nn.Linear(n_hidden, 1), nn.Sigmoid())
        self.last = last

    def forward(self, h, x, s, emask, c_weight):
        B, N, H = h.shape
        bi, ii, jj = torch.nonzero(emask, as_tuple=True)  # real edges only (i != j, both real)
        xd = x[bi, ii] - x[bi, jj]
        norms = psi(mdot(xd, xd))[:, None]
        dots = psi(mdot(x[bi, ii], x[bi, jj]))[:, None]
        m = self.phi_e(torch.cat([h[bi, ii], h[bi, jj], norms, dots], 1))
        m = m * self.phi_m(m)
        flat = bi * N + ii
        if not self.last:
            trans = torch.clamp(xd * self.phi_x(m), -100, 100)
            agg = torch.zeros(B * N, 4, dtype=x.dtype).index_add_(0, flat, trans)
            cnt = torch.zeros(B * N, 4, dtype=x.dtype).index_add_(0, flat, torch.ones_like(trans))
            x = x + (agg / cnt.clamp(min=1)).view(B, N, 4) * c_weight
        aggh = torch.zeros(B * N, H, dtype=h.dtype).index_add_(0, flat, m).view(B, N, H)
        h = h + self.phi_h(torch.cat([h, aggh, s], -1).view(B * N, -1)).view(B, N, H)
        return h, x


class LorentzNetDense(nn.Module):
    def __init__(self, n_hidden=72, n_layers=6, c_weight=0.005):
        super().__init__()
        self.c_weight = c_weight
        self.embedding = nn.Linear(2, n_hidden)
        self.LGEBs = nn.ModuleList([LGEB(n_hidden, 2, last=(i == n_layers - 1)) for i in range(n_layers)])
        self.graph_dec = nn.Sequential(nn.Linear(n_hidden, n_hidden), nn.ReLU(), nn.Dropout(0.0), nn.Linear(n_hidden, 2))

    def forward(self, pmu):
        """pmu: [B, Nmax, 4] (E, px, py, pz) zero-padded, Nmax = largest multiplicity in the batch."""
        B = pmu.shape[0]
        beams = torch.tensor([[math.sqrt(2.0), 0, 0, 1], [math.sqrt(2.0), 0, 0, -1]], dtype=pmu.dtype).expand(B, 2, 4)
        x = torch.cat([beams, pmu], 1)
        N = x.shape[1]
        node = x[..., 0] != 0
        emask = node[:, :, None] & node[:, None, :] & ~torch.eye(N, dtype=torch.bool)[None]
        mass = mdot(x, x).abs().sqrt()
        isbeam = torch.zeros(B, N, dtype=torch.bool)
        isbeam[:, :2] = True
        s = torch.stack([mass * (~isbeam), mass * isbeam], -1)  # OneHotEncoder categories [-1 (particle), +1 (beam)]
        s = psi(s)  # top_tagging.py applies psi to the node scalars before the model
        h = self.embedding(s)
        for layer in self.LGEBs:
            h, x = layer(h, x, s, emask, self.c_weight)
        h = (h * node[..., None]).mean(1)  # divides by the padded node count N, as in the original
        return torch.softmax(self.graph_dec(h), -1)[:, 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--weights", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--threads", type=int, default=10)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--bs", type=int, default=32)
    ap.add_argument("--shard", type=int, default=0, help="process batches shard, shard+nshards, ... (for parallel runs)")
    ap.add_argument("--nshards", type=int, default=1)
    ap.add_argument("--perm-seed", type=int, default=0)
    a = ap.parse_args()
    torch.set_num_threads(a.threads)
    sd = torch.load(a.weights, weights_only=True, map_location="cpu")
    sd = {k.removeprefix("module."): v for k, v in sd.items()}
    model = LorentzNetDense()
    missing, unexpected = model.load_state_dict(sd, strict=True), None
    model.eval()
    d = load(os.path.join(a.data, "test.h5"), 0, a.limit, n_const=200)
    p4 = torch.from_numpy(d["p4"].astype(np.float32))
    nobj = (p4[..., 0] != 0).sum(1)
    n = len(p4)
    order = np.random.default_rng(a.perm_seed).permutation(n)
    scores = np.full(n, np.nan, dtype=np.float64)
    t0 = time.time()
    with torch.no_grad():
        for bnum, k in enumerate(range(0, n, a.bs)):
            if bnum % a.nshards != a.shard:
                continue
            idx = order[k:k + a.bs]
            nmax = int(nobj[idx].max())
            scores[idx] = model(p4[idx, :nmax]).double().numpy()
            if (k // a.bs) % 2000 == 0:
                print(f"{k}/{n} {time.time() - t0:.0f}s", flush=True)
    if a.nshards > 1:
        done = ~np.isnan(scores)
        np.savez(a.out + f".shard{a.shard}of{a.nshards}.npz", rows=np.flatnonzero(done), scores=scores[done])
    else:
        with open(a.out, "w") as f:
            f.write("event_id,score\n")
            for i in range(n):
                f.write(f"test-{i:06d},{scores[i]:.8f}\n")
    print(f"done {n} jets in {(time.time() - t0) / 60:.1f} min", flush=True)


if __name__ == "__main__":
    main()
