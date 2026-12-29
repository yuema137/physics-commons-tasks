"""Offline integer checks for the endpoint interpolation and mirror geometry."""
from itertools import product
from math import comb


def check(condition):
    if not condition:
        raise ArithmeticError("identity failed")


for n in range(33):
    for j in range(n + 1):
        check(sum(comb(n, a) * (-1)**(a-j) * comb(a, j)
                  for a in range(j, n+1)) == int(n == j))

normals = [v for v in product(range(-1, 2), repeat=3)
           if sum(x*x for x in v) in (1, 2)]
check(len(normals) == 18)
for v in normals:
    d = sum(x*x for x in v)
    rows = [[int(i == j) - (2//d)*v[i]*v[j] for j in range(3)]
            for i in range(3)]
    check(all(sum(map(abs, row)) == 1 for row in rows))
    check(all(sum(map(abs, col)) == 1 for col in zip(*rows)))

check(9 * 2**132 < 2**150)
check((20*97-103)**2 > 300*103**2)
print("Newton inversion through order 32, 18 reflections and chart margins OK")
