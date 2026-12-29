"""Reference implementation of SCORING.md. Pure Python and numpy; no file access except the constants."""
import json, math, os
import numpy as np

C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reference', 'constants.json')))
T = [float(x) for x in C['true_nue_per_bin']]; TSUM = math.fsum(T); LEE = [float(x) for x in C['excess_weight_per_50MeV']]       # LEE: bins 0 to 15
N_FULL, W_FULL = C['inclusive_events_full'], float(C['inclusive_weight_full']); EXT_EVENTS = float(C['beam_off_events'])
DIRT, EXT, EXT_LOW = float(C['dirt']), float(C['beam_off_all']), float(C['beam_off_low'])
S_REF, T_REF, EFF_REF, FSYS = float(C['ref_excess']), float(C['ref_total']), float(C['ref_efficiency']), float(C['f'])
Z95 = 1.6448536269514722; TOL = 1e-9; NB = 81; LOW = 12; GROUPS = 100; ECUT = 600.0
BIN = [0 if j < 4 else 39 if j == 80 else j // 2 - 1 for j in range(NB)]                                                         # 50 MeV bin -> bin of T
LEVELS = {'L1': dict(M=.15, cosmic=3), 'L2': dict(M=.18, cosmic=3), 'L3': dict(M=.35, F=.7, cosmic=1, runs=3), 'L4': dict(M=.60, F=1.7, cosmic=1, runs=3, bound=True, stable=True)}          # bound: the lower bounds must reach M and F, not the values
SHIFTS = ('S1', 'S2', 'S3')


class Truth:
    """integer columns of truth.csv for one split, sorted by key"""
    def __init__(self, key, kind, cosmic, group, ebin, category=None):
        o = np.argsort(key); self.key, self.kind, self.cosmic, self.group, self.ebin = [np.asarray(x)[o] for x in (key, kind, cosmic, group, ebin)]
        self.category = np.zeros(len(o), 'i8') if category is None else np.asarray(category)[o]
        self.n_inc = int(((self.kind == 0) | (self.kind == 2)).sum()); self.n_cos = int((self.cosmic == 1).sum()); s = self.kind == 1
        self.n = np.bincount(self.group[s] * NB + self.ebin[s], minlength=GROUPS * NB).reshape(GROUPS, NB)
        if self.n_inc == 0 or self.n_cos == 0 or s.sum() == 0: raise ValueError('truth table without inclusive, cosmic-only or signal events')


def tally(truth, sel, low):
    """integer counts of a selection. sel: selected; low: selected and energy below 600 MeV"""
    s = truth.kind == 1; b = truth.kind == 0; c = truth.cosmic == 1; h = lambda m: np.bincount((truth.group * NB + truth.ebin)[s & m], minlength=GROUPS * NB).reshape(GROUPS, NB)
    return dict(n=truth.n, sel=h(sel), low=h(low), b=int((b & sel).sum()), b_low=int((b & low).sum()), c=int((c & sel).sum()), c_low=int((c & low).sum()), n_inc=truth.n_inc, n_cos=truth.n_cos)


def signal(n, sel, low):
    """n, sel, low: integer counts per 50 MeV bin -> efficiency, excess S, beam electron neutrinos N"""
    d = [0] * 40
    for j in range(NB): d[BIN[j]] += int(n[j])
    w = [t / x if x else 0. for t, x in zip(T, d)]
    eff = math.fsum(w[BIN[j]] * int(sel[j]) for j in range(NB)) / TSUM
    S = math.fsum(LEE[j] * w[BIN[j]] * int(low[j]) for j in range(LOW)); N = math.fsum(w[BIN[j]] * int(sel[j] if j < LOW else low[j]) for j in range(NB)); return eff, S, N


def combine(sig, b, b_low, c, c_low, n_inc, n_cos, f=FSYS):
    """b and b_low may be real numbers (upper limits)"""
    eff, S, N = sig; w, x = W_FULL * N_FULL / n_inc, EXT_EVENTS / n_cos; r = {}
    s = max(1., eff / EFF_REF); sig_n = eff * TSUM; tot = sig_n + w * b + (DIRT + EXT) * s + x * c
    r['purity'] = sig_n / tot; r['M'] = eff * r['purity']
    sl = max(1., S / S_REF); B = N + w * b_low + (DIRT + EXT_LOW) * sl + x * c_low; r['T_low'] = B
    r['F'] = S * S / (B + (f * B) ** 2) / (S_REF ** 2 / (T_REF + (f * T_REF) ** 2)); return r


def exposure(F):
    """the exposure, in units of Wire-Cell's, at which Wire-Cell itself would have this F; None if no exposure is enough"""
    g = FSYS ** 2 * T_REF; d = 1 + g - g * F; return F / d if d > 0 else None


def upper(n):
    """95% upper limit of a Poisson mean for n observed events: sum_{i<=n} exp(-u) u^i / i! = 0.05"""
    def p(u): return math.fsum(math.exp(-u + i * math.log(u) - math.lgamma(i + 1)) for i in range(n + 1))
    a, b = max(n, 1e-9) * 1., n + 10. + 6 * math.sqrt(n + 1.)
    for _ in range(200):
        m = (a + b) / 2
        if m in (a, b): break
        if p(m) > .05: a = m
        else: b = m
    return (a + b) / 2


def evaluate(t):
    """all results of one selection from its integer counts"""
    k = (t['n_inc'], t['n_cos']); tot = {x: t[x].sum(0) for x in ('n', 'sel', 'low')}; sig = signal(tot['n'], tot['sel'], tot['low']); b = (t['b'], t['b_low'], t['c'], t['c_low'])
    r = combine(sig, *b, *k); out = dict(efficiency=sig[0], purity=r['purity'], M=r['M'], F=r['F'], S=sig[1], N=sig[2], T_low=r['T_low'], b=t['b'], b_low=t['b_low'], c=t['c'], c_low=t['c_low'])
    for f in (0., .1): out[f'F_f{f:g}'] = combine(sig, *b, *k, f=f)['F']
    J = [signal(*[tot[x] - t[x][g] for x in ('n', 'sel', 'low')]) for g in range(GROUPS)]; J = [combine(s, *b, *k) for s in J]
    up = combine(sig, upper(t['b']), upper(t['b_low']), t['c'], t['c_low'], *k)
    for q in ('M', 'F'):
        v = [x[q] for x in J]; m = math.fsum(v) / GROUPS; out[f'sigma_{q}'] = math.sqrt((GROUPS - 1) / GROUPS * math.fsum((x - m) ** 2 for x in v))
        out[f'down_{q}'] = r[q] - up[q]; out[f'bound_{q}'] = r[q] - math.sqrt((Z95 * out[f'sigma_{q}']) ** 2 + out[f'down_{q}'] ** 2)
    out['exposure'] = exposure(r['F']); out['beam_off_per_cosmic'] = EXT_EVENTS / t['n_cos']; return out


def threshold(truth, score):
    """validation events only: the score of a signal event with the largest M computed with one extra background event; the highest one of equal results"""
    s, b, c = truth.kind == 1, truth.kind == 0, truth.cosmic == 1; cand = np.unique(score[s])[::-1]
    d = np.zeros(40); np.add.at(d, np.array(BIN)[truth.ebin[s]], 1); o = np.argsort(-score[s], kind='stable'); bins = np.array(BIN)[truth.ebin[s]][o]; at = np.searchsorted(-score[s][o], -cand, 'right')
    nb = np.searchsorted(np.sort(-score[b]), -cand, 'right'); nc = np.searchsorted(np.sort(-score[c]), -cand, 'right')
    k = [0] * 40; i = 0; out = []; W = [t / x if x else 0. for t, x in zip(T, d)]
    for q, t in enumerate(cand):
        while i < at[q]: k[bins[i]] += 1; i += 1
        eff = math.fsum(w * x for w, x in zip(W, k)) / TSUM; m = combine((eff, 0., 0.), int(nb[q]) + 1, 0, int(nc[q]), 0, truth.n_inc, truth.n_cos)['M']
        out.append(m)
    top = max(out) * (1 - 1e-12); return float(next(t for t, m in zip(cand, out) if m >= top))                                       # equal within rounding: the highest score


def sample_test(truth, sel):
    """same efficiency for electron neutrinos of the two samples; counts and z"""
    a, b = truth.kind == 1, truth.kind == 2; k1, n1, k2, n2 = int((sel & a).sum()), int(a.sum()), int((sel & b).sum()), int(b.sum())
    return dict(k1=k1, n1=n1, k2=k2, n2=n2, z=two_sample(k1, n1, k2, n2))


def two_sample(k1, n1, k2, n2):
    if n2 == 0 or k1 + k2 in (0, n1 + n2): return 0.
    p = (k1 + k2) / (n1 + n2); return (k1 / n1 - k2 / n2) / math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))


