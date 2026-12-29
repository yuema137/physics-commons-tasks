"""Exact Pauli-label checks. Run with python3 -I -B parity_check.py."""
from itertools import combinations, product
from collections import Counter


def require(ok):
    if not ok:
        raise ArithmeticError("failed parity certificate")


def mul(x, y):
    return tuple(a ^ b for a, b in zip(x, y))


def commutes(x, y):
    return sum(bool(a and b and a != b) for a, b in zip(x, y)) % 2 == 0


def keep(x, sites):
    return tuple(a if i in sites else 0 for i, a in enumerate(x))


sites = range(3)
triples = list(product((1, 2, 3), repeat=3))
singles = [x for x in product(range(4), repeat=3) if x.count(0) == 2]
pairs = [x for x in product(range(4), repeat=3) if x.count(0) == 1]
diag = {x: [keep(x, s) for s in combinations(sites, 2)] for x in triples}
mask = {x: 1 << i for i, x in enumerate(pairs)}
direct = {x: sum(mask[y] for y in diag[x]) for x in triples}
edges = {(x, y): mask.get(mul(x, y), 0) for x, y in combinations(triples, 2)}


def possible(p, family):
    # Physical Pauli representatives of distinct classes modulo p.
    pool = set(keep(p, [i]) for i in sites)
    pool.update(x for x in family if x != p and commutes(p, x))
    while True:
        supported = set()
        for x, y in combinations(pool, 2):
            if commutes(x, y):
                z = mul(x, y)
                supported.update([z, mul(z, p)])
        new = pool & supported
        if new == pool:
            return pool
        pool = new


counts = Counter()
for family in combinations(triples, 6):
    counts["all"] += 1
    if any(len({x[i] for x in family}) < 3 for i in sites):
        continue
    counts["axes"] += 1
    accessible = 0
    for p in family:
        accessible |= direct[p]
    for edge in combinations(family, 2):
        accessible |= edges[edge]
    if accessible != (1 << 27) - 1:
        continue
    counts["pairs"] += 1
    allowed = set()
    for p in family:
        for x in possible(p, family):
            allowed.update([x, mul(x, p)])
    counts["survive"] += int(set(pairs) <= allowed)
print(counts)
require(counts["all"] == 296010 and counts["pairs"] == 63 and counts["survive"] == 0)

rows = [(1,2,2), (1,3,3), (2,1,2), (2,3,1), (3,1,3), (3,2,1), (3,3,2)]
available = set(rows)
extra = []
for i, j in enumerate([1,4,3,5,2,0]):
    p, q = rows[i], rows[j]
    same = [k for k in sites if p[k] == q[k]]
    require(len(same) == 1 and commutes(p, q))
    g = keep(p, same)
    d = mul(p, q)
    require(d in pairs and commutes(g, d) and mul(g, d) != p)
    available.update([g, mul(g, p)])
    extra.append(d)
available.update(keep(rows[6], [k]) for k in sites)
require(set(singles) <= available)
for p in rows:
    available.update(diag[p])
require(len(available & set(pairs)) == 21)
available.update(extra)
require(set(pairs) <= available)
print("seven bases: all 9 singles and 27 pairs")
