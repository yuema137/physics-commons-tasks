"""Internal pilot: a small particle transformer with pairwise-interaction attention bias (ParT-style), CPU only.

Usage: python pilot_part_mini.py --data DATA_DIR --out OUT_DIR [--minutes 55] [--seed 1]

Inputs: constituent four-vectors only (first N_CONST by pT). No truth fields, no file row order.
Trains on train.h5, selects the checkpoint on val.h5 (AUC on a fixed 100k subset), predicts test.h5 once at the end.
"""
import argparse
import json
import os
import sys
import time

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reader import load  # noqa: E402

N_CONST = 40  # leading constituents by pT; set by --nconst


def particle_inputs(p4):
    """Return float32 arrays: x [N, C, 7] particle features, v [N, C, 4] (px, py, pz, E) for pair features, mask."""
    E, px, py, pz = (p4[..., i].astype(np.float64) for i in range(4))
    mask = E > 0
    pt = np.hypot(px, py)
    J = p4.astype(np.float64).sum(1)
    ptj = np.hypot(J[:, 1], J[:, 2])
    etaj = np.arcsinh(J[:, 3] / ptj)
    phij = np.arctan2(J[:, 2], J[:, 1])
    safe_pt = np.where(mask, pt, 1.0)
    eta = np.arcsinh(pz / safe_pt)
    phi = np.arctan2(py, px)
    deta = np.where(mask, eta - etaj[:, None], 0)
    dphi = np.where(mask, (phi - phij[:, None] + np.pi) % (2 * np.pi) - np.pi, 0)
    lpt = np.where(mask, np.log(safe_pt), 0)
    lE = np.where(mask, np.log(np.where(mask, E, 1.0)), 0)
    lptr = np.where(mask, np.log(safe_pt / ptj[:, None]), 0)
    lEr = np.where(mask, np.log(np.where(mask, E, 1.0) / J[:, 0][:, None]), 0)
    dr = np.where(mask, np.hypot(deta, dphi), 0)
    x = np.stack([(lpt - 1.7) * 0.7, (lE - 2.0) * 0.7, (lptr + 4.7) * 0.7, (lEr + 4.7) * 0.7, deta * 3, dphi * 3, dr * 3], -1)
    v = np.stack([px, py, pz, E], -1)
    return x.astype(np.float32), v.astype(np.float32), mask


def pair_features(v, mask):
    """ParT pairwise features ln Delta, ln kT, ln z, ln m^2 from four-vectors v [B, C, 4]."""
    px, py, pz, E = v.unbind(-1)
    pt = torch.sqrt(px**2 + py**2).clamp(min=1e-8)
    rap = 0.5 * torch.log(((E + pz).clamp(min=1e-8)) / ((E - pz).clamp(min=1e-8)))
    phi = torch.atan2(py, px)
    dr = torch.sqrt((rap[:, :, None] - rap[:, None, :]) ** 2 + ((phi[:, :, None] - phi[:, None, :] + np.pi) % (2 * np.pi) - np.pi) ** 2)
    ptmin = torch.minimum(pt[:, :, None], pt[:, None, :])
    lndelta = torch.log(dr.clamp(min=1e-8))
    lnkt = torch.log((ptmin * dr).clamp(min=1e-8))
    lnz = torch.log((ptmin / (pt[:, :, None] + pt[:, None, :])).clamp(min=1e-8))
    s = v[:, :, None, :] + v[:, None, :, :]
    m2 = s[..., 3] ** 2 - s[..., 0] ** 2 - s[..., 1] ** 2 - s[..., 2] ** 2
    lnm2 = torch.log(m2.clamp(min=1e-8))
    u = torch.stack([lndelta, lnkt, lnz, lnm2], 1)  # [B, 4, C, C]
    pm = (mask[:, :, None] & mask[:, None, :]).unsqueeze(1)
    return torch.where(pm, u, torch.zeros_like(u))


