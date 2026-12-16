"""Brute-force exact oracle for small polyhedra (independent of verifier/check.py).

Hull: every non-collinear triple of points spans a candidate plane; supporting
planes are kept; each face is the 2-D hull of the points on its plane.
Centroid: exact Fractions, cones from the vertex mean through face fans.
Equilibria: by definition, with explicit feet of perpendiculars:
  face  -- the foot of c lies strictly inside the polygon;
  edge  -- the foot lies in the open edge and foot - c = alpha a_i + beta a_j
           with alpha, beta > 0 (solved from the 2x2 Gram system);
  vertex-- v is the unique maximiser of (v - c).x over all vertices.
Degenerate (returned as None): an equilibrium on the relative boundary.
Cost is O(n^4); use only for n <= ~25.
"""
from fractions import Fraction as Q
from itertools import combinations


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def hull(points):
    pts = [tuple(Q(x) for x in p) for p in points]
    n = len(pts)
    planes = {}
    for i, j, k in combinations(range(n), 3):
        nrm = cross(sub(pts[j], pts[i]), sub(pts[k], pts[i]))
        if nrm == (0, 0, 0):
            continue
        off = dot(nrm, pts[i])
        side = [dot(nrm, p) - off for p in pts]
        if all(s <= 0 for s in side):
            pass
        elif all(s >= 0 for s in side):
            nrm = tuple(-x for x in nrm)
            off = -off
        else:
            continue
        # canonical key
        m = max(abs(x) for x in nrm)
        key = tuple(x / m for x in nrm) + (off / m,)
        planes[key] = (nrm, off)
    faces = []
    for key, (nrm, off) in planes.items():
        on = [i for i in range(n) if dot(nrm, pts[i]) == off]
        faces.append((nrm, off, polygon(pts, on, nrm)))
    verts = sorted({i for f in faces for i in f[2]})
    return pts, faces, verts


def polygon(pts, idx, nrm):
    """Corners of the planar hull of pts[idx], counter-clockwise about nrm."""
    # project to 2-D along the dominant axis keeping orientation
    k = max(range(3), key=lambda t: abs(nrm[t]))
    i1, i2 = ((k + 1) % 3, (k + 2) % 3) if nrm[k] > 0 else ((k + 2) % 3, (k + 1) % 3)
    P = sorted(set((pts[i][i1], pts[i][i2], i) for i in idx))

    def cr(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in P:
        while len(lower) >= 2 and cr(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(P):
        while len(upper) >= 2 and cr(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return [p[2] for p in lower[:-1] + upper[:-1]]


def centroid(pts, faces, verts):
    o = tuple(sum(pts[i][t] for i in verts) / len(verts) for t in range(3))
    vol = Q(0)
    mom = [Q(0)] * 3
    for nrm, off, cyc in faces:
        for i in range(1, len(cyc) - 1):
            a, b, c = pts[cyc[0]], pts[cyc[i]], pts[cyc[i + 1]]
            v = dot(cross(sub(b, o), sub(c, o)), sub(a, o)) / 6
            if v < 0:
                raise AssertionError('orientation')
            vol += v
            for t in range(3):
                mom[t] += v * (o[t] + a[t] + b[t] + c[t]) / 4
    return tuple(m / vol for m in mom), vol


def classify(points):
    pts, faces, verts = hull(points)
    c, vol = centroid(pts, faces, verts)
    S = H = U = 0
    degenerate = False
    for nrm, off, cyc in faces:
        foot = tuple(c[t] + (off - dot(nrm, c)) / dot(nrm, nrm) * nrm[t] for t in range(3))
        vals = []
        for i in range(len(cyc)):
            u, w = pts[cyc[i]], pts[cyc[(i + 1) % len(cyc)]]
            vals.append(dot(cross(sub(w, u), sub(foot, u)), nrm))
        if all(x > 0 for x in vals):
            S += 1
        elif all(x >= 0 for x in vals):
            degenerate = True
    edges = {}
    for fi, (nrm, off, cyc) in enumerate(faces):
        for i in range(len(cyc)):
            e = tuple(sorted((cyc[i], cyc[(i + 1) % len(cyc)])))
            edges.setdefault(e, []).append(nrm)
    for (iu, iw), nrms in edges.items():
        assert len(nrms) == 2
        u, w = pts[iu], pts[iw]
        e = sub(w, u)
        lam = dot(sub(c, u), e) / dot(e, e)
        if not (0 < lam < 1):
            continue
        q = tuple(u[t] + lam * e[t] for t in range(3))
        d = sub(q, c)
        a1, a2 = nrms
        g11, g12, g22 = dot(a1, a1), dot(a1, a2), dot(a2, a2)
        r1, r2 = dot(d, a1), dot(d, a2)
        det = g11 * g22 - g12 * g12
        al = (r1 * g22 - r2 * g12) / det
        be = (g11 * r2 - g12 * r1) / det
        if al > 0 and be > 0:
            H += 1
        elif al >= 0 and be >= 0:
            degenerate = True
    for iv in verts:
        v = pts[iv]
        g = sub(v, c)
        vals = [dot(g, pts[j]) for j in verts]
        mx = max(vals)
        if dot(g, v) == mx:
            if vals.count(mx) == 1:
                U += 1
            else:
                degenerate = True
    E = len(edges)
    return {'F': len(faces), 'E': E, 'V': len(verts), 'S': S, 'H': H, 'U': U,
            'degenerate': degenerate, 'all_points_vertices': len(verts) == len(pts),
            'centroid': c, 'volume': vol}


def halfspace_vertices(rows):
    """Vertices of {x : a.x <= b} by brute force over plane triples."""
    rows = [(tuple(Q(x) for x in r[:3]), Q(r[3])) for r in rows]
    out = set()
    for (a1, b1), (a2, b2), (a3, b3) in combinations(rows, 3):
        det = dot(a1, cross(a2, a3))
        if det == 0:
            continue
        x = tuple((b1 * cross(a2, a3)[t] + b2 * cross(a3, a1)[t] + b3 * cross(a1, a2)[t]) / det
                  for t in range(3))
        if all(dot(a, x) <= b for a, b in rows):
            out.add(x)
    return sorted(out)
