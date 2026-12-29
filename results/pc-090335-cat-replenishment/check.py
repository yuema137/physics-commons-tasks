"""Rational lower bounds for the stationary geometric routing scheme."""
from fractions import Fraction as Q
from math import factorial, isqrt


def exp_upper(x):
    """Upper bound on exp(-x), x positive, using the positive exp(x) series."""
    assert x > 0
    return 1 / sum(Q(x)**j / factorial(j) for j in range(101))


log2_upper = Q(".69315")
assert exp_upper(log2_upper) < Q(1, 2)
for x, k, tap, floor, target in [
    (16, 2, 4, "1.65", ".35048"),
    (25, 3, 5, "1.97", ".37955"),
    (100, 10, 11, "2.30", ".399818"),
    (1024, 47, 36, "2.14", ".399999999999994"),
]:
    m = Q(floor)
    assert tap + (2*k+2)*m + k*(k+1)*log2_upper/2 < x
    # A cap on the Taylor argument avoids carrying very large denominators.
    s = exp_upper(min(2*x, 64))
    u = exp_upper(tap)
    p = (1-2*u)/(2*(1+s)**2)
    r = (2-u*u-3*s)/(4*(1+s)**2)
    edge = Q(1, 2**k)
    total = 3 - 2*edge
    harvest = total/2 - 2*(2*k+1)*exp_upper(2*m)*edge
    assert 0 < edge/2 < harvest < total/2
    use = total - (1-s*s)*(harvest-edge/2)
    y = harvest/use
    assert y > Q(1, 4) and 0 < p < Q(1, 2) and 0 < r < Q(1, 2)
    rate = (p+r*y)/(2+r)
    assert rate > Q(target)
    if x >= 100:
        assert Q(2, 5) - Q(1, 10*x) < Q(target)
    print(f"|alpha| >= {isqrt(x)}: rate > {target}")
