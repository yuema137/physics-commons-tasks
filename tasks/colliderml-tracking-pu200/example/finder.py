"""A simple CPU track finder: pixel doublets, then a layer-by-layer extension on a circle through the beam line.

It is a pipeline example, not a baseline. It uses only the allowed input columns. Interface of task.md section 11:
  init(artifact_dir)            untimed; nothing to load here
  predict(events) -> tracks     events: list of dicts of arrays; tracks: per event, a list of hit-index arrays, best first
"""
import numpy as np
from scipy.spatial import cKDTree

R_PER_GEV = 1000 / (0.299792458 * 3.0)       # bending radius [mm] per GeV in the 3 T field
PT_MIN = 0.9                                 # GeV
C_MAX = 1 / (2 * R_PER_GEV * PT_MIN)
# surfaces in the order in which a track crosses them: (volume, window along phi [mm], window along z or r [mm])
VOLUMES = [(17, 0.5, 1.2), (16, 0.6, 1.2), (18, 0.6, 1.2), (24, 1.0, 4.0), (23, 1.0, 4.0), (25, 1.0, 4.0),
           (29, 1.5, 60.0), (28, 1.5, 60.0), (30, 1.5, 60.0)]
BARREL = {17, 24, 29}


def init(artifact_dir=None):
    return None


def wrap(a):
    return (a + np.pi) % (2 * np.pi) - np.pi


class Layer:
    def __init__(self, idx, ev, barrel, wphi, wlong):
        x, y, z = (ev[k][idx].astype(np.float64) for k in ("x", "y", "z"))
        self.idx, self.barrel, self.wphi, self.wlong = idx, barrel, wphi, wlong
        self.r, self.phi, self.z = np.hypot(x, y), np.arctan2(y, x), z
        self.surface = ev["surface_id"][idx]
        self.pos = np.median(self.r if barrel else self.z)
        self.long = self.z if barrel else self.r
        self.lo, self.hi = self.long.min() - 5, self.long.max() + 5
        # KD-tree in window units on (cos, sin) scaled by the radius, so that phi wraps correctly
        rr = np.full(len(idx), self.pos) if barrel else self.r
        self.tree = cKDTree(np.c_[rr * np.cos(self.phi) / wphi, rr * np.sin(self.phi) / wphi, self.long / wlong])


def layers(ev):
    out = []
    for vol, wphi, wlong in VOLUMES:
        inside = np.flatnonzero(ev["volume_id"] == vol)
        xyz = np.c_[ev["x"][inside], ev["y"][inside], ev["z"][inside]]     # one hit per position: the KD-tree breaks exact
        inside = inside[np.sort(np.unique(xyz, axis=0, return_index=True)[1])]     # ties differently on macOS and Linux
        lay = ev["layer_id"][inside]
        found = [Layer(inside[lay == k], ev, vol in BARREL, wphi, wlong) for k in np.unique(lay)]
        out += sorted(found, key=lambda s: abs(s.pos))
    return out


def doublets(a, b):
    """Pairs of hits on the two innermost barrel layers that point to the beam line within 200 mm in z."""
    order = np.argsort(b.phi)
    phi = np.r_[b.phi[order] - 2 * np.pi, b.phi[order], b.phi[order] + 2 * np.pi]
    ids = np.r_[order, order, order]
    w = C_MAX * (b.pos - a.pos) * 1.1
    lo, hi = np.searchsorted(phi, a.phi - w), np.searchsorted(phi, a.phi + w)
    n = hi - lo
    i = np.repeat(np.arange(len(n)), n)
    j = ids[np.repeat(lo - np.r_[0, np.cumsum(n)[:-1]], n) + np.arange(n.sum())]
    cot = (b.z[j] - a.z[i]) / (b.r[j] - a.r[i])
    ok = np.abs(a.z[i] - cot * a.r[i]) < 200
    return i[ok], j[ok]


def partner(layer):
    """For each hit, the closest hit of the same layer on another sensor (overlapping sensors), or -1."""
    d, m = layer.tree.query(layer.tree.data, k=2, distance_upper_bound=1.0)
    own = m[:, 0] == np.arange(len(m))
    d, m = np.where(own, d[:, 1], d[:, 0]), np.where(own, m[:, 1], m[:, 0])
    ok = np.isfinite(d)
    ok[ok] = layer.surface[m[ok]] != layer.surface[ok]
    out = np.full(len(m), -1, dtype=np.int64)
    out[ok] = layer.idx[m[ok]]
    return out


