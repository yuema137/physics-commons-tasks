"""True particle class of every hit, for training and validation events only (task.md, section 4). usage: labels_hits.py RAW.h5 OUT.npz
Classes: 0 no simulated deposit (real cosmic ray or noise), 1 shower of the primary electron, 2 other electron or photon, 3 muon, 4 proton, 5 other.
Hits are in the order of prepare.py (plane, wire, time, integral, rms, slice, pfp), events sorted by key, so they line up with the prepared input."""
import sys, os, time
import h5py, numpy as np
import prepare as P
src, out = sys.argv[1:3]; t0 = time.time()
with h5py.File(src, 'r') as h:
    fd = os.open(src, os.O_RDONLY); read = lambda a, b: os.pread(fd, b - a, a)
    key, split, _ = P.ids(h); n = len(key); nh = P.seqcnt(h, 'hit_table', n); st = P.offsets(nh); use = split < 2
    s = h['particle_table/event_id.seq_cnt'][:]; pe = np.repeat(s[:, 0], s[:, 1]).astype('i8'); g = h['particle_table/g4_id'][:].ravel().astype('i8'); par = h['particle_table/parent_id'][:].ravel().astype('i8'); pdg = abs(h['particle_table/g4_pdg'][:].ravel()); prim = h['particle_table/start_process'][:].ravel() == b'primary'
    B = 10 ** 8; k = pe * B + abs(g); o = np.argsort(k, kind='stable'); ks = k[o]
    def find(q): j = np.clip(np.searchsorted(ks, q), 0, len(ks) - 1); return np.where(ks[j] == q, o[j], -1)
    cls = np.select([pdg == 11, pdg == 22, pdg == 13, pdg == 2212], [2, 2, 3, 4], 5); el = (pdg == 11) & prim; up = find(pe * B + abs(par)); a = up.copy()
    for _ in range(60):                                                                             # follow the parents up to a primary electron
        el |= (a >= 0) & (((pdg[a] == 11) & prim[a]) | el[a]); a = np.where(a >= 0, up[a], -1)
        if (a < 0).all(): break
    cls = np.where(el & np.isin(cls, (2,)), 1, cls)
    ec = P.seqcnt(h, 'edep_table', n); eo = P.offsets(ec); C = {c: P.Column(h, 'edep_table/' + c, read) for c in ('hit_id', 'energy', 'g4_id')}; H = {c: P.Column(h, s, read) for c, s, _ in P.HIT}
    L, Q, lost = [], [], [0, 0]; e0 = 0; ev_l = []; ev_q = []
    while e0 < n:
        e1 = max(e0 + 1, int(np.searchsorted(st, st[e0] + 8_000_000, 'right')) - 1); r0, r1 = int(st[e0]), int(st[e1]); x0, x1 = int(eo[e0]), int(eo[e1])
        d = {c: H[c].rows(r0, r1).ravel().astype(t) for c, _, t in P.HIT}; ev = np.repeat(np.arange(e0, e1), nh[e0:e1]); W = np.zeros((r1 - r0, 6), 'f4')
        if x1 > x0:
            i, w, gi = [C[c].rows(x0, x1).ravel() for c in ('hit_id', 'energy', 'g4_id')]; ee = np.repeat(np.arange(e0, e1), ec[e0:e1]); j = find(ee.astype('i8') * B + abs(gi.astype('i8'))); lost[0] += int((j < 0).sum()); lost[1] += len(j)
            np.add.at(W, (st[ee] - r0 + i.astype('i8'), np.where(j >= 0, cls[j], 5)), w)
        order = np.lexsort([d[c] for c in ('pfp', 'slice', 'rms', 'integral', 'time', 'wire', 'plane')] + [ev]); tot = W.sum(1); lab = np.where(tot > 0, W.argmax(1), 0).astype('u1')
        L.append(lab[order]); Q.append(tot[order].astype('f2')); e0 = e1
    L, Q = np.concatenate(L), np.concatenate(Q); keep = np.where(use)[0]; keep = keep[np.argsort(key[keep])]; off = P.offsets(nh[keep]); idx = np.repeat(st[keep] - off[:-1], nh[keep]) + np.arange(off[-1])
    np.savez(out + '.tmp.npz', key=key[keep], offset=off, cls=L[idx], energy=Q[idx], nu_energy=h['event_table/nu_energy'][:].ravel()[keep], lep_energy=h['event_table/lep_energy'][:].ravel()[keep]); os.replace(out + '.tmp.npz', out)
    print(os.path.basename(src), len(keep), 'events', len(idx), 'hits; share per class', np.round(np.bincount(L[idx], minlength=6) / len(idx), 4).tolist(), 'deposits without particle %d of %d' % tuple(lost), '%.0f s' % (time.time() - t0), flush=True)
