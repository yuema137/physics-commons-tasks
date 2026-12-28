"""Raw Parquet files -> arrays of the task (SCORING.md, section 2).  python prepare.py --raw raw --out prep
Deterministic: the SHA-256 of every array must match arrays.json. prep/public is for training, prep/predict for the final prediction only, prep/truth for the checker."""
import argparse, hashlib, json, os, re, sys
import numpy as np, pyarrow.parquet as pq
HERE = os.path.dirname(os.path.abspath(__file__)); U = np.uint64
SAMPLES = ('threetag', 'top', 'signal', 'mixed')            # labels 0, 1, 2, 3
UNIT = 2.0 ** 24                                            # integer weights count units of 2^-24 events
REPAIR = (798590, 460199)                                   # mixed events in 2016 (F+G+H) and (F+H), post-VFP
LUMIS = (1000, 499)                                         # luminosity blocks simulated and released for the 2018 signal
JETS = [f'CanJet{i}_{q}' for i in range(1, 5) for q in ('pt', 'eta', 'phi', 'mass')] + [f'NotCanJet{i}_{q}' for i in range(1, 7) for q in ('pt', 'eta', 'phi', 'mass')]
BASE = ['run', 'luminosityBlock', 'event', 'SR', 'nSelJets']
RAW = [f'Jet{i}_{q}' for i in range(1, 13) for q in ('pt', 'eta', 'phi')]
SHIFTS = ('scale', 'resolution', 'softjets')                 # kinds 0 to 2 of the shifted simulation
SCALE = 0.04                                                # all jets 4% lower
WIDER = 0.5878775382679628                                  # sqrt(1.16^2 - 1): extra smearing for a resolution 16% worse
PAIRS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))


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


def pairings(x):
    """For the 3 pairings of the 4 candidate jets: number of angle conditions met, and inside the signal region or not (arXiv:2403.20241, equations 2 and 3). Also the four-jet mass."""
    x = x[:, :4].astype(np.float64); pt, eta, phi, m = [x[:, :, i] for i in range(4)]
    v = np.stack([np.sqrt((pt * np.cosh(eta)) ** 2 + m ** 2), pt * np.cos(phi), pt * np.sin(phi), pt * np.sinh(eta)], -1)
    mass = lambda q: np.sqrt(np.maximum(q[:, 0] ** 2 - q[:, 1] ** 2 - q[:, 2] ** 2 - q[:, 3] ** 2, 0)); m4 = mass(v[:, 0] + v[:, 1] + v[:, 2] + v[:, 3]); good, inside = [], []
    for ab, cd in PAIRS:
        A, B = [v[:, i] + v[:, j] for i, j in (ab, cd)]; ma, mb = mass(A), mass(B); first = A[:, 1] ** 2 + A[:, 2] ** 2 >= B[:, 1] ** 2 + B[:, 2] ** 2
        ra, rb = [np.hypot(eta[:, i] - eta[:, j], np.abs(np.mod(phi[:, i] - phi[:, j] + np.pi, 2 * np.pi) - np.pi)) for i, j in (ab, cd)]
        l, u, rl, ru = np.where(first, ma, mb), np.where(first, mb, ma), np.where(first, ra, rb), np.where(first, rb, ra)
        with np.errstate(divide='ignore', invalid='ignore'):
            good.append(((rl > 360 / m4 - .5) & (rl < np.maximum(1.5, 650 / m4 + .5))).astype(int) + ((ru > 235 / m4) & (ru < np.maximum(1.5, 650 / m4 + .7))))
            X = lambda a, b: np.sqrt(((l - 1.02 * a) / (.1 * l)) ** 2 + ((u - .98 * b) / (.1 * u)) ** 2); inside.append((X(91, 91) < 2.6) | (X(91, 125) < 1.9) | (X(125, 91) < 1.9) | (X(125, 125) < 1.9))
    return np.stack(good, 1), np.stack(inside, 1), m4


