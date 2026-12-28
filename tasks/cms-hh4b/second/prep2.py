"""Independent data preparation written from section 2 of SCORING.md (1.3) only."""
import hashlib, json, re, sys
import numpy as np, pyarrow as pa, pyarrow.parquet as pq
pa.set_cpu_count(3); pa.set_io_thread_count(1)
import os
HERE, RAW, OUT = os.path.dirname(os.path.abspath(__file__)), sys.argv[1] + '/', sys.argv[2]     # python prep2.py RAW OUT.json
def beside(name):   # next to this file, or one directory above
    return next((q for q in (f'{HERE}/{name}', f'{HERE}/../{name}') if os.path.exists(q)), None)
LAB = ['threetag', 'top', 'signal', 'mixed']
CUT = [['SR', 'threeTag'], ['SR', 'fourTag', 'passHLT'], ['SR', 'fourTag', 'passHLT'], ['SR', 'fourTag']]
JETS = [f'CanJet{i}' for i in range(1, 5)] + [f'NotCanJet{i}' for i in range(1, 7)]
JC = [f'{j}_{q}' for j in JETS for q in ('pt', 'eta', 'phi', 'mass')]
OWN = [f'Jet{i}_{q}' for i in range(1, 13) for q in ('pt', 'eta', 'phi')]
U = np.uint64

def mix(v):
    v = v.astype(U)
    v = v ^ (v >> U(33)); v = v * U(0xff51afd7ed558ccd)
    v = v ^ (v >> U(33)); v = v * U(0xc4ceb9fe1a85ec53)
    return v ^ (v >> U(33))

TWO_PI, HALF = 6.283185307179586, 3.141592653589793
def inputs(raw32, h):   # section 2, steps 1 to 4; raw32 (n, 10, 4) binary32
    there = np.isfinite(raw32).all(2) & (raw32[:, :, 0] > 0)
    x = np.where(there[:, :, None], raw32, 0).astype(np.float64)
    u = mix(h ^ U(0x9e3779b97f4a7c15)) >> U(11)
    rho = (u.astype(np.float64) * 2.0**-53) * TWO_PI
    a = x[:, :, 2] + rho[:, None]
    turns = np.floor((a + HALF) / TWO_PI)
    x[:, :, 2] = a - turns * TWO_PI
    x[:, :, 1] += 2.0**-16
    step = np.array([32.0, 512.0, 512.0, 32.0])
    x = (np.floor(step * x) + 0.5) / step
    x[~there] = 0
    y = x.astype(np.float32)
    stat['not_exact_b32'] += int((y != x).sum()); stat['missing'] += int((~there).sum())
    return y

def mass(x, js):   # mass and pT^2 of the sum of the jets js; x (n, 10, 4) binary64
    pt, eta, phi, m = (x[:, js, k] for k in range(4))
    E = np.sqrt((pt * np.cosh(eta))**2 + m**2).sum(1)
    px, py, pz = (pt * np.cos(phi)).sum(1), (pt * np.sin(phi)).sum(1), (pt * np.sinh(eta)).sum(1)
    pt2 = px**2 + py**2
    return np.sqrt(np.maximum(0, E**2 - pt2 - pz**2)), pt2

KIND = ['scale', 'resolution', 'softjets']   # kinds 3 and 4: copies of validation events and of three-tag test events
PAIRINGS = [([0, 1], [2, 3]), ([0, 2], [1, 3]), ([0, 3], [1, 2])]
wrap = lambda d: d - TWO_PI * np.round(d / TWO_PI)
def dist(x, p): return np.hypot(x[:, p[0], 1] - x[:, p[1], 1], wrap(x[:, p[0], 2] - x[:, p[1], 2]))
def pairing(x, p):   # ordered pair masses and distances, inside flag
    (Ma, Pa), (Mb, Pb), Ra, Rb = mass(x, p[0]), mass(x, p[1]), dist(x, p[0]), dist(x, p[1])
    first = Pa >= Pb
    Ml, Ms, Rl, Rs = (np.where(first, u, v) for u, v in ((Ma, Mb), (Mb, Ma), (Ra, Rb), (Rb, Ra)))
    with np.errstate(divide='ignore', invalid='ignore'):
        X = lambda a, b: np.sqrt(((Ml - 1.02 * a) / (0.1 * Ml))**2 + ((Ms - 0.98 * b) / (0.1 * Ms))**2)
        ins = (X(91, 91) < 2.6) | (X(91, 125) < 1.9) | (X(125, 91) < 1.9) | (X(125, 125) < 1.9)
    return Rl, Rs, ins
