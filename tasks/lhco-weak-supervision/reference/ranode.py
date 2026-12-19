"""R-ANODE (arXiv:2312.11629v1) reimplemented from the paper text (Sec. II-III, App. A), CPU only, learnable w.

Background model p_bg(x|m): the conditional affine MAF of cathode_flow.py, trained on the sidebands.
Scaling to (0,1), logit and standardization use the sideband parameters, reused in the SR.
p_bg(m) in the SR: histogram of the SR data mass (the paper uses scipy rv_histogram of the full data).
Signal model p_sig(x, m): unconditional MAF over (z, m - 3.5), fit to SR data only.
Likelihood: w p_sig(x,m) + (1 - w) p_bg(x|m) p_bg(m), with w = sigmoid(a) learned together with p_sig. The
preprocessing Jacobian is common to both terms, so the fit and the score are computed in the preprocessed space.
Anomaly score: log p_sig(x,m) - log p_bg(x|m) - log p_bg(m), averaging p_sig over the kept epochs.

Deviations from the paper, set by the CPU budget:
  - p_sig: affine MAF with 6 MADE blocks, 2 hidden layers of 64, no dropout, no BatchNorm. The paper uses RQS
    with dropout 0.2 and BatchNorm.
  - p_sig training: AdamW at lr 3e-4 and batch 256 (as in the paper), but N_EPOCHS_SIG epochs instead of 300 (task reference: 150), and
    N_SPLITS 80/20 train/val splits instead of 20, keeping the 5 best epochs per split instead of 10.
  - p_bg: one MAF (20 epochs at batch 1024, lr 3e-4; best 5 epochs averaged) instead of 100 epochs and 10 models.
  - The paper drops trainings whose w collapses to about 0 by a by-eye cut. We use a fixed rule instead: drop a split
    if its final w < 1e-4, unless that would remove every split.
"""
import os
import numpy as np
import torch
import torch.nn as nn

import cathode_flow as CF

SR = (3.3, 3.7)


class MADE2(nn.Module):
    """MADE with two hidden layers, no context; outputs (mu, log-scale)."""

    def __init__(self, d, h=64):
        super().__init__()
        deg_in = np.arange(1, d + 1)
        deg_h = (np.arange(h) % max(d - 1, 1)) + 1
        m1 = (deg_h[:, None] >= deg_in[None, :]).astype(np.float32)
        m2 = (deg_h[:, None] >= deg_h[None, :]).astype(np.float32)
        m3 = (deg_in[:, None] > deg_h[None, :]).astype(np.float32)
        self.l1 = CF.MaskedLinear(d, h, m1)
        self.l2 = CF.MaskedLinear(h, h, m2)
        self.l3 = CF.MaskedLinear(h, 2 * d, np.vstack([m3, m3]))
        nn.init.zeros_(self.l3.weight); nn.init.zeros_(self.l3.bias)
        self.d = d

    def forward(self, x):
        h = torch.relu(self.l2(torch.relu(self.l1(x))))
        out = self.l3(h)
        return out[:, : self.d], 3.0 * torch.tanh(out[:, self.d:] / 3.0)


class SigFlow(nn.Module):
    def __init__(self, d=5, n_blocks=6, h=64):
        super().__init__()
        self.blocks = nn.ModuleList([MADE2(d, h) for _ in range(n_blocks)])
        self.d = d
        self.a = nn.Parameter(torch.tensor(float(np.log(0.01 / 0.99))))  # w = sigmoid(a), start at 1 %

    def log_prob(self, x):
        ld = torch.zeros(len(x))
        for b in self.blocks:
            mu, la = b(x)
            x = (x - mu) * torch.exp(-la)
            ld = ld - la.sum(1)
            x = x.flip(1)
        return -0.5 * (x ** 2).sum(1) - 0.5 * self.d * np.log(2 * np.pi) + ld


def _bg_flow(Xtrain, seed, log):
    """Trains p_bg(x|m) on the sidebands. Returns a function giving log p_bg(z|m) in preprocessed space."""
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    m = Xtrain[:, 0]
    sr = (m > SR[0]) & (m < SR[1])
    sb = np.flatnonzero(~sr); sb = sb[rng.permutation(len(sb))]
    tr, va = sb[:500_000], sb[500_000:]
    prep = CF.Prep().fit(Xtrain[tr, 1:])
    m_mu, m_sd = m[tr].mean(), m[tr].std()
    def tens(x, mm):
        return (torch.tensor(prep.fwd(x), dtype=torch.float32),
                torch.tensor(((mm - m_mu) / m_sd)[:, None], dtype=torch.float32))
    xt, ct = tens(Xtrain[tr, 1:], m[tr]); xv, cv = tens(Xtrain[va, 1:], m[va])
    flow = CF.MAF(4, 1, int(os.environ.get("LHCO_FLOW_BLOCKS", "15")))
    opt = torch.optim.Adam(flow.parameters(), lr=3e-4)
    states = []
    for ep in range(int(os.environ.get("LHCO_FLOW_EPOCHS", "20"))):
        flow.train(); perm = torch.randperm(len(xt))
        for i in range(0, len(xt), 1024):
            j = perm[i:i + 1024]
            loss = -flow.log_prob(xt[j], ct[j]).mean()
            opt.zero_grad(); loss.backward(); opt.step()
        flow.eval()
        with torch.no_grad():
            vl = float(-torch.cat([flow.log_prob(xv[i:i + 50000], cv[i:i + 50000])
                                   for i in range(0, len(xv), 50000)]).mean())
        states.append((vl, {k: v.clone() for k, v in flow.state_dict().items()}))
        states = sorted(states, key=lambda s: s[0])[:5]
        log(f"bg epoch {ep} val {vl:.4f}")

    @torch.no_grad()
    def logp(x, mm):
        z, c = tens(x, mm)
        lps = []
        for _, sd in states:
            flow.load_state_dict(sd); flow.eval()
            lps.append(torch.cat([flow.log_prob(z[i:i + 50000], c[i:i + 50000]) for i in range(0, len(z), 50000)]))
        lp = torch.stack(lps)
        return (torch.logsumexp(lp, 0) - np.log(len(lps))).numpy().astype(np.float64)
    return prep, logp


