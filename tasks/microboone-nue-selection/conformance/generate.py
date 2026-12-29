"""Makes conformance/vectors.json with the reference implementation. All cases follow from fixed integer sequences; no random generator of a library is used."""
import json, os, struct, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import numpy as np
import prepare, scoring as sc
from compute import pred, run_case, run_counts, run_levels, tables

X = 88172645463325252
def rnd(n):                                                          # xorshift64, value modulo n
    global X
    X ^= (X << 13) & 0xffffffffffffffff; X ^= X >> 7; X ^= (X << 17) & 0xffffffffffffffff; return X % n
def f32(x): return struct.unpack('<f', struct.pack('<f', x))[0]
def step(x, k): i = struct.unpack('<i', struct.pack('<f', x))[0]; return struct.unpack('<f', struct.pack('<i', i + k))[0]


def hashes():
    o = []
    for e in [(4952, 0, 1), (7770, 999, 49999), (1, 2, 3)] + [(4952 + rnd(2900), rnd(600), rnd(50000)) for _ in range(40)] + [(r, 5, 6) for r in range(5000, 5060)]: o.append(dict(run=e[0], subrun=e[1], event=e[2], key='%016x' % prepare.key_of(*e), split=prepare.split_of_run(e[0]), group=prepare.group_of(*e[:2])))
    return o


class FakeH5(dict):
    """a small stand-in for an opened public file with one event"""


def truths():
    base = dict(sample='inclusive', is_cc=1, nu_pdg=12, nu_energy=1.0, nu_vtx=[100., 0., 500.], n_deposits=10, flashes=[100.]); o = []; mid = [100., 0., 500.]
    V = [dict(), dict(sample='nue'), dict(nu_pdg=-12), dict(nu_pdg=14), dict(is_cc=0), dict(sample='nue', is_cc=0), dict(nu_pdg=14, is_cc=0), dict(nu_pdg=16), dict(nu_pdg=-14), dict(sample='nue', nu_pdg=14)]
    for i, e in [(0, 3.), (0, 253.35), (1, 113.5), (1, -113.5), (2, 3.), (2, 1033.8)]:
        for k in (-1, 0, 1): v = list(mid); v[i] = step(f32(e), k); V += [dict(sample='nue', nu_vtx=v), dict(nu_pdg=14, nu_vtx=v)]
    for e in (.05, .2, .25, .3, .6, .8, 1., 3.95, 4., 9.):
        for k in (-1, 0, 1): V.append(dict(sample='nue', nu_energy=step(f32(e), k)))
    for d in (0, 1):
        for fl in ([], [50.], [step(50., 1)], [10., 60.], [30., 30.]): V += [dict(nu_pdg=14, n_deposits=d, flashes=fl), dict(nu_pdg=14, n_deposits=d, flashes=fl, nu_vtx=[300., 0., 500.]), dict(sample='nue', n_deposits=d, flashes=fl), dict(n_deposits=d, flashes=fl)]
    for v in V:
        c = {**base, **v}; c['nu_energy'] = f32(c['nu_energy']); c['nu_vtx'] = [f32(x) for x in c['nu_vtx']]; n = np.array
        h = {'event_table/event_id': n([[1, 2, 3]]), 'event_table/is_cc': n([[c['is_cc']]]), 'event_table/nu_pdg': n([[c['nu_pdg']]]), 'event_table/nu_vtx': n([c['nu_vtx']], 'f4'), 'event_table/nu_energy': n([[c['nu_energy']]], 'f4'),
             'edep_table/event_id.seq_cnt': n([[0, c['n_deposits']]] if c['n_deposits'] else np.zeros((0, 2), int)), 'opflash_table/event_id.seq_cnt': n([[0, len(c['flashes'])]] if c['flashes'] else np.zeros((0, 2), int)), 'opflash_table/totalpe': n(c['flashes'], 'f4').reshape(-1, 1)}
        r = prepare.truth_rows(h, c['sample'])[0]; o.append({**c, 'kind': int(r[2]), 'cosmic': int(r[3]), 'ebin': int(r[5]), 'category': int(r[6])})
    return o


