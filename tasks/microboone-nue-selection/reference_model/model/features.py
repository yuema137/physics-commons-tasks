"""Simple hit features of one Pandora slice per event, for the example (boosted trees). Input: a batch as described in README.md, section 5."""
import numpy as np
PITCH, TICK = 0.3, 0.0556          # cm per wire, cm per tick (0.111 cm/us x 0.5 us)
K_G = 20; K3 = 16
GEO = np.array([[-.866, .5], [.866, .5], [0., 1.]])        # wire coordinate = GEO . (y, z); checked against the released vertex wire positions

def three_d(x, y, q, p):
    """direction in (drift, y, z) from the charge centroid seen in the three planes, then dQ/dx with the true wire pitch"""
    out = np.full(K3, np.nan); c = np.full((3, 2), np.nan); s0 = [None] * 3
    for pl in range(3):
        m = p == pl
        if m.sum() < 3: continue
        X, Y, Q = x[m], y[m], q[m]; r = np.hypot(X, Y); i0 = np.argmin(r); dx, dy = X - X[i0], Y - Y[i0]
        near = np.hypot(dx, dy) < 14; c[pl] = [(Q[near] * dx[near]).sum() / Q[near].sum(), (Q[near] * dy[near]).sum() / Q[near].sum()]; s0[pl] = (dx, dy, Q)
    g = np.isfinite(c[:, 0])
    if g.sum() < 2: return out, None
    yz, *_ = np.linalg.lstsq(GEO[g], c[g, 0], rcond=None); v = np.r_[np.median(c[g, 1]), yz]; n = np.linalg.norm(v)
    if n < 1e-3: return out, None
    v = v / n; best = -1; prof = {}
    for pl in np.where(g)[0]:
        cp = abs(GEO[pl] @ v[1:]); pitch = PITCH / max(cp, .05); dx, dy, Q = s0[pl]; w = GEO[pl] @ v[1:]
        u = np.array([w, v[0]]); nu = np.hypot(*u) + 1e-9; u = u / nu; L = (dx * u[0] + dy * u[1]) / nu; T = abs(-dx * u[1] + dy * u[0])   # L: 3D length along the shower
        near = (L > -.5) & (T < 1.2) & (L < 16)
        wi = np.round(dx[near] / PITCH).astype(int)
        if not near.sum(): continue
        o = wi.min(); per = np.bincount(wi - o, Q[near]) / pitch; Lw = np.bincount(wi - o, L[near] * Q[near]) / np.maximum(np.bincount(wi - o, Q[near]), 1e-9); k = per > 0; per, Lw = per[k], Lw[k]
        a = per[Lw < 4]; out[pl] = np.median(a) if len(a) else np.nan; out[3 + pl] = cp
        prof[pl] = [np.median(per[(Lw >= l0) & (Lw < l1)]) if ((Lw >= l0) & (Lw < l1)).any() else np.nan for l0, l1 in ((-1, 1.5), (1.5, 3), (3, 5), (5, 8), (8, 14))]
        if best < 0 or cp > out[3 + best]: best = pl
    out[6:9] = v
    if best >= 0: out[9] = out[best]; out[10:15] = prof[best]; out[15] = np.nanmin(out[:3])
    return out, v

def pf_feats(x, y, q, p, f, vw, vt):
    """per-plane description of one Pandora particle; x,y in cm relative to the reconstructed vertex"""
    out = np.full((3, 9), np.nan)
    for pl in range(3):
        m = p == pl; n = m.sum()
        if n < 3: continue
        X, Y, Q = x[m], y[m], q[m]; r = np.hypot(X, Y); W = Q / Q.sum()
        cx, cy = (W * X).sum(), (W * Y).sum(); c = np.cov(np.c_[X - cx, Y - cy].T, aweights=Q) + 1e-6 * np.eye(2)
        l, V = np.linalg.eigh(c); u = V[:, 1]; u = u * (1 if u @ (cx, cy) >= 0 else -1)
        L = X * u[0] + Y * u[1]; T = -X * u[1] + Y * u[0]
        # start: hit nearest the vertex; local direction from charge within 10 cm
        i0 = np.argmin(r); dx, dy = X - X[i0], Y - Y[i0]; dd = np.hypot(dx, dy); near = dd < 10
        d = np.array([(Q[near] * dx[near]).sum(), (Q[near] * dy[near]).sum()]); nd = np.hypot(*d); d = d / nd if nd > 0 else u
        s = dx * d[0] + dy * d[1]; tr = abs(-dx * d[1] + dy * d[0]); st = (s >= -.5) & (s < 4) & (tr < 1)
        pitch = PITCH / max(abs(d[0]), .1)
        # dQ/dx: charge summed per wire in the first 4 cm, median over wires
        if st.sum():
            wi = np.round(X[st] / PITCH).astype(int); wi -= wi.min(); per = np.bincount(wi, Q[st]); per = per[per > 0]; dq = np.median(per) / pitch
        else: dq = np.nan
        far = L.max() - L.min(); hw = np.sqrt(max(l[0], 0))
        out[pl] = [dq, r[i0], Q.sum(), n, far, hw, hw / np.sqrt(l[1]), (Q[tr < 1].sum()) / Q.sum(), abs(d[0])]
    return out