top_bit = lambda h, const, j: (mix(h ^ U(const) ^ U(j)) >> U(63)) == 1

def shifted(raw32, own, sr, nsel, h):   # raw32 (n, 10, 4) binary32; own (n, 12, 3) binary64; gives per kind (kept, jets binary32, njet)
    n = len(h); rows = np.arange(n)
    there = np.isfinite(raw32).all(2) & (raw32[:, :, 0] > 0)
    x = np.where(there[:, :, None], raw32, 0).astype(np.float64)
    q = x[:, :, 0].copy()
    usable = own[:, :, 0] > 0
    for j in range(10):
        d = np.abs(own[:, :, 1] - x[:, None, j, 1]) + np.abs(wrap(own[:, :, 2] - x[:, None, j, 2]))
        d = np.where(usable & ~np.isnan(d), d, np.inf); k = d.argmin(1); near = there[:, j] & (d[rows, k] < 0.01)
        q[near, j] = own[near, k[near], 0]
        stat['own_pt_found'] = stat.get('own_pt_found', 0) + int(near.sum()); stat['own_pt_not_found'] = stat.get('own_pt_not_found', 0) + int((there[:, j] & ~near).sum())
    central = there & (np.abs(x[:, :, 1]) < 2.4); before = central & (q > 40)
    m4 = mass(x, [0, 1, 2, 3])[0]
    count, ins = np.zeros((n, 3), int), np.zeros((n, 3), bool)
    for k, p in enumerate(PAIRINGS):
        Rl, Rs, ins[:, k] = pairing(x, p)
        with np.errstate(divide='ignore', invalid='ignore'):
            count[:, k] = ((360 / m4 - 0.5 < Rl) & (Rl < np.maximum(1.5, 650 / m4 + 0.5))).astype(int) + ((235 / m4 < Rs) & (Rs < np.maximum(1.5, 650 / m4 + 0.7)))
    cand = count == count.max(1, keepdims=True); agree = cand & (ins == sr[:, None])
    known = agree.any(1); pick = np.where(known, agree.argmax(1), cand.argmax(1))
    stat['shift_rows'] = stat.get('shift_rows', 0) + n; stat['shift_unknown'] = stat.get('shift_unknown', 0) + int((~known).sum())
    p = np.maximum(q, 15.0); rho = np.sqrt(0.0012 + 0.44 / p + 8 / p**2)
    sign = np.stack([np.where(top_bit(h, 0x5851f42d4c957f2d, j), 1.0, -1.0) for j in range(10)], 1)
    drop = np.stack([top_bit(h, 0x14057b7ef767814f, j) for j in range(10)], 1)
    for kind in KIND:
        f = {'scale': 0.96, 'softjets': 1.0}.get(kind)
        f = np.full((n, 10), f) if f else 1 + sign * 0.5878775382679628 * rho
        y = x.copy(); y[:, :, 0] *= f; y[:, :, 3] *= f
        after = central & (q * f > 40)
        if kind == 'softjets':
            gone = there & ~after & drop; gone[:, :4] = False; y[gone] = 0; keep = sr.copy()
        else:
            now = np.stack([pairing(y, p)[2] for p in PAIRINGS], 1)[rows, pick]
            keep = np.where(known, now, sr)
        if kind == 'scale': keep &= ~(before[:, :4] & ~after[:, :4]).any(1)
        nj = nsel + after[:, 4:].sum(1) - before[:, 4:].sum(1)
        for lo, hi in ((0, 4), (4, 10)):
            y[:, lo:hi] = np.take_along_axis(y[:, lo:hi], np.argsort(-y[:, lo:hi, 0], axis=1, kind='stable')[:, :, None], 1)
        yield kind, keep, y.astype(np.float32), nj.astype(np.int32)

def period(path):
    p = re.search(r'UL\d\d(_(pre|post)VFP)?_[A-H]', path.rsplit('/', 1)[1]).group(0)
    return 'UL16_postVFP' if p.startswith('UL16_postVFP') else p

