#!/usr/bin/env python3
"""Exact SM2 (Donev et al. 2004) density enclosure and rational SM2 packings.

Construction (Donev, Stillinger, Chaikin & Torquato, PRL 92, 255506 (2004)):
layers of ellipsoids on a face-centred square lattice of side L, with the two
in-plane semi-axes p >= q along the square axes and the third semi-axis s
perpendicular to the layer. The next layer is rotated by 90 degrees about the
layer normal and sits in the holes at height h. Touching in-layer neighbours
along the square diagonals fix  L^2 = 16 p^2 q^2 / (p^2 + q^2).

For the inter-layer contact (centre offset (L/2, 0, h), axis-aligned
matrices S1 = diag(p^2,q^2,s^2), S2 = diag(q^2,p^2,s^2)) the Perram-Wertheim
function is
   m(mu) = mu(1-mu) [ (L^2/4) / (mu p^2 + (1-mu) q^2) + h^2/s^2 ] - 1,
so the smallest admissible spacing is h*^2 = s^2 * g_min with
   g(mu) = 1/(mu(1-mu)) - K/(1 + t mu),  K = 4 r^2/(1+r^2), t = r^2 - 1,
   r = p/q.  Two particles occupy the volume L^2 h, so
   density = 8 pi p q s / (3 L^2 h*) = pi (1+r^2) / (6 sqrt(r^2 g_min)).
g_min is enclosed rigorously: g >= G on (0,1) iff the cubic
   F_G(mu) = (1+t mu) - K mu (1-mu) - G mu (1-mu)(1+t mu)
has no root in (0,1) (F_G(0)=1, F_G(1)=1+t>0); decided by exact Sturm counts.
"""
import sys
from fractions import Fraction as Q
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from verifier.check import sturm_count, sqrt_bounds, pi_bounds  # noqa: E402


def gmin_bounds(r2, width=Q(1, 10 ** 60)):
    K = 4 * r2 / (1 + r2)
    t = r2 - 1

    def has_root(G):
        # coefficients in mu (low -> high)
        # (1+t mu) - K(mu - mu^2) - G (mu - mu^2)(1 + t mu)
        # (mu - mu^2)(1+t mu) = mu + (t-1) mu^2 - t mu^3
        F = [Q(1), t - K - G, K - G * (t - 1), G * t]
        return sturm_count(F, Q(0), Q(1)) > 0
    lo, hi = Q(0), Q(4)          # g(1/2) = 4 - K/(1+t/2) <= 4
    assert has_root(hi) and not has_root(lo)
    while hi - lo > width:
        mid = (lo + hi) / 2
        if has_root(mid):
            hi = mid
        else:
            lo = mid
    return lo, hi   # lo < g_min <= hi


def sm2_density_bounds(p2, q2):
    """Rigorous enclosure of the SM2 density for in-plane squared semi-axes p2 >= q2."""
    r2 = Q(p2) / Q(q2)
    glo, ghi = gmin_bounds(r2)
    plo, phi = pi_bounds()
    s_lo = sqrt_bounds(r2 * glo, 300)[0]
    s_hi = sqrt_bounds(r2 * ghi, 300)[1]
    return plo * (1 + r2) / (6 * s_hi), phi * (1 + r2) / (6 * s_lo), (glo, ghi)


def sm2_tau_bounds(p2, q2, abc2):
    """Enclosure of the reduced SM2 density tau = density / (pi * sqrt(abc2)),
    where abc2 = a^2 b^2 c^2 of the instance. Avoids pi entirely."""
    r2 = Q(p2) / Q(q2)
    glo, ghi = gmin_bounds(r2)
    s_lo = sqrt_bounds(r2 * glo * abc2, 300)[0]
    s_hi = sqrt_bounds(r2 * ghi * abc2, 300)[1]
    return (1 + r2) / (6 * s_hi), (1 + r2) / (6 * s_lo)


def axis_quaternion(perm):
    """Integer quaternion whose rotation sends body axis perm[k] to world axis k (up to sign)."""
    import itertools
    from verifier.check import rotation
    for q in itertools.product((-1, 0, 1), repeat=4):
        if not any(q):
            continue
        R = rotation([Q(x) for x in q])
        # column j of R is the world image of body axis j
        if all(abs(R[k][perm[k]]) == 1 for k in range(3)):
            return list(q)
    raise AssertionError


def sm2_packing(sq, inplane, slack=Q(1, 10 ** 12)):
    """Rational SM2 packing. sq: squared semi-axes in body order; inplane=(i,k) with
    sq[i] >= sq[k] the in-plane pair, the remaining index vertical.
    Lengths are rounded UP by a relative `slack`; the checker certifies the result."""
    i, k = inplane
    j = 3 - i - k
    p2, q2, s2 = Q(sq[i]), Q(sq[k]), Q(sq[j])
    L2 = 16 * p2 * q2 / (p2 + q2)
    r2 = p2 / q2
    glo, ghi = gmin_bounds(r2, Q(1, 10 ** 40))
    ell = sqrt_bounds(L2 / 4, 200)[1] * (1 + slack)          # >= L/2
    h = sqrt_bounds(s2 * ghi, 200)[1] * (1 + slack)          # >= h*
    ell = Q(ell).limit_denominator(10 ** 30)
    h = Q(h).limit_denominator(10 ** 30)
    # Round to modest denominators but stay above the exact values.
    ell = round_up(ell, 10 ** 24)
    h = round_up(h, 10 ** 24)
    q1 = axis_quaternion((i, k, j))      # layer 1: p along x, q along y, s along z
    q2_ = axis_quaternion((k, i, j))     # layer 2: rotated by 90 degrees about z
    lattice = [[ell, ell, Q(0)], [ell, -ell, Q(0)], [Q(0), Q(0), 2 * h]]
    ells = [([Q(0), Q(0), Q(0)], [Q(x) for x in q1]), ([ell, Q(0), h], [Q(x) for x in q2_])]
    return lattice, ells


def round_up(x, den):
    return Q(-((-x.numerator * den) // x.denominator), den)


if __name__ == '__main__':
    for p2, q2 in (('8649/4096', '1'), ('3', '1'), ('1', '1')):
        lo, hi, _ = sm2_density_bounds(Q(p2), Q(q2))
        print(p2, q2, float(lo), float(hi - lo))
