"""Exact small-instance checks for PC-1541, independent of check.py."""

from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product


def enumerate_law(n, neighborhoods, q):
    counts = Counter()
    for b in product(range(q), repeat=len(neighborhoods)):
        palettes = [
            set(range(q)) - {c for c, group in zip(b, neighborhoods) if i in group}
            for i in range(n)
        ]
        for a in product(*palettes):
            counts[sum(1 << i for i, c in enumerate(a) if c == 0)] += 1
    return counts


def tree_law(tree, q):
    @lru_cache(None)
    def visit(node, d, alive):
        sites, children = node
        counts = Counter()
        for k, available, ways in (
            (d, alive, d),
            (d + 1, False, int(alive)),
            (d + 1, alive, q - d - int(alive)),
        ):
            if not ways or k == q:
                continue
            partial = Counter({0: ways})
            for i in sites:
                new = Counter()
                for mask, weight in partial.items():
                    new[mask] += weight * (q - k - int(available))
                    if available:
                        new[mask | (1 << i)] += weight
                partial = new
            for child in children:
                branch = visit(child, k, available)
                partial = Counter({x | y: a * b for x, a in partial.items()
                                   for y, b in branch.items()})
            counts.update(partial)
        return counts

    return visit(tree, 0, True)


def verify(n, neighborhoods, tree, q):
    counts = enumerate_law(n, neighborhoods, q)
    assert counts == tree_law(tree, q)
    events = {frozenset()}
    for x in counts:
        cone = frozenset(y for y in counts if x & y == x)
        if n <= 4:
            events |= {e | cone for e in events}
        elif bin(x).count("1") == 2:
            events.add(cone)
    total = sum(counts.values())
    mass = {e: sum(counts[x] for x in e) for e in events}
    for e, f in combinations_with_replacement(events, 2):
        assert total * sum(counts[x] for x in e & f) >= mass[e] * mass[f]
    print(n, q, total, len(events), "events OK")


if __name__ == "__main__":
    branches = (((0, 1), ()), ((2, 3), ()))
    for q in (3, 4, 5):
        for n in (4, 5):
            groups = [range(n), range(n), (0, 1), (2, 3)]
            verify(n, groups, ((), ((tuple(range(4, n)), branches),)), q)
