"""pack.py INPUTS SPLIT OUT HITCLASSES [SHARD]   prepared training or validation events -> compact files. HITCLASSES: folder made by hit_classes.py"""
import sys, os, glob
import h5py, numpy as np
from arrays import arrays
from flat import write_flat
inp, split, out, lab = sys.argv[1:5]; assert split in ('train', 'val'); os.makedirs(out, exist_ok=True); Z = [np.load(f) for f in sorted(glob.glob(f'{lab}/*.npz'))]
LK = np.concatenate([z['key'] for z in Z]); LF = np.concatenate([np.full(len(z['key']), i) for i, z in enumerate(Z)]); LI = np.concatenate([np.arange(len(z['key'])) for z in Z]); LO, LC, LQ = [[z[k] for z in Z] for k in ('offset', 'cls', 'energy')]; o = np.argsort(LK); LKs = LK[o]
for x in ([int(sys.argv[5], 16)] if len(sys.argv) > 5 else range(16)):
    fn = f'{out}/{split}_{x:x}'
    if os.path.exists(fn + '.meta.npz'): continue
    with h5py.File(f'{inp}/{split}/{x:x}.h5', 'r') as h: key = h['key'][:]; g = lambda t: {k: v[:] for k, v in h[t].items()}; O = {t: h[f'{t}_offset'][:] for t in ('hit', 'slice', 'pfp', 'flash', 'pmt')}; T = [g(t) for t in ('hit', 'slice', 'pfp', 'flash', 'pmt')]
    d = arrays(*T, O, len(key)); ho = d['off']; cls = np.zeros(int(ho[-1]), 'u1'); en = np.zeros(int(ho[-1]), 'f2'); a = np.searchsorted(LKs, key); assert (LKs[np.minimum(a, len(LKs) - 1)] == key).all(), 'hit classes missing'; a = o[a]
    for e in range(len(key)):
        f, l = LF[a[e]], LI[a[e]]; u, v = LO[f][l], LO[f][l + 1]; assert v - u == ho[e + 1] - ho[e]; cls[ho[e]:ho[e + 1]] = LC[f][u:v]; en[ho[e]:ho[e + 1]] = LQ[f][u:v]
    write_flat(fn, dict(d, key=key, cls=cls, en=en)); print(fn, len(key), 'events', flush=True)
