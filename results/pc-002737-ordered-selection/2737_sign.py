from math import comb, factorial
from pathlib import Path
import sys


def transpose(a):
    return list(map(list, zip(*a)))


def cheb_power(c):
    n = len(c)
    p, q = [1]+[0]*(n-1), [0]*n
    r = [0]*n
    for i, v in enumerate(c):
        r = [a+v*b for a, b in zip(r, p)]
        factor = 1 if not i else 2
        p, q = [factor*(2*x-y)-z for x, y, z in zip([0]+p, p, q)], p
    return r


def convert(a, transform):
    return transpose([transform(c) for c in transpose([transform(c) for c in a])])


def bernstein(c):
    n = len(c)-1
    return [factorial(i)*factorial(n-i)*sum(c[j]*comb(n-j, i-j)
            for j in range(i+1)) for i in range(n+1)]


def split(c):
    left, right = [], []
    while c:
        left.append(c[0] << (len(c)-1))
        right.append(c[-1] << (len(c)-1))
        c = [a+b for a, b in zip(c, c[1:])]
    return left, right[::-1]


def bound(a, scale, lo, hi, depth=0):
    if min(map(min, a))*100 > scale*lo and max(map(max, a))*100 < scale*hi:
        return 1
    if depth >= 16:
        raise ArithmeticError((lo, hi, depth))
    parts = [split(row) for row in a]
    return sum(bound(transpose([pair[i] for pair in parts]),
                     scale << (len(a[0])-1), lo, hi, depth+1) for i in range(2))


def check(a, scale, lo, hi):
    norm = scale*factorial(len(a)-1)*factorial(len(a[0])-1)
    print(lo, hi, bound(convert(a, bernstein), norm, lo, hi))


def main(path):
    c = [list(map(int, line.split())) for line in path.read_text().splitlines()]
    if len(c) != 45 or any(len(row) != 45 for row in c):
        raise ValueError("expected a 45 by 45 table")
    p = convert(c, cheb_power)
    scale = 2**46
    h = [[0]+row for row in p]
    h[0][0] = 3*scale
    d = [[3*row[0]]+[3*v+i*u for i, (u, v) in enumerate(zip(row, row[1:]+[0]))]
         for row in h]
    ds = [[i*v for v in row] for i, row in enumerate(p) if i]
    check(h, 3*scale, 55, 180)
    check(d, 9*scale, 38, 190)
    check(ds, scale, 90, 1000)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
