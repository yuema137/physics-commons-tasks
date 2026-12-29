"""Exact leading-minor test for the six-point relaxations. Python 3."""
from itertools import combinations, product

V = range(6)
edges = list(combinations(V, 2))
stars = [set()]
for i in V:
    incident = [e for e in edges if i in e]
    for k in range(1, 6):
        stars.extend(map(set, combinations(incident, k)))
stars.extend(set(combinations(t, 2)) for t in combinations(V, 3))
diags = sorted({tuple(5 - 2 * len(f) + 4 * sum(i in e for e in f)
                      for i in V) for f in stars})


def check(weights, diag):
    # Fraction-free Hermitian elimination of 256 I - 5 H.
    a = [[(0, 0)] * 6 for _ in V]
    for i in V:
        a[i][i] = (256 - 5 * diag[i], 0)
    for (i, j), (x, y) in zip(edges, weights):
        a[i][j] = (-5 * x, 5 * y)
    prev = 1
    for k in V:
        p, q = a[k][k]
        if q or p <= 0:
            raise ArithmeticError((weights, diag, k, p))
        for i in range(k + 1, 6):
            x, y = a[k][i]
            for j in range(i, 6):
                u, v = a[k][j]
                r, s = a[i][j]
                a[i][j] = ((p*r - x*u - y*v)//prev,
                           (p*s - x*v + y*u)//prev)
        prev = p
    return p


def cases():
    # Test all triangle-free possibilities, without using degree restrictions.
    triangles = [set(combinations(t, 2)) for t in combinations(V, 3)]
    for full in combinations(edges, 5):
        f = set(full)
        if not any(t <= f for t in triangles):
            yield [(8, 8) if e in f else (6, 6) for e in edges]


def mixed():
    # Fix the first phase at a point of the smaller class.
    for other in range(1, 6):
        side = {0, other}
        for choices in product(((4, 8), (8, 4)), repeat=7):
            it = iter(choices)
            yield [next(it) if (i in side) == (j in side) else (7, 7)
                   for i, j in edges]


if __name__ == "__main__":
    for family in (mixed, cases):
        count = 0
        smallest = 256**6
        for weights in family():
            for diag in diags:
                smallest = min(smallest, check(weights, diag))
                count += 1
        print(family.__name__, count, smallest)
