import glob, os, sys, json, queue, threading
import numpy as np, torch
from flat import COL, REC
HITS = ('plane', 'wire', 'time', 'q', 'rms', 'cand', 'trk', 'cls')


class Events:
    """all events of a split; the hits are read from disk batch by batch. dirs: folder of pack.py; truth: truth rows of training and validation events (labels.csv)"""
    def __init__(s, d, split, labels, shards=range(16), en=True):
        Z = [np.load(f'{d}/{split}_{x:x}.meta.npz') for x in shards]; g = lambda k: np.concatenate([z[k] for z in Z]); s.key, s.s, s.vx, s.g = g('key'), g('s'), g('vx'), g('g'); s.fd = [os.open(f'{d}/{split}_{x:x}.bin', os.O_RDONLY) for x in shards]
        s.sh = np.concatenate([np.full(len(z['key']), i) for i, z in enumerate(Z)]); s.at = np.concatenate([z['off'][:-1] for z in Z]); s.nh = np.concatenate([np.diff(z['off']) for z in Z])
        if en: s.sl = g('sl')
        L = {}
        for l in open(labels).read().split('\n')[1:-1]: r = l.split(','); L[r[0]] = [int(v) for v in r[1:]]                       # split, kind, cosmic, group, ebin, category
        s.t = np.array([L['%016x' % k] for k in s.key.tolist()]); s.kind, s.cosmic, s.group, s.ebin, s.cat = s.t[:, 1:].T
        s.aux = np.where(s.kind == 1, 5, np.clip(s.cat - 1, 0, 4))                                                                    # category 1 no deposit, 2 outside, 3 NC, 4 numu, 5 other
    def read(s, i):
        n = int(s.nh[i]); b = b''; p = int(s.at[i]) * REC
        while len(b) < n * REC:
            c = os.pread(s.fd[s.sh[i]], n * REC - len(b), p + len(b)); assert c, 'short file'; b += c
        o, r = 0, {}
        for k, t in COL: r[k] = np.frombuffer(b, t, n, o); o += n * int(t[1])
        return r
    def batch(s, ii):
        R = [s.read(i) for i in ii]; b = {k: np.concatenate([r[k] for r in R]) for k in HITS}; b = {k: torch.from_numpy(v.astype('i4') if v.dtype == np.uint16 else v) for k, v in b.items()}
        b['ev'] = torch.from_numpy(np.repeat(np.arange(len(ii), dtype='i4'), s.nh[ii])); b['q'] = b['q'].float()
        b['s'], b['vx'], b['g'] = [torch.from_numpy(a[ii]) for a in (s.s, s.vx, s.g)]
        if hasattr(s, 'sl'): b['sl'] = torch.from_numpy(s.sl[ii])
        for k, v in (('y', s.kind == 1), ('aux', s.aux), ('ebin', s.ebin)): b[k] = torch.from_numpy(np.asarray(v)[ii].astype('i8'))
        b['i'] = torch.from_numpy(np.asarray(ii)); return b


def loader(E, order, size, workers=8, pin=True):
    """batches in order, prepared by threads"""
    from concurrent.futures import ThreadPoolExecutor
    from collections import deque
    f = lambda a: {k: (v.pin_memory() if pin else v) for k, v in E.batch(a).items()}
    with ThreadPoolExecutor(workers) as ex:
        q = deque(); L = [order[i:i + size] for i in range(0, len(order), size)]
        for a in L:
            q.append(ex.submit(f, a))
            if len(q) > 2 * workers: yield q.popleft().result()
        while q: yield q.popleft().result()