def table(n, sig=45, cos=6, k2=4, k3=2, lowbins=True):
    """n events of each of the splits validation and test"""
    o = []
    for s in (0, 1, 2):
        for i in range(n if s else 3):
            u = rnd(100); kind = 1 if u < sig else 2 if u < sig + k2 else 3 if u < sig + k2 + k3 else 0; c = int(kind == 0 and rnd(100) < cos * 3)
            e = rnd(81) if rnd(3) == 0 else 4 + rnd(30 if lowbins else 60); o.append([(rnd(1 << 62) * 4 + i) % (1 << 64), s, kind, c, rnd(100), e, 0 if kind else 1 if c else 1 + rnd(5)])
    if not any(r[3] and r[1] == 1 for r in o): o[3 + 0][2:4] = [0, 1]
    if not any(r[3] and r[1] == 2 for r in o): o[3 + n][2:4] = [0, 1]
    return sorted(o)


def dec(x): return repr(float(x))


def predict(t, s, power, ties=0, spread=20, bias=100, cosmic_bad=False):
    o = []
    for k, sp, kind, c, g, e, cat in t:
        if sp != s: continue
        v = rnd(1000) / 100. + (power if kind in (1, 2) else 0) - (0 if cosmic_bad else 3 * c)
        if ties: v = float(int(v * ties)) / ties
        o.append(['%016x' % k, dec(v), dec(max(1, (50 * e + 25) * (bias + rnd(2 * spread + 1) - spread) / 100.))])
    return o


def equal_maxima(add, cases):
    """W_full for which two thresholds give the same M: exactly at the crossing, and with the lower threshold better by 1e-13 and by 1e-10"""
    done = 0
    while done < 2:
        t = table(120); pv, pt = predict(t, 1, 5, 1), predict(t, 2, 5, 1); v = tables([','.join(['%016x' % r[0]] + [str(x) for x in r[1:]]) for r in t])[0]; s = pred([','.join(r) for r in pv], v)[0]; keep = sc.W_FULL, sc.EXT_EVENTS; sc.EXT_EVENTS = 800.
        def th(w): sc.W_FULL = w; return sc.threshold(v, s)
        def m(q):
            sel = s >= q; k = sc.tally(v, sel, sel); return sc.combine(sc.signal(k['n'].sum(0), k['sel'].sum(0), k['low'].sum(0)), k['b'] + 1, 0, k['c'], 0, k['n_inc'], k['n_cos'])['M']
        def diff(w): sc.W_FULL = w; return m(lo) / m(hi) - 1                                                                             # > 0: the lower threshold is better
        a, b = 1e-5, 1e-2; lo, hi = th(a), th(b)
        while lo != hi and a < b:                                                                                                        # neighbours in the sequence of best thresholds
            c = (a + b) / 2
            if c in (a, b): break
            q = th(c)
            if q == lo: a = c
            else: b, hi = c, q
        W = []
        if hi > lo:
            for goal in (0., 1e-13, 1e-10):
                x, y = a * .5, b * 2
                for _ in range(200):
                    c = (x + y) / 2
                    if diff(c) > goal: x = c
                    else: y = c
                W.append(repr(y))
        sc.W_FULL, sc.EXT_EVENTS = keep
        if W:
            for w in W: add(t, pv, pt); cases[-1]['W_full'] = w
            done += 1


