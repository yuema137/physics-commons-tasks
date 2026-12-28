"""Reference implementation of SCORING.md, sections 3 to 7. Pure functions; no file access."""
import math
from fractions import Fraction
import numpy as np

Z = 1.959963984540054          # normal quantile 0.975
Z95 = 1.644854                 # one-sided 95%
T95 = {2: 6.313752, 3: 2.919986, 4: 2.353363, 5: 2.131847, 6: 2.015048, 7: 1.943180, 8: 1.894579, 9: 1.859548, 10: 1.833113}
REPEAT = 0.05                  # a repeated training may be this much worse than the mean of the submitted runs
NCELL, NEFF, NGROUP, UNIT, TIE = 20, 60, 50, 2 ** 24, 1e-9
SHIFTS, REGIONS = ('scale', 'resolution', 'softjets'), ('low', 'middle', 'high')
WIDE, LONG, FILL = 240, 3, 80  # a joined bin above WIDE effective events, or of LONG or more cells, is cut at FILL events
THREE, TOP, SIG, MIXED = 0, 1, 2, 3
SHAPE, NSHAPE = 0.011, 5       # background shape: size of each of the 5 Legendre terms before the difference of the two models is added
DIFF = 0.19                    # share of the difference of the two background models that counts as uncertainty
RATE = 1.24                    # signal rate, factor for one standard deviation: b-tagging, trigger, luminosity, theory (SCORING.md, section 5)
REGION = 1.05                  # largest limit in a range of the four-jet mass, relative to the network reference, for L3 and L4
MAXIMUM = 1e6                  # no solution up to here: the limit counts as infinite
SHARE = 0.25                   # the test events are a quarter of the background sample that an analysis would use


class Refused(Exception):
    def __init__(self, rule, text): super().__init__(text); self.rule = rule


def isum(idx, w, n):
    """Exact integer sums of w and w*w per index. Every partial sum stays below 2^53, so binary64 sums are exact."""
    w = w.astype(np.int64); q = w * w
    a = np.bincount(idx, w.astype(np.float64), n); lo = np.bincount(idx, (q & 0xffffffff).astype(np.float64), n); hi = np.bincount(idx, (q >> 32).astype(np.float64), n)
    return [int(v) for v in a], [int(l) + (int(h) << 32) for l, h in zip(lo, hi)]


def thresholds(score, label, w):
    """Cell edges, falling: T_k is the largest signal score t with 20*S(score >= t) >= k*S."""
    m = label == SIG; u, inv = np.unique(score[m], return_inverse=True)
    s, _ = isum(inv, w[m], len(u)); s = s[::-1]; u = u[::-1]; tot = sum(s); out = []; c = 0; k = 1
    if tot <= 0: raise ValueError('no signal')
    for t, x in zip(u, s):
        c += x; hit = False
        while k < NCELL and NCELL * c >= k * tot: k += 1; hit = True
        if hit: out.append(t)
        if k == NCELL: break
    return np.array(out, score.dtype)


def cells(score, edges):
    """Cell number: 0 is the top cell (score >= edges[0]); the last one lies below all edges."""
    return len(edges) - np.searchsorted(edges[::-1], score, side='right')


def table(cell, label, w, n, kinds):
    return {k: isum(cell[label == k], w[label == k], n) for k in kinds}


def enough(S, B, V, need=None): return S > 0 and B > 0 and B * B >= (need or NEFF) * V


def factors(bkg):
    """T_j / Y_j for each background sample, times a common denominator. bkg: list of (W, V, total over all events)."""
    Y = [sum(W) for W, _, _ in bkg]
    return [T * math.prod(y for j, y in enumerate(Y) if j != i) for i, (_, _, T) in enumerate(bkg)]


def close(group, cur, S):
    """Cells left at the end: they join the last bin, but stay alone if they hold no signal."""
    if cur:
        if group and S > 0: group[-1] += cur
        else: group.append(cur)
    return group


def merge_scaled(sig, bkg):
    """As merge, but the totals over all events (last entry) are given and not taken from the bins."""
    Y = [y for *_, y in bkg]; return merge(sig, [b[:3] for b in bkg], [b[2] * math.prod(y for j, y in enumerate(Y) if j != i) for i, b in enumerate(bkg)])


