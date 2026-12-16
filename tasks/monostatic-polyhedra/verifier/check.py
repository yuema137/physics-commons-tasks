#!/usr/bin/env python3
"""Exact equilibrium checker for homogeneous convex polyhedra.

Python standard library only.  Every decision that affects validity or the
reported equilibrium counts is made with Python integers (exact rational
arithmetic).  See docs/verification.md for the mathematical argument.

Exit codes: 0 valid, 1 invalid (including exact degeneracy), 2 inconclusive
(a resource cap was reached), 3 internal consistency failure (not a verdict).
"""
import argparse
import json
import math
import re
import sys
import time
from fractions import Fraction as Q
from pathlib import Path

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)

# ---------------------------------------------------------------- resources
MAX_BYTES = 64 * 1048576          # input file size
MAX_ELEMENTS = 400000             # vertices or half-spaces in the submission
MAX_RATIONAL_BITS = 2048          # numerator/denominator of every input number
MAX_TOKEN_CHARS = 1400            # characters of one numeric string
MAX_HULL_WORK = 1_000_000_000     # bit-weighted plane evaluations in the hull
MAX_TREE_WORK = 10_000_000_000    # bit-weighted box/point tests, global check
MAX_PREDICATE_WORK = 1_000_000_000 # bit-weighted equilibrium predicate tests
EXACT_CENTROID_BITS = 2_000_000   # size cap of the exact rational centroid
ENCLOSURE_BITS = (512, 2048, 8192)  # fixed-point precisions for the centroid
TREE_SCALE_BITS = 64              # fixed-point resolution of k-d tree boxes
USE_LOCAL_CERTIFICATE = True      # False forces the global k-d tree check (tests)

# ---------------------------------------------------------------- baselines
# Hierarchy: one PRIMARY target, two SECONDARY records, one REPORT-ONLY item.
# Baseline = best currently publicly verifiable result (published paper, public
# data, or a disclosed internal pilot search), re-verified by this checker; a
# win is "strictly beats" it.  See task.md, "What is known" and
# "Your task and what counts as success".
PRIMARY = {
    'mono_monostatic_faces': {
        'class': '(S,U)=(1,1)', 'metric': 'F', 'verified_public_baseline': 112,
        'baseline_source': 'public data, unrefereed and AI-generated: Granaria, '
                           'lefttosolve2/open-math-agents PR #264534 (2026-12-12) and '
                           'mikkolaaks0, PR #286371 (2026-12-13), both F=112, V=220; '
                           're-verified by this checker (examples/public-*112); an '
                           'internal pilot search found nothing smaller',
        'context': 'first explicit example: 56,946 faces (Schettini Gherardini, '
                   'arXiv:2609.07827, AI-assisted, unrefereed preprint); far target '
                   '(not scored): at most 20 faces',
    },
}
SECONDARY = {
    'monostable_faces': {
        'class': 'S=1', 'metric': 'F', 'verified_public_baseline': 14,
        'baseline_source': 'A. Reshetov, IJCGA 24 (2014) 39-60, Appendix A (V=24)',
        'note': 'success is F<=13; values 5..12 are ruled out only if unrefereed PR '
                'claims (F>=13) hold; '
                'may be unbeatable if the Lone Facet claim (F>=14, unrefereed, main '
                'computer-assisted step not independently reproduced; see task.md) '
                'is correct',
    },
    'monostable_vertices': {
        'class': 'S=1', 'metric': 'V', 'verified_public_baseline': 24,
        'baseline_source': 'A. Reshetov, IJCGA 24 (2014), the same 14-face body',
        'context': 'Bezdek (2011 workshop abstract) reported 18 vertices; no '
                   'coordinates published, not compared',
    },
}
REPORT_ONLY = {
    'mono_unstable_vertices': {
        'class': 'U=1', 'metric': 'V',
        'context': 'not scored by design; public unrefereed PR #297305 gives a '
                   '14-vertex body (examples/public-rongou-mu14) that this checker '
                   'verifies as (S,H,U)=(2,1,1), V=14; Domokos et al. (2020) report '
                   '18 vertices without coordinates; no baseline comparison is made',
    },
}


class Invalid(ValueError):
    pass


class Degenerate(Invalid):
    pass


class ResourceLimit(ValueError):
    pass


class InternalError(RuntimeError):
    pass


# ---------------------------------------------------------------- parsing
_NUM = re.compile(r'[+-]?(?:\d+/\d+|\d+(?:\.\d+)?)')


def rational(s):
    if not isinstance(s, str):
        raise Invalid('Every number must be a JSON string.')
    if len(s) > MAX_TOKEN_CHARS:
        raise ResourceLimit('A numeric string exceeds %d characters.' % MAX_TOKEN_CHARS)
    if not _NUM.fullmatch(s):
        raise Invalid('Bad number %r: use an integer, a plain decimal or p/q '
                      '(no exponents).' % s[:40])
    try:
        v = Q(s)
    except ZeroDivisionError:
        raise Invalid('Zero denominator.')
    if max(v.numerator.bit_length(), v.denominator.bit_length()) > MAX_RATIONAL_BITS:
        raise ResourceLimit('A number exceeds %d bits after reduction.' % MAX_RATIONAL_BITS)
    return v


