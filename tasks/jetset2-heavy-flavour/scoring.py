"""Reference implementation of SCORING.md (task version 1.2). Section numbers below refer to that file.

All selections, cuts and counts are integers. binary64 appears only in the score (one division, section 2) and after the counts.
"""
import itertools
import math
import os
import shutil
import tempfile
from fractions import Fraction

import numpy as np
from scipy import special

VERSION = "1.2"
NG = 100                      # event groups
WONE = 1 << 20                # integer weight that stands for 1
WCAP = 20 * WONE
NONE = 255
MIN_SIG, MIN_BG = 100_000, 10_000
BAND = 1e-10                  # section 9: closer to a limit than this, the decision is repeated with 60 digits
FLOOR = 2.0 ** -126
F3 = float.fromhex("0x1.93bf1feb15e6ap-1")    # 0.77 * 1.10^(1/4), section 9, rounded correctly
F4 = float.fromhex("0x1.a4f72c3beb036p-1")    # 0.77 * 1.30^(1/4)
H4 = float.fromhex("0x1.115aaf02561cdp+0")    # 1.30^(1/4)

B, C, LIGHT, TAU = (0,), (1,), (2, 3, 4), (5,)
BG = {"b": B, "c": C, "light": LIGHT, "tau": TAU, "s": (2,), "ud": (3,), "g": (4,)}

# base bins: (process, DSID or None, low, high) in MeV; high None means no upper edge
BINS = [("ttbar", None, 20000, 50000), ("ttbar", None, 50000, 100000), ("ttbar", None, 100000, 150000), ("ttbar", None, 150000, 250000)]
for _p, _d in (("Zprime", 800030), ("qcd", None)):
    BINS += [(_p, _d, a * 1000, b * 1000) for a, b in ((250, 400), (400, 600), (600, 1000), (1000, 1500), (1500, 2500))]
for _p in ("VHbb", "VHcc", "VHtautau", "Gammatautau"):
    BINS += [(_p, None, 20000, 250000), (_p, None, 250000, None)]
GUARD_BINS = {}
for _i, _b in enumerate(BINS):
    GUARD_BINS.setdefault(_b[0], []).append(_i)
BINS += [("Zprime", 800030, 2500000, None), ("qcd", None, 2500000, None),            # reported only
         ("Zprime", 426345, 20000, 250000), ("Zprime", 426345, 250000, None)]
PROCESSES = list(GUARD_BINS)
REGIONS = {"M": ("ttbar", None, 20000, 250000), "Z1": ("Zprime", 800030, 250000, 1000000), "Z2": ("Zprime", 800030, 1000000, 2500000)}
REGION_BINS = {"M": [0, 1, 2, 3], "Z1": [4, 5, 6], "Z2": [7, 8]}
NSPEC = 23 * 5
RUN = {410470: 1, 410471: 1, 601229: 2, 601230: 2, 601237: 2}     # 1 = Run 2, 2 = Run 3; 601589 is mixed: 0


# ---------------------------------------------------------------- sections 2 and 3: per-jet quantities

def bin_name(i):
    p, d, a, b = BINS[i]
    return f"{p}{'-' + str(d) if d == 426345 else ''}:{a // 1000}-{'inf' if b is None else b // 1000}"


def check_probabilities(p):
    """Reason for refusal, or None. p: float32 array (n, 4) in the order b, c, light, tau."""
    q = np.asarray(p).astype(np.float64)
    if not np.isfinite(q).all():
        return "a value is not finite"
    if (q < 0).any():
        return "a probability is negative"
    s = ((q[:, 0] + q[:, 1]) + q[:, 2]) + q[:, 3]
    if (np.abs(s - 1.0) > 0.01).any():
        return "the four probabilities of a jet do not sum to 1 within 0.01"
    return None