files = json.load(open(beside('files.json')))['files']
assert len(files) == 117
stat = dict(null=0, missing=0, nonfinite_pos_pt=0, not_exact_b32=0, w_nonfinite=0)
P = {k: [] for k in ('jets', 'njet', 'label', 'weight', 'h')}
ysum, mixn, mixparts = {}, {}, []
SH = {k: [] for k in ('jets', 'njet', 'label', 'weight', 'kind', 'h', 'i')}; shift_n = 0
for lab, name in enumerate(LAB):
    for f in (x for x in files if x['sample'] == name):
        path = f['path']
        if lab == 0 and path.endswith('part_UL16_postVFP_G.parquet'):
            continue
        wc = [['pseudoTagWeight', 'FvT'], ['weight'], ['weight'], []][lab]
        t = pq.read_table(RAW + path, columns=CUT[lab] + wc + ['run', 'luminosityBlock', 'event', 'nSelJets'] + JC + (OWN if lab in (1, 2) else []))
        stat['null'] += sum(c.null_count for c in t.columns)
        c = lambda n: t[n].to_numpy()
        keep = np.logical_and.reduce([c(n).astype(bool) for n in CUT[lab]])
        n = int(keep.sum())
        with np.errstate(over='ignore'):
            j32 = np.stack([c(k)[keep].astype(np.float32) for k in JC], 1).reshape(n, 10, 4)
        stat['nonfinite_pos_pt'] += int((~np.isfinite(j32).all(2) & (j32[:, :, 0] > 0)).sum())
        if lab < 3:
            d = lambda k: c(k)[keep].astype(np.float64)
            w = d('weight') if lab else d('pseudoTagWeight') * d('FvT')
            if lab == 0 and re.search('UL16_postVFP_[FH]', path):
                w = w * 798590.0 / 460199.0
            if lab == 2 and 'part_UL18_0' in path:
                w = w * 1000.0 / 499.0; stat['repaired18'] = stat.get('repaired18', 0) + n
            stat['w_nonfinite'] += int((~np.isfinite(w)).sum())
            W = np.floor(w * 16777216.0 + 0.5).astype(np.int64)
            if lab == 0:
                ysum[period(path)] = ysum.get(period(path), 0) + int(W.sum())
        else:
            p = period(path); mixn[p] = mixn.get(p, 0) + n; mixparts.append((len(P['weight']), p, n)); W = None
        with np.errstate(over='ignore'):
            r, l, e = (c(k)[keep].astype(U) for k in ('run', 'luminosityBlock', 'event'))
            P['h'].append(mix((r * U(1000003) + l) * U(1000003) + e))
        P['jets'].append(inputs(j32, P['h'][-1])); P['njet'].append(c('nSelJets')[keep].astype(np.int32))
        P['label'].append(np.full(n, lab, np.int8)); P['weight'].append(W)
        if lab not in (1, 2): continue
        # ---- the shifted simulation, from all rows outside SR as well ----
        keep = c('fourTag').astype(bool) & c('passHLT').astype(bool) & np.isfinite(c('weight').astype(np.float64)); n = int(keep.sum())
        w = c('weight')[keep].astype(np.float64)
        if lab == 2 and 'part_UL18_0' in path: w = w * 1000.0 / 499.0
        W = np.floor(w * 16777216.0 + 0.5).astype(np.int64)
        with np.errstate(over='ignore'):
            r, l, e = (c(k)[keep].astype(U) for k in ('run', 'luminosityBlock', 'event')); hh = mix((r * U(1000003) + l) * U(1000003) + e)
            j32 = np.stack([c(k)[keep].astype(np.float32) for k in JC], 1).reshape(n, 10, 4)
            own = np.stack([c(k)[keep].astype(np.float64) for k in OWN], 1).reshape(n, 12, 3)
        ff = hh % U(1000)
        for kd, (_, kept, y, nj) in enumerate(shifted(j32, own, c('SR')[keep].astype(bool), c('nSelJets')[keep].astype(np.int64), hh)):
            ix = np.flatnonzero(kept); num = shift_n + np.arange(len(ix)); shift_n += len(ix)
            t_ = ff[ix] >= 750; ix, num = ix[t_], num[t_]
            for key, a in dict(jets=inputs(y[ix], hh[ix]), njet=nj[ix], label=np.full(len(ix), lab, np.int8), weight=W[ix], kind=np.full(len(ix), kd, np.int8), h=hh[ix], i=num.astype(U)).items(): SH[key].append(a)
