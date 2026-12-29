"""Prepared events -> compact arrays for the network. Every hit stays. A hit knows its candidate slice (0 to K-1; 255 another slice, 254 no slice).
Candidates: Pandora's neutrino slice first, then the best match with the light; scored slices only."""
import numpy as np
NS, NG, K = 22, 48, 3


def arrays(H, S, P, F, M, O, n):
    """H, S, P, F, M: columns of hit, slice, pfp, flash, pmt; O: their offsets; n: number of events"""
    H = dict(H)
    H['integral'] = np.clip(H['integral'], 0, 6e4); ho = O['hit']; N = int(ho[-1]); ev = np.repeat(np.arange(n), np.diff(ho)); se = np.repeat(np.arange(n), np.diff(O['slice'])); nu = np.isin(S['pdg'], (12, 14)); ok = S['nu_score'] > -1
    # Pandora often lists one slice in several rows: only the best-ranked row of a slice counts, and it gets all hits of the slice
    w = -(10. * nu - np.minimum(S['flash_score'], 1e4) / 1e4) + 1e6 * ~ok; r = np.lexsort((w, S['id'], se)); one = np.zeros(len(se), bool); one[r[np.r_[True, (np.diff(se[r]) != 0) | (np.diff(S['id'][r]) != 0)][:len(r)]]] = True
    r = np.where(one)[0]; r = r[np.lexsort((w[r], se[r]))]; rank = np.full(len(se), K); rank[r] = np.arange(len(r)) - np.searchsorted(se[r], se[r]); c = np.where(ok & (rank < K), rank, 255)
    B = 1 << 20; look = lambda e, i, te, ti, tv, miss: (lambda k, oo: (lambda j: np.where(k[oo][j] == e.astype('i8') * B + i + 5, tv[oo][j], miss))(np.clip(np.searchsorted(k[oo], e.astype('i8') * B + i + 5), 0, max(len(k) - 1, 0))))(te.astype('i8') * B + ti + 5, np.argsort(te.astype('i8') * B + ti + 5, kind='stable')) if len(te) else np.full(len(e), miss)
    cand = look(ev, H['slice'].astype('i8'), se[one], S['id'][one].astype('i8'), c[one], 254).astype('u1')
    pe = np.repeat(np.arange(n), np.diff(O['pfp'])); trk = look(ev, H['pfp'].astype('i8'), pe, P['id'].astype('i8'), np.nan_to_num(P['trkshr_score']).clip(0, 1) * 200 + 1, 0.).round().astype('u1')
    s = np.zeros((n, K, NS), 'f4'); vx = np.zeros((n, K, 4), 'f4'); m = c < K; i, j = se[m], c[m]
    s[i, j, 0] = 1; s[i, j, 1] = nu[m]; s[i, j, 2] = S['pdg'][m] == 12; s[i, j, 3] = S['nu_score'][m]; s[i, j, 4] = np.log1p(np.clip(S['flash_score'][m], 0, 9999)) / 5; s[i, j, 5] = S['flash_score'][m] < 9000; s[i, j, 6:9] = S['vtx'][m] / np.array([128, 116, 518]) - np.array([1, 0, 1]); vx[i, j, :3] = S['vtx_wire'][m]; vx[i, j, 3] = S['vtx_time'][m]
    g = cand < K; b = (ev[g] * K + cand[g]) * 3 + H['plane'][g]; q = H['integral'][g].astype('f8'); sq = np.bincount(b, q, n * K * 3); cnt = np.bincount(b, minlength=n * K * 3); sq0 = np.maximum(sq, 1)
    s[:, :, 9:12] = np.log1p(sq).reshape(n, K, 3) / 10; s[:, :, 12:15] = np.log1p(cnt).reshape(n, K, 3) / 8
    w = np.bincount(b, q * H['wire'][g], n * K * 3) / sq0; w2 = np.bincount(b, q * H['wire'][g].astype('f8') ** 2, n * K * 3) / sq0; t = np.bincount(b, q * H['time'][g], n * K * 3) / sq0; t2 = np.bincount(b, q * H['time'][g].astype('f8') ** 2, n * K * 3) / sq0
    w, w2, t, t2 = [a.reshape(n, K, 3) for a in (w, w2, t, t2)]; s[:, :, 15] = w[:, :, 2] / 1728 - 1; s[:, :, 16] = np.sqrt(np.maximum(w2 - w * w, 0))[:, :, 2] / 500; s[:, :, 17] = t[:, :, 2] / 2000 - 1.5; s[:, :, 18] = np.sqrt(np.maximum(t2 - t * t, 0))[:, :, 2] / 500
    npf = np.bincount(ev[g] * K + cand[g], trk[g] > 100, n * K).reshape(n, K); ns = np.bincount(ev[g] * K + cand[g], (trk[g] > 0) & (trk[g] <= 100), n * K).reshape(n, K); s[:, :, 19] = npf / np.maximum(npf + ns, 1); s[:, :, 20] = np.log1p(ns) / 8; s[:, :, 21] = (npf + ns) > 0
    # event: brightest flash inside the beam window (and of the whole recording), light per photomultiplier of it, numbers of slices and hits
    G = np.zeros((n, NG), 'f4'); fe = np.repeat(np.arange(n), np.diff(O['flash'])); fk = fe
    if len(fe):
        r = np.lexsort((-F['pe'] - 1e7 * ((F['time'] > 0) & (F['time'] < 25)), fe)); first = r[np.r_[True, np.diff(fe[r]) > 0]]; e = fe[first]
        G[e, 0] = 1; G[e, 1] = np.log1p(F['pe'][first].clip(0)) / 8; G[e, 2] = F['y'][first] / 116; G[e, 3] = F['y_width'][first] / 60; G[e, 4] = F['z'][first] / 518 - 1; G[e, 5] = F['z_width'][first] / 300; G[e, 6] = (F['time'][first] / 10).clip(-3, 3); G[e, 7] = F['time_width'][first].clip(0, 5)
        me = np.repeat(np.arange(n), np.diff(O['pmt'])); fid = np.full(n, -99); fid[e] = F['id'][first]; mm = (M['flash'] == fid[me]) & (M['channel'] >= 0) & (M['channel'] < 32); G[me[mm], 8 + M['channel'][mm]] = np.log1p(M['pe'][mm].clip(0)) / 6
    G[:, 40] = np.log1p(np.diff(ho)) / 10; G[:, 41] = np.diff(O['slice']) / 20; G[:, 42] = np.bincount(se, ok, n) / 10; G[:, 43] = np.bincount(se, nu, n); G[:, 44] = np.diff(O['flash']) / 10
    return dict(off=ho, plane=H['plane'].astype('u1'), wire=H['wire'].astype('u2'), time=(H['time'] * 4).round().clip(0, 65535).astype('u2'), q=np.minimum(H['integral'], 6e4).astype('f2'), rms=(H['rms'] * 10).round().clip(0, 255).astype('u1'), cand=cand, trk=trk, s=s, vx=vx, g=G)
