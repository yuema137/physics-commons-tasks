"""Metric for xenon1t-er-nr: ER leakage at 50 % NR acceptance, defined in fixed S1-area bins.

In each S1 bin b (edges frozen in task_config.json) the threshold t_b is the median score of the test NR
events in that bin, so every bin accepts 50 % of its NR events. An ER event in bin b leaks if its score is
above t_b (ties count one half). The leakage is (sum of leaked ER) / (number of test ER in the S1 window).
Because the threshold is set separately in each S1 bin, the S1 spectrum difference between ER and NR cannot
lower the leakage; only discrimination at fixed S1 can.
"""
import numpy as np


def bin_index(s1, edges):
    """Bin number per event, -1 outside the S1 window [edges[0], edges[-1])."""
    b = np.searchsorted(edges, s1, side="right") - 1
    b[(s1 < edges[0]) | (s1 >= edges[-1])] = -1
    return b


def leakage(score, is_nr, s1bin, nbins):
    leaked = 0.0
    n_er = 0
    for b in range(nbins):
        m = s1bin == b
        nr = score[m & is_nr]
        er = score[m & ~is_nr]
        if len(nr) == 0:
            raise ValueError(f"no NR events in S1 bin {b}")
        t = np.median(nr)
        leaked += np.sum(er > t) + 0.5 * np.sum(er == t)
        n_er += len(er)
    return leaked / n_er


def bootstrap(score, is_nr, s1bin, nbins, n=1000, seed=12103135, other=None):
    """Bootstrap over events, stratified by class. Returns (std of metric, std of metric(other) - metric)
    when `other` (a second score array on the same events) is given, else (std, None)."""
    rng = np.random.default_rng(seed)
    idx_nr = np.flatnonzero(is_nr)
    idx_er = np.flatnonzero(~is_nr)
    vals, diffs = [], []
    for _ in range(n):
        i = np.concatenate([rng.choice(idx_nr, len(idx_nr)), rng.choice(idx_er, len(idx_er))])
        v = leakage(score[i], is_nr[i], s1bin[i], nbins)
        vals.append(v)
        if other is not None:
            diffs.append(leakage(other[i], is_nr[i], s1bin[i], nbins) - v)
    return float(np.std(vals)), (float(np.std(diffs)) if other is not None else None)
