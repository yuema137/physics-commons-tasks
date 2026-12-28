from fractions import Fraction as F
from math import comb, lcm

Q = [(700635101539822, -163131652683311, 169684851315312, -673576699134698),
     (-302151945215811, 123109981284321, -290356706354061, 899578299863718)]
lo = F(4069527916565, 10**13)
hi = F(4069527916567, 10**13)
I = range(3)
J = range(13)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def frame(q):
    w, x, y, z = q
    d = dot(q, q)
    a = [d-2*(y*y+z*z), 2*(x*y+w*z), 2*(x*z-w*y)]
    b = [2*(x*y-w*z), d-2*(x*x+z*z), 2*(y*z+w*x)]
    assert dot(a, a) == dot(b, b) == d*d and dot(a, b) == 0
    return [[F(a[i]*a[j]-b[i]*b[j], 2*d*d) for j in I] for i in I]


frames = []
for q in Q:
    D = frame(q)
    frames.extend([D, [[v if (i == 0) == (j == 0) else -v
                        for j, v in enumerate(row)] for i, row in enumerate(D)]])
L = lcm(lo.denominator, hi.denominator,
        *(v.denominator for D in frames for row in D for v in row))
E = [[[int(L*v) for v in row] for row in D] for D in frames]
C = int(L*lo)**2
B = [[dot(sum(A, []), sum(D, [])) for D in E] for A in E]


def evaluate(n):
    s = dot(n, n)
    v = [[dot(row, n) for row in D] for D in E]
    p = [dot(u, n) for u in v]
    G = [[2*s*s*B[i][j]-4*s*dot(u, t)+p[i]*p[j]
          for j, t in enumerate(v)] for i, u in enumerate(v)]
    tr = sum(row[i] for i, row in enumerate(G))
    h = 2*s*s*C
    return tr-2*h, tr*tr-sum(dot(row, row) for row in G)-2*h*(tr-h)


def cubic(y, z):
    s = y*y+z*z
    p = [F(evaluate([x, y, z])[1], x*x+s) for x in range(5)]
    d = p[0]
    r, u, v = [(p[x]-d)/(x*x) for x in (1, 2, 3)]
    a = ((v-u)/5-(u-r)/3)/8
    b = (u-r)/3-5*a
    c = r-b-a
    assert p[4] == ((16*a+b)*16+c)*16+d
    assert a == evaluate([1, 0, 0])[1] > 0
    disc = b*b*c*c-4*a*c**3-4*b**3*d-27*a*a*d*d+18*a*b*c*d
    return b, c, d, -disc


def transform():
    # Invert the Bernstein evaluation matrix, up to one positive factor.
    M = [[F(comb(12, k)*i**k*(12-i)**(12-k)) for k in J]
         + [F(i == k) for k in J] for i in J]
    for i in J:
        r = [x/M[i][i] for x in M[i]]
        M = [r if j == i else [x-row[i]*y for x, y in zip(row, r)]
             for j, row in enumerate(M)]
    scale = lcm(*(x.denominator for row in M for x in row[13:]))
    return [[int(scale*x) for x in row[13:]] for row in M]


T = transform()


def convert(values):
    coeff = [dot(row, values) for row in T]
    scale = lcm(*(x.denominator for x in coeff))
    return [int(scale*x) for x in coeff]


def bisect(col):
    left, right = [], []
    while col:
        left.append(col[0] << (len(col)-1))
        right.append(col[-1] << (len(col)-1))
        col = [x+y for x, y in zip(col, col[1:])]
    return left, right[::-1]


def prove(M, depth=0):
    b, c, d, neg_disc = M
    if min(d) > 0 and (min(neg_disc) > 0 or (min(b) > 0 and min(c) > 0)):
        return 1, depth
    if depth >= 60:
        raise ValueError("unproved box", depth)
    children = [prove(child, depth+1) for child in zip(*(bisect(col) for col in M))]
    return sum(c for c, d in children), max(d for c, d in children)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    u, v = [[D[0][i] for D in E] for i in (1, 2)]
    h = int(L*hi)**2
    assert (2*dot(u, u)-h)*(2*dot(v, v)-h) < 4*dot(u, v)**2
    for axis in (0, 1):
        grid = [cubic(6, i-6) if axis == 0 else cubic(i-6, 6) for i in J]
        print(axis, prove([convert(col) for col in zip(*grid)]))
    assert evaluate([1, 0, 0])[0] > 0
    print(lo, "< m(network) <", hi)
