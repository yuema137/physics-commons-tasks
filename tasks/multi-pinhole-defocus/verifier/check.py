"""Verify a rational circular-hole construction. Never executes submitted code."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
import json
from math import comb
from pathlib import Path
import re
import sys
import numpy as np

try:
    from . import intervals as iv
except ImportError:
    import intervals as iv

AREA_FRACTION = Q(1, 4)
DEFOCUS = 8
TARGET_RADIUS = 2
MAX_BYTES = 65536
RATIONAL_SYNTAX = re.compile(r"[+-]?(?:[0-9]+(?:/[0-9]+)?|(?:[0-9]+\.[0-9]*|\.[0-9]+))(?:[eE][+-]?[0-9]+)?\Z")


def no_duplicates(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise ValueError("duplicate JSON key: " + k)
        d[k] = v
    return d


def parse_q(x):
    if isinstance(x, Q):
        q=x
    elif type(x) is int:
        q=Q(x)
    elif isinstance(x,str):
        x=x.strip()
        if not 1 <= len(x) <= 100 or RATIONAL_SYNTAX.fullmatch(x) is None:
            raise ValueError("expected an integer, decimal, or fraction of at most 100 characters")
        parts=re.split('[eE]',x)
        if len(parts)>1 and ('/' in parts[0] or abs(int(parts[1]))>50):
            raise ValueError("decimal exponent must be between -50 and 50")
        q=Q(x)
    else:
        raise ValueError("coordinates and radii must be finite numbers or numeric strings")
    if max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > 256:
        raise ValueError("rational exceeds 256-bit limit")
    return q


def parse_integer(token):
    if len(token)>100:
        raise ValueError("integer token exceeds 100 characters")
    return int(token)


def load_submission(path):
    path = Path(path)
    if path.is_dir():
        path = path / "aperture.json"
    if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_BYTES:
        raise ValueError("expected a regular aperture.json of at most 65536 bytes")
    with path.open("rb") as stream:
        data = stream.read(MAX_BYTES+1)
    if len(data) > MAX_BYTES:
        raise ValueError("aperture.json exceeds 65536 bytes")
    raw = json.loads(data.decode("utf-8"), object_pairs_hook=no_duplicates,
                     parse_float=parse_q,parse_int=parse_integer,
                     parse_constant=lambda s: (_ for _ in ()).throw(ValueError("nonfinite JSON")))
    if not isinstance(raw, dict) or set(raw) != {"version", "holes"} or type(raw["version"]) is not int or raw["version"] != 1:
        raise ValueError("expected exactly version=1 and holes")
    if not isinstance(raw["holes"], list) or not raw["holes"]:
        raise ValueError("holes must be a nonempty list")
    holes = []
    for h in raw["holes"]:
        if not isinstance(h, dict) or set(h) != {"x", "y", "r"}:
            raise ValueError("each hole requires exactly x, y, r")
        x, y, r = (parse_q(h[k]) for k in ("x", "y", "r"))
        if r<=0:
            raise ValueError("hole radius must be positive")
        holes.append((x, y, r))
    radius_sum=sum(r*r for x,y,r in holes)
    for x,y,r in holes:
        # After common scaling t=1/(2*sqrt(radius_sum)), containment is
        # sqrt(x*x+y*y)+r <= 2*sqrt(radius_sum). Square with sign checks.
        p=x*x+y*y
        d=4*radius_sum-p-r*r
        if d<0 or d*d<4*r*r*p:
            raise ValueError("hole outside unit pupil after area normalization")
    for i, (x, y, r) in enumerate(holes):
        for xx, yy, rr in holes[:i]:
            if (x-xx)**2+(y-yy)**2 < (r+rr)**2:
                raise ValueError("hole interiors overlap")
    return holes


def sqrt_enclosure(q):
    """The floating square root is only a seed; rational squares certify it."""
    seed=float(np.sqrt(float(q)))
    if not np.isfinite(seed) or seed<=0:
        raise ValueError("normalization scale is out of range")
    lo=hi=seed
    for _ in range(128):
        if Q.from_float(lo)**2<=q<=Q.from_float(hi)**2:
            return np.asarray(lo),np.asarray(hi)
        if Q.from_float(lo)**2>q:
            lo=float(iv.down(lo))
        if Q.from_float(hi)**2<q:
            hi=float(iv.up(hi))
    raise ValueError("could not enclose normalization scale")


def legendre(n, x):
    p, q = Q(1), x
    if n == 0:
        return p
    for j in range(2, n+1):
        p, q = q, ((2*j-1)*x*q-(j-1)*p)/j
    return q


@lru_cache(maxsize=4)
def gauss(n):
    """Prove root brackets with exact rational signs; approximate roots are seeds."""
    if n not in (12, 16, 20):
        raise ValueError("unsupported radial rule")
    guesses, _ = np.polynomial.legendre.leggauss(n)
    roots = []
    for guess in guesses:
        center = Q.from_float(float(guess))
        a, b = center-Q(1, 10**10), center+Q(1, 10**10)
        pa, pb = legendre(n, a), legendre(n, b)
        if not -1 < a < b < 1 or pa*pb >= 0:
            raise ValueError("could not isolate Legendre root")
        while b-a > Q(1, 2**65):
            m = (a+b)/2
            pm = legendre(n, m)
            if pm == 0:
                a = b = m
                break
            if pa*pm < 0:
                b, pb = m, pm
            else:
                a, pa = m, pm
        if roots and roots[-1][1] >= a:
            raise ValueError("Legendre root brackets overlap")
        roots.append((a, b))
    x = (np.array([iv.rational(a)[0] for a, b in roots]),
         np.array([iv.rational(b)[1] for a, b in roots]))
    derivative_bounds = []
    for a, b in roots:
        midpoint = (a+b)/2
        derivative_midpoint = n*(legendre(n-1,midpoint)-midpoint*legendre(n,midpoint))/(1-midpoint**2)
        # Markov applied twice to |P_n|<=1 on [-1,1]: |P_n''|<=n^4.
        variation = n**4*(b-a)/2
        derivative_bounds.append((derivative_midpoint-variation, derivative_midpoint+variation))
    derivative = (np.array([iv.rational(a)[0] for a,b in derivative_bounds]),
                  np.array([iv.rational(b)[1] for a,b in derivative_bounds]))
    weight = iv.div(iv.exact(2), iv.mul(iv.sub(iv.exact(1), iv.square(x)), iv.square(derivative)))
    # [0,1] radial rule with normalized disk density 2r dr: weight = w_GL * r.
    r = iv.mul(iv.add(x, iv.exact(1)), iv.rational("1/2"))
    w = iv.mul(weight, r)
    return r, w


def expand(a, axis):
    return tuple(np.expand_dims(v, axis) for v in a)


def disk_rule(n, m):
    r, w = gauss(n)
    theta = iv.mul(iv.PI, iv.exact(2*np.arange(m)/m))  # m is a power of two.
    sine, cosine = iv.sincos(theta)
    xx = iv.mul(expand(r, 1), expand(cosine, 0))
    yy = iv.mul(expand(r, 1), expand(sine, 0))
    ww = tuple(np.broadcast_to(v[:, None]/m, (n, m)).reshape(-1) for v in w)
    # Division by the power-of-two m is exact for these normal values.
    return tuple(v.reshape(-1) for v in xx), tuple(v.reshape(-1) for v in yy), ww


def quadrature_error(n, m):
    """Uniform rigorous analytic error; derivation in docs/verification.md."""
    # exp(m/2) > its positive Taylor partial sum; no libm call.
    t = Q(m, 2)
    term, lower_exp = Q(1), Q(1)
    for k in range(1, 101):
        term *= t/k
        lower_exp += term
    denominator = lower_exp-1
    c = Q(1, (2*n+1)*comb(2*n, n)**2)
    field_error = 240000*c + 300/denominator
    target_error = 220*c + 18/denominator
    # Both exact disk and product quadrature measures are positive with mass one.
    return (2*field_error+field_error**2+target_error)/4


def evaluate(holes, n=16, m=64, batch=16):
    if m not in (64, 128):
        raise ValueError("unsupported angular rule")
    dx, dy, weights = disk_rule(n, m)
    qx, qy = iv.mul(dx, iv.exact(2)), iv.mul(dy, iv.exact(2))
    count = n*m
    radius_sum=sum(r*r for x,y,r in holes)
    scale=sqrt_enclosure(AREA_FRACTION/radius_sum)
    # These accumulators are mutated: their endpoints must not alias.
    re = (np.zeros(count), np.zeros(count))
    im = (np.zeros(count), np.zeros(count))
    for cx, cy, radius in holes:
        ux = iv.mul(scale,iv.add(iv.rational(cx), iv.mul(iv.rational(radius), dx)))
        uy = iv.mul(scale,iv.add(iv.rational(cy), iv.mul(iv.rational(radius), dy)))
        phase = iv.mul(iv.exact(8), iv.add(iv.square(ux), iv.square(uy)))
        hole_weight = iv.mul(weights, iv.rational(radius*radius/radius_sum))
        for start in range(0, count, batch):
            stop = min(start+batch, count)
            ax = expand(tuple(v[start:stop] for v in qx), 1)
            ay = expand(tuple(v[start:stop] for v in qy), 1)
            p = iv.sub(expand(phase, 0), iv.add(iv.mul(ax, expand(ux, 0)), iv.mul(ay, expand(uy, 0))))
            sn, cs = iv.sincos(p)
            rr = iv.total(iv.mul(cs, expand(hole_weight, 0)))
            ii = iv.total(iv.mul(sn, expand(hole_weight, 0)))
            for dest, inc in ((re, rr), (im, ii)):
                result = iv.add(tuple(v[start:stop] for v in dest), inc)
                dest[0][start:stop], dest[1][start:stop] = result
    intensity = iv.add(iv.square(re), iv.square(im))
    # E = area_fraction * target_radius^2 / 4 * normalized target average = average/4.
    result = iv.mul(iv.total(iv.mul(intensity, weights)), iv.rational("1/4"))
    error = iv.rational(quadrature_error(n, m))[1]
    lo, hi = float(iv.down(result[0]-error)), float(iv.up(result[1]+error))
    if not np.isfinite(lo+hi) or lo > hi:
        raise ValueError("nonfinite or inverted numerical enclosure")
    lo, hi = max(0.0, lo), min(0.25, hi)
    if lo > hi:
        raise ValueError("enclosure does not intersect the proved universal range")
    return lo, hi


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("submission")
    p.add_argument("--refine", action="store_true", help="20 radial x 128 angular nodes")
    args = p.parse_args()
    try:
        holes = load_submission(args.submission)
        n, m = (20, 128) if args.refine else (16, 64)
        lo, hi = evaluate(holes, n, m)
        # Exact downward rounding of the score to four decimal places.
        score_ticks=(Q.from_float(lo)*4000000).__floor__()
        result = {"valid": True,
                  "energy_lower": lo, "energy_upper": hi, "score": score_ticks/10000,
                  "holes": len(holes),
                  "quadrature": {"radial": n, "angular": m},
                  "analytic_error_bound": float(iv.rational(quadrature_error(n, m))[1])}
    except (ValueError, OSError, TypeError, KeyError, OverflowError, ZeroDivisionError, RecursionError) as e:
        result = {"valid": False, "score": None, "error": str(e)}
    print(json.dumps(result, allow_nan=False, sort_keys=True))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