def score_b(p):
    p = np.asarray(p).astype(np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        s = p[:, 0] / ((2.0 * p[:, 1] + p[:, 3]) + 7.0 * p[:, 2])
    return np.where(np.isnan(s), 0.0, s)


def score_c(p):
    p = np.asarray(p).astype(np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        s = p[:, 1] / ((30.0 * p[:, 0] + p[:, 3]) + 69.0 * p[:, 2])
    return np.where(np.isnan(s), 0.0, s)


def bits(s):
    """Order-preserving integer of a non-negative binary64 (its bit pattern); -0 becomes +0."""
    return (np.asarray(s, np.float64) + 0.0).view(np.int64)


def jet_codes(process, pt, abseta, dsid, event, flav):
    """Section 3: base bin, spectrum bin, flavour, group and flags (bit 0: half = group mod 2; bits 1-2: run) of every jet, all uint8."""
    pt, eta = np.asarray(pt).astype(np.float64), np.asarray(abseta).astype(np.float64)
    dsid, event, flav = np.asarray(dsid), np.asarray(event).astype(np.int64), np.asarray(flav)
    ok = (eta >= 0) & (eta < 2.5) & (flav >= 0) & (flav <= 5)
    code = np.full(len(pt), NONE, np.uint8)
    for i, (p, d, a, b) in enumerate(BINS):
        if p == process:
            m = ok & (pt >= a)
            if b is not None:
                m &= pt < b
            if d is not None:
                m &= dsid == d
            code[m] = i
    spec = np.full(len(pt), NONE, np.uint8)
    for p, d, a, b in REGIONS.values():
        if p == process:
            m = ok & (pt >= a) & (pt < b)
            if d is not None:
                m &= dsid == d
            x = 23.0 * (pt[m] - a)                      # exact for float32 inputs
            k = np.searchsorted(np.arange(1, 23) * float(b - a), x, side="right")
            spec[m] = 5 * k + np.floor(2.0 * eta[m]).astype(np.int64)
    group = ((event // 10) % NG).astype(np.uint8)
    half = group % 2
    run = np.zeros(len(pt), np.uint8)
    for d, r in RUN.items():
        run[dsid == d] = r
    return {"bin": code, "spec": spec, "flav": np.where(ok, flav, NONE).astype(np.uint8), "group": group, "flags": half | (run << 1)}


def integer_weights(h):
    """Section 4. h: integer histogram [6 flavours, NSPEC]. Returns int64 weights of the same shape."""
    h = np.asarray(h, dtype=object)
    light = [int(sum(h[f][k] for f in LIGHT)) for k in range(NSPEC)]
    nl = sum(light)
    w = np.full((6, NSPEC), WONE, np.int64)
    for f in (0, 1, 5):
        nj = int(sum(int(x) for x in h[f]))
        for k in range(NSPEC):
            j = int(h[f][k])
            w[f, k] = min(WCAP, WONE * light[k] * nj // (nl * j)) if j and nl else 0
    return w


# ---------------------------------------------------------------- section 5: exact counting, out of core

class Counter:
    """Jets of one process, sorted by score inside (flavour, bin, group). Answers 'how many jets, or how much integer weight,
    have score >= cut'. Above `limit` bytes the jets go to memory-mapped scratch files."""

    def __init__(self, nbins=1, groups=NG, weighted=False, scratch=None, parts=10, limit=1 << 28):
        self.nb, self.ng, self.weighted, self.parts, self.limit, self.scratch = nbins, groups, weighted, parts, limit, scratch
        self.dir, self.files, self.data, self.buf, self.size = None, {}, {}, [], 0

    def add(self, s, flav, b, group, w=None):
        """s: scores; b: bin index or NONE; w: integer weights."""
        keep = (b != NONE) & (flav != NONE)
        group = group[keep].astype(np.int32) if self.ng > 1 else 0
        x = (bits(s)[keep], flav[keep], b[keep].astype(np.int32) * self.ng + group, w[keep].astype(np.int64) if self.weighted else None)
        self.buf.append(x)
        self.size += len(x[0]) * (21 if self.weighted else 13)
        if self.size > self.limit:
            self._spill()

    def _spill(self):
        self.dir = self.dir or tempfile.mkdtemp(prefix="js2_", dir=self.scratch)
        for s, flav, key, w in self.buf:
            part = key % self.ng * self.parts // self.ng
            for f in np.unique(flav):
                for q in np.unique(part[flav == f]):
                    m = (flav == f) & (part == q)
                    for kind, a in (("s", s), ("k", key), ("w", w)):
                        if a is not None:
                            name = f"{f}_{q}_{kind}"
                            if name not in self.files:
                                self.files[name] = open(os.path.join(self.dir, name), "wb")
                            a[m].tofile(self.files[name])
        self.buf, self.size = [], 0

    def _store(self, f, s, k, w, path=None):
        o = np.lexsort((s, k))
        s, k = s[o], k[o]
        cum = np.concatenate(([0], np.cumsum(w[o]))) if self.weighted else None
        if path:
            s.tofile(path + "s")
            s = np.memmap(path + "s", np.int64, "r")
            if self.weighted:
                cum.tofile(path + "w")
                cum = np.memmap(path + "w", np.int64, "r")
        keys, first = np.unique(k, return_index=True)
        for key, a, e in zip(keys.tolist(), first.tolist(), first.tolist()[1:] + [len(k)]):
            self.data.setdefault((f, key // self.ng), []).append((key % self.ng, s[a:e], None if cum is None else cum[a:e + 1]))

    def finish(self):
        if self.dir is None:
            if self.buf:
                s, flav, k = (np.concatenate([x[i] for x in self.buf]) for i in range(3))
                w = np.concatenate([x[3] for x in self.buf]) if self.weighted else None
                for f in np.unique(flav).tolist():
                    m = flav == f
                    self._store(f, s[m], k[m], w[m] if self.weighted else None)
        else:
            self._spill()
            for h in self.files.values():
                h.close()
            for name in list(self.files):
                if name.endswith("_s"):
                    path = os.path.join(self.dir, name[:-1])
                    self._store(int(name.split("_")[0]), np.fromfile(path + "s", np.int64), np.fromfile(path + "k", np.int32),
                                np.fromfile(path + "w", np.int64) if self.weighted else None, path)
                    os.remove(path + "k")
        self.files, self.buf = {}, []
        return self

    def close(self):
        self.data = {}
        if self.dir:
            shutil.rmtree(self.dir, ignore_errors=True)

    def tagged(self, flavs, bins, cuts, weighted=False):
        """Integer counts [groups, len(cuts)] of jets with bits(score) >= cut."""
        cuts = np.asarray(cuts, np.int64)
        out = np.zeros((self.ng, len(cuts)), np.int64)
        for f in flavs:
            for b in bins:
                for g, s, cum in self.data.get((f, b), ()):
                    i = np.searchsorted(s, cuts, side="left")
                    out[g] += (cum[-1] - cum[i]) if weighted else len(s) - i
        return out

    def loo(self, flavs, bins, cuts, weighted=False):
        """cuts [L, Q] -> counts [L, Q]; row 0 uses all jets, row g+1 leaves out group g. L is 1 or groups + 1."""
        L, Q = cuts.shape
        c = self.tagged(flavs, bins, cuts.ravel(), weighted).reshape(self.ng, L, Q)
        t = c.sum(0)
        if L > 1:
            t[1:] -= c[np.arange(self.ng), np.arange(1, L)]
        return t

    def total(self, flavs, bins, weighted=False, L=None):
        return self.loo(flavs, bins, np.zeros((L or self.ng + 1, 1), np.int64), weighted)[:, 0]

    def largest_cut(self, flavs, bins, need, weighted=False):
        """Largest integer cut with count >= need, element by element; 0 where even the lowest cut gives less than need."""
        need = np.asarray(need, np.int64)
        lo, hi = np.zeros(need.shape, np.int64), np.full(need.shape, INF + 1, np.int64)
        while (hi - lo > 1).any():
            mid = lo + (hi - lo) // 2
            ok = self.loo(flavs, bins, mid, weighted) >= need
            lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
        return lo


INF = int(np.array([np.inf]).view(np.int64)[0])


def efficiency_cut(cnt, sig, bins, percents, weighted=False, L=None):
    """Cuts [L, Q]: largest score with 100 * tagged >= percent * all. None if a row has no signal."""
    w = cnt.total(sig, bins, weighted, L)
    if (w == 0).any():
        return None
    need = np.stack([(q * w + 99) // 100 for q in percents], 1)
    return cnt.largest_cut(sig, bins, need, weighted)


def e_targets(cnt, bins, weighted):
    """Section 6, step 1: tagged background (c, light) of the reference at its own 77% cut, for every row."""
    cut = efficiency_cut(cnt, B, bins, [77], weighted)
    if cut is None:
        return None
    return np.stack([cnt.loo(f, bins, cut, weighted)[:, 0] for f in (C, LIGHT)], 1)


def e_counts(cnt, bins, targets, weighted):
    """Section 6, steps 2 and 3: tagged b-jets at the two single-target cuts [L, 2] and all b-jets [L]."""
    out = []
    for i, f in enumerate((C, LIGHT)):
        need = targets[:, i:i + 1] + 1
        cut = cnt.largest_cut(f, bins, need, weighted)
        free = cnt.total(f, bins, weighted)[:, None] < need             # the target allows every background jet
        out.append(cnt.loo(B, bins, np.where(free, 0, cut + 1), weighted)[:, 0])
    return np.stack(out, 1), cnt.total(B, bins, weighted)


# ---------------------------------------------------------------- section 7: calibration

LAB = np.array([0, 1, 2, 2, 2, 3])


def log_ratios(p):
    q = np.maximum(np.asarray(p).astype(np.float64), FLOOR)
    l = np.log(q)
    return np.stack([l[:, 0] - l[:, 2], l[:, 1] - l[:, 2], l[:, 3] - l[:, 2]], 1)       # b, c, tau against light


def class_logp(x, th):
    """ln of the recalibrated probabilities in the order b, c, light, tau. th = (1/T, a_b, a_c, a_tau)."""
    z = np.zeros((len(x), 4))
    z[:, 0], z[:, 1], z[:, 3] = th[0] * x[:, 0] + th[1], th[0] * x[:, 1] + th[2], th[0] * x[:, 2] + th[3]
    m = z.max(1, keepdims=True)
    return z - m - np.log(np.exp(z - m).sum(1, keepdims=True))


BETA = (0.01, 100.0)
START = np.array([1.0, 0.0, 0.0, 0.0])         # no recalibration
KAPPA = 1e-6                  # section 7: strength of the pull towards START, so that the minimum is always unique


class FitError(RuntimeError):
    """The minimum of section 7 was not reached. There is no verdict then."""


def bounded_step(th, g, h):
    """Minimum of the quadratic model g.d + d.h.d/2 with beta + d[0] inside BETA. The model is convex and one variable is bounded: if the free
    minimum leaves the interval, beta goes to the bound it crosses and the other three parameters are solved again."""
    d = -np.linalg.solve(h, g)
    b = min(max(th[0] + d[0], BETA[0]), BETA[1]) - th[0]
    if b != d[0]:
        d = np.concatenate(([b], -np.linalg.solve(h[1:, 1:], g[1:] + b * h[1:, 0])))
    return d


def fit_constants(blocks, start, tol=1e-12):
    """Constants of both halves (section 7, step 1). Returns (constants, class counts), or None if a class is missing.

    Newton's method with a trust region. F is convex but almost piecewise linear for saturated probabilities, with nearly no curvature, so a plain
    Newton step can be far too long and point the wrong way. Here damp * scale is added to the Hessian, more after a step that keeps less than a
    quarter of the predicted gain and less after a good one. For a smooth convex function this converges from any start if the number of passes is not limited; here it
    is. Near the minimum the damping vanishes and the steps are Newton steps."""
    n, sq = np.zeros((2, 4), np.int64), np.zeros((2, 4))
    for p, y, g, h in blocks():
        np.add.at(n, (h, LAB[y]), 1)
        np.add.at(sq, (h, LAB[y]), (log_ratios(p) ** 2).sum(1))
    if (n == 0).any():
        return None

    scale = np.ones((2, 4))                                          # natural size of the curvature: mean square of x for beta, 1 for the offsets
    scale[:, 0] = np.maximum((sq / n).mean(1), 1e-12)

    def nll(ths):
        f, gr, he = np.zeros(2), np.zeros((2, 4)), np.zeros((2, 4, 4))
        for p, y, g, h in blocks():
            x, y = log_ratios(p), LAB[y]
            for k in (0, 1):
                m = h == k
                xm, ym = x[m], y[m]
                l = class_logp(xm, ths[k])
                w = 1.0 / (4.0 * n[k, ym])
                f[k] -= w @ l[np.arange(len(l)), ym]
                q = np.exp(l)[:, [0, 1, 3]]                          # d z / d(beta, a_b, a_c, a_tau): x_k for beta, 1 for its own a
                m1 = (q * xm).sum(1)
                o, i = np.exp(l), np.arange(len(l))                  # res = [y = class] - P. For the true class this is the sum of the other
                o[i, ym] = 0.0                                       # probabilities; 1 - P would lose digits when P is close to 1
                res = -o
                res[i, ym] = o.sum(1)
                res = res[:, [0, 1, 3]]                              # b, c, tau; light has z = 0
                gr[k, 0] -= w @ (res * xm).sum(1)
                gr[k, 1:] -= w @ res
                he[k, 0, 0] += w @ ((q * xm * xm).sum(1) - m1 * m1)
                c = w @ (q * (xm - m1[:, None]))
                he[k, 0, 1:] += c
                he[k, 1:, 0] += c
                he[k, 1:, 1:] += np.diag(w @ q) - (q * w[:, None]).T @ q
        d = ths - START
        return f + KAPPA / 2 * (d * d).sum(1), gr + KAPPA * d, he + KAPPA * np.eye(4)
    th = np.array(start, float)
    f, gr, he = nll(th)
    newton = lambda t, g, h: np.abs(bounded_step(t, g, h)).max()     # distance to the minimum, close to it
    left = np.array([newton(th[k], gr[k], he[k]) for k in (0, 1)])
    damp, stale = np.zeros(2), np.zeros(2, int)
    for _ in range(300):
        live = (left > tol) & (stale < 3)                            # each half stops on its own
        if not live.any():
            break
        step = np.stack([bounded_step(th[k], gr[k], he[k] + np.diag(damp[k] * scale[k])) if live[k] else np.zeros(4) for k in (0, 1)])
        new = th + step
        new[:, 0] = np.clip(new[:, 0], *BETA)
        r = nll(new)
        for k in np.flatnonzero(live):
            gain = -(gr[k] @ step[k] + step[k] @ he[k] @ step[k] / 2)         # predicted by the quadratic model
            q = newton(new[k], r[1][k], r[2][k])
            ratio = float(q < left[k]) if gain < 1e-12 else (f[k] - r[0][k]) / gain     # a gain below the rounding of F: the distance decides
            damp[k] = max(4 * damp[k], 1e-4) if ratio < 0.25 else damp[k] / 8 if ratio > 0.75 else damp[k]
            damp[k] = 0.0 if damp[k] < 1e-6 else damp[k]
            stale[k] = stale[k] + 1 if left[k] < 1e-8 and q > 0.5 * left[k] else 0      # near the minimum: count steps that no longer help
            if ratio > 0:
                th[k], f[k], gr[k], he[k], left[k] = new[k], r[0][k], r[1][k], r[2][k], q
    if (left > 1e-10).any():
        raise FitError(f"the calibration fit did not reach the minimum, remaining step {left.max():.1e}")
    return th, n


def calibrate(blocks):
    """blocks: callable giving (p, flav, group, half) of region-M jets. Returns NLL per row (before, after), ECE and constants."""
    start = [[1.0, 0, 0, 0]] * 2
    try:
        first = fit_constants(lambda: itertools.islice(blocks(), 10), start)  # a good start from a few blocks saves passes over all data
    except FitError:
        first = None
    fit = fit_constants(blocks, start if first is None else first[0])
    if fit is None:
        return None
    th, n = fit
    cnt, sums, ece = np.zeros((4, NG), np.int64), np.zeros((2, 4, NG)), np.zeros((2, 4, 20, 3))
    ntot = n.sum(0)
    for p, y, g, h in blocks():
        x, y, g = log_ratios(p), LAB[y], g.astype(np.int64)
        np.add.at(cnt, (y, g), 1)
        after = np.where((h == 0)[:, None], class_logp(x, th[1]), class_logp(x, th[0]))  # constants of the other half
        for v, l in enumerate((class_logp(x, (1.0, 0, 0, 0)), after)):
            np.add.at(sums[v], (y, g), -l[np.arange(len(l)), y])
            q, w = np.exp(l), 1.0 / (4.0 * ntot[y])
            for k in range(4):
                i = np.minimum(np.floor(20.0 * q[:, k]), 19).astype(int)
                for j, a in enumerate((w, w * q[:, k], w * (y == k))):
                    ece[v, k, :, j] += np.bincount(i, a, 20)
    out = {"constants": th.tolist()}
    for v, name in enumerate(("before", "after")):
        s, c = sums[v].sum(1), cnt.sum(1)
        out["nll_" + name] = [math.fsum(s / c) / 4] + [math.fsum((s - sums[v][:, g]) / (c - cnt[:, g])) / 4 for g in range(NG)]
        out["ece_" + name] = float(np.abs(ece[v, :, :, 1] - ece[v, :, :, 2]).sum() / 4)
    return out


# ---------------------------------------------------------------- section 8: errors and bounds

def jackknife(x):
    """x: 101 values, row 0 = all jets. Standard error from the 100 leave-one-group-out values."""
    v = [float(a) for a in x[1:]]
    m = math.fsum(v) / len(v)
    return math.sqrt((len(v) - 1) / len(v) * math.fsum((a - m) ** 2 for a in v))


def spread(v):
    if max(v) == min(v):                                          # exactly zero, whatever the rounding of the mean
        return 0.0
    m = math.fsum(v) / len(v)
    return math.sqrt(math.fsum((a - m) ** 2 for a in v) / (len(v) - 1))


def t95(nu):
    return float(special.ndtri(0.95)) if math.isinf(nu) else float(special.stdtrit(nu, 0.95))


def z_bonferroni(m):
    return -float(special.ndtri(0.05 / m))


def lower_bound(mean, stat, s, n, nu=None):
    """One-sided 95% lower bound. nu is given only for a single training."""
    var = s * s / n
    sig2 = stat * stat + var
    if nu is None:
        nu = math.inf if var == 0 else sig2 * sig2 * (n - 1) / (var * var)
    return mean - t95(nu) * math.sqrt(sig2), math.sqrt(sig2), nu


# ---------------------------------------------------------------- section 8: guard list

def merge_bins(bins, good):
    """bins: ascending list. good(list of bins) -> bool. Returns groups of bins, or [] if the whole process fails."""
    out, cur = [], []
    for b in reversed(bins):
        cur = [b] + cur
        if good(cur):
            out.insert(0, cur)
            cur = []
    while cur:
        if not out:
            return []
        cur = cur + out.pop(0)
        if good(cur):
            out.insert(0, cur)
            cur = []
    return out


REGION_GUARDS = [("b", q, k) for q in (70, 77, 85, 90) for k in ("c", "light")] + [("b", q, "tau") for q in (70, 77, 85)] \
    + [("c", q, k) for q in (20, 30, 50) for k in ("b", "light", "tau")]
BIN_GUARDS = [(q, k) for q in (70, 77) for k in ("c", "light")]


def exact_reaches(rows, small, mode, limit, m=None, plus=False, strict=False):
    """Section 9 with rational numbers and 60 digits: is mean - q * sigma >= limit? rows: per run 101 Fractions; small: Fractions.
    limit: callable (mpmath) -> number. m: number of guards (normal quantile, no run error) or None (Student t). plus: mean + q * sigma >= limit.
    strict: > instead of >=. Closer than 1e-45 counts as equal."""
    import mpmath as mp
    with mp.workdps(60):
        f = lambda x: mp.mpf(x.numerator) / x.denominator
        n = len(rows)
        mean = [sum(c) / n for c in zip(*rows)]
        g = mean[1:]
        a = sum(g) / len(g)
        stat = Fraction(len(g) - 1, len(g)) * sum((x - a) ** 2 for x in g)
        v, k = ([x[0] for x in rows], n) if mode == "seeds" else (small, 1) if mode == "single training" else ([], 1)
        s2 = Fraction(0)
        if v:
            b = sum(v) / len(v)
            s2 = sum((x - b) ** 2 for x in v) / (len(v) - 1)
        var = s2 / k
        sig2 = stat + var
        if m is not None:
            q = -mp.sqrt(2) * mp.erfinv(mp.mpf(1) / 10 / m - 1)
        elif mode == "seeds" and var == 0:
            q = mp.sqrt(2) * mp.erfinv(mp.mpf(9) / 10)
        else:
            nu = f(sig2 * sig2 * (n - 1) / (var * var)) if mode == "seeds" else mp.mpf(len(small) - 1)
            tail = lambda t: mp.betainc(nu / 2, mp.mpf(1) / 2, 0, nu / (nu + t * t), regularized=True) / 2 - mp.mpf(1) / 20
            q = mp.findroot(tail, t95(float(nu)), tol=1e-100) if sig2 else mp.mpf(0)
        d = f(mean[0]) + (1 if plus else -1) * q * mp.sqrt(f(sig2)) - limit(mp)
        return bool(d > mp.mpf(10) ** -45 if strict else d >= -mp.mpf(10) ** -45)