def score_run(val, test, pv, pt, shifts=None):
    """pv, pt: (score, energy) aligned with the truth tables; shifts: {'S1': (score, energy), ...}"""
    t = threshold(val, pv[0]); pick = lambda p: (p[0] >= t, (p[0] >= t) & (p[1] < ECUT)); sel, low = pick(pt); r = evaluate(tally(test, sel, low)); r['threshold'] = t; r['sample'] = sample_test(test, sel)
    r['validation'] = {k: v for k, v in evaluate(tally(val, *pick(pv))).items() if k in ('M', 'F', 'efficiency', 'purity', 'b', 'c')}
    r['selected_background'] = {n: int(((test.kind == 0) & sel & (test.category == i)).sum()) for i, n in enumerate(('', 'no deposit', 'vertex outside', 'neutral current', 'muon neutrino', 'other')) if i}
    if shifts:
        r['shifts'] = {}
        for k, p in shifts.items(): x = evaluate(tally(test, *pick(p))); r['shifts'][k] = {q: x[q] for q in ('M', 'F', 'c')}
    return r


def ge(x, limit): return x >= limit - TOL


def conditions(r, level):
    """conditions on one run"""
    L = LEVELS[level]; o = []; bound = L.get('bound', False)
    o.append(('M' if not bound else 'lower bound of M', ge(r['bound_M' if bound else 'M'], L['M']))); o.append(('cosmic gate', r['c'] <= L['cosmic'])); o.append(('sample test', abs(r['sample']['z']) <= 3 + TOL))
    if 'F' in L: o.append(('F' if not bound else 'lower bound of F', ge(r['bound_F' if bound else 'F'], L['F'])))
    if L.get('stable'):
        s = r.get('shifts') or {}
        for k in SHIFTS: o.append((f'stability {k}', k in s and ge(s[k]['M'], .95 * r['M']) and ge(s[k]['F'], .9 * r['F'])))
    return o


def level(runs):
    """one run: it must meet all conditions; three runs: at least two of them, each all conditions of the level and of the levels below"""
    got, why, good = None, [], [True] * len(runs)
    for L in LEVELS:
        miss = [[f'{L}, run {i + 1}: {n}' for n, ok in conditions(r, L) if not ok] for i, r in enumerate(runs)]; good = [g and not m for g, m in zip(good, miss)]
        if 'runs' in LEVELS[L] and len(runs) < LEVELS[L]['runs']: why = [f'{L}: three runs are needed']; break
        if sum(good) < (2 if len(runs) == 3 else 1): why = [x for m in miss for x in m] or [f'{L}: a lower level is not met']; break
        got = L
    return got, why


def headline(runs):
    """number of the run that stands for the submission: the only one, or the one with the middle M"""
    return sorted(range(len(runs)), key=lambda i: (runs[i]['M'], i))[len(runs) // 2]


def same_order(a, b):
    """True if two score lists order all events in the same way, ties included"""
    return np.array_equal(np.unique(a, return_inverse=True)[1], np.unique(b, return_inverse=True)[1])
