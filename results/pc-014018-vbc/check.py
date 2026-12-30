"""Finite optical amplitude check for PC-14018, ideal detectors."""

from collections import defaultdict
from itertools import product
from math import comb, cos, pi, sin, sqrt


def overlap(angle, outcome, basis):
    c, s = cos(angle / 2), sin(angle / 2)
    return ((c, s), (-s, c))[outcome][basis]


def distribution(t, maximum, x, y, z, w):
    probabilities = defaultdict(float)
    for g, c, d in product(range(2), repeat=3):
        amplitudes = defaultdict(float)
        for arm, u in enumerate((x, y)):
            k = 1 if u == g else maximum
            for reflected in range(k + 1):
                n = k - reflected
                taps = (0, reflected) if arm else (reflected, 0)
                # Interfere only when taps, decoder flag and local reservoirs agree.
                reservoirs = [maximum, maximum]
                reservoirs[arm] += (1 if g == 0 else maximum) - k
                amplitude = sqrt(comb(k, reflected) * t**n * (1-t)**reflected)
                amplitude *= overlap(w*pi/2, d, arm)
                amplitude *= overlap((-1)**z*pi/4, c, arm if n else 0)
                amplitudes[taps, n, tuple(reservoirs)] += amplitude / 2
        for ((i, j), n, reservoirs), amplitude in amplitudes.items():
            probabilities[g, c, d, bool(i), bool(j)] += amplitude**2
    return probabilities


def check(t, maximum):
    marginals = defaultdict(float)
    scores = [0., 0., 0.]
    settings = list(product(range(2), repeat=4))
    for x, y, z, w in settings:
        p = distribution(t, maximum, x, y, z, w)
        assert abs(sum(p.values()) - 1) < 1e-12
        r = sum(v for (*_, i, j), v in p.items() if not (i or j))
        assert abs(r - (t + t**maximum)/2) < 1e-12
        for (g, c, d, i, j), v in p.items():
            if not w and (i if d else j):
                assert v < 1e-12
            for arm, click in enumerate((i, j)):
                marginals[x, y, z, w, arm, g, d, click] += v
            if not (i or j):
                if not w and g == (y if d else x):
                    scores[d] += v / (8*r)
                if not (x or y) and (c ^ d) == z*w:
                    scores[2] += v / (4*r)
    for (x, y, z, w, arm, g, d, click), v in list(marginals.items()):
        other = (0, y) if arm else (x, 0)
        assert abs(v - marginals[other + (z, w, arm, g, d, click)]) < 1e-12
    expected = 1/(1 + t**(maximum-1)) + (2 + sqrt(2))/4
    assert abs(sum(scores) - expected) < 1e-12
    print(f"t={t} M={maximum} retention={r:.10f} score={sum(scores):.10f}")


if __name__ == "__main__":
    for parameters in ((0.5, 6), (0.8, 30), (0.3, 5)):
        check(*parameters)
