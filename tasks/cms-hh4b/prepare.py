"""Raw Parquet files -> arrays of the task (SCORING.md, section 2).  python prepare.py --raw raw --out prep
Deterministic: the SHA-256 of every array must match arrays.json. prep/public is for training and prediction, prep/truth for the checker."""
import argparse, hashlib, json, os, re, sys
import numpy as np, pyarrow.parquet as pq
HERE = os.path.dirname(os.path.abspath(__file__)); U = np.uint64
SAMPLES = ('threetag', 'top', 'signal', 'mixed')            # labels 0, 1, 2, 3
UNIT = 2.0 ** 24                                            # integer weights count units of 2^-24 events
REPAIR = (798590, 460199)                                   # mixed events in 2016 (F+G+H) and (F+H), post-VFP
LUMIS = (1000, 499)                                         # luminosity blocks simulated and released for the 2018 signal
JETS = [f'CanJet{i}_{q}' for i in range(1, 5) for q in ('pt', 'eta', 'phi', 'mass')] + [f'NotCanJet{i}_{q}' for i in range(1, 7) for q in ('pt', 'eta', 'phi', 'mass')]
BASE = ['run', 'luminosityBlock', 'event', 'SR', 'nSelJets']


def mix(v):
    v = v ^ (v >> U(33)); v = v * U(0xff51afd7ed558ccd); v = v ^ (v >> U(33)); v = v * U(0xc4ceb9fe1a85ec53); return v ^ (v >> U(33))


def grid(x, h):
    """Turn each event by a fixed angle and put all numbers on one grid. The files store phi with range and precision that depend on the sample."""
    miss = ~np.isfinite(x).all(2) | (x[:, :, 0] <= 0); v = np.where(miss[:, :, None], 0, x).astype(np.float64)
    turn = (mix(h ^ U(0x9e3779b97f4a7c15)) >> U(11)).astype(np.float64) * 2.0 ** -53 * 6.283185307179586
    p = v[:, :, 2] + turn[:, None]; v[:, :, 2] = p - np.floor((p + 3.141592653589793) / 6.283185307179586) * 6.283185307179586
    n = np.array([32., 512., 512., 32.]); shift = np.array([0., 2.0 ** -16, 0., 0.])                   # pT, eta, phi, mass
    r = (np.floor((v + shift) * n) + 0.5) / n; r[miss] = 0; return r.astype(np.float32)                 # exact in binary32


def period(path):                                           # e.g. UL16_postVFP_G; simulation files have no period letter
    m = re.search(r'UL\d\d(_preVFP|_postVFP)?_[A-H](?=[_.])', path); return m[0] if m else ''


def read(raw, rec, sample):
    extra = {'threetag': ['threeTag', 'pseudoTagWeight', 'FvT'], 'mixed': ['fourTag']}.get(sample, ['fourTag', 'passHLT', 'weight'])
    t = pq.read_table(os.path.join(raw, rec['path']), columns=BASE + extra + JETS)
    d = {c: t[c].to_numpy(zero_copy_only=False) for c in t.column_names}
    keep = d['SR'].astype(bool)
    for c in ('threeTag', 'fourTag', 'passHLT'):
        if c in d: keep &= d[c].astype(bool)
    per = period(rec['path']); n = int(keep.sum())
    if sample == 'threetag':
        w = d['pseudoTagWeight'].astype(np.float64) * d['FvT'].astype(np.float64)
        if per == 'UL16_postVFP_G': keep[:] = False
        if per in ('UL16_postVFP_F', 'UL16_postVFP_H'): w = w * REPAIR[0] / REPAIR[1]
        n = int(keep.sum())
    elif sample == 'mixed': w = np.zeros(len(keep))
    else:
        w = d['weight'].astype(np.float64)
        if sample == 'signal' and 'UL18' in rec['path']: w = w * LUMIS[0] / LUMIS[1]
    if not np.isfinite(w[keep]).all(): sys.exit('weight not finite in ' + rec['path'])
    x = np.stack([d[c][keep].astype(np.float32) for c in JETS], 1).reshape(n, 10, 4)
    with np.errstate(over='ignore'):
        h = mix((d['run'][keep].astype(U) * U(1000003) + d['luminosityBlock'][keep].astype(U)) * U(1000003) + d['event'][keep].astype(U))
        x = grid(x, h)
    return x, d['nSelJets'][keep].astype(np.int32), np.floor(w[keep] * UNIT + 0.5).astype(np.int64), h, np.full(n, per)