class Block(nn.Module):
    def __init__(self, d, h, ff):
        super().__init__()
        self.h = h
        self.n1 = nn.LayerNorm(d)
        self.qkv = nn.Linear(d, 3 * d)
        self.o = nn.Linear(d, d)
        self.n2 = nn.LayerNorm(d)
        self.ff = nn.Sequential(nn.Linear(d, ff), nn.GELU(), nn.Linear(ff, d))

    def forward(self, x, bias):
        B, C, D = x.shape
        q, k, v = self.qkv(self.n1(x)).view(B, C, 3, self.h, D // self.h).permute(2, 0, 3, 1, 4)
        a = F.scaled_dot_product_attention(q, k, v, attn_mask=bias)
        x = x + self.o(a.transpose(1, 2).reshape(B, C, D))
        return x + self.ff(self.n2(x))


class ClassBlock(nn.Module):
    def __init__(self, d, h, ff):
        super().__init__()
        self.attn = nn.MultiheadAttention(d, h, batch_first=True)
        self.n1 = nn.LayerNorm(d)
        self.n2 = nn.LayerNorm(d)
        self.ff = nn.Sequential(nn.Linear(d, ff), nn.GELU(), nn.Linear(ff, d))

    def forward(self, cls, x, pad):
        kv = torch.cat([cls, x], 1)
        kpm = torch.cat([torch.zeros_like(pad[:, :1]), pad], 1)
        a, _ = self.attn(self.n1(cls), self.n1(kv), self.n1(kv), key_padding_mask=kpm, need_weights=False)
        cls = cls + a
        return cls + self.ff(self.n2(cls))


class ParTMini(nn.Module):
    def __init__(self, d=64, h=4, ff=192, L=4, Lc=1):
        super().__init__()
        self.h = h
        self.embed = nn.Sequential(nn.LayerNorm(7), nn.Linear(7, d), nn.GELU(), nn.Linear(d, d))
        self.pair = nn.Sequential(nn.BatchNorm2d(4), nn.Conv2d(4, 32, 1), nn.GELU(), nn.Conv2d(32, h, 1))
        self.blocks = nn.ModuleList([Block(d, h, ff) for _ in range(L)])
        self.cblocks = nn.ModuleList([ClassBlock(d, h, ff) for _ in range(Lc)])
        self.cls = nn.Parameter(torch.zeros(1, 1, d))
        self.norm = nn.LayerNorm(d)
        self.head = nn.Linear(d, 1)

    def forward(self, x, v, mask):
        pad = ~mask
        bias = self.pair(pair_features(v, mask))  # [B, h, C, C]
        bias = bias.masked_fill(pad[:, None, None, :], float("-inf"))
        h = self.embed(x) * mask[..., None]
        for b in self.blocks:
            h = b(h, bias)
            h = h * mask[..., None]
        cls = self.cls.expand(x.shape[0], -1, -1)
        for b in self.cblocks:
            cls = b(cls, h, pad)
        return self.head(self.norm(cls[:, 0])).squeeze(-1)


def prep(path, n=None, n_const=None):
    d = load(path, 0, n, n_const=n_const or N_CONST)
    x, v, m = particle_inputs(d["p4"])
    return torch.from_numpy(x), torch.from_numpy(v), torch.from_numpy(m), torch.from_numpy(d["label"].astype(np.float32))


@torch.no_grad()
def predict(model, X, V, M, bs=2048):
    model.eval()
    out = [model(X[i:i + bs], V[i:i + bs], M[i:i + bs]) for i in range(0, len(X), bs)]
    model.train()
    return torch.cat(out).numpy()


def auc(y, s):
    o = np.argsort(s)
    r = np.empty(len(s))
    r[o] = np.arange(1, len(s) + 1)
    n1 = y.sum()
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * (len(y) - n1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--minutes", type=float, default=55)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--bs", type=int, default=512)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--ntrain", type=int, default=None)
    ap.add_argument("--threads", type=int, default=10)
    ap.add_argument("--nconst", type=int, default=40)
    ap.add_argument("--layers", type=int, default=3)
    a = ap.parse_args()
    torch.manual_seed(a.seed)
    np.random.seed(a.seed)
    torch.set_num_threads(a.threads)
    os.makedirs(a.out, exist_ok=True)
    t0 = time.time()
    Xtr, Vtr, Mtr, Ytr = prep(os.path.join(a.data, "train.h5"), a.ntrain, a.nconst)
    Xva, Vva, Mva, Yva = prep(os.path.join(a.data, "val.h5"), 100000, a.nconst)
    print(f"loaded train {len(Ytr)} val {len(Yva)} in {time.time() - t0:.0f}s", flush=True)
    model = ParTMini(L=a.layers)
    nparam = sum(p.numel() for p in model.parameters())
    print("params", nparam, flush=True)
    opt = torch.optim.AdamW(model.parameters(), lr=a.lr, weight_decay=0.01)
    budget = a.minutes * 60
    t_train = time.time()
    step, best, log = 0, -1, []
    gen = torch.Generator().manual_seed(a.seed)
    est_steps = None
    while True:
        perm = torch.randperm(len(Ytr), generator=gen)
        for i in range(0, len(perm) - a.bs + 1, a.bs):
            el = time.time() - t_train
            if est_steps is None and step == 200:
                est_steps = int(budget / (el / 200))
                print("estimated total steps", est_steps, flush=True)
            frac = min(1.0, el / budget)
            lr = a.lr * min(1.0, step / 500) * 0.5 * (1 + np.cos(np.pi * frac))
            for g in opt.param_groups:
                g["lr"] = lr
            idx = perm[i:i + a.bs]
            logit = model(Xtr[idx], Vtr[idx], Mtr[idx])
            loss = F.binary_cross_entropy_with_logits(logit, Ytr[idx])
            opt.zero_grad()
            loss.backward()
            opt.step()
            step += 1
            if step % 1000 == 0 or el > budget:
                sv = predict(model, Xva[:50000], Vva[:50000], Mva[:50000])
                va = auc(Yva[:50000].numpy(), sv)
                log.append({"step": step, "min": el / 60, "loss": float(loss), "val_auc50k": va, "lr": lr})
                print(json.dumps(log[-1]), flush=True)
                if va > best:
                    best = va
                    torch.save(model.state_dict(), os.path.join(a.out, "best.pt"))
            if el > budget:
                break
        else:
            continue
        break
    train_min = (time.time() - t_train) / 60
    model.load_state_dict(torch.load(os.path.join(a.out, "best.pt"), weights_only=True))
    sv = predict(model, Xva, Vva, Mva)
    print("val AUC (100k) of selected checkpoint", auc(Yva.numpy(), sv), flush=True)
    del Xtr, Vtr, Mtr
    Xte, Vte, Mte, _ = prep(os.path.join(a.data, "test.h5"), None, a.nconst)
    t1 = time.time()
    st = predict(model, Xte, Vte, Mte)
    inf_min = (time.time() - t1) / 60
    with open(os.path.join(a.out, "predictions.csv"), "w") as f:
        f.write("event_id,score\n")
        for i, s in enumerate(st):
            f.write(f"test-{i:06d},{s:.6f}\n")
    meta = {"params": nparam, "seed": a.seed, "steps": step, "batch": a.bs, "train_minutes": train_min,
            "inference_minutes": inf_min, "threads": a.threads, "n_const": a.nconst, "layers": a.layers, "log": log,
            "ntrain": int(len(Ytr)) if a.ntrain is None else a.ntrain}
    json.dump(meta, open(os.path.join(a.out, "run_meta.json"), "w"), indent=1)
    print("done", json.dumps({k: v for k, v in meta.items() if k != "log"}), flush=True)


if __name__ == "__main__":
    main()