assert set(ysum) == set(mixn), (ysum, mixn)
mw = {p: ysum[p] // mixn[p] for p in ysum}
for k, p, n in mixparts:
    P['weight'][k] = np.full(n, mw[p], np.int64)
A = {}
for k in list(P): A[k] = np.concatenate(P.pop(k))
tot = {n: int(A['weight'][A['label'] == l].sum()) for l, n in enumerate(LAB)}
h = A['h']; f = (h % U(1000)).astype(np.int64)
i = np.arange(len(h), dtype=U)
order = np.lexsort((i, mix(h ^ mix(i + U(1)))))
fo, lo = f[order], A['label'][order]
sel = {'train': (fo < 600) & (lo < 3), 'val': (fo >= 600) & (fo < 750) & (lo < 3), 'test': fo >= 750}
sha, counts = {}, {}
def put(name, a, dt): sha[name] = hashlib.sha256(np.ascontiguousarray(a, dtype=dt).tobytes()).hexdigest()
for s, m in sel.items():
    ix = order[m]; lb = A['label'][ix]; w = A['weight'][ix]
    counts[s] = {n: int((lb == l).sum()) for l, n in enumerate(LAB)}
    where = 'predict' if s == 'test' else 'public'
    put(f'{where}/{s}_jets', A['jets'][ix], '<f4'); put(f'{where}/{s}_njet', A['njet'][ix], '<i4')
    if s != 'test': put(f'public/{s}_label', lb, 'i1'); put(f'public/{s}_weight', w, '<i8')
    if s != 'train': put(f'truth/{s}_label', lb, 'i1'); put(f'truth/{s}_weight', w, '<i8')
    if s == 'test': 
        put('truth/test_group', (f[ix] - 750) // 5, '<i4')
        m4 = mass(A['jets'][ix].astype(np.float64), [0, 1, 2, 3])[0]
        put('truth/test_region', (m4 >= 400).astype(np.int8) + (m4 >= 600), 'i1')
for k in list(SH): SH[k] = np.concatenate(SH.pop(k))
SH['origin'] = np.full(len(SH['i']), -1, np.int32)
def with_copies(SH, A, sets, first):   # sets: (kind, rows of A in the order of the validation or test arrays, which of them are copied)
    parts = [SH]
    for kind, rows, use in sets:
        origin = np.flatnonzero(use); ix = rows[origin]; n = len(ix)
        parts.append(dict({k: A[k][ix] for k in ('jets', 'njet', 'label', 'weight', 'h')}, kind=np.full(n, kind, np.int8), origin=origin.astype(np.int32), i=(first + np.arange(n)).astype(U)))
        first += n
    J = {k: np.concatenate([q[k] for q in parts]) for k in SH}; o = np.lexsort((J['i'], mix(J['h'] ^ mix(J['i'] + U(1)))))
    return {k: v[o] for k, v in J.items()}
val, test = order[sel['val']], order[sel['test']]
S = with_copies(SH, A, [(3, val, np.ones(len(val), bool)), (4, test, A['label'][test] == 0)], shift_n); del SH
counts['shift'] = {f'{l} {k}': int(((S['label'] == l) & (S['kind'] == k)).sum()) for k in range(5) for l in range(3)}   # key: label, kind
put('predict/shift_jets', S['jets'], '<f4'); put('predict/shift_njet', S['njet'], '<i4')
put('truth/shift_label', S['label'], 'i1'); put('truth/shift_weight', S['weight'], '<i8'); put('truth/shift_kind', S['kind'], 'i1'); put('truth/shift_origin', S['origin'], '<i4')
print(stat)
json.dump({'totals': tot, 'mixed_weight': mw, 'counts': counts, 'sha256': sha}, open(OUT, 'w'), indent=1)
if not beside('arrays.json'): print('no arrays.json to compare with'); sys.exit(0)
ref = json.load(open(beside('arrays.json'))); same = True
for k, mine in (('totals', tot), ('counts', counts), ('sha256', sha)):
    for q in sorted(set(mine) | set(ref[k])):
        if (k, q) == ('counts', 'shift'):   # the text does not name these keys; the hashes of shift_label and shift_kind fix the numbers
            print('shift counts, not compared: mine', mine.get(q), 'arrays.json', ref[k].get(q)); continue
        if mine.get(q) != ref[k].get(q): same = False; print('different:', k, q, mine.get(q), ref[k].get(q))
print('same arrays as arrays.json' if same else 'DIFFERENT from arrays.json'); sys.exit(not same)