def _no_dupes(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise Invalid('Duplicate JSON key %r.' % k)
        out[k] = v
    return out


def _json_int(tok):
    if len(tok) > 6:
        raise Invalid('Only "schema" is a JSON integer; numbers are strings.')
    return int(tok)


def _json_float(tok):
    raise Invalid('Bare JSON floats are not accepted; write numbers as strings.')


def _lcm(a, b):
    return a // math.gcd(a, b) * b


def _gcd_all(vals):
    g = 0
    for x in vals:
        g = math.gcd(g, x)
    return g


def read_submission(path):
    path = Path(path)
    if path.is_dir():
        path = path / 'polyhedron.json'
    if not path.is_file():
        raise Invalid('Missing polyhedron.json.')
    if path.stat().st_size > MAX_BYTES:
        raise ResourceLimit('Input exceeds %d bytes.' % MAX_BYTES)
    try:
        data = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=_no_dupes,
                          parse_int=_json_int, parse_float=_json_float,
                          parse_constant=_json_float)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise Invalid('Malformed JSON: %s' % exc)
    if not isinstance(data, dict):
        raise Invalid('Top level must be an object.')
    keys = set(data)
    if 'schema' not in data or type(data['schema']) is not int or data['schema'] != 1:
        raise Invalid('schema must be the integer 1.')
    if keys == {'schema', 'vertices'}:
        kind, rows, width = 'vertices', data['vertices'], 3
    elif keys == {'schema', 'halfspaces'}:
        kind, rows, width = 'halfspaces', data['halfspaces'], 4
    else:
        raise Invalid('Expected exactly {schema, vertices} or {schema, halfspaces}.')
    if not isinstance(rows, list):
        raise Invalid('%s must be a list.' % kind)
    if len(rows) > MAX_ELEMENTS:
        raise ResourceLimit('More than %d %s.' % (MAX_ELEMENTS, kind))
    if len(rows) < 4:
        raise Invalid('A polyhedron needs at least four %s.' % kind)
    ints = []
    for r in rows:
        if not isinstance(r, list) or len(r) != width:
            raise Invalid('Each %s row must have %d numeric strings.' % (kind[:-1], width))
        vals = [rational(x) for x in r]
        den = 1
        for v in vals:
            den = _lcm(den, v.denominator)
        iv = [v.numerator * (den // v.denominator) for v in vals]
        if kind == 'vertices':
            iv.append(den)              # homogeneous (X, Y, Z, W), W > 0
        g = _gcd_all(iv)
        ints.append(tuple(x // g for x in iv))
    if kind == 'halfspaces':
        for i, (a0, a1, a2, b) in enumerate(ints):
            if a0 == 0 and a1 == 0 and a2 == 0:
                raise Invalid('Half-space %d has a zero normal.' % i)
            if b <= 0:
                raise Invalid('Half-space %d: the origin must lie strictly inside every '
                              'half-space (b > 0); translate the polyhedron.' % i)
    if len(set(ints)) != len(ints):
        raise Invalid('Duplicate %s.' % ('points' if kind == 'vertices' else
                                         'half-spaces (same plane)'))
    return kind, ints


# ---------------------------------------------------------------- budget
class Budget:
    def __init__(self):
        self.hull = 0
        self.tree = 0
        self.pred = 0
        self.seconds = {}

    def add_hull(self, n):
        self.hull += n
        if self.hull > MAX_HULL_WORK:
            raise ResourceLimit('Convex-hull work budget exhausted.')

    def add_tree(self, n):
        self.tree += n
        if self.tree > MAX_TREE_WORK:
            raise ResourceLimit('Global containment-check budget exhausted.')

    def add_pred(self, n):
        self.pred += n
        if self.pred > MAX_PREDICATE_WORK:
            raise ResourceLimit('Equilibrium-predicate budget exhausted.')


def bit_weight(bits):
    """Deterministic cost weight of one integer dot product at this size."""
    w = 1 + bits // 256
    return w * w


# ---------------------------------------------------------------- exact hull
def plane_through(p, q, r):
    """Integer 4-vector pi with pi.x = 0 for x in {p,q,r}; pi.x > 0 means x lies
    on the side from which (p,q,r) appears counter-clockwise."""
    p0, p1, p2, p3 = p
    q0, q1, q2, q3 = q
    r0, r1, r2, r3 = r
    a01 = p0 * q1 - p1 * q0
    a02 = p0 * q2 - p2 * q0
    a03 = p0 * q3 - p3 * q0
    a12 = p1 * q2 - p2 * q1
    a13 = p1 * q3 - p3 * q1
    a23 = p2 * q3 - p3 * q2
    m0 = r1 * a23 - r2 * a13 + r3 * a12
    m1 = r0 * a23 - r2 * a03 + r3 * a02
    m2 = r0 * a13 - r1 * a03 + r3 * a01
    m3 = r0 * a12 - r1 * a02 + r2 * a01
    return (m0, -m1, m2, -m3)


def dot4(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]


def _approx(x, w):
    try:
        return x / w
    except OverflowError:
        return 1e300 if (x > 0) == (w > 0) else -1e300


class _Face:
    __slots__ = ('v', 'pl', 'out', 'best', 'bests', 'alive')

    def __init__(self, v, pl):
        self.v = v
        self.pl = pl
        self.out = []
        self.best = -1
        self.bests = None
        self.alive = True


def convex_hull(P, budget, what):
    """Exact Quickhull on homogeneous integer points (w > 0).

    Returns the list of hull triangles (index triples, CCW seen from outside)
    with outward integer planes.  Points coplanar with a face are treated as
    not visible, so the result may contain coplanar adjacent triangles; these
    are merged afterwards.  Any non-extreme input point is reported by the
    caller.  The output is verified independently by certify_complex().
    """
    n = len(P)
    maxbits = max(max(abs(c).bit_length() for c in p) for p in P)
    wdot = bit_weight(4 * maxbits)
    # --- initial tetrahedron (heuristic choice, exact acceptance)
    ax = [_approx(p[0], p[3]) for p in P]
    i0 = min(range(n), key=ax.__getitem__)
    i1 = max(range(n), key=ax.__getitem__)
    if P[i0] == P[i1] or i0 == i1:
        i1 = 1 if i0 == 0 else 0
    # exact search for a third non-collinear point and a fourth non-coplanar one
    def first(pred, order):
        for j in order:
            if pred(j):
                return j
        return None
    approx = [(_approx(p[0], p[3]), _approx(p[1], p[3]), _approx(p[2], p[3])) for p in P]
    a, b = approx[i0], approx[i1]
    ab = (b[0] - a[0], b[1] - a[1], b[2] - a[2])

    def line_dist(j):
        c = approx[j]
        d = (c[0] - a[0], c[1] - a[1], c[2] - a[2])
        x = (ab[1] * d[2] - ab[2] * d[1], ab[2] * d[0] - ab[0] * d[2], ab[0] * d[1] - ab[1] * d[0])
        return x[0] * x[0] + x[1] * x[1] + x[2] * x[2]
    order = sorted(range(n), key=line_dist, reverse=True)
    i2 = first(lambda j: any(plane_through(P[i0], P[i1], P[j])), order)
    budget.add_hull(n * wdot)
    if i2 is None:
        raise Invalid('All %s are collinear.' % what)
    pl = plane_through(P[i0], P[i1], P[i2])
    vals = [dot4(pl, p) for p in P]
    budget.add_hull(n * wdot)
    i3 = max(range(n), key=lambda j: abs(vals[j]))
    if vals[i3] == 0:
        raise Invalid('All %s are coplanar: the body has no volume.' % what)
    tet = [i0, i1, i2, i3]
    o = tuple(sum(P[j][k] for j in tet) for k in range(4))  # strictly interior
    faces = {}
    edge = {}
    nid = [0]

    def make(v):
        pl = plane_through(P[v[0]], P[v[1]], P[v[2]])
        if dot4(pl, o) >= 0:
            raise InternalError('hull orientation invariant violated')
        f = _Face(v, pl)
        fid = nid[0]
        nid[0] += 1
        faces[fid] = f
        for e in ((v[0], v[1]), (v[1], v[2]), (v[2], v[0])):
            if e in edge:
                raise InternalError('hull directed edge registered twice')
            edge[e] = fid
        return fid
    for k in range(4):
        tri = [tet[j] for j in range(4) if j != k]
        pl = plane_through(P[tri[0]], P[tri[1]], P[tri[2]])
        if dot4(pl, P[tet[k]]) > 0:
            tri[1], tri[2] = tri[2], tri[1]
        make(tuple(tri))
    used = set(tet)
    init = list(faces)

    def assign(points, fids):
        cnt = 0
        flist = [faces[f] for f in fids]
        for q in points:
            pq = P[q]
            x0, x1, x2, x3 = pq
            for f in flist:
                cnt += 1
                p0, p1, p2, p3 = f.pl
                d = p0 * x0 + p1 * x1 + p2 * x2 + p3 * x3
                if d > 0:
                    f.out.append(q)
                    s = (d << 40) // x3
                    if f.bests is None or s > f.bests:
                        f.bests = s
                        f.best = q
                    break
        budget.add_hull(cnt * wdot)
    assign([j for j in range(n) if j not in used], init)
    stack = [f for f in init if faces[f].out]
    while stack:
        fid = stack.pop()
        f = faces.get(fid)
        if f is None or not f.out:
            continue
        eye = f.best
        pe = P[eye]
        visible = {fid}
        seen = {fid}
        queue = [fid]
        cnt = 0
        while queue:
            g = faces[queue.pop()]
            v = g.v
            for e in ((v[1], v[0]), (v[2], v[1]), (v[0], v[2])):
                h = edge[e]
                if h in seen:
                    continue
                seen.add(h)
                cnt += 1
                if dot4(faces[h].pl, pe) > 0:
                    visible.add(h)
                    queue.append(h)
        budget.add_hull(cnt * wdot)
        horizon = []
        pts = []
        for g in visible:
            gf = faces[g]
            v = gf.v
            for e in ((v[0], v[1]), (v[1], v[2]), (v[2], v[0])):
                if edge[(e[1], e[0])] not in visible:
                    horizon.append(e)
            pts.extend(gf.out)
        for g in visible:
            v = faces[g].v
            for e in ((v[0], v[1]), (v[1], v[2]), (v[2], v[0])):
                del edge[e]
            del faces[g]
        new = [make((a, b, eye)) for (a, b) in horizon]
        used.add(eye)
        assign([q for q in pts if q != eye], new)
        stack.extend(g for g in new if faces[g].out)
    for e in edge:
        if (e[1], e[0]) not in edge:
            raise InternalError('hull surface not closed')
    return [(f.v, f.pl) for f in faces.values()]


def _normalize(pl):
    g = _gcd_all(pl)
    return tuple(x // g for x in pl)


def merge_coplanar(tris, P, what):
    """Group adjacent coplanar triangles into polygons.  Returns a list of
    (normalized outward plane, CCW boundary cycle of point indices).  Raises
    Invalid if some input point is not a strict vertex of the hull."""
    n = len(P)
    keys = [_normalize(pl) for _, pl in tris]
    edge = {}
    for t, (v, _) in enumerate(tris):
        for e in ((v[0], v[1]), (v[1], v[2]), (v[2], v[0])):
            edge[e] = t
    parent = list(range(len(tris)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for (a, b), t in edge.items():
        u = edge[(b, a)]
        if keys[u] == keys[t]:
            ru, rt = find(u), find(t)
            if ru != rt:
                parent[ru] = rt
    groups = {}
    for t in range(len(tris)):
        groups.setdefault(find(t), []).append(t)
    on_hull = set()
    for v, _ in tris:
        on_hull.update(v)
    bad = set(j for j in range(n) if j not in on_hull)
    polys = []
    boundary_pts = set()
    for root, ts in groups.items():
        nxt = {}
        for t in ts:
            v = tris[t][0]
            for (a, b) in ((v[0], v[1]), (v[1], v[2]), (v[2], v[0])):
                if find(edge[(b, a)]) != root:
                    if a in nxt:
                        raise InternalError('non-simple boundary in a coplanar group')
                    nxt[a] = b
        start = next(iter(nxt))
        cyc = [start]
        x = nxt[start]
        while x != start:
            cyc.append(x)
            x = nxt[x]
            if len(cyc) > len(nxt):
                raise InternalError('broken boundary cycle')
        if len(cyc) != len(nxt):
            raise InternalError('coplanar group with several boundary cycles')
        boundary_pts.update(cyc)
        polys.append((keys[ts[0]], cyc))
    bad.update(j for j in on_hull if j not in boundary_pts)
    # strict corners: a point in the middle of a hull edge is not a vertex
    for key, cyc in polys:
        k = len(cyc)
        for i in range(k):
            u, v, w = P[cyc[i - 1]], P[cyc[i]], P[cyc[(i + 1) % k]]
            if not any(plane_through(u, v, w)):
                bad.add(cyc[i])
    return polys, sorted(bad)


# ---------------------------------------------------------------- the complex
class Complex:
    """verts: homogeneous integer vertices (X, Y, Z, W), W > 0.
    faces: list of (a, b, cyc): face plane a.x = b, outward normal a, body on
    a.x <= b, cyc: vertex indices counter-clockwise seen from outside."""

    def __init__(self, verts, faces, face_label, vert_label):
        self.verts = verts
        self.faces = faces
        self.face_label = face_label
        self.vert_label = vert_label


def _hull_polys(P, budget, what):
    try:
        tris = convex_hull(P, budget, what)
    except Invalid as exc:
        if what == 'half-spaces':
            raise Invalid('The half-spaces do not bound a finite polytope (%s)' % exc)
        raise
    return merge_coplanar(tris, P, what)


def complex_from_vertices(P, labels, budget):
    polys, bad = _hull_polys(P, budget, 'points')
    faces = []
    for (A, B, C, D), cyc in polys:
        faces.append(((A, B, C), -D, cyc))
    return Complex(list(P), faces, None, list(labels)), bad


def complex_from_halfspaces(H, labels, budget):
    """Primal polytope {x : a_j.x <= b_j} via the exact hull of the polar
    points a_j / b_j (homogeneous (a_j, b_j)); b_j > 0 is enforced on input."""
    polys, bad = _hull_polys(H, budget, 'half-spaces')
    for (A, B, C, D), cyc in polys:
        if D >= 0:
            raise Invalid('The half-spaces do not bound a finite polytope.')
    if bad:
        return None, bad
    verts = []
    vlab = []
    owner = {}    # directed polar edge (p, q) -> polar facet index (primal vertex)
    succ = []
    for g, ((A, B, C, D), cyc) in enumerate(polys):
        verts.append((A, B, C, -D))
        vlab.append('planes ' + ','.join(str(labels[j]) for j in sorted(cyc)))
        k = len(cyc)
        sg = {}
        for i in range(k):
            owner[(cyc[i], cyc[(i + 1) % k])] = g
            sg[cyc[i]] = cyc[(i + 1) % k]
        succ.append(sg)
    incident = {}
    for g, (_, cyc) in enumerate(polys):
        for j in cyc:
            incident.setdefault(j, []).append(g)
    faces = []
    for j in range(len(H)):
        start = incident[j][0]
        cyc = [start]
        g = start
        while True:
            q = succ[g][j]
            g = owner[(q, j)]
            if g == start:
                break
            cyc.append(g)
            if len(cyc) > len(incident[j]):
                raise InternalError('polar vertex link is not a cycle')
        if len(cyc) != len(incident[j]):
            raise InternalError('polar vertex link incomplete')
        a = H[j][:3]
        b = H[j][3]
        # orient counter-clockwise as seen from outside (a)
        if _corner(verts, cyc, 0, a) < 0:
            cyc.reverse()
        faces.append((a, b, cyc))
    return Complex(verts, faces, list(labels), vlab), []


def build_certified_complex(kind, data, budget):
    """Exact hull + independent certificate.  If some submitted element is not
    a strict vertex (resp. not a facet), certify the hull of the remaining
    elements and prove exactly that the offending element is superfluous;
    then return Invalid."""
    labels = list(range(len(data)))
    make = complex_from_vertices if kind == 'vertices' else complex_from_halfspaces
    t0 = time.time()
    cx, bad = make(data, labels, budget)
    budget.seconds['exact_hull'] = round(time.time() - t0, 3)
    if not bad:
        t0 = time.time()
        certify_complex(cx, budget)
        budget.seconds['certificate_C1_C5'] = round(time.time() - t0, 3)
        return cx
    badset = set(bad)
    keep = [i for i in labels if i not in badset]
    if len(keep) < 4:
        raise Invalid('Fewer than four %s are extreme.' % kind)
    cx2, bad2 = make([data[i] for i in keep], keep, budget)
    if bad2:
        raise InternalError('non-extreme elements remain after removal')
    certify_complex(cx2, budget)
    q = bad[0]
    if kind == 'vertices':
        X = data[q]
        for a, b, cyc in cx2.faces:
            if a[0] * X[0] + a[1] * X[1] + a[2] * X[2] - b * X[3] > 0:
                raise InternalError('a discarded point lies outside the certified hull')
        raise Invalid('%d submitted point(s) are not vertices of the convex hull; for '
                      'example point %d lies in the convex hull of the others.' % (len(bad), q))
    a0, a1, a2, b = data[q]
    for X in cx2.verts:
        if a0 * X[0] + a1 * X[1] + a2 * X[2] - b * X[3] > 0:
            raise InternalError('a discarded half-space cuts the certified polytope')
    raise Invalid('%d submitted half-space(s) do not define a face; for example '
                  'half-space %d is implied by the others (redundant or touching only '
                  'an edge or a vertex).' % (len(bad), q))


def _diff(u, v):
    """Positive multiple (by W_u W_v) of v - u."""
    wu, wv = u[3], v[3]
    return (v[0] * wu - u[0] * wv, v[1] * wu - u[1] * wv, v[2] * wu - u[2] * wv)


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot3(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _corner(verts, cyc, i, a):
    k = len(cyc)
    u, v, w = verts[cyc[i - 1]], verts[cyc[i]], verts[cyc[(i + 1) % k]]
    return _dot3(_cross(_diff(u, v), _diff(v, w)), a)


# ---------------------------------------------------------------- certificate
def certify_complex(cx, budget):
    """Independent exact proof that cx is the boundary complex of the convex
    polytope conv(verts) = {x : a_f.x <= b_f for all faces f}.

    C1 every face vertex lies on its face plane;
    C2 every face is a strictly convex polygon, counter-clockwise about a,
       winding once;
    C3 the faces form a closed, connected, oriented 2-manifold, V-E+F = 2;
    C4/C5 every vertex not on face f satisfies a_f.x < b_f strictly.
    """
    verts, faces = cx.verts, cx.faces
    V, F = len(verts), len(faces)
    dedge = {}
    for fi, (a, b, cyc) in enumerate(faces):
        k = len(cyc)
        if k < 3:
            raise InternalError('C2: face with fewer than three vertices')
        if len(set(cyc)) != k:
            raise InternalError('C2: repeated vertex on a face')
        for v in cyc:
            X = verts[v]
            if a[0] * X[0] + a[1] * X[1] + a[2] * X[2] - b * X[3] != 0:
                raise InternalError('C1: vertex off its face plane')
        kk = max(range(3), key=lambda t: abs(a[t]))
        i1, i2 = ((kk + 1) % 3, (kk + 2) % 3) if a[kk] > 0 else ((kk + 2) % 3, (kk + 1) % 3)
        wraps = 0
        prev_half = None
        first_half = None
        for i in range(k):
            if _corner(verts, cyc, i, a) <= 0:
                raise InternalError('C2: face polygon not strictly convex')
            d = _diff(verts[cyc[i]], verts[cyc[(i + 1) % k]])
            dx, dy = d[i1], d[i2]
            half = 0 if (dy > 0 or (dy == 0 and dx > 0)) else 1
            if prev_half == 1 and half == 0:
                wraps += 1
            if first_half is None:
                first_half = half
            prev_half = half
        if prev_half == 1 and first_half == 0:
            wraps += 1
        if wraps != 1:
            raise InternalError('C2: face polygon winds %d times' % wraps)
        for i in range(k):
            e = (cyc[i], cyc[(i + 1) % k])
            if e in dedge:
                raise InternalError('C3: directed edge used twice')
            dedge[e] = fi
    budget.add_pred(len(dedge))
    for (u, w) in dedge:
        if (w, u) not in dedge:
            raise InternalError('C3: surface has a boundary edge')
    E = len(dedge) // 2
    # vertex links are single cycles
    out = {}
    for (u, w), fi in dedge.items():
        out.setdefault(u, []).append(w)
    if len(out) != V:
        raise InternalError('C3: vertex not on any face')
    nxt_in_face = {}
    for fi, (a, b, cyc) in enumerate(faces):
        k = len(cyc)
        for i in range(k):
            nxt_in_face[(fi, cyc[i])] = cyc[(i + 1) % k]
    for v, nbrs in out.items():
        if len(nbrs) < 3:
            raise InternalError('C3: vertex of degree < 3')
        # rotate: face containing (v,w) ; previous vertex p in that face -> edge (v,p) is
        # in the face containing (p, v)'s twin ... walk via twins
        w0 = nbrs[0]
        w = w0
        steps = 0
        while True:
            f = dedge[(w, v)]               # face containing w -> v
            w = nxt_in_face[(f, v)]         # in that face, v -> w'
            steps += 1
            if w == w0:
                break
            if steps > len(nbrs):
                raise InternalError('C3: vertex link is not a single cycle')
        if steps != len(nbrs):
            raise InternalError('C3: vertex link is not a single cycle')
    # connectivity
    seen = {0}
    stack = [0]
    while stack:
        f = stack.pop()
        cyc = faces[f][2]
        k = len(cyc)
        for i in range(k):
            g = dedge[(cyc[(i + 1) % k], cyc[i])]
            if g not in seen:
                seen.add(g)
                stack.append(g)
    if len(seen) != F:
        raise InternalError('C3: surface not connected')
    if V - E + F != 2:
        raise InternalError('C3: Euler characteristic %d' % (V - E + F))
    if not (USE_LOCAL_CERTIFICATE and _local_certificate(cx, dedge, budget)):
        _global_containment(cx, budget)
        budget.seconds['containment_method'] = 'k-d tree (global)'
    else:
        budget.seconds['containment_method'] = 'star-shaped + local convexity'
    return V, E, F


RAY_DIRECTIONS = ((1, 0, 0), (7, 3, 5), (-11, 13, 2), (5, -17, 19), (23, 29, -31), (-37, 41, 43))


def _local_certificate(cx, dedge, budget):
    """C4/C5 by a linear-size certificate (docs/verification.md, Section 3b):
    L1  a rational point o lies strictly inside every face plane, and one ray
        from o meets exactly one fan triangle (radial degree 1);
    L2  at every vertex v, for faces f, g through v, every vertex of g not on f
        satisfies a_f.x < b_f.
    With C1-C3 this makes the region bounded by the surface closed, connected,
    star-shaped and locally convex, hence convex (Tietze-Nakajima).
    Returns False (caller falls back to the global k-d tree check) if no
    suitable o or generic ray was found; raises InternalError if L2 fails."""
    verts, faces = cx.verts, cx.faces
    vbits = max(max(abs(c).bit_length() for c in X) for X in verts)
    pbits = max(max(abs(c).bit_length() for c in a) + abs(b).bit_length() for a, b, _ in faces)
    w = bit_weight(vbits + pbits)
    # --- choose o
    if all(b > 0 for a, b, _ in faces):
        O, Do = (0, 0, 0), 1
    else:
        n = len(verts)
        avg = [sum(_approx(X[k], X[3]) for X in verts) / n for k in range(3)]
        if not all(math.isfinite(x) and abs(x) < 1e250 for x in avg):
            return False                 # heuristic point unusable: global fallback
        Do = 1 << 60
        O = tuple(int(round(x * Do)) for x in avg)
    cnt = 0
    for a, b, _ in faces:
        cnt += 1
        if a[0] * O[0] + a[1] * O[1] + a[2] * O[2] - b * Do >= 0:
            budget.add_tree(cnt * w)
            return False
    budget.add_tree(cnt * w)
    # --- radial degree with one generic ray
    rel = [(X[0] * Do - O[0] * X[3], X[1] * Do - O[1] * X[3], X[2] * Do - O[2] * X[3])
           for X in verts]           # positive multiples of v - o
    degree_ok = False
    for r in RAY_DIRECTIONS:
        hits = 0
        ambiguous = False
        cnt = 0
        for a, b, cyc in faces:
            p0 = rel[cyc[0]]
            r_p0 = _cross(r, p0)
            for i in range(1, len(cyc) - 1):
                p1, p2 = rel[cyc[i]], rel[cyc[i + 1]]
                cnt += 1
                d1 = _dot3(r_p0, p1)                   # det(r, p0, p1)
                if d1 < 0:
                    continue
                d2 = _dot3(_cross(r, p1), p2)          # det(r, p1, p2)
                if d2 < 0:
                    continue
                d3 = _dot3(_cross(r, p2), p0)          # det(r, p2, p0)
                if d3 < 0:
                    continue
                if d1 == 0 or d2 == 0 or d3 == 0:
                    ambiguous = True
                    break
                hits += 1
            if ambiguous:
                break
        budget.add_tree(cnt * w)
        if ambiguous:
            continue
        if hits != 1:
            raise InternalError('L1: radial degree %d' % hits)
        degree_ok = True
        break
    if not degree_ok:
        return False
    # --- local convexity at every vertex
    incident = {}
    for (u, x), fi in dedge.items():
        incident.setdefault(u, []).append(fi)
    cnt = 0
    for v, fl in incident.items():
        for f in fl:
            a, b, cyc_f = faces[f]
            a0, a1, a2 = a
            on_f = set(cyc_f)
            for g in fl:
                if g == f:
                    continue
                for x in faces[g][2]:
                    if x in on_f:
                        continue
                    X = verts[x]
                    cnt += 1
                    if a0 * X[0] + a1 * X[1] + a2 * X[2] - b * X[3] >= 0:
                        raise InternalError('L2: surface not locally convex')
    budget.add_tree(cnt * w)
    return True


def _global_containment(cx, budget):
    """C4/C5 with an exact integer k-d tree: prune a box only when the maximum
    of a.x over the (outward-rounded) box is provably < b."""
    S = TREE_SCALE_BITS
    verts, faces = cx.verts, cx.faces
    lo = []
    hi = []
    for X in verts:
        W = X[3]
        l = tuple((X[k] << S) // W for k in range(3))
        h = tuple(-((-X[k] << S) // W) for k in range(3))
        lo.append(l)
        hi.append(h)
    maxbits = max(max(abs(c).bit_length() for c in a) + abs(b).bit_length() for a, b, _ in faces)
    maxbits += max(max(abs(c).bit_length() for c in l + h) for l, h in zip(lo, hi))
    wbox = bit_weight(maxbits)
    vbits = max(max(abs(c).bit_length() for c in X) for X in verts)
    wpt = bit_weight(maxbits + vbits)
    # build tree: nodes = [lo3, hi3, left, right, items]
    LEAF = 8

    def build(idx, depth):
        nlo = [min(lo[i][k] for i in idx) for k in range(3)]
        nhi = [max(hi[i][k] for i in idx) for k in range(3)]
        if len(idx) <= LEAF:
            return (nlo, nhi, None, None, idx)
        ext = [nhi[k] - nlo[k] for k in range(3)]
        ax = max(range(3), key=ext.__getitem__)
        idx = sorted(idx, key=lambda i: lo[i][ax])
        m = len(idx) // 2
        return (nlo, nhi, build(idx[:m], depth + 1), build(idx[m:], depth + 1), None)
    sys.setrecursionlimit(max(10000, sys.getrecursionlimit()))
    root = build(list(range(len(verts))), 0)
    for fi, (a, b, cyc) in enumerate(faces):
        a0, a1, a2 = a
        bS = b << S
        onface = set(cyc)
        st = [root]
        nb = 0
        npnt = 0
        while st:
            node = st.pop()
            nlo, nhi, left, right, items = node
            nb += 1
            m = (a0 * (nhi[0] if a0 > 0 else nlo[0]) + a1 * (nhi[1] if a1 > 0 else nlo[1])
                 + a2 * (nhi[2] if a2 > 0 else nlo[2]))
            if m < bS:
                continue
            if items is None:
                st.append(left)
                st.append(right)
                continue
            for i in items:
                if i in onface:
                    continue
                npnt += 1
                X = verts[i]
                if a0 * X[0] + a1 * X[1] + a2 * X[2] - b * X[3] >= 0:
                    raise InternalError('C5: a vertex violates or touches face plane %d' % fi)
        budget.add_tree(nb * wbox + npnt * wpt)


# ---------------------------------------------------------------- centroid
def _fan(cx):
    verts = cx.verts
    for a, b, cyc in cx.faces:
        v0 = verts[cyc[0]]
        for i in range(1, len(cyc) - 1):
            yield v0, verts[cyc[i]], verts[cyc[i + 1]]


def _tet_terms(v0, v1, v2):
    x0, y0, z0, w0 = v0
    x1, y1, z1, w1 = v1
    x2, y2, z2, w2 = v2
    d = (x0 * (y1 * z2 - z1 * y2) - y0 * (x1 * z2 - z1 * x2) + z0 * (x1 * y2 - y1 * x2))
    w12, w02, w01 = w1 * w2, w0 * w2, w0 * w1
    W = w0 * w12
    s = (x0 * w12 + x1 * w02 + x2 * w01, y0 * w12 + y1 * w02 + y2 * w01,
         z0 * w12 + z1 * w02 + z2 * w01)
    return d, W, s


def _scale_shift(cx):
    """Extra fixed-point bits for small bodies: about 3 bits per halving of
    the largest vertex coordinate below 1 (the volume scales as length^3)."""
    s = max(max(abs(c).bit_length() for c in X[:3]) - X[3].bit_length() for X in cx.verts)
    return 3 * max(0, -s) + 64 if s < 0 else 0


def centroid_enclosure(cx, K):
    """Rigorous fixed-point enclosure.  6*vol = sum d/W; 24*moment = sum d*s/W^2;
    each term is floored at 2^-K, so the exact sums lie in [S, S + n] / 2^K.
    Returns None if the volume enclosure is not strictly positive (caller
    refines K or uses the exact centroid)."""
    K = K + _scale_shift(cx)
    n = 0
    v6 = 0
    m0 = m1 = m2 = 0
    for v0, v1, v2 in _fan(cx):
        d, W, s = _tet_terms(v0, v1, v2)
        n += 1
        if d == 0:
            continue
        v6 += (d << K) // W
        W2 = W * W
        dK = d << K
        m0 += (dK * s[0]) // W2
        m1 += (dK * s[1]) // W2
        m2 += (dK * s[2]) // W2
    vlo, vhi = Q(v6, 1 << K), Q(v6 + n, 1 << K)
    if vlo <= 0:
        return None                      # precision too coarse for this scale
    box = []
    for m in (m0, m1, m2):
        mlo, mhi = Q(m, 1 << K), Q(m + n, 1 << K)
        cands = [mlo / (4 * vlo), mlo / (4 * vhi), mhi / (4 * vlo), mhi / (4 * vhi)]
        box.append((min(cands), max(cands)))
    C = []
    R = 0
    for lo, hi in box:
        c = math.floor((lo + hi) / 2 * (1 << K))
        C.append(c)
        cq = Q(c, 1 << K)
        r = max(hi - cq, cq - lo) * (1 << K)
        R = max(R, math.ceil(r) + 1)
    return {'K': K, 'C': tuple(C), 'R': R, 'volume': (vlo / 6, vhi / 6), 'box': box}


def centroid_exact(cx):
    """Exact rational centroid, or None if its size exceeds EXACT_CENTROID_BITS."""
    v6 = Q(0)
    m = [Q(0), Q(0), Q(0)]
    for v0, v1, v2 in _fan(cx):
        d, W, s = _tet_terms(v0, v1, v2)
        if d == 0:
            continue
        v6 += Q(d, W)
        W2 = W * W
        for k in range(3):
            m[k] += Q(d * s[k], W2)
        size = v6.denominator.bit_length() + sum(x.denominator.bit_length() for x in m)
        if size > EXACT_CENTROID_BITS:
            return None
    c = [mk / (4 * v6) for mk in m]
    den = 1
    for x in c:
        den = _lcm(den, x.denominator)
    return {'C': tuple(x.numerator * (den // x.denominator) for x in c), 'D': den,
            'volume': v6 / 6, 'rational': c}


# ---------------------------------------------------------------- equilibria
def edge_predicates(cx, enc, exact, budget, need=None):
    """For every directed edge (u,w) lying in face f (CCW):
      t[(u,w)]     = sign of ((a_f x (w-u)) . (c-u))  > 0 : c's foot on the face
                     plane lies strictly on the inner side of this edge;
      sig[(u,w)]   = sign of ((c-u) . (w-u))          > 0 : c's foot on the edge
                     line lies strictly beyond u in the direction of w.
    Signs are decided with the enclosure when the margin exceeds the
    enclosure error, otherwise with the exact centroid; None if neither."""
    verts = cx.verts
    t = {}
    sig = {}
    undecided = 0
    if enc is not None:
        K, C, R = enc['K'], enc['C'], enc['R']
        two = 1 << K
        Du = [(C[0] * X[3] - X[0] * two, C[1] * X[3] - X[1] * two, C[2] * X[3] - X[2] * two)
              for X in verts]
    if exact is not None:
        Ce, De = exact['C'], exact['D']
        De_u = [(Ce[0] * X[3] - X[0] * De, Ce[1] * X[3] - X[1] * De, Ce[2] * X[3] - X[2] * De)
                for X in verts]
    bits = max(max(abs(c).bit_length() for c in X) for X in verts)
    if enc is not None:
        bits += max(abs(c).bit_length() for c in enc['C'])
    w = bit_weight(2 * bits)
    cnt = 0
    for a, b, cyc in cx.faces:
        k = len(cyc)
        for i in range(k):
            u, wv = cyc[i], cyc[(i + 1) % k]
            if need is not None and (u, wv) not in need:
                continue
            U, Wt = verts[u], verts[wv]
            ep = _diff(U, Wt)
            m = _cross(a, ep)
            st = ss = None
            cnt += 2
            if enc is not None:
                du = Du[u]
                Wu = U[3]
                T = _dot3(m, du)
                if abs(T) > Wu * R * (abs(m[0]) + abs(m[1]) + abs(m[2])):
                    st = 1 if T > 0 else -1
                Sg = _dot3(ep, du)
                if abs(Sg) > Wu * R * (abs(ep[0]) + abs(ep[1]) + abs(ep[2])):
                    ss = 1 if Sg > 0 else -1
            if exact is not None and (st is None or ss is None):
                de = De_u[u]
                if st is None:
                    T = _dot3(m, de)
                    st = (T > 0) - (T < 0)
                if ss is None:
                    Sg = _dot3(ep, de)
                    ss = (Sg > 0) - (Sg < 0)
            if st is None or ss is None:
                undecided += 1
            t[(u, wv)] = st
            sig[(u, wv)] = ss
    budget.add_pred(cnt * w)
    return t, sig, undecided


def classify(cx, t, sig):
    """Count nondegenerate equilibria; raise Degenerate on an exact tie."""
    stable, saddle, unstable = [], [], []
    for fi, (a, b, cyc) in enumerate(cx.faces):
        k = len(cyc)
        vals = [t[(cyc[i], cyc[(i + 1) % k])] for i in range(k)]
        if all(x > 0 for x in vals):
            stable.append(fi)
        elif all(x >= 0 for x in vals):
            raise Degenerate('Degenerate equilibrium: the centroid projects onto the '
                             'boundary of face %s.' % _flabel(cx, fi))
    for (u, w) in t:
        if u > w:
            continue
        s1, s2 = sig[(u, w)], sig[(w, u)]
        if s1 > 0 and s2 > 0:
            t1, t2 = t[(u, w)], t[(w, u)]
            if t1 > 0 and t2 > 0:
                saddle.append((u, w))
            elif t1 >= 0 and t2 >= 0:
                raise Degenerate('Degenerate equilibrium on the edge between vertices '
                                 '%s and %s.' % (_vlabel(cx, u), _vlabel(cx, w)))
    out = {}
    for (u, w), s in sig.items():
        out.setdefault(u, []).append(s)
    for v, vals in out.items():
        if all(x > 0 for x in vals):
            unstable.append(v)
        elif all(x >= 0 for x in vals):
            raise Degenerate('Degenerate equilibrium at vertex %s.' % _vlabel(cx, v))
    return stable, saddle, unstable


def _flabel(cx, fi):
    return str(cx.face_label[fi]) if cx.face_label is not None else 'with plane %s' % (
        [str(x) for x in cx.faces[fi][0]] + [str(cx.faces[fi][1])])


def _vlabel(cx, v):
    return str(cx.vert_label[v]) if cx.vert_label is not None else _qstr3(cx.verts[v])


def _qstr(x):
    x = Q(x)
    return str(x.numerator) if x.denominator == 1 else '%d/%d' % (x.numerator, x.denominator)


def _qstr3(X):
    return [_qstr(Q(X[k], X[3])) for k in range(3)]


def _dec(x, digits=20):
    x = Q(x)
    sgn = '-' if x < 0 else ''
    x = abs(x)
    ip = x.numerator // x.denominator
    frac = x - ip
    s = str(ip)
    if digits:
        f = (frac.numerator * 10 ** digits) // frac.denominator
        s += '.' + str(f).rjust(digits, '0')
    return sgn + s


# ---------------------------------------------------------------- driver
def records(S, U, F, V):
    """Return (primary, secondary, report_only) blocks in hierarchy order."""
    eligible = {'mono_monostatic_faces': S == 1 and U == 1, 'monostable_faces': S == 1,
                'monostable_vertices': S == 1, 'mono_unstable_vertices': U == 1}

    def scored(key, spec):
        val = F if spec['metric'] == 'F' else V
        ok = eligible[key]
        r = {'record': key, 'class': spec['class'], 'eligible': ok, 'metric': spec['metric'],
             'value': val if ok else None,
             'verified_public_baseline': spec['verified_public_baseline'],
             'strictly_beats_verified_public_baseline':
                 (val < spec['verified_public_baseline']) if ok else None,
             'baseline_source': spec['baseline_source']}
        for extra in ('note', 'context'):
            if extra in spec:
                r[extra] = spec[extra]
        return r
    primary = [scored(k, v) for k, v in PRIMARY.items()][0]
    secondary = {k: scored(k, v) for k, v in SECONDARY.items()}
    report = {}
    for key, spec in REPORT_ONLY.items():
        ok = eligible[key]
        report[key] = {'record': key, 'class': spec['class'], 'eligible': ok,
                       'metric': spec['metric'], 'value': (V if ok else None),
                       'report_only': True, 'context': spec['context']}
    return primary, secondary, report


def check(path, verbose=False):
    t0 = time.time()
    timings = {}
    budget = Budget()

    def lap(name):
        timings[name] = round(time.time() - t0, 3)
        if verbose:
            print('[%8.2fs] %s' % (time.time() - t0, name), file=sys.stderr)
    kind, data = read_submission(path)
    lap('parsed')
    cx = build_certified_complex(kind, data, budget)
    V = len(cx.verts)
    F = len(cx.faces)
    E = V + F - 2
    lap('hull and certified boundary complex')
    exact = None
    exact_tried = False
    level = 0
    enc = centroid_enclosure(cx, ENCLOSURE_BITS[0])
    while enc is None and level + 1 < len(ENCLOSURE_BITS):
        level += 1
        enc = centroid_enclosure(cx, ENCLOSURE_BITS[level])
    lap('centroid enclosure')
    if enc is None:
        exact_tried = True
        exact = centroid_exact(cx)
        if exact is None:
            raise ResourceLimit('No positive volume enclosure up to %d bits and the exact '
                                'centroid exceeds %d bits.' % (ENCLOSURE_BITS[-1],
                                                               EXACT_CENTROID_BITS))
        t, sig, und = edge_predicates(cx, None, exact, budget)
    else:
        t, sig, und = edge_predicates(cx, enc, None, budget)
    lap('predicates')
    while und:
        need = {e for e in t if t[e] is None or sig[e] is None}
        if not exact_tried:
            exact_tried = True
            exact = centroid_exact(cx)
            lap('exact centroid attempt')
            if exact is not None:
                t2, s2, und = edge_predicates(cx, None, exact, budget, need)
                t.update(t2)
                sig.update(s2)
                continue
        level += 1
        if level >= len(ENCLOSURE_BITS):
            raise ResourceLimit('%d equilibrium signs could not be decided: the exact '
                                'centroid exceeds %d bits and the finest enclosure is '
                                'too coarse.' % (und, EXACT_CENTROID_BITS))
        enc2 = centroid_enclosure(cx, ENCLOSURE_BITS[level])
        if enc2 is None:
            continue
        enc = enc2
        t2, s2, und = edge_predicates(cx, enc, None, budget, need)
        t.update(t2)
        sig.update(s2)
        lap('refined enclosure K=%d' % ENCLOSURE_BITS[level])
    stable, saddle, unstable = classify(cx, t, sig)
    lap('classified')
    S, H, U = len(stable), len(saddle), len(unstable)
    if S - H + U != 2:
        raise InternalError('Poincare-Hopf check failed: S-H+U=%d' % (S - H + U))
    primary, secondary, report = records(S, U, F, V)
    res = {
        'status': 'valid', 'valid': True,
        'primary_target': primary,
        'secondary_records': secondary,
        'report_only': report,
        'representation': kind,
        'F': F, 'E': E, 'V': V, 'S': S, 'H': H, 'U': U,
        'euler_V_minus_E_plus_F': V - E + F, 'S_minus_H_plus_U': S - H + U,
        'class': {'mono_monostatic': S == 1 and U == 1, 'monostable': S == 1,
                  'mono_unstable': U == 1},
        'stable_faces': [_flabel(cx, f) for f in stable[:50]],
        'unstable_vertices': [_vlabel(cx, v) for v in unstable[:50]],
        'saddle_edges': [[_vlabel(cx, u), _vlabel(cx, w)] for u, w in saddle[:50]],
        'centroid': {
            'exact': [_qstr(x) for x in exact['rational']] if exact is not None and
            sum(len(_qstr(x)) for x in exact['rational']) < 3000 else None,
            'enclosure_decimal': ([[_dec(lo), _dec(hi)] for lo, hi in enc['box']]
                                  if enc is not None else None),
            'enclosure_bits': enc['K'] if enc is not None else None,
            'decided_with_exact_centroid': exact is not None,
        },
        'volume_decimal': ([_dec(enc['volume'][0]), _dec(enc['volume'][1])] if enc is not None
                           else [_dec(exact['volume'])] * 2),
        'work': {'hull': budget.hull, 'containment': budget.tree, 'predicates': budget.pred},
        'seconds': timings,
        'seconds_detail': budget.seconds,
    }
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('submission', help='directory containing polyhedron.json, or the file')
    ap.add_argument('-v', '--verbose', action='store_true')
    args = ap.parse_args(argv)
    try:
        res = check(args.submission, args.verbose)
        code = 0
    except Degenerate as exc:
        res = {'status': 'invalid', 'valid': False, 'degenerate': True, 'reason': str(exc)}
        code = 1
    except Invalid as exc:
        res = {'status': 'invalid', 'valid': False, 'reason': str(exc)}
        code = 1
    except ResourceLimit as exc:
        res = {'status': 'inconclusive', 'valid': None, 'reason': str(exc)}
        code = 2
    except (InternalError, RecursionError, MemoryError) as exc:
        res = {'status': 'error', 'valid': None,
               'reason': 'Checker internal consistency failure (not a verdict): %s' % exc}
        code = 3
    except Exception as exc:  # any unexpected failure is not a verdict either
        res = {'status': 'error', 'valid': None,
               'reason': 'Unexpected checker failure (not a verdict): %s: %s'
                         % (type(exc).__name__, exc)}
        code = 3
    print(json.dumps(res, sort_keys=False))
    return code


if __name__ == '__main__':
    sys.exit(main())
