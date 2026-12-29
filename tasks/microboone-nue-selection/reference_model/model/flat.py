"""Compact arrays on disk: hits event by event, the rest in one small file per shard."""
import os, numpy as np
COL = (('wire', 'u2'), ('time', 'u2'), ('q', 'f2'), ('plane', 'u1'), ('rms', 'u1'), ('cand', 'u1'), ('trk', 'u1'), ('cls', 'u1')); REC = 11      # bytes per hit, event by event, so that the hits stay on disk


def shares(en, cand, cls, off, K):
    """share of the event's true deposit, and of its electron deposit, in each candidate slice"""
    e = en.astype('f4'); n = len(off) - 1; ev = np.repeat(np.arange(n, dtype='i4'), np.diff(off)); m = cand < K; el = cls == 1; f = lambda q: np.bincount(ev[q].astype('i8') * K + cand[q], e[q], n * K).reshape(n, K); T, E = np.bincount(ev, e, n), np.bincount(ev[el], e[el], n); D, El = f(m), f(m & el)
    return np.stack([D / np.maximum(T, 1e-6)[:, None] * (T > 0)[:, None], El / np.maximum(E, 1e-6)[:, None] * (E > 0)[:, None]], 2).astype('f4')


def write_flat(base, z):
    """BASE.bin: hits, one block per event; BASE.meta.npz: everything else"""
    o = z['off']; h = [np.ascontiguousarray(z[k]).astype(t, copy=False).view('u1').reshape(-1, int(t[1])) for k, t in COL]
    with open(base + '.bin.tmp', 'wb', 1 << 24) as f:
        for u, v in zip(o[:-1].tolist(), o[1:].tolist()):
            for c in h: f.write(c[u:v].tobytes())
    assert os.path.getsize(base + '.bin.tmp') == REC * int(o[-1]); os.replace(base + '.bin.tmp', base + '.bin')
    np.savez(base + '.tmp.npz', key=z['key'], off=o, s=z['s'], vx=z['vx'], g=z['g'], sl=shares(z['en'], z['cand'], z['cls'], o, z['s'].shape[1])); os.replace(base + '.tmp.npz', base + '.meta.npz')
