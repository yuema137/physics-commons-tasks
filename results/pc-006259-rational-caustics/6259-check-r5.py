"""Independent finite checks on angle weights, variable flux and tame orders."""
from datetime import datetime, timezone
from fractions import Fraction
from math import gcd

import numpy as np


def stamp():
    print(datetime.now(timezone.utc).isoformat(), flush=True)


stamp()
# Exact profile in the Joachimsthal parameter c, without normalization:
# normalizing constants only shift the b_i. Increasing c orders the frequencies.
c = np.linspace(0.15, 0.88, 11)
kappa = 0.07


def profile(c, sigma):
    h2 = 1 + kappa * np.cos(2 * sigma)
    return -0.5 * np.log(h2 * (1 - c**2 * h2))


for sign in (1, -1):
    s = 2.3 + sign * (c - 0.5)
    x = (s[1:] + s[:-1]) / 2
    # Adjacent profiles cross exactly at the midpoint between their sites.
    b = np.r_[0, np.cumsum(profile(c[:-1], x) - profile(c[1:], x))]
    gaps = []
    for i, center in enumerate(s):
        for t in np.linspace(center - 0.01, center + 0.01, 51):
            p = profile(c, t) + b
            gaps.append(min(np.delete(p, i)) - p[i])
    print("site slope, min and max winning margins", sign, min(gaps), max(gaps))
    assert (max(gaps) < 0 if sign > 0 else min(gaps) > 0)


def solve_cycle(a, d):
    # Edge i connects i to i+1. flux_i - flux_{i-1} = d_i.
    flux = np.cumsum(d)
    flux -= np.sum(flux / a) / np.sum(1 / a)
    f = np.r_[0.0, np.cumsum((flux / a)[:-1])]
    return f - np.mean(f)


for q in (13, 31, 73, 149, 307):
    p = round(0.27 * q)
    assert gcd(p, q) == 1
    x = (np.arange(q) * p % q) * (2 * np.pi / q)
    a = 1 + 0.25 * np.sin(3 * x)
    e = 0.01 * np.cos(x) / q**2
    d = np.cos(2 * np.pi * np.arange(q) / q)
    d -= d.mean()
    def laplace(f):
        flux = a * (np.roll(f, -1) - f)
        return flux - np.roll(flux, 1)

    def project(f):
        return f - f.mean()

    f = solve_cycle(a, d)
    pure_error = np.max(np.abs(laplace(f) - d))
    for _ in range(8):
        f = solve_cycle(a, d - project(e * f))
    perturbed_error = np.max(np.abs(laplace(f) + project(e * f) - d))
    scaled = np.max(np.abs(f)) / q**2
    print("q, pure error, row error, norm/q²", q, pure_error, perturbed_error, scaled)
    assert max(pure_error, perturbed_error) < 1e-9 and 0.01 < scaled < 0.04

for r in (2, 5, 29, 100):
    b = 2 * r + 4
    for N in range(b + 1, b + 121):
        for l in range(N):
            P = max(l, l + r, b)
            if P >= N:
                continue
            extra = min(N - b, max(0, N - l - (b - 1)))
            assert Fraction(P - b + extra, N - b) <= 1
print("interpolation budgets ok; the checks are not an existence proof")
stamp()