def ranode(Xtrain, Xtest, seed=0, log=print):
    torch.set_num_threads(int(os.environ.get("LHCO_TORCH_THREADS", "2")))
    n_ep = int(os.environ.get("LHCO_RANODE_EPOCHS", "40"))
    n_splits = int(os.environ.get("LHCO_RANODE_SPLITS", "3"))
    m = Xtrain[:, 0]
    sr = (m > SR[0]) & (m < SR[1])
    Xsr = Xtrain[sr]
    cache = os.environ.get("LHCO_RANODE_CACHE")  # optional: background log-densities cached per training sample
    import hashlib
    key = hashlib.sha256(Xtrain[:2000].tobytes() + str(len(Xtrain)).encode()).hexdigest()[:16]
    cpath = os.path.join(cache, f"bg_{key}_s{seed}.npz") if cache else None
    if cpath and os.path.exists(cpath):
        c = np.load(cpath); prep = CF.Prep()
        prep.lo, prep.hi, prep.mu, prep.sd = c["lo"], c["hi"], c["mu"], c["sd"]
        lbg_x_tr, lbg_x_te = c["tr"], c["te"]
        log(f"loaded background cache {cpath}")
    else:
        prep, logp_bg = _bg_flow(Xtrain, seed, log)
        lbg_x_tr = logp_bg(Xsr[:, 1:], Xsr[:, 0]); lbg_x_te = logp_bg(Xtest[:, 1:], Xtest[:, 0])
        if cpath:
            os.makedirs(cache, exist_ok=True)
            np.savez(cpath, lo=prep.lo, hi=prep.hi, mu=prep.mu, sd=prep.sd, tr=lbg_x_tr, te=lbg_x_te)
    edges = np.linspace(SR[0], SR[1], 41)
    hist, _ = np.histogram(Xsr[:, 0], bins=edges, density=True)
    def logp_m(mm):
        i = np.clip(np.searchsorted(edges, mm, side="right") - 1, 0, len(hist) - 1)
        return np.log(np.maximum(hist[i], 1e-12))
    def feats(X):
        return np.c_[prep.fwd(X[:, 1:]), X[:, 0] - 3.5]
    lbg_tr = lbg_x_tr + logp_m(Xsr[:, 0])
    lbg_te = lbg_x_te + logp_m(Xtest[:, 0])
    F = torch.tensor(feats(Xsr), dtype=torch.float32); LB = torch.tensor(lbg_tr, dtype=torch.float32)
    Ft = torch.tensor(feats(Xtest), dtype=torch.float32)
    rng = np.random.default_rng(seed + 7)
    split_scores, split_w = [], []
    for s in range(n_splits):
        torch.manual_seed(seed * 1000 + s)
        perm = rng.permutation(len(F)); ntr = int(0.8 * len(F))
        tr, va = perm[:ntr], perm[ntr:]
        sf = SigFlow()
        opt = torch.optim.AdamW(sf.parameters(), lr=3e-4)
        def nll(idx):
            w = torch.sigmoid(sf.a)
            return -torch.logaddexp(torch.log(w) + sf.log_prob(F[idx]), torch.log1p(-w) + LB[idx]).mean()
        kept = []
        for ep in range(n_ep):
            sf.train(); p = torch.as_tensor(tr[np.random.default_rng(ep + 100 * s).permutation(len(tr))])
            for i in range(0, len(p), 256):
                loss = nll(p[i:i + 256]); opt.zero_grad(); loss.backward(); opt.step()
            sf.eval()
            with torch.no_grad():
                vl = float(nll(torch.as_tensor(va)))
                w = float(torch.sigmoid(sf.a))
                lps = torch.cat([sf.log_prob(Ft[i:i + 50000]) for i in range(0, len(Ft), 50000)]).numpy()
            kept.append((vl, w, lps)); kept = sorted(kept, key=lambda k: k[0])[:5]
            log(f"split {s} epoch {ep} val {vl:.5f} w {w:.5f}")
        lp = np.logaddexp.reduce(np.stack([k[2] for k in kept]), 0) - np.log(len(kept))
        split_scores.append(lp); split_w.append(np.mean([k[1] for k in kept]))
    good = [i for i, w in enumerate(split_w) if w >= 1e-4] or list(range(n_splits))
    log(f"learned w per split {split_w}; kept splits {good}")
    lsig = np.logaddexp.reduce(np.stack([split_scores[i] for i in good]), 0) - np.log(len(good))
    return lsig - lbg_te
