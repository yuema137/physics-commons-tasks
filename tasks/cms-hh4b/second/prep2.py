"""Independent data preparation written from section 2 of SCORING.md only."""
import hashlib, json, re, sys
import numpy as np, pyarrow as pa, pyarrow.parquet as pq
pa.set_cpu_count(3); pa.set_io_thread_count(1)
import os
HERE, RAW, OUT = os.path.dirname(os.path.abspath(__file__)) + '/../', sys.argv[1] + '/', sys.argv[2]     # python second/prep2.py RAW OUT.json
LAB = ['threetag', 'top', 'signal', 'mixed']
CUT = [['SR', 'threeTag'], ['SR', 'fourTag', 'passHLT'], ['SR', 'fourTag', 'passHLT'], ['SR', 'fourTag']]
JETS = [f'CanJet{i}' for i in range(1, 5)] + [f'NotCanJet{i}' for i in range(1, 7)]
JC = [f'{j}_{q}' for j in JETS for q in ('pt', 'eta', 'phi', 'mass')]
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

def period(path):
    p = re.search(r'UL\d\d(_(pre|post)VFP)?_[A-H]', path.rsplit('/', 1)[1]).group(0)
    return 'UL16_postVFP' if p.startswith('UL16_postVFP') else p

files = json.load(open(HERE + 'files.json'))['files']
assert len(files) == 117
stat = dict(null=0, missing=0, nonfinite_pos_pt=0, not_exact_b32=0, w_nonfinite=0)
P = {k: [] for k in ('jets', 'njet', 'label', 'weight', 'h')}
ysum, mixn, mixparts = {}, {}, []
for lab, name in enumerate(LAB):
    for f in (x for x in files if x['sample'] == name):
        path = f['path']
        if lab == 0 and path.endswith('part_UL16_postVFP_G.parquet'):
            continue
        wc = [['pseudoTagWeight', 'FvT'], ['weight'], ['weight'], []][lab]
        t = pq.read_table(RAW + path, columns=CUT[lab] + wc + ['run', 'luminosityBlock', 'event', 'nSelJets'] + JC)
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
    put(f'public/{s}_jets', A['jets'][ix], '<f4'); put(f'public/{s}_njet', A['njet'][ix], '<i4')
    if s != 'test': put(f'public/{s}_label', lb, 'i1'); put(f'public/{s}_weight', w, '<i8')
    if s != 'train': put(f'truth/{s}_label', lb, 'i1'); put(f'truth/{s}_weight', w, '<i8')
    if s == 'test': put('truth/test_group', (f[ix] - 750) // 5, '<i4')
json.dump({'totals': tot, 'mixed_weight': mw, 'counts': counts, 'sha256': sha}, open(OUT, 'w'), indent=1)
ref = json.load(open(HERE + 'arrays.json')); same = ref['totals'] == tot and ref['counts'] == counts and ref['sha256'] == sha
print('same arrays as arrays.json' if same else 'DIFFERENT from arrays.json'); sys.exit(not same)
