"""CATHODE reimplementation from the text of arXiv:2109.00546v3 (Sec. III), CPU only. No external code used.

Density estimator, as printed in the paper:
  - conditional MAF with affine MADE blocks, each with one hidden layer of 128 nodes;
  - trained on the sidebands (SB = outside 3.3-3.7 TeV);
  - features scaled to (0,1), logit-transformed and standardized;
  - SB split into 500,000 training events and the rest for validation;
  - Adam, learning rate 1e-4, batch size 256;
  - the 10 epochs with the lowest validation loss form the sampling ensemble;
  - 400,000 SR samples in total (40,000 per kept state), m drawn from a KDE of SR masses (bandwidth 0.01 TeV).
Classifier: the Finke et al. HistGradientBoosting ensemble (arXiv:2309.13111, N = 50), trained on SR data vs
samples. This replaces CATHODE's NN classifier; see methods.hgb_ensemble.

Deviations (CPU budget; stated in task.md):
  - The paper trains for 100 epochs at batch size 256 and learning rate 1e-4. Here these are arguments; the task
    reference uses 20 epochs at batch size 1024 and learning rate 3e-4.
  - The paper uses BatchNorm layers between MADE blocks with momentum 1.0. We use none; blocks alternate with
    order reversals.
  - Each MADE output layer starts at zero, so each block is the identity at initialization, and the log-scale is
    soft-clamped to (-3, 3). Without this the 15-block stack diverged at initialization.
  - The classifier is the HGB ensemble of arXiv:2309.13111 (N = 50), not CATHODE's NN.
"""
import numpy as np
import torch
import torch.nn as nn

SR = (3.3, 3.7)


class MaskedLinear(nn.Linear):
    def __init__(self, nin, nout, mask):
        super().__init__(nin, nout)
        self.register_buffer("mask", torch.as_tensor(mask, dtype=torch.float32))

    def forward(self, x):
        return nn.functional.linear(x, self.weight * self.mask, self.bias)


class MADE(nn.Module):
    """Gaussian MADE: outputs (mu, log_alpha) for each dim, autoregressive in x, fully conditioned on context."""

    def __init__(self, d, ctx, h=128):
        super().__init__()
        deg_in = np.arange(1, d + 1)
        deg_h = (np.arange(h) % max(d - 1, 1)) + 1
        m1 = (deg_h[:, None] >= deg_in[None, :]).astype(np.float32)
        m2 = (deg_in[:, None] > deg_h[None, :]).astype(np.float32)
        self.l1 = MaskedLinear(d, h, m1)
        self.c1 = nn.Linear(ctx, h)
        self.l2 = MaskedLinear(h, 2 * d, np.vstack([m2, m2]))
        nn.init.zeros_(self.l2.weight); nn.init.zeros_(self.l2.bias)  # each block starts as the identity
        self.d = d

    def forward(self, x, c):
        hdn = torch.relu(self.l1(x) + self.c1(c))
        out = self.l2(hdn)
        mu, la = out[:, : self.d], out[:, self.d:]
        return mu, 3.0 * torch.tanh(la / 3.0)  # soft clamp of the log-scale


class MAF(nn.Module):
    def __init__(self, d, ctx=1, n_blocks=15, h=128):
        super().__init__()
        self.blocks = nn.ModuleList([MADE(d, ctx, h) for _ in range(n_blocks)])
        self.d = d

    def log_prob(self, x, c):
        logdet = torch.zeros(len(x))
        for k, b in enumerate(self.blocks):
            mu, la = b(x, c)
            x = (x - mu) * torch.exp(-la)
            logdet = logdet - la.sum(1)
            x = x.flip(1)
        return -0.5 * (x ** 2).sum(1) - 0.5 * self.d * np.log(2 * np.pi) + logdet

    @torch.no_grad()
    def sample(self, c, gen):
        u = torch.randn(len(c), self.d, generator=gen)
        for b in reversed(self.blocks):
            u = u.flip(1)
            x = torch.zeros_like(u)
            for i in range(self.d):
                mu, la = b(x, c)
                x[:, i] = u[:, i] * torch.exp(la[:, i]) + mu[:, i]
            u = x
        return u


class Prep:
    """Scale to (0,1) with the SB min/max (plus margin), logit, standardize (CATHODE Sec. III A)."""

    def fit(self, x):
        lo, hi = x.min(0), x.max(0)
        pad = 1e-3 * (hi - lo)
        self.lo, self.hi = lo - pad, hi + pad
        z = self._logit(x)
        self.mu, self.sd = z.mean(0), z.std(0)
        return self

    def _logit(self, x):
        u = np.clip((x - self.lo) / (self.hi - self.lo), 1e-6, 1 - 1e-6)
        return np.log(u) - np.log1p(-u)

    def fwd(self, x):
        return (self._logit(x) - self.mu) / self.sd

    def inv(self, z):
        u = 1 / (1 + np.exp(-(z * self.sd + self.mu)))
        return u * (self.hi - self.lo) + self.lo


def train_and_sample(Xtrain, seed=0, n_blocks=15, n_epochs=100, lr=1e-4, batch=256, n_keep=10,
                     n_samples=400_000, n_train=500_000, log=print):
    import os
    torch.set_num_threads(int(os.environ.get("LHCO_TORCH_THREADS", "2")))
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    m = Xtrain[:, 0]
    sr = (m > SR[0]) & (m < SR[1])
    sb = np.flatnonzero(~sr)
    sb = sb[rng.permutation(len(sb))]
    tr, va = sb[:n_train], sb[n_train:]
    prep = Prep().fit(Xtrain[tr, 1:])
    m_mu, m_sd = m[tr].mean(), m[tr].std()
    def tens(idx):
        return (torch.tensor(prep.fwd(Xtrain[idx, 1:]), dtype=torch.float32),
                torch.tensor(((m[idx] - m_mu) / m_sd)[:, None], dtype=torch.float32))
    xt, ct = tens(tr); xv, cv = tens(va)
    flow = MAF(4, 1, n_blocks)
    opt = torch.optim.Adam(flow.parameters(), lr=lr)
    states = []  # (val_loss, epoch, state_dict)
    for ep in range(n_epochs):
        flow.train()
        perm = torch.randperm(len(xt))
        for i in range(0, len(xt), batch):
            j = perm[i:i + batch]
            loss = -flow.log_prob(xt[j], ct[j]).mean()
            opt.zero_grad(); loss.backward(); opt.step()
        flow.eval()
        with torch.no_grad():
            vl = float(-torch.cat([flow.log_prob(xv[i:i + 50000], cv[i:i + 50000])
                                   for i in range(0, len(xv), 50000)]).mean())
        states.append((vl, ep, {k: v.clone() for k, v in flow.state_dict().items()}))
        states = sorted(states, key=lambda s: s[0])[:n_keep]
        log(f"epoch {ep} val_nll {vl:.4f}")
    gen = torch.Generator().manual_seed(seed + 1)
    msr = m[sr]
    per = n_samples // len(states)
    out = []
    for vl, ep, sd in states:
        flow.load_state_dict(sd); flow.eval()
        ms = rng.choice(msr, size=per) + 0.01 * rng.standard_normal(per)  # KDE, bandwidth 0.01 TeV
        c = torch.tensor(((ms - m_mu) / m_sd)[:, None], dtype=torch.float32)
        z = flow.sample(c, gen).numpy().astype(np.float64)
        out.append(np.c_[ms, prep.inv(z)])
    samp = np.vstack(out)
    return samp[rng.permutation(len(samp))], [s[1] for s in states]