def edges(add, cases):
    """limits missed by 5e-10 (still met) and by 5e-9 (not met); scores just below the threshold (not selected)"""
    def quick(v, s, w, q, x):                                                                                                            # M of the test split only
        sc.EXT_EVENTS = x; z = q >= sc.threshold(v, s); k = sc.tally(w, z, z); return sc.combine(sc.signal(k['n'].sum(0), k['sel'].sum(0), k['low'].sum(0)), k['b'], 0, k['c'], 0, k['n_inc'], k['n_cos'])['M']
    for lim in (.15, .25):
        found = []
        while len(found) < 2:                                                                                                            # X decides; no cosmic-only event of the validation split is selected, so X does not move the threshold
            t = table(300, sig=60); cosmic = {'%016x' % r[0] for r in t if r[3]}; pv, pt = [[k, '-50' if k in cosmic else a, e] for k, a, e in predict(t, 1, 9)], predict(t, 2, 9, cosmic_bad=True); add(t, pv, pt); base = cases.pop(); found = []
            for miss in (5e-10, 5e-9):
                c = dict(base); x, y = 0., 80000.
                v, w = tables(c['truth']); s, q = pred(c['val'], v)[0], pred(c['test'], w)[0]; keep = sc.W_FULL, sc.EXT_EVENTS; sc.W_FULL = float(c['W_full'])
                for _ in range(60):
                    z = (x + y) / 2
                    if quick(v, s, w, q, z) > lim - miss: x = z
                    else: y = z
                sc.W_FULL, sc.EXT_EVENTS = keep; c['X'] = repr(z)
                if abs(run_case(c)['M'] - lim + miss) < 1e-12: found.append(c)
        cases += found
    q = run_case(base)['threshold']; e = [r[:] for r in pt]
    for i, d in enumerate((np.nextafter(q, -1e9), q - 5e-10, q, q - 5e-9)):
        for j in range(4): e[4 * i + j][1] = dec(d)
    add(t, pv, e)


def scores():
    cases = []
    def add(t, pv, pt, sh=(None, None, None)): cases.append(dict(W_full='0.0008', X='800', truth=[','.join(['%016x' % r[0]] + [str(x) for x in r[1:]]) for r in t], val=[','.join(r) for r in pv], test=[','.join(r) for r in pt], **{f'S{i + 1}': None if x is None else [','.join(r) for r in x] for i, x in enumerate(sh)}))
    for power, ties, cb in [(2, 0, 0), (4, 0, 0), (6, 0, 0), (9, 0, 0), (12, 0, 0), (5, 1, 0), (7, 2, 0), (3, 3, 1), (8, 0, 1), (10, 1, 0)] + [(3 + i / 2, 0, 0) for i in range(14)]:
        t = table(300); add(t, predict(t, 1, power, ties, cosmic_bad=cb), predict(t, 2, power, ties, cosmic_bad=cb))
    found = 0
    while found < 3:                                                                                                                     # cases in which the extra background event of section 7 matters
        t = table(150); p = predict(t, 1, 5, 2); v = tables([','.join(['%016x' % r[0]] + [str(x) for x in r[1:]]) for r in t])[0]; s = pred([','.join(r) for r in p], v)[0]
        keep = sc.W_FULL, sc.EXT_EVENTS, sc.combine; sc.W_FULL, sc.EXT_EVENTS = .0008, 800.; a = sc.threshold(v, s); sc.combine = lambda g, b, *k, **q: keep[2](g, b - 1, *k, **q); b = sc.threshold(v, s); sc.W_FULL, sc.EXT_EVENTS, sc.combine = keep
        if a != b: add(t, p, predict(t, 2, 5, 2)); found += 1
    for power, bias, spread in [(7, 100, 0), (7, 60, 10), (11, 150, 10), (11, 100, 60)]: t = table(400); add(t, predict(t, 1, power, 0, spread, bias), predict(t, 2, power, 0, spread, bias), [predict(t, 2, power - i / 2, 0, spread, bias) for i in range(3)])
    t = table(500, sig=80, cos=9); p = predict(t, 1, 11); q = predict(t, 2, 11); add(t, p, q, [q, q, q])                                   # perfect separation and stable
    q2 = [[a, dec(float(b) - .5), c] for a, b, c in q]; add(t, p, q, [q, q2, q])
    e = [[a, b, '600' if i % 3 == 0 else dec(np.nextafter(600., 0)) if i % 3 == 1 else '6.0000000001e2'] for i, (a, b, c) in enumerate(q)]; add(t, p, e)     # edge of the energy cut
    t = table(200, k2=0); add(t, predict(t, 1, 6), predict(t, 2, 6)); t = table(200, k2=25); r = predict(t, 2, 9); k2 = {'%016x' % x[0] for x in t if x[2] == 2}; add(t, predict(t, 1, 9), [[a, '0' if a in k2 else b, c] for a, b, c in r])   # sample test fails
    t = table(120); r = predict(t, 2, 5); add(t, predict(t, 1, 5), [[a, dec(float(b) - 100), c] for a, b, c in r])                       # nothing selected
    t = table(120); v = [[a, str(i % 2), c] for i, (a, b, c) in enumerate(predict(t, 1, 5))]; add(t, v, [[a, str(i % 2), c] for i, (a, b, c) in enumerate(predict(t, 2, 5))])  # two values only
    t = table(260, sig=60); g = [r[:4] + [7] + r[5:] for r in t]; add(g, predict(g, 1, 8), predict(g, 2, 8))                              # all signal in one group
    t = table(200, sig=70, cos=1); add(t, predict(t, 1, 10), predict(t, 2, 10)[::-1])                                                     # rows in another order
    for k2, power in ((12, 6), (30, 3), (30, 4)):                                                                                        # cosmic-only events of kind 2 count too
        t = table(300, sig=60, k2=k2); i = 0
        for r in t:
            if r[2] == 2: r[3] = i % 2; i += 1
        add(t, predict(t, 1, power, cosmic_bad=True), predict(t, 2, power, cosmic_bad=True))
    equal_maxima(add, cases); edges(add, cases)
    for c in cases: c['expect'] = run_case(c); c['level_as_one_run'], c['level_as_three_runs'] = c['expect'].pop('one'), c['expect'].pop('three')
    return cases


