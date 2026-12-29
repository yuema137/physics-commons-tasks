"""Exact two-jet checks of a circular metric, with no field equations imposed."""
from fractions import Fraction as Q
from random import Random

rng = Random(2453)
indices = range(4)
base = range(2, 4)


def product(*fields):
    v, g, h = Q(1), [Q(0)] * 4, [[Q(0)] * 4 for _ in indices]
    for b, d, e in fields:
        h = [[b*h[i][k]+g[i]*d[k]+g[k]*d[i]+v*e[i][k] for k in indices] for i in indices]
        g = [b*g[i]+v*d[i] for i in indices]
        v *= b
    return v, g, h


def jet(value):
    x, z, xx, xz, zz = (Q(rng.randint(-7, 7), 5) for _ in range(5))
    return Q(value), [0, 0, x, z], [[0]*4, [0]*4, [0, 0, xx, xz], [0, 0, xz, zz]]


def check(shift):
    n, r, j, m = [jet(v) for v in (Q(3, 2), Q(5, 3), shift, Q(7, 4))]
    N, R, J, M = [f[0] for f in (n, r, j, m)]
    F, y = N*R, N/R
    G = [[None]*4 for _ in indices]
    G[0][1] = G[1][0] = product(r, r, j)
    G[0][0], G[1][1] = product(r, r, j, j), product(r, r)
    G[2][2] = G[3][3] = product(m, m)
    nn = product(n, n)

    def dg(i, k, a, b=None):
        def get(f):
            return f[1][a] if b is None else f[2][a][b]
        if G[i][k] is None:
            return 0
        return (-1 if i != k else 1)*get(G[i][k]) - (get(nn) if i == k == 0 else 0)

    inv = [[-1/N**2, -J/N**2, 0, 0], [-J/N**2, 1/R**2-J**2/N**2, 0, 0],
           [0, 0, 1/M**2, 0], [0, 0, 0, 1/M**2]]
    from functools import lru_cache

    @lru_cache(None)
    def gamma(a, i, k, b=None):
        def low(l, t=None):
            return dg(l, k, i, t)+dg(l, i, k, t)-dg(i, k, l, t)
        if b is None:
            return sum(inv[a][l]*low(l) for l in indices)/2
        return sum(inv[a][l]*(Q(low(l, b), 2)-sum(dg(l, p, b)*gamma(p, i, k) for p in indices)) for l in indices)

    ric = [[sum(gamma(a, i, k, a)-gamma(a, i, a, k)
                +sum(gamma(a, a, p)*gamma(p, i, k)-gamma(a, k, p)*gamma(p, i, a)
                     for p in indices) for a in indices) for k in indices] for i in indices]
    assert all(ric[a][i] == ric[i][a] == 0 for a in (0, 1) for i in base)
    mixed = [[sum(inv[a][p]*ric[p][b] for p in indices)*M**2 for b in (0, 1)] for a in (0, 1)]
    area = product(n, r)
    def log2(f, i, k):
        return f[2][i][k]/f[0]-f[1][i]*f[1][k]/f[0]**2
    def lapse(i):
        return n[1][i]/N
    def shift_term(i):
        return j[1][i]**2/y**2
    A = sum(area[2][i][i]/F for i in base)
    B = sum(log2(n,i,i)+area[1][i]/F*lapse(i)-shift_term(i)/2 for i in base)
    C = sum((j[2][i][i]+(3*r[1][i]/R-lapse(i))*j[1][i])/y**2 for i in base)
    D = sum(log2(m,i,i)+log2(n,i,i)+lapse(i)**2-3*shift_term(i)/4 for i in base)
    assert mixed[0][0]+mixed[1][1] == -A
    assert mixed[0][1] == -C/2
    assert mixed[0][0]+J*mixed[0][1] == -B
    assert ric[2][2]+ric[3][3] == -2*D-A+2*B
    def constraint(i,k):
        return (area[2][i][k]-(m[1][i]/M+lapse(i))*area[1][k]
                -(m[1][k]/M+lapse(k))*area[1][i]+2*F*lapse(i)*lapse(k)
                -F*j[1][i]*j[1][k]/(2*y**2))
    assert ric[2][3] == -constraint(2,3)/F
    assert ric[2][2]-ric[3][3] == (constraint(3,3)-constraint(2,2))/F


for shift in (0, Q(-1, 2), Q(9, 10), 2):
    for _ in range(12):
        check(shift)
print("48 exact jets: mixed, orbit, base trace and trace-free equations agree")
