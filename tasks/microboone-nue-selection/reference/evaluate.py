"""evaluate.py LABELS.csv NAME=val.csv ...   validation events only.
M without the penalty for cosmic-only events; those are counted separately. The threshold comes from one half of the subrun groups and is used on the other half, so it is not chosen on the events that it is judged on.
Errors: 400 bootstrap repeats over the 100 subrun groups, thresholds fixed. F and the low-energy efficiency use the same selection."""
import sys, json, os
import numpy as np
sys.path.insert(0, os.environ['PKG']); import scoring as sc
R = [l.split(',') for l in open(sys.argv[1]).read().split('\n')[1:-1]]; R = [r for r in R if r[1] == '1']; key = np.array([int(r[0], 16) for r in R], 'u8'); A = np.array([[int(x) for x in r[1:]] for r in R]); o = np.argsort(key); key, A = key[o], A[o]
T = sc.Truth(key, A[:, 1], A[:, 2], A[:, 3], A[:, 4], A[:, 5]); TK = np.array(sc.T); LOWB = np.arange(4, 12)
def ev(t, sel, low, cosmic=False):
    c = sc.tally(t, sel, low)
    if not cosmic: c['c'] = c['c_low'] = 0
    return c
def part(mask): return sc.Truth(T.key[mask], T.kind[mask], T.cosmic[mask], T.group[mask], T.ebin[mask], T.category[mask])
def thr(t, s):
    """largest M with one extra background event, as in scoring.threshold, without the penalty"""
    cand = np.unique(s[t.kind == 1])[::-1]; cand = cand[::max(1, len(cand) // 400)]; best = (-1, None); bg = np.sort(-s[t.kind == 0]); d = np.zeros(40); np.add.at(d, np.array(sc.BIN)[t.ebin[t.kind == 1]], 1); w = np.where(d > 0, TK / np.maximum(d, 1), 0)[np.array(sc.BIN)[t.ebin[t.kind == 1]]]; ss = s[t.kind == 1]; r = np.argsort(-ss); cw = np.r_[0, np.cumsum(w[r])] / TK.sum()
    for x in cand:
        eff = cw[np.searchsorted(-ss[r], -x, 'right')]; nb = np.searchsorted(bg, -x, 'right') + 1; m = sc.combine((eff, 0., 0.), int(nb), 0, 0, 0, t.n_inc, t.n_cos)['M']
        if m > best[0]: best = (m, x)
    return best[1]
def loweff(c):
    n, k = c['n'].sum(0), c['sel'].sum(0); w = TK; e = 0; W = 0
    for j in LOWB: g = max(sum(n[i] for i in range(81) if sc.BIN[i] == sc.BIN[j]), 1); e += w[sc.BIN[j]] / g * k[j]; W += w[sc.BIN[j]] / g * n[j]
    return e / W
def full(c):
    k = (c['n_inc'], c['n_cos']); s = sc.signal(c['n'].sum(0), c['sel'].sum(0), c['low'].sum(0)); r = sc.combine(s, c['b'], c['b_low'], c['c'], c['c_low'], *k); return dict(M=r['M'], F=r['F'], eff=s[0], pur=r['purity'], low=loweff(c))
def add(a, b): return {k: a[k] + b[k] for k in a}
half = T.group < 50; out = {}
for arg in sys.argv[2:]:
    name, fn = arg.split('='); fn, _, nom = fn.partition('@'); Z = [l.split(',') for l in open(fn).read().split('\n')[1:-1]]; k = np.array([int(z[0], 16) for z in Z], 'u8'); q = np.argsort(k); assert np.array_equal(k[q], T.key), 'events differ'; s = np.array([float(z[1]) for z in Z])[q]; E = np.array([float(z[2]) for z in Z])[q]
    s0 = s
    if nom: z0 = {l[:16]: float(l.split(',')[1]) for l in open(nom).read().split('\n')[1:-1]}; s0 = np.array([z0['%016x' % x] for x in key.tolist()])                    # shifted copy: thresholds from the normal one
    ts = [thr(part(m), s0[m]) for m in (half, ~half)]; sel = np.where(half, s >= ts[1], s >= ts[0]); low = sel & (E < 600); c = ev(T, sel, low); r = full(c); g = T.group; rng = np.random.default_rng(0); bb = np.bincount(g[(T.kind == 0) & sel], minlength=100); bl = np.bincount(g[(T.kind == 0) & low], minlength=100); ni = np.bincount(g[(T.kind == 0) | (T.kind == 2)], minlength=100); B = []
    for _ in range(400): u = np.bincount(rng.integers(0, 100, 100), minlength=100); B.append(full(dict(n=c['n'] * u[:, None], sel=c['sel'] * u[:, None], low=c['low'] * u[:, None], b=int(bb @ u), b_low=int(bl @ u), c=0, c_low=0, n_inc=int(ni @ u), n_cos=c['n_cos'])))
    sd = {k: float(np.std([x[k] for x in B])) for k in r}; cat = np.bincount(T.category[(T.kind == 0) & sel], minlength=6)[1:].tolist(); k1, n1, k2, n2 = [int(x) for x in ((sel & (T.kind == 1)).sum(), (T.kind == 1).sum(), (sel & (T.kind == 2)).sum(), (T.kind == 2).sum())]; pos = (T.kind == 1); lt = np.median(E[pos] / (T.ebin[pos] * 50 + 25)); nc = int(((T.cosmic == 1) & sel).sum())
    best = max((full(ev(T, s >= x, (s >= x) & (E < 600)))['M']) for x in np.unique(s[pos])[::-1][::max(1, pos.sum() // 300)][:-1])
    out[name] = dict({k: [round(float(r[k]), 4), round(sd[k], 4)] for k in r}, background_events=int(c['b']), background_low=int(c['b_low']), by_category=cat, cosmic_only_selected=nc, cosmic_only=int(T.n_cos), M_if_threshold_chosen_on_all=round(float(best), 4), sample_test_z=round(sc.two_sample(k1, n1, k2, n2), 2), inclusive_nue=[k2, n2], energy_ratio_median=round(float(lt), 3))
    print(name, json.dumps(out[name]), flush=True)
json.dump(out, open('results.json', 'w'), indent=1) if False else None