def shifted(d, x, nsel, h, sr):
    """The simulation with shifted jets. d: columns of all events with the right tags, also outside the signal region; x: their jets as stored. Yields kind, index, jets, njet."""
    n = len(x); x = np.where((np.isfinite(x).all(2) & (x[:, :, 0] > 0))[:, :, None], x, 0).astype(np.float64); have = x[:, :, 0] > 0; can = np.arange(10) < 4; r = np.arange(n)
    jet = {q: np.nan_to_num(np.stack([d[f'Jet{i}_{q}'] for i in range(1, 13)], 1).astype(np.float64), nan=-99.) for q in ('pt', 'eta', 'phi')}
    own = x[:, :, 0].copy()                                  # pT before the b-jet correction: the 40 GeV cut acts on it
    for j in range(10):
        c = np.where(jet['pt'] > 0, np.abs(jet['eta'] - x[:, j, 1][:, None]) + np.abs(np.mod(jet['phi'] - x[:, j, 2][:, None] + np.pi, 2 * np.pi) - np.pi), 9.); k = c.argmin(1); ok = have[:, j] & (c[r, k] < .01)
        own[:, j] = np.where(ok, jet['pt'][r, k], own[:, j])
    p = np.maximum(own, 15.); res = np.sqrt(.0012 + .44 / p + 8 / (p * p))      # relative resolution, a fit to the CMS estimate bRegRes in the signal files
    good, inside, _ = pairings(x); cand = good == good.max(1, keepdims=True); fit = cand & (inside == sr[:, None]); pick = np.where(fit.any(1), fit.argmax(1), cand.argmax(1)); known = inside[r, pick] == sr
    bits = np.stack([(mix(h ^ U(0x5851f42d4c957f2d) ^ U(j)) >> U(63)).astype(np.float64) for j in range(10)], 1); drop = np.stack([mix(h ^ U(0x14057b7ef767814f) ^ U(j)) >> U(63) for j in range(10)], 1).astype(bool)
    sel = have & (own > 40) & (np.abs(x[:, :, 1]) < 2.4)
    for kind, name in enumerate(SHIFTS):
        f = {'scale': np.full((n, 10), 1 - SCALE), 'resolution': 1 + (2 * bits - 1) * WIDER * res, 'softjets': np.ones((n, 10))}[name]
        y = x.copy(); y[:, :, 0] *= f; y[:, :, 3] *= f; new = have & (own * f > 40) & (np.abs(x[:, :, 1]) < 2.4)
        if name == 'softjets': y[drop & ~sel & ~can] = 0; new = sel
        lost = (sel & ~new)[:, :4].any(1) & (name == 'scale')      # events that a better jet would bring above 40 GeV are not in the files, so the resolution keeps this cut fixed
        ns = nsel + (new & ~can).sum(1) - (sel & ~can).sum(1)
        now = np.where(known, pairings(y)[1][r, pick], sr) if name != 'softjets' else sr
        for a, b in ((0, 4), (4, 10)): o = np.argsort(-y[:, a:b, 0], 1, kind='stable') + a; y[:, a:b] = np.take_along_axis(y, o[:, :, None], 1)
        i = np.flatnonzero(now & ~lost); yield kind, i, y[i].astype(np.float32), ns[i]


def read(raw, rec, sample, more=None):
    extra = {'threetag': ['threeTag', 'pseudoTagWeight', 'FvT'], 'mixed': ['fourTag']}.get(sample, ['fourTag', 'passHLT', 'weight'])
    t = pq.read_table(os.path.join(raw, rec['path']), columns=BASE + extra + JETS + (RAW if more is not None and sample in ('top', 'signal') else []))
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
        if more is not None and sample in ('top', 'signal'):
            tags = d['fourTag'].astype(bool) & d['passHLT'].astype(bool) & np.isfinite(w); e = {k: v[tags] for k, v in d.items()}
            g = mix((e['run'].astype(U) * U(1000003) + e['luminosityBlock'].astype(U)) * U(1000003) + e['event'].astype(U)); full = np.stack([e[c].astype(np.float32) for c in JETS], 1).reshape(-1, 10, 4)
            for kind, i, y, ns in shifted(e, full, e['nSelJets'].astype(np.int64), g, e['SR'].astype(bool)):
                more.append((grid(y, g[i]), ns.astype(np.int32), np.floor(w[tags][i] * UNIT + 0.5).astype(np.int64), g[i], np.full(len(i), kind, np.int8), np.full(len(i), SAMPLES.index(sample), np.int8)))
        x = grid(x, h)
    return x, d['nSelJets'][keep].astype(np.int32), np.floor(w[keep] * UNIT + 0.5).astype(np.int64), h, np.full(n, per)


