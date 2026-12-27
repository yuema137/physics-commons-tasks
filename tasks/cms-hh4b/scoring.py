"""Reference implementation of SCORING.md, sections 3 to 7. Pure functions; no file access."""
import math
import numpy as np

Z = 1.959963984540054          # normal quantile 0.975
Z95 = 1.644854                 # one-sided 95%
T95 = {2: 6.313752, 3: 2.919986, 4: 2.353363, 5: 2.131847, 6: 2.015048, 7: 1.943180, 8: 1.894579, 9: 1.859548, 10: 1.833113}
REPEAT = 0.03                  # a repeated training may be this much worse than the mean of the submitted runs
NCELL, NEFF, NGROUP, UNIT, TIE = 20, 60, 50, 2 ** 24, 1e-9
WIDE, LONG, FILL = 240, 3, 80  # a joined bin above WIDE effective events, or of LONG or more cells, is cut at FILL events
THREE, TOP, SIG, MIXED = 0, 1, 2, 3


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


def merge(sig, bkg):
    """Join bins from the top until S > 0, B > 0 and B^2 >= 60 V."""
    f = factors(bkg); group = []; cur = []; S = 0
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


def yields(sig, bkg, tot_sig, group):
    """Expected events per bin at full luminosity: s, b (without correction), v (variance of b)."""
    S = sum(sig); r = []
    for g in group:
        s = sum(sig[i] for i in g) * tot_sig / S / UNIT if S > 0 else 0.0; b = v = 0.0
        for W, q, T in bkg:
            y = sum(W)
            if y > 0: b += sum(W[i] for i in g) * T / y / UNIT; v += sum(q[i] for i in g) * T * T / (y * y) / (UNIT * UNIT)
        r.append((s, b, v))
    return r


def limit(r, flat=0.0):
    """Median expected 95% CLs upper limit. flat > 0: relative background error per bin, Gaussian form."""
    p = [(s, b + v / b) for s, b, v in r if s > 0 and b > 0]
    if not p: return math.inf
    if flat: return Z / math.sqrt(math.fsum(s * s / (b + (flat * b) ** 2) for s, b in p))
    q = lambda m: 2 * math.fsum(m * s - b * math.log1p(m * s / b) for s, b in p) - Z * Z
    lo, hi = 0.0, 1.0
    while q(hi) < 0: lo, hi = hi, 2 * hi
    for _ in range(200):
        mid = (lo + hi) / 2
        if mid in (lo, hi): break
        if q(mid) < 0: lo = mid
        else: hi = mid
    return hi


def score_run(val, test, truth):
    """One run. Returns the limits on both backgrounds, bins, and jackknife limits."""
    T = truth['totals']; e, pre = make_bins(val, truth['val_label'], truth['val_weight'], T); n = len(e) + 1
    cell = cells(test, e); lab, w, grp = truth['test_label'], truth['test_weight'], truth['test_group']
    full = {k: isum(cell[lab == k] * NGROUP + grp[lab == k], w[lab == k], n * NGROUP) for k in range(4)}
    def pick(k, leave=None):
        return [[sum(full[k][j][c * NGROUP + g] for g in range(NGROUP) if g != leave) for c in range(n)] for j in (0, 1)]
    def pool(a, group): return [sum(a[i] for i in g) for g in group]
    out = {'edges': [float(x) for x in e]}; allv = {k: pick(k) for k in range(4)}; sub = [{k: pick(k, g) for k in range(4)} for g in range(NGROUP)]
    for name, mj in (('primary', THREE), ('mixed', MIXED)):
        def parts(a): return pool(a[SIG][0], pre), [(pool(a[mj][0], pre), pool(a[mj][1], pre), T[mj]), (pool(a[TOP][0], pre), pool(a[TOP][1], pre), T[TOP])]
        sig, bkg = parts(allv); group = merge(sig, bkg); r = yields(sig, bkg, T[SIG], group)
        jk = []
        for a in sub: sj, bj = parts(a); jk.append(limit(yields(sj, bj, T[SIG], group)))
        out[name] = {'limit': limit(r), 'limit_flat5': limit(r, 0.05), 'cells': [[c for i in g for c in pre[i]] for g in group],
                     'signal': [x[0] for x in r], 'background': [x[1] for x in r], 'variance': [x[2] for x in r], 'jackknife': jk}
    return out


def repeat(x, new):
    """Compare a training repeated with a new seed (limit new) with the limits x of the submitted runs. True: no further repetition is needed."""
    n = len(x); m = math.fsum(x) / n; s = math.sqrt(math.fsum((v - m) ** 2 for v in x) / (n - 1)); within, scatter = new <= m * (1 + REPEAT), abs(new - m) <= 5 * s
    return {'limit': new, 'change': new / m - 1, 'within_tolerance': within, 'fits_scatter': scatter, 'accepted': within and scatter}


def data_equivalent(a, levels):
    """How many times the data of the network reference this limit is worth, with statistical errors only: (A_net / A)^2."""
    return (levels['network']['primary'] / a) ** 2


def combine(runs, levels):
    """Means, errors, bound and level (SCORING.md, sections 6 and 7)."""
    n = len(runs); res = {}
    for name in ('primary', 'mixed'):
        x = [r[name]['limit'] for r in runs]; m = math.fsum(x) / n
        j = [math.fsum(r[name]['jackknife'][g] for r in runs) / n for g in range(NGROUP)]; jm = math.fsum(j) / NGROUP
        stat = math.sqrt((NGROUP - 1) / NGROUP * math.fsum((v - jm) ** 2 for v in j)); s = math.sqrt(math.fsum((v - m) ** 2 for v in x) / (n - 1)) if n > 1 else None
        up = m + math.sqrt((Z95 * stat) ** 2 + (T95[min(n, 10)] * s) ** 2 / n) if n > 1 else None
        res[name] = {'runs': x, 'mean': m, 'stat': stat, 'seed_sd': s, 'upper95': up}
    A, M = res['primary']['mean'], res['mixed']['mean']; ref = levels['reference']
    g3, gm = 1 - A / ref['primary'], 1 - M / ref['mixed']; res['gain_primary'], res['gain_mixed'] = g3, gm; res['transfer'] = g3 <= 0 or gm >= g3 / 2
    net = levels['network']; h3, hm = 1 - A / net['primary'], 1 - M / net['mixed']; res['transfer_network'] = h3 <= 0 or hm >= h3 / 2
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
                if le(res['primary']['upper95'], levels['L3']):
                    if res['transfer_network']: mile = 'L4' if le(res['primary']['upper95'], levels['L4']) else 'L3'
                    else: why.append('gain over the network reference does not carry over to the mixed sample: no L3 or L4')
    res['milestone'], res['reasons'] = mile, why
    return res
