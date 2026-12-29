"""Exact two-copy free-perimeter tensor norm for a 9 by 12 block."""
from fractions import Fraction as F


def columns():
    masks = [x for x in range(1024) if not x & (x << 1)]
    states = [(x, y) for x in masks for y in masks if not (x ^ y) & 513]
    ids = {pair: i for i, pair in enumerate(states)}
    legal = {x: [y for y in masks if not x & (y | (y << 1))] for x in masks}
    edges = []
    for a, b in states:
        edges.append([ids[c, d] for c in legal[a] for d in legal[b] if not (c ^ d) & 513])
    return states, edges


def norm2(states, edges, p, q):
    def side(x):
        return 18 - 3 * bin(x).count("1") + 2 * (x & 1) + (x >> 9)

    def other(x):
        return 18 - 3 * bin(x).count("1") + (x & 1) + 2 * (x >> 9)

    left = [side(x) + side(y) for x, y in states]
    right = [other(x) + other(y) for x, y in states]
    weights = [p**k * q**(36-k) for k in range(37)]
    grouped = []
    for i, row in enumerate(edges):
        by_power = {}
        for j in row:
            k = left[i] + right[j] - 36
            assert 0 <= k <= 36
            by_power.setdefault(k, []).append(j)
        grouped.append([(weights[k], js) for k, js in by_power.items()])
    v = [int(x == y) for x, y in states]
    for _ in range(12):
        v = [sum(w * sum(v[j] for j in js) for w, js in row) for row in grouped]
    return sum(v[i] for i, (x, y) in enumerate(states) if x == y), q**432


if __name__ == "__main__":
    states, edges = columns()
    a, d = norm2(states, edges, 5, 8)
    assert a < 29**2 * d
    q = F(5, 8)
    low = F(5**5, 4**4) * 3 * 29 * (1 + q**6)**9
    high = F(1321, 1000) * F(256, 257)
    assert F(100, 98)**88 < 100 * q**6
    assert high**87 * low * F(1001, 1000)**88 < F(101, 100)**(36 * 88)
    print(len(states), "states; squared norm < 841; interpolation passed")
