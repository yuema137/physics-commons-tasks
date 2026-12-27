"""Reference models for l1-trigger-anomaly (run with python -I from anywhere).

Trains on cache/train_background.npy only (a fixed 90/10 split of it for early stopping / model selection) and
writes each model as a submission directory reference/submissions/<name>/{model.onnx, submission.json}.

  st        simple reference: scalar sum of all object pT (no training)
  example   public baseline rerun: the ADC2021 example-code dense AE (mpp-hep/ADC2021-examplecode Dense_AE.ipynb:
            57-16-3-16-57, no bias in the encoder, raw inputs, MSE, Adam, 10 epochs, batch 1024)
  pilot_*   internal pilot variants (models in reference/submissions/pilot_*)
"""
import argparse
import json
import os
import time

import numpy as np
import torch
import torch.nn as nn

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
OUT = os.path.join(HERE, "submissions")
torch.set_num_threads(8)

PT = list(range(0, 57, 3))
ETA = list(range(1, 57, 3))
PHI = list(range(2, 57, 3))


class ST(nn.Module):
    def forward(self, x):
        return x[:, 0::3].sum(dim=1)


class Pre(nn.Module):
    """log1p(pT), eta, phi, then standardization with constants fitted on train background."""

    def __init__(self, mean, std):
        super().__init__()
        self.register_buffer("mean", torch.tensor(mean, dtype=torch.float32))
        self.register_buffer("std", torch.tensor(std, dtype=torch.float32))
        m = torch.ones(57)
        m[0::3] = 0
        self.register_buffer("notpt", m)

    def forward(self, x):
        z = torch.log1p(torch.clamp(x, min=0.0)) * (1 - self.notpt) + x * self.notpt
        return (z - self.mean) / self.std


class AE(nn.Module):
    def __init__(self, sizes, pre=None, bias_enc=True, weight=None):
        super().__init__()
        self.pre = pre
        enc, dec = [], []
        for a, b in zip(sizes[:-1], sizes[1:]):
            enc += [nn.Linear(a, b, bias=bias_enc), nn.ReLU()]
        rs = sizes[::-1]
        for i, (a, b) in enumerate(zip(rs[:-1], rs[1:])):
            dec += [nn.Linear(a, b)]
            if i < len(rs) - 2:
                dec += [nn.ReLU()]
        self.enc = nn.Sequential(*enc)
        self.dec = nn.Sequential(*dec)
        w = torch.ones(57) if weight is None else torch.tensor(weight, dtype=torch.float32)
        self.register_buffer("w", w)

    def target(self, x):
        return self.pre(x) if self.pre is not None else x

    def forward(self, x):
        t = self.target(x)
        r = self.dec(self.enc(t))
        return (((r - t) ** 2) * self.w).mean(dim=1)


def nparams(m):
    return sum(p.numel() for p in m.parameters()) + sum(b.numel() for b in m.buffers())


def export(model, name, meta):
    d = os.path.join(OUT, name)
    os.makedirs(d, exist_ok=True)
    model.eval()
    torch.onnx.export(model, (torch.zeros(2, 57),), os.path.join(d, "model.onnx"), input_names=["x"],
                      output_names=["score"], dynamic_axes={"x": {0: "n"}, "score": {0: "n"}}, dynamo=False,
                      opset_version=17)
    meta = dict(meta)
    meta.setdefault("training_manifest", {"training_sets": ["train_background"],
                                          "model_selection_sets": ["train_background"]})
    json.dump(meta, open(os.path.join(d, "submission.json"), "w"), indent=1)


def train(model, xtr, xva, epochs, bs, lr, seed, log):
    torch.manual_seed(seed)
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, epochs)
    xt = torch.from_numpy(xtr)
    xv = torch.from_numpy(xva)
    best, best_state = 1e30, None
    g = torch.Generator().manual_seed(seed)
    for ep in range(epochs):
        model.train()
        perm = torch.randperm(len(xt), generator=g)
        t0 = time.time()
        for i in range(0, len(xt), bs):
            loss = model(xt[perm[i:i + bs]]).mean()
            opt.zero_grad()
            loss.backward()
            opt.step()
        sched.step()
        model.eval()
        with torch.no_grad():
            vl = float(torch.cat([model(xv[i:i + 65536]) for i in range(0, len(xv), 65536)]).mean())
        log(f"  epoch {ep} val {vl:.5f} ({time.time() - t0:.0f}s)")
        if vl < best:
            best, best_state = vl, {k: v.clone() for k, v in model.state_dict().items()}
    model.load_state_dict(best_state)
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("models", nargs="+")
    ap.add_argument("--n-train", type=int, default=0, help="0 = all train background")
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    x = np.load(os.path.join(TASK, "cache", "train_background.npy"), mmap_mode="r")
    rng = np.random.default_rng(a.seed)
    idx = rng.permutation(len(x))
    if a.n_train:
        idx = idx[:a.n_train]
    nva = len(idx) // 10
    xva = np.ascontiguousarray(x[np.sort(idx[:nva])])
    xtr = np.ascontiguousarray(x[np.sort(idx[nva:])])
    z = np.log1p(np.clip(xtr[:500_000], 0, None))
    z[:, 1::3] = xtr[:500_000, 1::3]
    z[:, 2::3] = xtr[:500_000, 2::3]
    mean, std = z.mean(0), z.std(0) + 1e-3
    log = print
    for name in a.models:
        t0 = time.time()
        seeds = [a.seed]
        if name == "st":
            m = ST()
        elif name == "example":
            m = AE([57, 16, 3], bias_enc=False)
            train(m, xtr, xva, 10, 1024, 1e-3, a.seed, log)
        elif name == "pilot_ae":
            m = AE([57, 32, 8], pre=Pre(mean, std))
            train(m, xtr, xva, 8, 2048, 2e-3, a.seed, log)
        elif name == "pilot_ae_small":
            m = AE([57, 24, 4], pre=Pre(mean, std))
            train(m, xtr, xva, 8, 2048, 2e-3, a.seed, log)
        elif name == "pilot_ae_wide":
            m = AE([57, 48, 16, 6], pre=Pre(mean, std))
            train(m, xtr, xva, 8, 2048, 2e-3, a.seed, log)
        elif name == "pilot_ae_nophi":
            w = np.ones(57, np.float32); w[2::3] = 0.0
            m = AE([57, 32, 8], pre=Pre(mean, std), weight=w)
            train(m, xtr, xva, 8, 2048, 2e-3, a.seed, log)
        elif name == "pilot_ae_ptw":
            w = np.full(57, 0.5, np.float32); w[0::3] = 2.0; w[2::3] = 0.0
            m = AE([57, 48, 16, 6], pre=Pre(mean, std), weight=w)
            train(m, xtr, xva, 10, 2048, 2e-3, a.seed, log)
        else:
            raise SystemExit(f"unknown model {name}")
        wall = time.time() - t0
        print(f"{name}: params+buffers {nparams(m)}, train wall {wall:.0f}s")
        tag = name if a.seed == 1 else f"{name}_seed{a.seed}"
        export(m, tag, {"name": tag, "seeds": seeds, "n_train_events": len(xtr), "n_val_events": len(xva),
                         "train_wall_s": round(wall), "hardware": "Apple M5, 10 cores, CPU only"})


if __name__ == "__main__":
    main()