def main():
    p = argparse.ArgumentParser(); p.add_argument('--raw', required=True); p.add_argument('--out', required=True); a = p.parse_args()
    files = json.load(open(os.path.join(HERE, 'files.json')))['files']; parts, more = {}, []
    for lab, s in enumerate(SAMPLES):
        got = [read(a.raw, r, s, more) for r in files if r['sample'] == s]; parts[s] = [np.concatenate(q) for q in zip(*got)]
        print(s, len(parts[s][0]), 'events', flush=True)
    # mixed events: one weight per run period, so that each period has the yield of the repaired three-tag model
    per3, perm = parts['threetag'][4], parts['mixed'][4]; y = {str(q): int(parts['threetag'][2][per3 == q].sum()) for q in sorted(set(per3))}
    post = ['UL16_postVFP_F', 'UL16_postVFP_G', 'UL16_postVFP_H']; nm = {str(q): int((perm == q).sum()) for q in sorted(set(perm))}
    k = {str(q): y[q] // nm[q] for q in nm if q not in post}; kp = sum(y[q] for q in post if q in y) // sum(nm[q] for q in post); k.update({q: kp for q in post})
    parts['mixed'][2] = np.array([k[q] for q in perm], np.int64)
    x, ns, w, h = [np.concatenate([parts[s][i] for s in SAMPLES]) for i in range(4)]
    lab = np.concatenate([np.full(len(parts[s][0]), i, np.int8) for i, s in enumerate(SAMPLES)])
    fold = (h % U(1000)).astype(np.int64); m4 = pairings(x)[2]; region = (m4 >= 400).astype(np.int8) + (m4 >= 600).astype(np.int8)        # low, middle and high four-jet mass (GeV)
    order = np.lexsort((np.arange(len(h)), mix(h ^ mix(np.arange(len(h), dtype=U) + U(1)))))        # fixed shuffle: row order says nothing about the sample
    x, ns, w, h, lab, fold, region = [q[order] for q in (x, ns, w, h, lab, fold, region)]
    info = {'unit': '2^-24 events', 'mixed_weight': k, 'totals': {s: int(w[lab == i].sum()) for i, s in enumerate(SAMPLES)}, 'counts': {}, 'sha256': {}}
    os.makedirs(a.out + '/public', exist_ok=True); os.makedirs(a.out + '/truth', exist_ok=True); os.makedirs(a.out + '/predict', exist_ok=True)

    def save(name, v):
        v = np.ascontiguousarray(v); np.save(f'{a.out}/{name}.npy', v); info['sha256'][name] = hashlib.sha256(v.astype(v.dtype.newbyteorder('<')).tobytes()).hexdigest()
    for name, sel in (('train', (fold < 600) & (lab < 3)), ('val', (fold >= 600) & (fold < 750) & (lab < 3)), ('test', fold >= 750)):
        info['counts'][name] = {s: int((lab[sel] == i).sum()) for i, s in enumerate(SAMPLES)}
        d = 'predict' if name == 'test' else 'public'; save(f'{d}/{name}_jets', x[sel]); save(f'{d}/{name}_njet', ns[sel])
        if name != 'test': save(f'public/{name}_label', lab[sel]); save(f'public/{name}_weight', w[sel])
        if name != 'train': save(f'truth/{name}_label', lab[sel]); save(f'truth/{name}_weight', w[sel])
    save('truth/test_group', ((fold[fold >= 750] - 750) // 5).astype(np.int32)); save('truth/test_region', region[fold >= 750])
    # changed simulation: test events only, all kinds in one file, mixed with copies of all validation events (kind 3) and of the three-tag test events (kind 4)
    y, m, v, g, kind, l = [np.concatenate(q) for q in zip(*more)]; origin = np.full(len(g), -1)
    for q, sel in ((3, (fold >= 600) & (fold < 750) & (lab < 3)), (4, fold >= 750)):
        i = np.flatnonzero(sel); at = np.arange(len(i)); keep = (lab[i] == 0) | (q == 3); i, at = i[keep], at[keep]
        y, m, v, g, kind, l, origin = [np.concatenate(z) for z in ((y, x[i]), (m, ns[i]), (v, w[i]), (g, h[i]), (kind, np.full(len(i), q, np.int8)), (l, lab[i]), (origin, at))]
    k = np.flatnonzero((kind > 2) | ((g % U(1000)).astype(np.int64) >= 750)); k = k[np.lexsort((k, mix(g[k] ^ mix(k.astype(U) + U(1)))))]
    save('predict/shift_jets', y[k]); save('predict/shift_njet', m[k]); save('truth/shift_label', l[k]); save('truth/shift_weight', v[k]); save('truth/shift_kind', kind[k]); save('truth/shift_origin', origin[k].astype(np.int32))
    info['counts']['shift'] = {f'{s} {n}': int(((l[k] == SAMPLES.index(s)) & (kind[k] == i)).sum()) for s in ('top', 'signal') for i, n in enumerate(SHIFTS)} | {'copies of validation events': int((kind[k] == 3).sum()), 'copies of test events': int((kind[k] == 4).sum())}
    json.dump(info, open(a.out + '/truth/info.json', 'w'), indent=1)
    ref = os.path.join(HERE, 'arrays.json')
    if os.path.exists(ref):
        same = json.load(open(ref)) == json.loads(json.dumps(info)); print('prepared arrays match arrays.json' if same else 'DIFFERENT from arrays.json'); sys.exit(not same)
    print('no arrays.json to compare with')


if __name__ == '__main__': main()
