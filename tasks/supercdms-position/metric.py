"""Metric and uncertainties for supercdms-position. RMSE in mm over all HOS events (pooled, as published)."""
import numpy as np


def rmse(p, y):
    return float(np.sqrt(np.mean((p - y) ** 2)))


def per_position(p, y, pos):
    return {float(u): rmse(p[pos == u], y[pos == u]) for u in np.unique(pos)}


def bootstrap(p, y, pos, n=2000, seed=20261218, other=None):
    """Event bootstrap stratified by source position (event counts per position fixed). Returns the standard
    deviation of RMSE(p) and, if `other` is given, of the paired difference RMSE(other) - RMSE(p)."""
    rng = np.random.default_rng(seed)
    groups = [np.flatnonzero(pos == u) for u in np.unique(pos)]
    a, dd = np.empty(n), np.empty(n)
    for i in range(n):
        j = np.concatenate([rng.choice(g, g.size, replace=True) for g in groups])
        a[i] = rmse(p[j], y[j])
        if other is not None:
            dd[i] = rmse(other[j], y[j]) - a[i]
    return float(a.std(ddof=1)), (float(dd.std(ddof=1)) if other is not None else None)