def merge(sig, bkg, f=None):
    """Join bins from the top until S > 0, B > 0 and B^2 >= 60 V."""
    f = f or factors(bkg); group = []; cur = []; S = 0
    for c in range(len(sig)):
        cur.append(c); S = sum(sig[i] for i in cur)
        B = sum(g * sum(W[i] for i in cur) for g, (W, _, _) in zip(f, bkg)); V = sum(g * g * sum(q[i] for i in cur) for g, (_, q, _) in zip(f, bkg))
        if enough(S, B, V): group.append(cur); cur = []
    return close(group, cur, S)


def cut(score, label, w, f, start):
    """Walk down the events of one cell, starting from the sums (S, B, V) of the open bin, until the bin holds FILL effective events. Returns the edge, the sums and what is left."""
    o = np.argsort(-score, kind='stable'); x = score[o]; S, B, V = start; i = 0
    while i < len(o):
        t = x[i]
        while i < len(o) and x[i] == t:
            l, y = int(label[o[i]]), int(w[o[i]]); i += 1
            if l == SIG: S += y
            else: B += f[l] * y; V += f[l] * f[l] * y * y
        if enough(S, B, V, FILL): break
    return t, (S, B, V), o[i:]


def make_bins(score, label, w, totals):
    """Edges and bins from validation events (SCORING.md, section 4, steps 1 and 2). A bin is a list of cell numbers; every cut adds one edge and one cell."""
    first = thresholds(score, label, w); n = len(first) + 1; cell = cells(score, first); t = table(cell, label, w, n, (THREE, TOP, SIG))
    f = factors([(*t[THREE], totals[THREE]), (*t[TOP], totals[TOP])]); edges, group, cur, k = [], [], [], 0; S = B = V = 0
    for c in range(n):
        s, b, v = t[SIG][0][c], sum(g * t[j][0][c] for j, g in enumerate(f)), sum(g * g * t[j][1][c] for j, g in enumerate(f))
        if cur and enough(S + s, B + b, V + v) and (len(cur) + 1 >= LONG or (B + b) ** 2 > WIDE * (V + v)):
            m = cell == c; e, (S1, B1, V1), left = cut(score[m], label[m], w[m], f, (S, B, V))
            if len(left): s, b, v = S + s - S1, B + b - B1, V + v - V1; edges.append(e); group.append(cur + [k]); k += 1; cur = []; S = B = V = 0
        S, B, V = S + s, B + b, V + v; cur.append(k); k += 1
        if c < n - 1: edges.append(first[c])
        if enough(S, B, V): group.append(cur); cur = []; S = B = V = 0
    return np.array(edges, score.dtype), close(group, cur, S)


def limit(r):
    """Median expected 95% CLs upper limit with statistical uncertainties only. r: list of (s, b, v)."""
    p = [(s, b + v / b) for s, b, v in r if s > 0 and b > 0]
    if not p: return math.inf
    q = lambda m: 2 * math.fsum(m * s - b * math.log1p(m * s / b) for s, b in p) - Z * Z
    lo, hi = 0.0, 1.0
    while q(hi) < 0: lo, hi = hi, 2 * hi
    for _ in range(200):
        mid = (lo + hi) / 2
        if mid in (lo, hi): break
        if q(mid) < 0: lo = mid
        else: hi = mid
    return hi


def legendre(lo, hi):
    """Mean of the Legendre polynomials P_0 .. P_6 of 2x - 1 over lo <= x <= hi (value at the point if lo = hi); returns P_1 .. P_5."""
    def P(t):
        q = [1.0, t]
        for k in range(1, NSHAPE + 1): q.append(((2 * k + 1) * t * q[k] - k * q[k - 1]) / (k + 1))
        return q
    a, b = P(2 * lo - 1), P(2 * hi - 1)
    if hi <= lo: return a[1:NSHAPE + 1]
    return [((b[k + 1] - b[k - 1]) - (a[k + 1] - a[k - 1])) / ((2 * k + 1) * 2 * (hi - lo)) for k in range(1, NSHAPE + 1)]


def shape_terms(s, b, multijet, other):
    """Form and common size of the five shape terms. multijet, other: (yield, variance) per bin of the ranked and of the other multijet model."""
    tot = math.fsum(s); up = 0.0; hi = []; lo = []; C = []
    for x in s: hi.append(1 - up); up = up + x / tot; lo.append(max(0.0, 1 - up))
    lo[-1] = 0.0; P = [legendre(l, h) for l, h in zip(lo, hi)]
    for k in range(1, NSHAPE + 1):                             # c: coefficient of the relative difference of the two models; its own statistical variance is taken off
        t = [(2 * k + 1) * (h - l) * p[k - 1] / x for l, h, p, x in zip(lo, hi, P, b)]
        c = math.fsum(q * (o[0] - m[0]) for q, o, m in zip(t, other, multijet)); C.append(c * c - math.fsum(q * q * (o[1] + m[1]) for q, o, m in zip(t, other, multijet)))
    return P, math.sqrt(SHAPE ** 2 + DIFF ** 2 * max(0.0, math.fsum(C) / NSHAPE))


