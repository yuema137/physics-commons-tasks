"""PC-851: rational certificate, Python 3.8+, no external packages."""
from fractions import Fraction as Q
from math import isqrt

K = Q(28, 1000)
b = Q(135, 1000)
B = b**3
S = 10**20
steps = 800


def ceil_root(x, n):
    """Integer Newton iteration from above, followed by an exact check."""
    x = up_div(x.numerator, x.denominator)
    if n == 2:
        return 1 + isqrt(x - 1) if x else 0
    v = 1 << up_div(x.bit_length(), n)
    while v:
        y = ((n - 1)*v + x // v**(n - 1)) // n
        if y >= v:
            break
        v = y
    v += v**n < x
    assert (v - 1)**n < x <= v**n or v == x == 0
    return v


def mass(j, r):
    # Units 0.001 for radii; j unrestricted beads, all others capped at r.
    spare = 7880 - 19 * 135
    total = 1000**3
    for cap in [1000] * j + [r] * (19 - j):
        extra = min(spare, cap - 135)
        total += (135 + extra)**3
        spare -= extra
    return Q(total, 1000**3)


def radius(L, j):
    lo, hi = 135, 1001
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mass(j - 1, mid) < L:
            lo = mid
        else:
            hi = mid
    assert mass(j - 1, lo) < L
    return Q(lo, 1000)


def geometry(L, U, n):
    # Affine majorant in z_1,...,z_19; cost is the amount subtracted.
    cost = [Q(0)] * 20
    g = Q(1229, 1000) * U
    for i in range(1, 20):
        p = min(i, U - (20 - i) * B)
        h = p * (1 + Q(156, 1000) * (1 - p / U))
        mixed = Q(356, 1000) if i <= n else 0
        g += h * (Q(2457, 1000) + mixed) - Q(106, 100) * (p - 1 - (i - 1) * B)
        cost[i - 1] += h * (Q(42, 100) + mixed)
        cost[i] += h * (Q(42, 100) + mixed)
        for j in range(1, i):
            cost[j] -= Q(106, 100) * (1 - B)
    low = max(0, (L - 1 - 19 * B) / (1 - B))
    high = (U - 1 - 19 * B) / (1 - B)
    g -= cost[0]
    for j, c in enumerate(sorted(cost[1:])):
        g -= c * min(1, max(0, (high if c < 0 else low) - j))
    return g


def up_div(x, y):
    return (x + y - 1) // y


def w_step(old, z, d):
    gap = max(0, z*z - isqrt(old**5 // S))
    return min(ceil_root(z**4 * S, 5),
               old + up_div(d * ceil_root(gap, 2), 100000))


def propagate(inputs, r, last):
    # Coefficients in thousandths, including worst allowed adjacent radii.
    def coefficient(base, wall=False):
        power = base**10 / (r**13 * (1 if wall else (1 + r)**2))
        return ceil_root(power, 10)

    c = coefficient(1144)
    d = coefficient(1207, True) if last else coefficient(915)
    z = w = 0
    out = []
    for x in inputs:
        energy = isqrt(x**5 // S) + 1
        slope = ceil_root(up_div(max(0, energy - z*z)**3, S), 5)
        z = min(ceil_root(energy, 2), z + up_div(c * slope, 100000))
        w = w_step(w, z, d)
        out.append(w)
    return out


def arrival(initial, L, count):
    large, small = radius(L, 3), radius(L, count)
    caps = {(0, 0): initial}
    for a in range(4):
        for s in range(count - 2):
            if a + s == 0:
                continue
            last = a + s == count
            choices = []
            if a:
                choices.append(propagate(caps[a - 1, s], large, last))
            if s:
                choices.append(propagate(caps[a, s - 1], small, last))
            caps[a, s] = [max(pair) for pair in zip(*choices)]
    impulse = ticks = 0
    for x in caps[3, count - 3]:
        force = 151 * ceil_root(up_div(x**3, S), 2)
        if force >= 100 * S * K:
            break
        impulse += force
        ticks += 1
    return Q(ticks, 100), Q(impulse, 10000 * S)


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O: assertions are the certificate")
    assert mass(19, 1000) < Q(7048, 1000)
    for j in range(3):
        assert Q(2457 - 420*j - 356*(j == 2), 1000)**3 >= j + (2-j)/b
    assert Q(1229, 1000)**3 >= 1/(4*b)
    assert Q(1259, 1000)**3 <= 2 and 1259*844 >= 1060000
    assert Q(797, 1000)**5 >= Q(4, 5)**2 / 2
    assert Q(1144, 1000)**5 >= Q(5, 4)**3
    assert Q(915, 1000)**5 >= Q(4, 5)**2
    assert Q(1207, 1000)**5 >= 4 * Q(4, 5)**2
    assert Q(151, 100)**5 >= 4 * Q(5, 4)**3
    assert (Q(355, 113)**2 / 4 - 2) / 3 < Q(156, 1000)
    assert 19 * Q(2457, 1000) * Q(7048, 1000) / 4 < 83
    k23 = Q(ceil_root(K**2 * S**3, 3), S)
    assert (150*K - 1 - 8*K)**2 > Q(11, 7)**2 * 19 * Q(2, 3) * K * k23 * 83
    assert K**5 > Q(125, 16) * Q(1856, 100000)**5

    initial = []
    w = 0
    for _ in range(steps):
        w = w_step(w, S, 797)
        initial.append(w)
    edges = [1000, 4000, 4500, 4700] + list(range(4800, 7048, 40)) + [7048]
    margins = []
    for l, u in zip(edges, edges[1:]):
        L, U = Q(l, 1000), Q(u, 1000)
        g = min(geometry(L, U, n) for n in range(4, 7))
        count = 4 if l < 5500 else 5 if l < 6560 else 6
        t, impulse = (0, 0) if l < 4700 else arrival(initial, L, count)
        assert 0 <= impulse < 1 and g > 0
        margin = (1-impulse)**2 / (2*K) + (1-impulse)*t - k23*g
        margins.append((margin, l))
        print(l, u, "t", t, "I <=", float(impulse), "margin", float(margin))
    worst, lower = min(margins)
    print("rows", len(margins), "worst at", lower, "margin", float(worst))
    assert worst > 0


if __name__ == "__main__":
    verify()
