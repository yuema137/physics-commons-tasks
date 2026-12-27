"""Boosted trees on 34 features of the jets. Interface: load(seed, device) -> object with predict(jets, njet) -> (n,) scores, higher = more signal-like."""
import os
import numpy as np, lightgbm as lgb
PAIRS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))


def features(jets, njet):
    x = jets.astype(np.float64); pt, eta, phi, m = [x[..., i] for i in range(4)]
    v = np.stack([np.sqrt((pt * np.cosh(eta)) ** 2 + m ** 2), pt * np.cos(phi), pt * np.sin(phi), pt * np.sinh(eta)], -1)
    mass = lambda q: np.sqrt(np.maximum(q[:, 0] ** 2 - (q[:, 1:] ** 2).sum(1), 0)); tr = lambda q: np.hypot(q[:, 1], q[:, 2])
    dr = lambda i, j: np.hypot(eta[:, i] - eta[:, j], np.angle(np.exp(1j * (phi[:, i] - phi[:, j]))))
    r = []
    for (a, b), (c, d) in PAIRS:
        p, q = v[:, a] + v[:, b], v[:, c] + v[:, d]; f = np.stack([mass(p), mass(q), tr(p), tr(q), dr(a, b), dr(c, d)], 1)
        s = f[:, 2] < f[:, 3]; f[s] = f[s][:, [1, 0, 3, 2, 5, 4]]; r.append(np.c_[np.hypot(f[:, 0] - 125, f[:, 1] - 120), f])
    r = np.stack(r, 1); r = np.take_along_axis(r, np.argsort(r[:, :, 0], 1, kind='stable')[:, :, None], 1).reshape(len(x), -1)
    t = v[:, :4].sum(1)
    return np.c_[r, -np.sort(-pt[:, :4], 1), np.sort(abs(eta[:, :4]), 1), mass(t), tr(t), np.ptp(eta[:, :4], 1), pt.sum(1), njet].astype(np.float32)


class Trees:
    def __init__(self, path): self.b = lgb.Booster(model_file=path)
    def predict(self, jets, njet): return self.b.predict(features(jets, njet), raw_score=True, num_threads=4).astype(np.float32)


def load(seed, device): return Trees(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'trees_{seed}.txt'))