def in_order(sig, bkg, final):
    """The final bins in falling order of signal over background on the test events. sig: signal per cell; bkg: as for merge. Equal ratios keep the order of the scores; bins without background come last."""
    f = factors(bkg)
    def key(g): B = sum(x * sum(W[i] for i in g) for x, (W, _, _) in zip(f, bkg)); return (0, -Fraction(sum(sig[i] for i in g), B)) if B > 0 else (1, 0)
    return sorted(final, key=key)


def profile(e, n, J):
    """Minimum over t of 2 sum(L - n - n ln(L/n)) + sum(t^2), with L = e + n + J t; t[0], the background yield, has no penalty term. Convex; damped Newton steps. Returns the minimum and 2 sum((1 - n/L) e)."""
    t = np.zeros(J.shape[1]); pen = np.ones(len(t)); pen[0] = 0
    def f(t):
        d = (e + J @ t) / n
        return np.inf if d.min() <= -1 else 2 * math.fsum(n * (d - np.log1p(d))) + math.fsum(pen * t * t)
    v = f(t); last = 0
    for _ in range(100):
        L = n + e + J @ t; g = 2 * (J.T @ (1 - n / L)) + 2 * pen * t; H = 2 * (J.T * (n / L ** 2)) @ J + 2 * np.diag(pen); d = np.linalg.solve(H, g); dec = float(g @ d); step = 1.0
        if dec < 1e-8:                                         # near the minimum the function itself no longer shows progress: three full steps, so that the gradient converges
            t = t - d; v = f(t); last += 1
            if last == 3: break
            continue
        while step > 1e-9 and not f(t - step * d) <= v - 1e-4 * step * dec: step /= 2
        t = t - step * d; v = f(t)
    L = n + e + J @ t; return v, 2 * math.fsum((1 - n / L) * e)


def full_limit(b, off=()):
    """Limit with uncertainties, and the size of the shape terms. b: dict of lists per bin, in falling order of signal over background; off: names of sources left out (for studies)."""
    k = [i for i in range(len(b['b'])) if b['b'][i] > 0]; s = np.array([max(b['s'][i], 0.0) for i in k]); x = [b['b'][i] for i in k]; var = [b['v'][i] for i in k]
    if len(k) < 2 or s.sum() <= 0: return math.inf, SHAPE     # one bin: the free background yield takes up any signal
    n = np.array([p + q / p for p, q in zip(x, var)]); m = len(k); P, size = shape_terms(s, x, [b['multijet'][i] for i in k], [b['other'][i] for i in k]); cols = [n]
    if 'shape' not in off: cols += [n * np.array([p[j] for p in P]) * size for j in range(NSHAPE)]
    if 'sample' not in off: cols += list(np.diag([math.sqrt(SHARE * v) * q / p for v, q, p in zip(var, n, x)]))
    J = np.array(cols).T; rate = 0.0 if 'rate' in off else math.log(RATE)
    def F(r):                                                  # r: signal after the pull of the rate. The best pull is known: tau = rate/2 dq/d ln r
        q, d = profile(r * s, n, J); tau = rate * d / 2; return math.sqrt(q + tau * tau) - Z, tau
    lo, flo, r = 0.0, -Z, limit(list(zip(s, x, var)))
    while (y := F(r))[0] < 0:
        lo, flo, r = r, y[0], 1.3 * r
        if r > MAXIMUM: return math.inf, size
    hi, fhi, side = r, y[0], 0
    for _ in range(200):                                       # rising function: false position, Illinois variant
        if fhi == 0: break
        r = (lo * fhi - hi * flo) / (fhi - flo)
        if not lo < r < hi: r = (lo + hi) / 2
        y = F(r)
        if y[0] < 0: fhi /= 2 if side < 0 else 1; lo, flo, side = r, y[0], -1
        else: flo /= 2 if side > 0 else 1; hi, fhi, side = r, y[0], 1
        if abs(y[0]) < 1e-14 or hi - lo <= 1e-14 * hi: break
    return r * math.exp(rate * y[1]), size