def find(ev):
    surf = layers(ev)
    if len(surf) < 4 or not surf[0].barrel:
        return []
    a, b = surf[0], surf[1]
    i, j = doublets(a, b)
    hits = np.full((len(i), 2 * len(surf)), -1, dtype=np.int64)
    hits[:, 0], hits[:, 1], hits[:, 2], hits[:, 3] = a.idx[i], partner(a)[i], b.idx[j], partner(b)[j]
    r1, p1, z1 = a.r[i], a.phi[i], a.z[i]                       # first hit
    r2, p2, z2 = b.r[j], b.phi[j], b.z[j]                       # last hit so far
    holes, chi, nl = np.zeros(len(i), int), np.zeros(len(i)), np.full(len(i), 2)
    for k, s in enumerate(surf[2:], 2):
        dphi = wrap(p2 - p1)
        c = dphi / (r2 - r1)
        for _ in range(3):                                      # phi(r) = phi0 + asin(c r)
            c = dphi / np.where(np.abs(c) > 1e-12, (np.arcsin(np.clip(c * r2, -.99, .99))
                                                   - np.arcsin(np.clip(c * r1, -.99, .99))) / c, r2 - r1)
        c = np.where(np.abs(c) < 1e-9, 1e-9, c)
        path = lambda r: np.arcsin(np.clip(c * r, -.99, .99)) / c
        cot = (z2 - z1) / (path(r2) - path(r1))
        if s.barrel:
            r = np.full(len(c), s.pos)
            along = z2 + cot * (path(r) - path(r2))
            hit_it = (along > s.lo) & (along < s.hi) & (np.abs(c * r) < .95)
        else:
            sp = path(r2) + (s.pos - z2) / np.where(np.abs(cot) < 1e-6, 1e-6, cot)
            r = np.where(np.abs(c * sp) < 1.4, np.sin(np.clip(c * sp, -1.4, 1.4)) / c, 1e6)
            along = r
            hit_it = (r > s.lo) & (r < s.hi) & (sp > path(r2))
        q = np.flatnonzero(hit_it)
        if not len(q):
            continue
        phi = p2[q] + np.arcsin(np.clip(c[q] * r[q], -.99, .99)) - np.arcsin(np.clip(c[q] * r2[q], -.99, .99))
        d, m = s.tree.query(np.c_[r[q] * np.cos(phi) / s.wphi, r[q] * np.sin(phi) / s.wphi, along[q] / s.wlong],
                            k=2, distance_upper_bound=1.0)
        got = np.isfinite(d[:, 0])
        g, m1 = q[got], m[got, 0]
        hits[g, 2 * k] = s.idx[m1]
        two = np.isfinite(d[got, 1])                            # a second hit where two sensors overlap
        m2 = m[got, 1][two]
        other = s.surface[m2] != s.surface[m1[two]]
        hits[g[two][other], 2 * k + 1] = s.idx[m2[other]]
        r2[g], p2[g] = s.r[m1], s.phi[m1]
        z2[g] = along[g] if s.barrel and s.wlong > 10 else s.z[m1]   # long strips do not measure z well
        chi[g] += d[got, 0] ** 2
        nl[g] += 1
        holes[q[~got]] += 1
        keep = holes <= (0 if k < 4 else 1)
        hits, holes, chi, nl = hits[keep], holes[keep], chi[keep], nl[keep]
        r1, p1, z1, r2, p2, z2 = (v[keep] for v in (r1, p1, z1, r2, p2, z2))
    n = (hits >= 0).sum(1)
    good = np.flatnonzero(n >= 7)
    good = good[np.lexsort((chi[good] / nl[good], -n[good]))]
    used, out = np.zeros(len(ev["x"]), dtype=bool), []
    for t in good.tolist():                                     # greedy choice: at most one hit already used
        h = hits[t][hits[t] >= 0]
        if used[h].sum() <= 1:
            used[h] = True
            out.append(h)
    return out


def predict(events):
    return [find(ev) for ev in events]
