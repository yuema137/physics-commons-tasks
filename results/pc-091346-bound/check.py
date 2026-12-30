"""Exact certificate for the repeated-letter deletion lemma, PC-91346."""

from fractions import Fraction as F
from math import comb


M = 12


def bound(a, y, d):
    """Lower bound for H+ on M copies of weights (a,1,y,d)."""
    powers = [a**i for i in range(M + 1)]
    w = 4*y*d/(y+d) if y+d else F(0)
    total = 0
    for k in range(0, M + 1, 2):
        n = M - k
        inner = sum(
            comb(n, j) * 2 * powers[n] / (powers[j] + powers[n-j])
            for j in range(n + 1)
        )
        total += comb(M, k) * w**k * inner
    return total


def lower_b(lo, hi, left, right):
    a, d = hi, right
    h1 = 4*a*d/(a+d)
    h3 = 4*(a*d)**3/(a**3+d**3) + 12*(a*d)**2/(a+d)
    low, high = F(0), lo + left
    for _ in range(14):
        b = (low + high) / 2
        if 2*(h3 + 3*b*b*h1) < (lo + left - b)**3:
            low = b
        else:
            high = b
    return low


def certify(lo, hi, left, right, depth=0):
    y = max(left, lower_b(lo, hi, left, right) - 1,
            lo - 1 - 7*right + 8*left**2/(hi + right))
    upper = hi + 1 - left - y
    if upper <= 0 or bound(lo, y, left) >= upper**M:
        return 1, depth
    if depth >= 32:
        raise ArithmeticError((lo, hi, left, right))
    if hi - lo > 6 * (right - left):
        mid = (lo + hi) / 2
        boxes = [(lo, mid, left, right), (mid, hi, left, right)]
    else:
        mid = (left + right) / 2
        boxes = [(lo, hi, left, mid), (lo, hi, mid, right)]
    a, b = [certify(*box, depth + 1) for box in boxes]
    return a[0] + b[0], max(a[1], b[1])


if __name__ == "__main__":
    if comb(M, M // 2) * 25**(M // 2) < 8**M:
        raise ArithmeticError("large-ratio tail")
    print("leaves, maximum depth:", certify(F(5, 3), F(25), F(0), F(1)))