def features(B):
    """batch -> (n, 170) array; the columns use nothing but the allowed inputs"""
    n = len(B['hit_offset']) - 1; F = np.full((n, K_G + 81 + 15 + 3 * K3 + 6), np.nan, 'f4'); H, S, P_, L = B['hit'], B['slice'], B['pfp'], B['flash']
    for e in range(n):
        s0, s1 = B['slice_offset'][e:e + 2]; f0, f1 = B['flash_offset'][e:e + 2]; F[e, 7] = L['pe'][f0:f1].max(initial=0); F[e, 8] = f1 - f0; F[e, 9] = s1 - s0; F[e, 0] = 0
        if s0 == s1: continue
        # one slice: Pandora's neutrino slice if there is one, else the best neutrino score
        nu = np.isin(S['pdg'][s0:s1], (12, 14)); j = s0 + int(np.argmax(S['nu_score'][s0:s1].astype('f8') + 10. * nu)); g = np.r_[float(nu[j - s0]), S['pdg'][j], S['nu_score'][j], min(S['flash_score'][j], 9999), S['vtx'][j], S['vtx_wire'][j], S['vtx_time'][j]]
        F[e, :7] = g[:7]; h0, h1 = B['hit_offset'][e:e + 2]; m = H['slice'][h0:h1] == S['id'][j]
        if g[0] != 1 or m.sum() < 10: continue
        p = H['plane'][h0:h1][m].astype(int); q = H['integral'][h0:h1][m].astype('f8'); f = H['pfp'][h0:h1][m]
        x = (H['wire'][h0:h1][m].astype('f8') - g[7:10][p]) * PITCH; y = (H['time'][h0:h1][m].astype('f8') - g[10]) * TICK; a, b = 0, len(p)
        p0, p1 = B['pfp_offset'][e:e + 2]; P = np.c_[np.zeros(p1 - p0), P_['id'][p0:p1], P_['pdg'][p0:p1], P_['trkshr_score'][p0:p1], P_['vtx'][p0:p1]]; r = np.hypot(x, y)
        F[e, 10:13] = [len(P), (P[:, 3] < .5).sum(), (P[:, 3] >= .5).sum()]
        lst = []; whole = len(P) == 0                       # slices without Pandora particles: treat the slice as one shower
        if whole: P = np.array([[e, -1, 0, .49, *g[4:7]]], 'f4')
        for row in P:
            m = np.ones(b - a, bool) if whole else f == int(row[1])
            if m.sum() < 5: continue
            lst.append((row[3], pf_feats(x[m], y[m], q[m], p[m], f[m], 0, 0), q[m & (p == 2)].sum(), np.sqrt(((row[4:7] - g[4:7]) ** 2).sum()), m))
        sh = sorted([l for l in lst if l[0] < .5], key=lambda l: -l[2]); tr = sorted([l for l in lst if l[0] >= .5], key=lambda l: -np.nanmax(np.r_[0, l[1][:, 4]]))
        F[e, 13] = min([l[0] for l in lst], default=np.nan); F[e, 14] = max([l[0] for l in lst], default=np.nan)
        if sh: F[e, 15] = sh[0][0]; F[e, 16] = sh[0][3]
        if len(sh) > 1: F[e, 17] = sh[1][3]
        if tr: F[e, 18] = tr[0][0]
        F[e, 19] = b - a; k = K_G
        for l in (sh[0] if sh else None, sh[1] if len(sh) > 1 else None, tr[0] if tr else None):
            if l is not None: F[e, k:k + 27] = l[1].ravel()
            k += 27
        for pl in range(3):
            m = p == pl; Q = q[m].sum()
            F[e, k:k + 5] = [Q, q[m][r[m] < 2].sum(), q[m][r[m] < 5].sum(), q[m & (f < 0)].sum() / (Q + 1), r[m].max() if m.any() else np.nan]; k += 5
        dirs = []
        for l in (sh[0] if sh else None, sh[1] if len(sh) > 1 else None, tr[0] if tr else None):
            v3 = None
            if l is not None: F[e, k:k + K3], v3 = three_d(x[l[4]], y[l[4]], q[l[4]], p[l[4]])
            dirs.append(v3); k += K3
        qs = [l[2] for l in sh]; F[e, k] = sum(qs); F[e, k + 1] = sum(l[2] for l in tr); F[e, k + 2] = qs[0] / (F[e, k] + F[e, k + 1] + 1) if qs else np.nan
        if len(dirs) and dirs[0] is not None:
            if dirs[1] is not None: c = dirs[0] @ dirs[1]; F[e, k + 3] = c; F[e, k + 4] = np.sqrt(max(2 * qs[0] * qs[1] * (1 - c), 0))
            if dirs[2] is not None: F[e, k + 5] = dirs[0] @ dirs[2]
        k += 6
    return F