def score_run(val, test, truth, shift=None):
    """One run. Returns for both backgrounds the limit with uncertainties, the limit with statistical errors only, the bins, and jackknife values."""
    T = truth['totals']; e, pre = make_bins(val, truth['val_label'], truth['val_weight'], T); n = len(e) + 1
    def grouped(score, lab, w, grp, labels):
        c = cells(score, e); return {k: isum(c[lab == k] * NGROUP + grp[lab == k], w[lab == k], n * NGROUP) for k in labels}
    full = grouped(test, truth['test_label'], truth['test_weight'], truth['test_group'], range(4)); moved = {}
    for i, q in enumerate(SHIFTS if shift is not None else ()):
        k = truth['shift_kind'] == i; c, lab, w = cells(shift[k], e), truth['shift_label'][k], truth['shift_weight'][k]; moved[q] = {j: isum(c[lab == j], w[lab == j], n)[0] for j in (TOP, SIG)}
    def pick(t, k, leave): return [[sum(t[k][j][c * NGROUP + g] for g in range(NGROUP) if g != leave) for c in range(n)] for j in (0, 1)]
    def pool(a, group): return [sum(a[i] for i in g) for g in group]
    out = {'edges': [float(x) for x in e]}; views = [{k: pick(full, k, g) for k in range(4)} for g in [None, *range(NGROUP)]]
    for name, mj, alt in (('primary', THREE, MIXED), ('mixed', MIXED, THREE)):
        a = views[0]; group = merge(pool(a[SIG][0], pre), [(pool(a[mj][0], pre), pool(a[mj][1], pre), T[mj]), (pool(a[TOP][0], pre), pool(a[TOP][1], pre), T[TOP])]); final = [[c for i in g for c in pre[i]] for g in group]; final = in_order(a[SIG][0], [(*a[mj], T[mj]), (*a[TOP], T[TOP])], final); r = []; first = None
        for a in views:
            Y = {k: sum(a[k][0]) for k in range(4)}; S = Y[SIG]; one = lambda w, k, Y=Y: [x * T[k] / Y[k] / UNIT if Y[k] else 0.0 for x in pool(w, final)]; two = lambda k: list(zip(one(a[k][0], k), [x * T[k] * T[k] / (Y[k] * Y[k]) / (UNIT * UNIT) if Y[k] else 0.0 for x in pool(a[k][1], final)]))
            M, A, tt = two(mj), two(alt), two(TOP); s = one(a[SIG][0], SIG) if S > 0 else [0.0] * len(final); b = {'s': s, 'b': [p[0] + q[0] for p, q in zip(M, tt)], 'v': [p[1] + q[1] for p, q in zip(M, tt)], 'multijet': M, 'other': A}
            r.append(b); first = first or (one, S)
        lim = [full_limit(b) for b in r]; b = r[0]; tab = lambda b: list(zip(b['s'], b['b'], b['v']))
        changed = {}; one, S = first
        for q, t in moved.items():                             # frozen model, changed simulation: the shifted events in place of the nominal ones, same denominators
            changed[q] = full_limit({**b, 's': one(t[SIG], SIG) if S > 0 else b['s'], 'b': [p[0] + x for p, x in zip(b['multijet'], one(t[TOP], TOP))]})[0]
        out[name] = {'limit': lim[0][0], 'changed': changed, 'limit_stat': limit(tab(b)), 'cells': final, 'signal': b['s'], 'background': b['b'], 'variance': b['v'], 'shape_size': lim[0][1], 'jackknife': [x[0] for x in lim[1:]], 'jackknife_stat': [limit(tab(x)) for x in r[1:]], 'table': b}
    # statistics-only limit in three ranges of the four-jet mass: same edges, joined again on the events of the range, yields at full luminosity
    c = cells(test, e); lab, w = truth['test_label'], truth['test_weight']; Y = {k: sum(isum(np.zeros(int((lab == k).sum()), int), w[lab == k], 1)[0]) for k in range(4)}
    for name, mj in (('primary', THREE), ('mixed', MIXED)):
        out[name]['regions'] = {}
        for i, q in enumerate(REGIONS):
            m = truth['test_region'] == i; t = {k: [pool(x, pre) for x in isum(c[m & (lab == k)], w[m & (lab == k)], n)] for k in (SIG, mj, TOP)}
            f = {k: T[k] / Y[k] if Y[k] else 0.0 for k in t}; group = merge_scaled(t[SIG][0], [(*t[mj], T[mj], Y[mj]), (*t[TOP], T[TOP], Y[TOP])])
            out[name]['regions'][q] = limit([(sum(t[SIG][0][i] for i in g) * f[SIG] / UNIT, sum(f[k] * sum(t[k][0][i] for i in g) for k in (mj, TOP)) / UNIT, sum(f[k] ** 2 * sum(t[k][1][i] for i in g) for k in (mj, TOP)) / UNIT ** 2) for g in group])
    return out


