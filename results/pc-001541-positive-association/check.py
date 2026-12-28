"""Exact checks for the biclique argument of PC-1541; standard library only."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def law(m, neighbors, q):
    counts = Counter()
    for a in product(range(q), repeat=m):
        choices = [set(range(q)) - {a[i] for i in group} for group in neighbors]
        for b in product(*choices):
            # Color zero is the distinguished color.
            mask = sum(1 << i for i, c in enumerate(a) if c == 0)
            mask |= sum(1 << (m + j) for j, c in enumerate(b) if c != 0)
            counts[mask] += 1
    return counts


def check_upsets(counts):
    # Every upset is a union of principal upsets of its support points.
    upsets = {frozenset()}
    for x in counts:
        cone = frozenset(y for y in counts if x & y == x)
        upsets |= {event | cone for event in upsets}
    weights = {event: sum(counts[x] for x in event) for event in upsets}
    total = sum(counts.values())
    for e, f in combinations_with_replacement(upsets, 2):
        assert total * weights[e & f] >= weights[e] * weights[f], (e, f)


for q in (3, 4):
    counts = law(3, [range(3)] * 3, q)
    check_upsets(counts)
    for i in range(6):
        for bit in (0, 1):
            check_upsets({x: n for x, n in counts.items() if (x >> i) & 1 == bit})
    print("K3,3:", q, "colors,", sum(counts.values()), "colorings, all upsets OK")

counts = law(6, [range(3), range(6), range(3, 6)], 4)


def mass(mask):
    return sum(n for x, n in counts.items() if x & mask == mask)


pairs = [(1 << i) | (1 << j) for i, j in combinations(range(6), 2)]
for first, second in combinations_with_replacement(pairs, 2):
    assert mass(0) * mass(first | second) >= mass(first) * mass(second)
print("Glued K3,2:", mass(0), "colorings, all pair pairs OK")
