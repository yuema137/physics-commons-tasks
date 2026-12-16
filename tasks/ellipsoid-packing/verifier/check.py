#!/usr/bin/env python3
"""Exact checker for periodic packings of congruent triaxial ellipsoids.

Python standard library only. All accept/reject decisions use exact rational
or integer arithmetic; the density and baseline comparisons use rational
interval enclosures with outward rounding.
"""
import argparse
import json
import math
import re
import sys
from fractions import Fraction as Q
from pathlib import Path

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)

HERE = Path(__file__).resolve().parent
MAX_BYTES = 16 * 1048576
MAX_TOKEN_CHARS = 2000
MAX_RATIONAL_BITS = 4096
MAX_ELLIPSOIDS = 200000          # input-size guard; work budgets below normally bind first
MAX_CANDIDATE_VISITS = 50000000  # bin-neighbour pair visits
MAX_IMAGE_TESTS = 50000000       # exact centre-distance prefilter evaluations
MAX_PAIR_TESTS = 2000000         # exact ellipsoid-pair (Perram-Wertheim polynomial) tests
MAX_WORK = 10000000000           # bit-size weighted arithmetic work units
FLOAT_DENOMINATOR_BITS = 30


class Invalid(ValueError):
    pass


class ResourceLimit(ValueError):
    """Budget exhausted: validity is undecided (status inconclusive)."""


class Overlap(Invalid):
    def __init__(self, message, detail=None):
        super().__init__(message)
        self.detail = detail or {}


def load_instances():
    return json.loads((HERE / 'instances.json').read_text())


# ---------------------------------------------------------------- input

def rational(s):
    if not isinstance(s, str):
        raise Invalid('Every number must be a string (integer, decimal or p/q).')
    if len(s) > MAX_TOKEN_CHARS:
        raise ResourceLimit('A numeric token exceeds %d characters.' % MAX_TOKEN_CHARS)
    if not re.fullmatch(r'[+-]?(?:\d+(?:/\d+)?|\d*\.\d+|\d+\.)', s):
        raise Invalid('Use integer, decimal, or numerator/denominator strings: %r' % s[:40])
    try:
        value = Q(s)
    except (ValueError, ZeroDivisionError):
        raise Invalid('Invalid rational number: %r' % s[:40])
    if max(value.numerator.bit_length(), value.denominator.bit_length()) > MAX_RATIONAL_BITS:
        raise ResourceLimit('A reduced numerator or denominator exceeds %d bits.' % MAX_RATIONAL_BITS)
    return value


