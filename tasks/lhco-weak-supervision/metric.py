"""Metric shared by check.py and the references. Pure numpy."""
import numpy as np

MIN_BKG_PASS = 25  # relative statistical error on eps_B <= 1/sqrt(25) = 20 % (as in arXiv:2309.13111, 2312.11629)


def sic_curve(score, label):
    order = np.argsort(-score, kind="mergesort")
    s = score[order]; y = label[order]
    tp = np.cumsum(y); fp = np.cumsum(1 - y)
    last = np.r_[s[1:] != s[:-1], True]  # thresholds only between distinct scores
    tp, fp = tp[last], fp[last]
    return tp / max(label.sum(), 1), fp / max((1 - label).sum(), 1), fp


def max_sic(score, label, min_bkg=MIN_BKG_PASS):
    es, eb, nfp = sic_curve(score, label)
    ok = nfp >= min_bkg
    if not ok.any():
        return 0.0
    return float(np.max(es[ok] / np.sqrt(eb[ok])))


def rejection_at(score, label, eff_s=0.2):
    es, eb, _ = sic_curve(score, label)
    i = np.searchsorted(es, eff_s)
    i = min(i, len(es) - 1)
    return float(1.0 / max(eb[i], 1.0 / max((1 - label).sum(), 1)))


def sic_at_eb(score, label, eff_b=1e-3):
    es, eb, _ = sic_curve(score, label)
    i = np.searchsorted(eb, eff_b, side="right") - 1
    if i < 0:
        return 0.0
    return float(es[i] / np.sqrt(eff_b))