def counts():
    """integer counts of realistic size: rows [group, ebin, n, selected, low] and the background counts; three equal shifted versions with fewer selected events"""
    out = []; N, C = 300000, 26000
    for eff, low, b, bl, c, cl, k2, cut, sc_ in [(35, 30, 260, 60, 3, 1, 200, 0, 3), (35, 30, 260, 60, 4, 1, 200, 0, 4), (48, 45, 60, 12, 0, 0, 280, 0, 0), (50, 50, 30, 3, 0, 0, 290, 3, 0), (50, 50, 30, 3, 1, 1, 290, 0, 0), (52, 50, 25, 2, 0, 0, 200, 0, 0), (75, 75, 12, 1, 0, 0, 440, 2, 0),
            (75, 75, 12, 1, 0, 0, 440, 2, 2), (75, 75, 12, 1, 0, 0, 440, 9, 0), (75, 75, 12, 1, 0, 0, 440, -15, 0), (75, 75, 12, 1, 0, 0, 440, -4, 0), (75, 75, 12, 1, 0, 0, 440, -3, 0), (75, 75, 12, 1, 0, 0, 440, -6, 0), (37, 30, 235, 60, 2, 1, 218, 0, 2), (36, 30, 245, 60, 2, 1, 212, 0, 2), (35, 30, 245, 60, 2, 1, 212, 0, 2), (37, 30, 250, 60, 2, 1, 218, 0, 2), (75, 35, 12, 1, 0, 0, 440, 0, 1), (90, 90, 0, 0, 0, 0, 530, 0, 1), (0, 0, 0, 0, 0, 0, 0, 0, 0), (50, 45, 100, 20, 3, 0, 290, 0, 0), (50, 45, 100, 20, 4, 0, 290, 0, 0), (48, 90, 65, 6, 0, 0, 280, 0, 0), (47, 90, 60, 3, 0, 0, 280, 0, 0), (46, 90, 55, 3, 0, 0, 280, 0, 0), (42, 60, 150, 20, 0, 0, 250, 0, 0), (30, 25, 80, 10, 0, 0, 180, 0, 0)]:
        rows = []
        for g in range(0, 100, 5):
            for j in range(81): n = 1 + rnd(40); s = sum(rnd(100) < eff for _ in range(n)); rows.append([g, j, n, s, sum(rnd(100) < (low if j < 12 else 3) for _ in range(s))])
        sh = {f'S{q}': dict(rows=[[s - (s * cut) // 100 - int(cut > 0 and rnd(100) < cut), l] if cut >= 0 else [s, l * (rnd(100) >= -cut)] for _, _, _, s, l in rows], b=b, b_low=bl, c=sc_, c_low=0) for q in (1, 2, 3)}
        for x in sh.values(): x['rows'] = [[max(s, 0), min(l, max(s, 0))] for s, l in x['rows']]
        c_ = dict(rows=rows, b=b, b_low=bl, c=c, c_low=cl, n_inc=N, n_cos=C, k2=k2, n2=590, shifts=sh); c_['expect'] = run_counts(c_); c_['level_as_one_run'], c_['level_as_three_runs'] = c_['expect'].pop('one'), c_['expect'].pop('three'); out.append(c_)
    return out


def levels():
    """three runs of different quality, near all limits; one run for comparison"""
    base = dict(M=.7, bound_M=.65, F=2.4, bound_F=1.8, c=0, z=.5); sh = lambda m=.69, f=2.3, c=0: {s: dict(M=m, F=f, c=c) for s in sc.SHIFTS}; good = {**base, 'shifts': sh()}; o = []
    change = [dict(), dict(bound_F=1.7), dict(bound_F=1.6999999995), dict(bound_F=1.69), dict(F=.7), dict(F=.6999999995), dict(F=.69), dict(bound_F=.5), dict(bound_M=.6), dict(bound_M=.59), dict(M=.35, bound_M=.33), dict(M=.3499999995, bound_M=.33), dict(M=.34, bound_M=.33), dict(c=1), dict(c=2), dict(c=3), dict(c=4), dict(z=3.), dict(z=3 + 5e-10), dict(z=-3.01), dict(shifts=None), dict(shifts=sh(m=.665)), dict(shifts=sh(m=.66)), dict(shifts=sh(f=2.16)), dict(shifts=sh(f=2.15)), dict(shifts=sh(c=5)), dict(M=.18, bound_M=.1), dict(M=.19, bound_M=.1), dict(M=.17, bound_M=.1), dict(M=.15, bound_M=.1), dict(M=.14, bound_M=.1)]
    for d in change:
        x = {**good, **d}; o += [[x], [x, good, good], [good, x, x], [x, x, x]]
    for _ in range(40): o.append([{**good, **change[rnd(len(change))], **change[rnd(len(change))], 'M': round(.12 + rnd(58) / 100, 2)} for _ in range(3)])
    o.append([{**good, 'M': .34}, {**good, 'F': .6}, good]); o.append([{**good, 'z': 4.}, {**good, 'c': 4}, good]); o.append([{**good, 'bound_M': .3}, {**good, 'F': .6}, good]); return [dict(runs=r, expect=run_levels(dict(runs=r))) for r in o]


def orders():
    a = [.1, .5, .5, -2., 3., .7]; return [dict(a=a, b=b, same=bool(sc.same_order(np.array(a), np.array(b)))) for b in (a, [2 * x + 1 for x in a], [x ** 3 for x in a], [.1, .5, .5000001, -2., 3., .7], [-x for x in a], [.1, .7, .7, -2., 3., .5], [0., 1., 1., -1., 9., 2.], [0., 1., 1., 0., 9., 2.])]


def lines():
    from check import KEY, NUM
    k = '0123456789abcdef'; o = [f'{k},1,2', f'{k},-1.5,2e3', f'{k},1E-5,2.50', f'{k},nan,2', f'{k},inf,2', f'{k},1.,2', f'{k},.5,2', f'{k},+1,2', f'{k}, 1,2', f'{k},1,2 ', f'{k},1', f'{k},1,2,3', f'{k.upper()},1,2', f'{k[1:]},1,2', f'{k},,2', '', f'{k},0x1,2', f'{k},1_0,2', f'{k},-0,1e+2', f'{k},1e5.0,2', f'{k},1,2\r', f'{k},007,2', f'{k},--1,2', f'0{k},1,2', f'{k},1,-2', f'{k},1,1e999', f'{k},1,0', f'{k},1,1e-400']
    def ok(t): r = t.encode().split(b','); return len(r) == 3 and bool(KEY.match(r[0]) and NUM.match(r[1]) and NUM.match(r[2]))
    return [dict(text=t, ok=ok(t)) for t in o]


if __name__ == '__main__':
    v = dict(hash=hashes(), truth=truths(), score=scores(), counts=counts(), levels=levels(), order=orders(), line=lines()); json.dump(v, open(f'{HERE}/vectors.json', 'w'), separators=(',', ':'))
    print({k: len(x) for k, x in v.items()}, 'levels', sorted({str(c['level_as_three_runs']) for c in v['score'] + v['counts']}))