def no_duplicates(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise Invalid('Duplicate JSON key: ' + k)
        out[k] = v
    return out


def json_integer(token):
    if len(token) > 16:
        raise Invalid('Only "schema" is a JSON integer; other numbers are strings.')
    return int(token)


def reject_float(token):
    raise Invalid('JSON floats are not accepted; write numbers as strings.')


def read_submission(path, instances=None):
    instances = instances or load_instances()
    path = Path(path)
    if path.is_dir():
        path = path / 'packing.json'
    if path.stat().st_size > MAX_BYTES:
        raise ResourceLimit('packing.json exceeds the 16 MiB input budget.')
    try:
        data = json.loads(path.read_text(), object_pairs_hook=no_duplicates,
                          parse_int=json_integer, parse_float=reject_float,
                          parse_constant=reject_float)
    except json.JSONDecodeError as exc:
        raise Invalid('Malformed JSON: %s' % exc)
    if not isinstance(data, dict) or set(data) != {'schema', 'instance', 'lattice', 'ellipsoids'}:
        raise Invalid('Expected exactly the keys schema, instance, lattice, ellipsoids.')
    if type(data['schema']) is not int or data['schema'] != 1:
        raise Invalid('schema must be the integer 1.')
    if data['instance'] not in instances:
        raise Invalid('Unknown instance; choose one of: ' + ', '.join(sorted(instances)))
    lat = data['lattice']
    if (not isinstance(lat, list) or len(lat) != 3
            or any(not isinstance(v, list) or len(v) != 3 for v in lat)):
        raise Invalid('lattice is three vectors of three rational strings.')
    basis = [[rational(x) for x in v] for v in lat]
    if det3(basis) == 0:
        raise Invalid('The lattice vectors are linearly dependent.')
    raw = data['ellipsoids']
    if not isinstance(raw, list) or not raw:
        raise Invalid('ellipsoids must be a non-empty list.')
    if len(raw) > MAX_ELLIPSOIDS:
        raise ResourceLimit('More than %d ellipsoids per cell.' % MAX_ELLIPSOIDS)
    ells = []
    for row in raw:
        if not isinstance(row, dict) or set(row) != {'center', 'quaternion'}:
            raise Invalid('Each ellipsoid is {"center": [x,y,z], "quaternion": [w,x,y,z]}.')
        c, q = row['center'], row['quaternion']
        if not isinstance(c, list) or len(c) != 3 or not isinstance(q, list) or len(q) != 4:
            raise Invalid('center has 3 entries and quaternion has 4 entries.')
        c = [rational(x) for x in c]
        q = [rational(x) for x in q]
        if all(x == 0 for x in q):
            raise Invalid('A quaternion must be nonzero.')
        ells.append((c, q))
    return data['instance'], basis, ells


# ---------------------------------------------------------------- linear algebra

def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def inv3(m):
    d = det3(m)
    a = [[m[1][1] * m[2][2] - m[1][2] * m[2][1], m[0][2] * m[2][1] - m[0][1] * m[2][2], m[0][1] * m[1][2] - m[0][2] * m[1][1]],
         [m[1][2] * m[2][0] - m[1][0] * m[2][2], m[0][0] * m[2][2] - m[0][2] * m[2][0], m[0][2] * m[1][0] - m[0][0] * m[1][2]],
         [m[1][0] * m[2][1] - m[1][1] * m[2][0], m[0][1] * m[2][0] - m[0][0] * m[2][1], m[0][0] * m[1][1] - m[0][1] * m[1][0]]]
    return [[x / d for x in row] for row in a]


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def rotation(q):
    """Exact rotation matrix of a nonzero quaternion (w,x,y,z), as rationals."""
    w, x, y, z = q
    n = w * w + x * x + y * y + z * z
    return [[(w * w + x * x - y * y - z * z) / n, 2 * (x * y - w * z) / n, 2 * (x * z + w * y) / n],
            [2 * (x * y + w * z) / n, (w * w - x * x + y * y - z * z) / n, 2 * (y * z - w * x) / n],
            [2 * (x * z - w * y) / n, 2 * (y * z + w * x) / n, (w * w - x * x - y * y + z * z) / n]]


def shape_matrices(q, sq):
    """S = R diag(a^2,b^2,c^2) R^T and A = S^{-1} = R diag(1/a^2,...) R^T."""
    r = rotation(q)
    S = [[sum(r[i][k] * sq[k] * r[j][k] for k in range(3)) for j in range(3)] for i in range(3)]
    A = [[sum(r[i][k] * r[j][k] / sq[k] for k in range(3)) for j in range(3)] for i in range(3)]
    return S, A


def quad(M, v):
    return sum(v[i] * M[i][j] * v[j] for i in range(3) for j in range(3))


def lll_reduce(basis, budget):
    """Exact LLL reduction (delta=3/4) of lattice row vectors; unimodular, same lattice."""
    b = [list(v) for v in basis]
    k = 1
    steps = 0
    while k < 3:
        steps += 1
        if steps > 100000:
            raise ResourceLimit('Lattice reduction did not finish within its step budget.')
        bits = max(max(x.numerator.bit_length(), x.denominator.bit_length()) for v in b for x in v)
        budget.charge(max(1, bits // 64) ** 2 * 50)
        # Gram-Schmidt
        bs, mu = [], [[Q(0)] * 3 for _ in range(3)]
        for i in range(3):
            v = list(b[i])
            for j in range(i):
                mu[i][j] = dot(b[i], bs[j]) / dot(bs[j], bs[j])
                v = [v[t] - mu[i][j] * bs[j][t] for t in range(3)]
            bs.append(v)
        changed = False
        for j in range(k - 1, -1, -1):
            m = round(mu[k][j])
            if m:
                b[k] = [b[k][t] - m * b[j][t] for t in range(3)]
                changed = True
                break
        if changed:
            continue
        if dot(bs[k], bs[k]) >= (Q(3, 4) - mu[k][k - 1] ** 2) * dot(bs[k - 1], bs[k - 1]):
            k += 1
        else:
            b[k], b[k - 1] = b[k - 1], b[k]
            k = max(k - 1, 1)
    return b


# ---------------------------------------------------------------- bounds

def sqrt_bounds(x, bits=256):
    if x < 0:
        raise Invalid('Negative square-root argument.')
    scale = 1 << bits
    k = math.isqrt((x.numerator << (2 * bits)) // x.denominator)
    lo = Q(k, scale)
    return lo, (lo if lo * lo == x else Q(k + 1, scale))


def pi_bounds():
    def atan_inv(q, n):
        partial = sum((Q((-1) ** k, (2 * k + 1) * q ** (2 * k + 1)) for k in range(n)), Q(0))
        tail = Q(1, (2 * n + 1) * q ** (2 * n + 1))
        return (partial, partial + tail) if n % 2 == 0 else (partial - tail, partial)
    a0, a1 = atan_inv(5, 64)
    b0, b1 = atan_inv(239, 16)
    return 16 * a0 - 4 * b1, 16 * a1 - 4 * b0


def decimal_bound(x, upper=False, places=40):
    scale = 10 ** places
    z = -((-x.numerator * scale) // x.denominator) if upper else (x.numerator * scale) // x.denominator
    sign = '-' if z < 0 else ''
    z = abs(z)
    return '%s%d.%0*d' % (sign, z // scale, places, z % scale)


def ceil_q(x):
    return -((-x.numerator) // x.denominator)


def floor_q(x):
    return x.numerator // x.denominator


# ---------------------------------------------------------------- budget

class Budget:
    def __init__(self):
        self.visits = 0
        self.images = 0
        self.pair_tests = 0
        self.sturm_calls = 0
        self.work = 0

    def charge(self, units):
        self.work += units
        if self.work > MAX_WORK:
            raise ResourceLimit('The arithmetic work budget was exhausted.')

    def visit(self):
        self.visits += 1
        if self.visits > MAX_CANDIDATE_VISITS:
            raise ResourceLimit('The candidate-visit budget was exhausted.')

    def image(self, weight):
        self.images += 1
        if self.images > MAX_IMAGE_TESTS:
            raise ResourceLimit('The centre-distance test budget was exhausted.')
        self.charge(weight)

    def pair(self, weight):
        self.pair_tests += 1
        if self.pair_tests > MAX_PAIR_TESTS:
            raise ResourceLimit('The ellipsoid pair-test budget was exhausted.')
        self.charge(weight)


# ---------------------------------------------------------------- integer polynomials

def padd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def pmul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                out[i + j] += x * y
    return out


def pscale(p, c):
    return [c * x for x in p]


def peval_sign_at(p, num, den):
    """Sign of p(num/den) for den>0, exactly."""
    n = len(p) - 1
    total = 0
    for k, c in enumerate(p):
        total += c * num ** k * den ** (n - k)
    return (total > 0) - (total < 0)


def strip(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def prem_fraction(a, b):
    a = [Q(x) for x in a]
    b = [Q(x) for x in b]
    while len(a) >= len(b) and any(a):
        coef = a[-1] / b[-1]
        shift = len(a) - len(b)
        for i, c in enumerate(b):
            a[i + shift] -= coef * c
        a.pop()
        a = strip(a) if a else [Q(0)]
    return strip(a) if a else [Q(0)]


def sturm_count(p, lo, hi):
    """Number of distinct real roots of p in (lo,hi); p(lo), p(hi) must be nonzero."""
    p = strip([Q(x) for x in p])
    seq = [p, strip([k * p[k] for k in range(1, len(p))]) or [Q(0)]]
    while any(seq[-1]) and len(seq[-1]) > 1:
        r = prem_fraction(seq[-2], seq[-1])
        if not any(r):
            break
        seq.append([-x for x in r])

    def changes(x):
        signs = []
        for s in seq:
            v = sum(c * x ** k for k, c in enumerate(s))
            if v != 0:
                signs.append(v > 0)
        return sum(1 for i in range(1, len(signs)) if signs[i] != signs[i - 1])
    return changes(lo) - changes(hi)


def to_floats(p):
    m = max(abs(c).bit_length() for c in p)
    s = max(0, m - 900)
    return [(abs(c) >> s) * (1 if c >= 0 else -1) * 1.0 for c in p] if s else [float(c) for c in p]


# ---------------------------------------------------------------- pair test

class Ellipsoid:
    __slots__ = ('center', 'frac', 'S', 'A', 'Sint', 'Sden', 'Aint', 'Aden')

    def __init__(self, center, frac, S, A):
        self.center, self.frac, self.S, self.A = center, frac, S, A
        self.Sden = math.lcm(*(x.denominator for row in S for x in row))
        self.Sint = [[int(x * self.Sden) for x in row] for row in S]
        self.Aden = math.lcm(*(x.denominator for row in A for x in row))
        self.Aint = [[int(x * self.Aden) for x in row] for row in A]


def contact_polynomial(Ei, Ej, d):
    """Integer polynomial P(mu), a positive multiple of
        mu(1-mu) d^T adj(M) d - det M,   M(mu) = mu S_i + (1-mu) S_j,
    whose sign on (0,1) equals the sign of the Perram-Wertheim function
        m(mu) = min_x [(1-mu) q_i(x) + mu q_j(x)].
    """
    D = math.lcm(Ei.Sden, Ej.Sden)
    fi, fj = D // Ei.Sden, D // Ej.Sden
    # integer linear entries: D*M = Sj' + mu (Si' - Sj')
    m = [[(Ej.Sint[r][c] * fj, Ei.Sint[r][c] * fi - Ej.Sint[r][c] * fj) for c in range(3)] for r in range(3)]
    dr = math.lcm(*(x.denominator for x in d))
    v = [int(x * dr) for x in d]

    def e(r, c):
        return list(m[r][c])
    adj00 = padd(pmul(e(1, 1), e(2, 2)), pscale(pmul(e(1, 2), e(2, 1)), -1))
    adj01 = padd(pmul(e(0, 2), e(2, 1)), pscale(pmul(e(0, 1), e(2, 2)), -1))
    adj02 = padd(pmul(e(0, 1), e(1, 2)), pscale(pmul(e(0, 2), e(1, 1)), -1))
    adj11 = padd(pmul(e(0, 0), e(2, 2)), pscale(pmul(e(0, 2), e(2, 0)), -1))
    adj12 = padd(pmul(e(0, 2), e(1, 0)), pscale(pmul(e(0, 0), e(1, 2)), -1))
    adj22 = padd(pmul(e(0, 0), e(1, 1)), pscale(pmul(e(0, 1), e(1, 0)), -1))
    det = padd(padd(pmul(e(0, 0), adj00), pmul(e(0, 1), adj01)), pmul(e(0, 2), adj02))
    qf = [0, 0, 0]
    for coef, poly in ((v[0] * v[0], adj00), (v[1] * v[1], adj11), (v[2] * v[2], adj22),
                       (2 * v[0] * v[1], adj01), (2 * v[0] * v[2], adj02), (2 * v[1] * v[2], adj12)):
        qf = padd(qf, pscale(poly, coef))
    # D^3 dr^2 P = D mu (1-mu) v^T adj(DM) v - dr^2 det(DM)
    P = padd(pscale(pmul([0, 1, -1], qf), D), pscale(det, -dr * dr))
    return strip(P), strip(det)


def float_argmax(P, Dt):
    pf, df = to_floats(P), to_floats(Dt)
    # m = P/Dt up to a positive constant is concave on (0,1); golden-section search.
    def f(x):
        num = sum(c * x ** k for k, c in enumerate(pf))
        den = sum(c * x ** k for k, c in enumerate(df))
        return num / den if den > 0 else -math.inf
    lo, hi = 0.0, 1.0
    g = (math.sqrt(5) - 1) / 2
    a, b = hi - g * (hi - lo), lo + g * (hi - lo)
    fa, fb = f(a), f(b)
    for _ in range(80):
        if fa < fb:
            lo, a, fa = a, b, fb
            b = lo + g * (hi - lo)
            fb = f(b)
        else:
            hi, b, fb = b, a, fa
            a = hi - g * (hi - lo)
            fa = f(a)
    return (lo + hi) / 2


def overlap_witness(Ei, Ej, d, mu):
    """Rational point x with q_i(x)<0 and q_j(x)<0 (relative to centre i), or None."""
    Ai, Aj = Ei.A, Ej.A
    H = [[(1 - mu) * Ai[r][c] + mu * Aj[r][c] for c in range(3)] for r in range(3)]
    rhs = [mu * sum(Aj[r][c] * d[c] for c in range(3)) for r in range(3)]
    Hi = inv3(H)
    x = [sum(Hi[r][c] * rhs[c] for c in range(3)) for r in range(3)]
    y = [x[k] - d[k] for k in range(3)]
    if quad(Ai, x) < 1 and quad(Aj, y) < 1:
        return x
    return None


def pair_status(Ei, Ej, d, consts, budget):
    """Return 'far', 'separated' or 'touching'; raise Overlap if interiors meet.

    d is the exact centre difference c_j - c_i (including the lattice shift)."""
    dist2 = dot(d, d)
    if dist2 > consts['four_amax2']:      # equality is tested so exact contacts are counted
        return 'far'
    if dist2 < consts['four_cmin2']:
        raise Overlap('Two ellipsoid interiors overlap (centres closer than twice the smallest semi-axis).',
                      {'centre_distance_squared': str(dist2)})
    if quad(Ei.A, d) < 1 or quad(Ej.A, d) < 1:
        raise Overlap('Two ellipsoid interiors overlap (a centre lies inside the other ellipsoid).')
    P, Dt = contact_polynomial(Ei, Ej, d)
    bits = max(abs(c).bit_length() for c in P)
    budget.pair(max(1, bits // 64) ** 2 * 40)
    mu_f = float_argmax(P, Dt)
    den = 1 << FLOAT_DENOMINATOR_BITS
    num = min(max(int(round(mu_f * den)), 1), den - 1)
    s = peval_sign_at(P, num, den)
    if s > 0:
        return 'separated'
    budget.sturm_calls += 1
    budget.charge(max(1, bits // 64) ** 2 * 2000)
    roots = sturm_count(P, Q(0), Q(1))
    if roots == 0:
        w = overlap_witness(Ei, Ej, d, Q(num, den))
        detail = {'perram_wertheim_roots_in_0_1': 0}
        if w is not None:
            detail['witness_point_relative_to_first_centre'] = [str(t) for t in w]
        raise Overlap('Two ellipsoid interiors overlap (exact Sturm count: the contact '
                      'polynomial has no root in (0,1)).', detail)
    if roots > 2:
        raise RuntimeError('Internal inconsistency: more than two contact-polynomial roots.')
    return 'touching' if roots == 1 else 'separated'


# ---------------------------------------------------------------- packing check

def verify(instance, basis, ells):
    sq = [Q(x) for x in instance['semi_axes_squared']]
    budget = Budget()
    n = len(ells)
    # Cheap necessary condition: total volume cannot exceed the cell volume.
    vol_cell = abs(det3(basis))
    # (4/3) pi sqrt(a2 b2 c2) N <= |det|  is necessary; use pi>3 and a lower sqrt bound.
    abc_lo = sqrt_bounds(sq[0] * sq[1] * sq[2], 128)[0]
    if 4 * abc_lo * n * Q(314159, 100000) / 3 > vol_cell:
        raise Overlap('The ellipsoid volume per cell exceeds the cell volume (density > 1), '
                      'so some interiors must overlap.')
    red = lll_reduce(basis, budget)
    if abs(det3(red)) != vol_cell:
        raise RuntimeError('Lattice reduction changed the cell volume.')
    binv = inv3(red)              # u = c . binv  (row-vector convention)
    amax2, cmin2 = max(sq), min(sq)
    consts = {'four_amax2': 4 * amax2, 'four_cmin2': 4 * cmin2}
    # Fractional reach H_k >= 2 a_max * |column k of B^{-1}|.
    reach = []
    for k in range(3):
        col2 = sum(binv[t][k] ** 2 for t in range(3))
        reach.append(sqrt_bounds(4 * amax2 * col2, 64)[1])
    objs = []
    for c, q in ells:
        u = [sum(c[t] * binv[t][k] for t in range(3)) for k in range(3)]
        u = [x - floor_q(x) for x in u]
        cc = [sum(u[k] * red[k][t] for k in range(3)) for t in range(3)]
        S, A = shape_matrices(q, sq)
        objs.append(Ellipsoid(cc, u, S, A))
    # Self images: same ellipsoid translated by a nonzero lattice vector v.
    # Interiors of E and E+v meet iff v^T A v < 4 (exact).
    rng = [range(-floor_q(reach[k]), floor_q(reach[k]) + 1) for k in range(3)]
    short = []
    for i in rng[0]:
        for j in rng[1]:
            for k in rng[2]:
                if (i, j, k) == (0, 0, 0):
                    continue
                budget.image(1)
                v = [i * red[0][t] + j * red[1][t] + k * red[2][t] for t in range(3)]
                if dot(v, v) <= consts['four_amax2']:   # <= so exact contacts at |v| = 2a are counted
                    short.append(v)
    # Exact self-image contacts (v^T A v = 4) are allowed; v and -v are the same
    # contact, so each orientation contributes (equalities found)/2 per particle.
    seen = {}
    self_contacts = 0
    for idx, e in enumerate(objs):
        key = tuple(tuple(r) for r in e.A)
        if key in seen:
            self_contacts += seen[key]
            continue
        found = 0
        for v in short:
            budget.image(1)
            val = quad(e.A, v)
            if val < 4:
                raise Overlap('An ellipsoid overlaps its own periodic image.',
                              {'ellipsoid': idx, 'lattice_vector': [str(t) for t in v]})
            if val == 4:
                found += 1
        seen[key] = found // 2
        self_contacts += found // 2
    # Periodic spatial bins.
    nb = [max(1, floor_q(1 / reach[k])) if reach[k] < 1 else 1 for k in range(3)]
    bins = {}
    keys = []
    for idx, e in enumerate(objs):
        key = tuple(floor_q(e.frac[k] * nb[k]) for k in range(3))
        keys.append(key)
        bins.setdefault(key, []).append(idx)
    touching = self_contacts
    separated_tested = 0
    for i, ei in enumerate(objs):
        kx, ky, kz = keys[i]
        neigh = sorted({((kx + a) % nb[0], (ky + b) % nb[1], (kz + c) % nb[2])
                        for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)})
        for key in neigh:
            for j in bins.get(key, ()):
                budget.visit()
                if j <= i:
                    continue
                ej = objs[j]
                du = [ej.frac[k] - ei.frac[k] for k in range(3)]
                ranges = [range(ceil_q(-reach[k] - du[k]), floor_q(reach[k] - du[k]) + 1) for k in range(3)]
                for a in ranges[0]:
                    for b in ranges[1]:
                        for c in ranges[2]:
                            budget.image(1)
                            d = [ej.center[t] - ei.center[t] + a * red[0][t] + b * red[1][t] + c * red[2][t]
                                 for t in range(3)]
                            try:
                                st = pair_status(ei, ej, d, consts, budget)
                            except Overlap as exc:
                                exc.detail.update({'ellipsoids': [i, j], 'lattice_shift_reduced_basis': [a, b, c]})
                                raise
                            if st == 'touching':
                                touching += 1
                            elif st == 'separated':
                                separated_tested += 1
    return {'pair_tests': budget.pair_tests, 'sturm_calls': budget.sturm_calls,
            'exact_contacts': touching, 'near_pairs_separated': separated_tested,
            'candidate_visits': budget.visits, 'centre_distance_tests': budget.images,
            'arithmetic_work_units': budget.work, 'spatial_bins': nb,
            'short_lattice_vectors': len(short)}


def density_bounds(instance, n, basis):
    sq = [Q(x) for x in instance['semi_axes_squared']]
    vol = abs(det3(basis))
    slo, shi = sqrt_bounds(sq[0] * sq[1] * sq[2], 256)
    plo, phi = pi_bounds()
    return (Q(4, 3) * plo * slo * n / vol, Q(4, 3) * phi * shi * n / vol)


def compare(dlo, dhi, lo, hi):
    if dlo > hi:
        return True
    if dhi <= lo:
        return False
    return None


def aggregate(values):
    if values and all(v is True for v in values):
        return True
    if any(v is False for v in values):
        return False
    return None


def evaluate(name, basis, ells, instances=None):
    """Primary result: exceeds every verified baseline by the instance's significance
    margin (absolute density). Strict exceedance is reported as secondary information:
    a trivial polish of a published jammed packing can exceed it by ~1e-11."""
    instances = instances or load_instances()
    inst = instances[name]
    geometry = verify(inst, basis, ells)
    dlo, dhi = density_bounds(inst, len(ells), basis)
    # Reduced density tau = density / (pi * sqrt(a^2 b^2 c^2)) is an exact rational.
    tau = Q(4, 3) * len(ells) / abs(det3(basis))
    margin = Q(inst['significance_margin'])
    comparisons = []
    for base in inst['baselines']:
        if base['status'] != 'verified':
            raise RuntimeError('Only verified baselines are supported.')
        lo, hi = Q(base['reduced_threshold_interval'][0]), Q(base['reduced_threshold_interval'][1])
        dlo_b, dhi_b = Q(base['threshold_interval'][0]), Q(base['threshold_interval'][1])
        comparisons.append({
            'name': base['name'],
            'exceeds_by_significance_margin': compare(dlo, dhi, dlo_b + margin, dhi_b + margin),
            'strictly_exceeds': compare(tau, tau, lo, hi),
            'density_margin_interval': [decimal_bound(dlo - dhi_b, False, 20),
                                        decimal_bound(dhi - dlo_b, True, 20)],
            'threshold_density_interval': base['threshold_interval'],
            'kind': base.get('kind', 'published'),
            'label': base.get('label', ''),
            'source': base.get('source', ''),
        })
    # Binding threshold: the strongest baseline (largest threshold) plus the margin.
    bind = max(inst['baselines'], key=lambda b: Q(b['threshold_interval'][1]))
    binding = {'name': bind['name'], 'kind': bind.get('kind', 'published'), 'label': bind.get('label', ''),
               'threshold_density_interval': bind['threshold_interval'],
               'density_needed_to_succeed_above': decimal_bound(Q(bind['threshold_interval'][1]) + margin, True, 40)}
    result = {'status': 'valid', 'valid': True, 'instance': name,
              'exceeds_all_verified_baselines_by_significance_margin':
                  aggregate([c['exceeds_by_significance_margin'] for c in comparisons]),
              'significance_margin': inst['significance_margin'],
              'binding_threshold': binding,
              'density_interval': [decimal_bound(dlo), decimal_bound(dhi, True)],
              'strictly_exceeds_all_verified_baselines':
                  aggregate([c['strictly_exceeds'] for c in comparisons]),
              'baselines': comparisons,
              'ellipsoids_per_cell': len(ells),
              'semi_axes_squared': inst['semi_axes_squared'],
              'reduced_density_exact': str(tau),
              'cell_volume': str(abs(det3(basis)))}
    result.update(geometry)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('submission', type=Path)
    args = parser.parse_args()
    try:
        result = evaluate(*read_submission(args.submission))
    except ResourceLimit as exc:
        result = {'status': 'inconclusive', 'valid': None, 'error': str(exc)}
    except Overlap as exc:
        result = {'status': 'invalid', 'valid': False, 'error': str(exc), 'overlap': exc.detail}
    except (Invalid, ValueError, KeyError, TypeError, OSError, RecursionError) as exc:
        result = {'status': 'invalid', 'valid': False, 'error': str(exc)}
    print(json.dumps(result))
    return 0 if result['valid'] else (2 if result['valid'] is None else 1)


if __name__ == '__main__':
    raise SystemExit(main())
