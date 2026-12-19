"""Shared feature code for the simple reference and the pilot. Reads only the common format of prepare.py."""
import glob
import os

import numpy as np

PT_REF = 1000.0  # GeV, reference jet pT for the boost rescaling


def load_jetclass(workdir, pattern="*.npz", with_labels=False):
    files = sorted(f for f in glob.glob(os.path.join(workdir, pattern)) if not f.endswith(".labels.npz"))
    out = {"part": [], "mask": [], "jet": [], "event_id": []}
    labs = []
    for f in files:
        d = np.load(f)
        for k in out:
            out[k].append(d[k])
        if with_labels:
            labs.append(np.load(f.replace(".npz", ".labels.npz"))["label"])
    res = {k: np.concatenate(v) for k, v in out.items()}
    if with_labels:
        res["label"] = np.concatenate(labs)
    return res


def jet_mass(part, mask, jpt):
    """Invariant mass of the (up to 30) constituents, treated as massless; small-angle approximation exact enough."""
    pt = part[..., 2] * jpt[:, None] * mask
    eta, phi = part[..., 0], part[..., 1]
    px, py = pt * np.cos(phi), pt * np.sin(phi)
    pz, e = pt * np.sinh(eta), pt * np.cosh(eta)
    m2 = e.sum(1) ** 2 - px.sum(1) ** 2 - py.sum(1) ** 2 - pz.sum(1) ** 2
    return np.sqrt(np.clip(m2, 0, None))


def nsubjettiness(part, mask, nmax=3, iters=8, r0=0.8):
    """tau_1..tau_nmax (beta = 1) with axes from a pT-weighted k-means seeded by the hardest constituents."""
    w = part[..., 2] * mask
    xy = part[..., :2]
    taus = []
    norm = (w.sum(1) * r0) + 1e-12
    for n in range(1, nmax + 1):
        ax = xy[:, :n, :].copy()
        for _ in range(iters):
            d = np.linalg.norm(xy[:, :, None, :] - ax[:, None, :, :], axis=-1)  # [B, P, n]
            a = d.argmin(-1)
            oh = (a[..., None] == np.arange(n)) * w[..., None]  # [B, P, n]
            s = oh.sum(1)  # [B, n]
            new = np.einsum("bpn,bpk->bnk", oh, xy) / np.maximum(s, 1e-12)[..., None]
            ax = np.where(s[..., None] > 0, new, ax)
        d = np.linalg.norm(xy[:, :, None, :] - ax[:, None, :, :], axis=-1).min(-1)
        taus.append((w * d).sum(1) / norm)
    return np.stack(taus, 1)


def high_level(d, chunk=200000):
    """Jet mass, tau21, tau32, tau1 and the 30-constituent multiplicity, computed from allowed inputs."""
    feats = []
    for i in range(0, len(d["jet"]), chunk):
        p, m, j = d["part"][i:i + chunk], d["mask"][i:i + chunk], d["jet"][i:i + chunk]
        mass = jet_mass(p, m, j[:, 0])
        t = nsubjettiness(p, m)
        feats.append(np.stack([mass, t[:, 1] / (t[:, 0] + 1e-9), t[:, 2] / (t[:, 1] + 1e-9), t[:, 0],
                               m.sum(1)], 1))
    return np.concatenate(feats).astype(np.float32)


HL_NAMES = ["mass", "tau21", "tau32", "tau1", "n30"]


def particle_inputs(d, boost=True):
    """Per-particle inputs for the neural pilot: (deta', dphi', log ptrel, dR'), with optional boost rescaling."""
    p, m = d["part"], d["mask"]
    s = (d["jet"][:, 0] / PT_REF)[:, None] if boost else 1.0
    de, dp = p[..., 0] * s, p[..., 1] * s
    lpt = np.log(np.clip(p[..., 2], 1e-6, None))
    dr = np.hypot(de, dp)
    x = np.stack([de * 5, dp * 5, (lpt + 4) / 2, dr * 5], -1) * m[..., None]
    return x.astype(np.float32), m.astype(np.float32)


def load_hl(workdir, pattern="*_1[01][0-9].npz"):
    """Cached high-level features (hl_cache.py), in the same file order as load_jetclass(workdir/jetclass, pattern)."""
    files = sorted(f for f in glob.glob(os.path.join(workdir, "jetclass", pattern)) if not f.endswith(".labels.npz"))
    return np.concatenate([np.load(f.replace(".npz", ".hl.npy")) for f in files])