def repeat(x, new, level=math.inf):
    """Compare a training repeated with a new seed (limit new) with the limits x of the submitted runs. level: limit of the level that the submission would get; the new run must reach it as well."""
    m = math.fsum(x) / len(x); return {'limit': new, 'change': new / m - 1, 'accepted': new <= m * (1 + REPEAT) and new <= level * (1 + TIE)}


def data_equivalent(a, points):
    """How many times the data of the network reference this limit is worth: straight lines in log-log through the points (factor, limit) of levels.json. None outside of them."""
    for (f, x), (g, y) in zip(points, points[1:]):
        if y <= a <= x: return f * (g / f) ** (math.log(a / x) / math.log(y / x))
    return None


def combine(runs, levels):
    """Means, errors, bound and level (SCORING.md, sections 6 and 7). None: not defined, because there is one run only or a limit is infinite."""
    n = len(runs); res = {}; mean = lambda x: math.fsum(x) / len(x)
    def error(key, name): j = [mean([r[name][key][g] for r in runs]) for g in range(NGROUP)]; m = mean(j); return None if math.isinf(m) else math.sqrt((NGROUP - 1) / NGROUP * math.fsum((v - m) ** 2 for v in j))
    for name in ('primary', 'mixed'):
        x = [r[name]['limit'] for r in runs]; m = mean(x); stat = error('jackknife', name); s = math.sqrt(math.fsum((v - m) ** 2 for v in x) / (n - 1)) if n > 1 and m < math.inf else None
        up = m + math.sqrt((Z95 * stat) ** 2 + (T95[min(n, 10)] * s) ** 2 / n) if None not in (s, stat) else None
        res[name] = {'runs': x, 'mean': m, 'stat': stat, 'seed_sd': s, 'upper95': up, 'stat_only': mean([r[name]['limit_stat'] for r in runs]), 'stat_only_error': error('jackknife_stat', name),
                     'changed': {q: mean([r[name]['changed'][q] for r in runs]) for q in SHIFTS}, 'regions': {q: mean([r[name]['regions'][q] for r in runs]) for q in REGIONS}}
    pr = res['primary']; A, M = pr['mean'], res['mixed']['mean']; ref, net = levels['reference'], levels['network']
    g3, gm = 1 - A / ref['primary'], 1 - M / ref['mixed']; res['gain_primary'], res['gain_mixed'] = g3, gm; res['transfer'] = g3 <= 0 or gm >= g3 / 2
    h3, hm = 1 - A / net['primary'], 1 - M / net['mixed']; res['transfer_network'] = h3 <= 0 or hm >= h3 / 2
    res['frozen'] = h3 <= 0 or all(1 - pr['changed'][q] / net['changed'][q] >= h3 / 2 for q in SHIFTS)
    res['all_regions'] = all(pr['regions'][q] <= REGION * net['regions'][q] for q in REGIONS)
    le = lambda v, L: v is not None and v <= L * (1 + TIE)
    mile, why = None, []
    if n != 3: why.append('not exactly 3 runs: no level')
    elif not le(A, levels['entry']): why.append('mean limit above the entry value')
    else:
        mile = 'Entry'
        if not res['transfer']: why.append('gain does not carry over to the mixed sample: no level above Entry')
        elif le(A, levels['L1']):
            mile = 'L1'
            if le(A, levels['L2']):
                mile = 'L2'
                if le(pr['upper95'], levels['L3']):
                    if not res['transfer_network']: why.append('gain over the network reference does not carry over to the mixed sample: no L3 or L4')
                    if not res['frozen']: why.append('gain over the network reference does not hold under changed conditions: no L3 or L4')
                    if not res['all_regions']: why.append('worse than the network reference in a range of the four-jet mass: no L3 or L4')
                    if not why: mile = 'L4' if le(pr['upper95'], levels['L4']) else 'L3'
    res['milestone'], res['reasons'] = mile, why
    return res