def main():
    p = argparse.ArgumentParser(); p.add_argument('--raw', required=True); p.add_argument('--out', required=True); a = p.parse_args()
    files = json.load(open(os.path.join(HERE, 'files.json')))['files']; parts = {}
    for lab, s in enumerate(SAMPLES):
        got = [read(a.raw, r, s) for r in files if r['sample'] == s]; parts[s] = [np.concatenate(q) for q in zip(*got)]
        print(s, len(parts[s][0]), 'events', flush=True)
    # mixed events: one weight per run period, so that each period has the yield of the repaired three-tag model
    per3, perm = parts['threetag'][4], parts['mixed'][4]; y = {str(q): int(parts['threetag'][2][per3 == q].sum()) for q in sorted(set(per3))}
    post = ['UL16_postVFP_F', 'UL16_postVFP_G', 'UL16_postVFP_H']; nm = {str(q): int((perm == q).sum()) for q in sorted(set(perm))}
    k = {str(q): y[q] // nm[q] for q in nm if q not in post}; kp = sum(y[q] for q in post if q in y) // sum(nm[q] for q in post); k.update({q: kp for q in post})
    parts['mixed'][2] = np.array([k[q] for q in perm], np.int64)
    x, ns, w, h = [np.concatenate([parts[s][i] for s in SAMPLES]) for i in range(4)]
    lab = np.concatenate([np.full(len(parts[s][0]), i, np.int8) for i, s in enumerate(SAMPLES)])
    fold = (h % U(1000)).astype(np.int64)
    order = np.lexsort((np.arange(len(h)), mix(h ^ mix(np.arange(len(h), dtype=U) + U(1)))))        # fixed shuffle: row order says nothing about the sample
    x, ns, w, h, lab, fold = [q[order] for q in (x, ns, w, h, lab, fold)]
    info = {'unit': '2^-24 events', 'mixed_weight': k, 'totals': {s: int(w[lab == i].sum()) for i, s in enumerate(SAMPLES)}, 'counts': {}, 'sha256': {}}
    os.makedirs(a.out + '/public', exist_ok=True); os.makedirs(a.out + '/truth', exist_ok=True)

    def save(name, v):
        v = np.ascontiguousarray(v); np.save(f'{a.out}/{name}.npy', v); info['sha256'][name] = hashlib.sha256(v.astype(v.dtype.newbyteorder('<')).tobytes()).hexdigest()
    for name, sel in (('train', (fold < 600) & (lab < 3)), ('val', (fold >= 600) & (fold < 750) & (lab < 3)), ('test', fold >= 750)):
        info['counts'][name] = {s: int((lab[sel] == i).sum()) for i, s in enumerate(SAMPLES)}
        save(f'public/{name}_jets', x[sel]); save(f'public/{name}_njet', ns[sel])
        if name != 'test': save(f'public/{name}_label', lab[sel]); save(f'public/{name}_weight', w[sel])
        if name != 'train': save(f'truth/{name}_label', lab[sel]); save(f'truth/{name}_weight', w[sel])
    save('truth/test_group', ((fold[fold >= 750] - 750) // 5).astype(np.int32))
    json.dump(info, open(a.out + '/truth/info.json', 'w'), indent=1)
    ref = os.path.join(HERE, 'arrays.json')
    if os.path.exists(ref):
        same = json.load(open(ref)) == json.loads(json.dumps(info)); print('prepared arrays match arrays.json' if same else 'DIFFERENT from arrays.json'); sys.exit(not same)
    print('no arrays.json to compare with')


if __name__ == '__main__': main()
