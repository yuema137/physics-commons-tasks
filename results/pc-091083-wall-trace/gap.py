"""PC-091083. Adapted from Yohtaro Soga's check.py, Apache-2.0.
Changes: wall residual, length subdivision, 12 modes, new area and energy tests.
Original: gawakkyu0603-bit/physics@3eabf655ede72affec1ee559b833ab0c801b6af8
OpenRSI-Physics/physics-commons-pc91083/check.py
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
from pathlib import Path
import hashlib
import json
import sys


def require(ok, info):
    if not ok:
        raise ValueError(info)


def pi_bounds():
    # Machin's formula, with alternating bounds on each arctangent.
    def arctan(n, m):
        return sum(Q((-1)**j, n**(2*j+1)*(2*j+1)) for j in range(m))
    lo = 16*arctan(5, 18)-4*arctan(239, 7)
    hi = 16*arctan(5, 19)-4*arctan(239, 6)
    part = Q(3141592653589793, 10**15)
    require(part < lo < hi < part+Q(1, 10**15), "pi")
    return part


PI = pi_bounds()
S = 10**25


@lru_cache(None)
def cosine(j, d):
    # Bounds scaled by S for cos(pi*j/2^d).
    m = 1 << d
    j %= 2*m
    j = min(j, 2*m-j)
    if j == 0:
        return S, S
    if j*2 == m:
        return 0, 0
    if j*2 > m:
        lo, hi = cosine(m-j, d)
        return -hi, -lo
    lo, hi = cosine(j, d-1)
    return isqrt(S*(S+lo)//2), isqrt(S*(S+hi)//2)+1


def trig(j, d):
    lo, hi = cosine(j, d)
    require(hi-lo <= 10**8, "cosine enclosure")
    return Q(lo, S)


beta = Q(9,10)


def dual():
    gamma = Q(7,5)
    D = 1/(256*beta)
    for n in range(1,129):
        b = beta/n
        c = 1/(1-b*b)**2
        p = ((2+gamma)*(b**3-2*b)-b*b-gamma*b)*c/(3+2*gamma)
        q = (b**3-2*b)*c-p
        require(c*b*b+p-2*q == gamma*(-b*c+q-p), "second trace")
        require(c*(-b**3+2*b)+p+q == 0, "third trace")
        D += (c/(2*b)+p/(1+b)+q/(1+b)**2)/n**3
    require(9*D < 2*PI, "dual constant")


ROOT=Q(1414213562373,10**12)
EPS=Q(1,10**12)
require(ROOT**2<2<(ROOT+EPS)**2, "sqrt two")


@lru_cache(None)
def tau(nL,upper):
    # (3/2+sqrt(2)*coth(sqrt(2)*a))^(-1), a=n*pi*L/2.
    r = ROOT if upper else ROOT+EPS
    x = nL*((ROOT+EPS)*(PI+EPS) if upper else ROOT*PI)
    grid=10**12
    # Bracket exp(-x) by alternating partial sums at x/64, then square.
    require(0<x<128,"exponential range")
    term=t=Q(1)
    for j in range(1,23 if not upper else 22):
        term *= -x/(64*j)
        t += term
    require(0<t<=1,"exponential sign")
    def down(v):
        return Q(v.numerator*grid//v.denominator,grid)
    def rnd(v):
        return down(v) if upper else -down(-v)
    t=rnd(t)
    for _ in range(6):
        t=rnd(t*t)
    v=(1-t)/(Q(3,2)*(1-t)+r*(1+t))
    return -rnd(-v)


def penalty(L,lo,hi,t):
    W=-6*sum((-1)**n*v for n,v in enumerate(t,1))**2
    low=high=Q(0)
    for n,v in enumerate(t,1):
        T=tau(n*hi,True)
        k=(PI+EPS)*n
        a=k*L/2
        W+=k*k*v*v*(Q(3,4)+5*a/8+a*a/6+(2+a)**2*T/(16*a))
        def c(x,s):
            return (x*(n+3*beta/4)-beta*(2+x)*s/8)/(n+beta)**2
        p=c(PI*n*lo/2,T)
        q=c(k*hi/2,tau(n*lo,False))
        w=(-1)**n*v
        low+=min(w*p,w*q)
        high+=max(w*p,w*q)
    return W-9*max(0,low,-high)**2/L


def lower_row(row):
    left, right, lam, *v = row
    require(left < right and lam >= 0 and len(v) == 12, "lower row")
    t = [Q(i, 10**6) for i in v]
    z = sum((-1)**n*v for n, v in enumerate(t, 1))
    intercept=max(Q(946,100)+(57-lam)*A-Q(57,16) for A in [Q(1,16),Q(1,8)])
    step=1 if 250<=left<430 else 4
    required=None
    for i in range(left,right,step):
        lo,hi=Q(i,1000),Q(min(right,i+step),1000)
        v0=max(penalty(L,lo,hi,t)+intercept/L for L in (lo,hi))
        required=v0 if required is None else max(required,v0)
    mass = sum(abs(x) for x in t)
    # Bounds for |V|, |V'|, |V''| and midpoint evaluation errors.
    M0 = 1+mass+abs(z)
    M1 = 3*abs(z)+sum(4*n*abs(v) for n, v in enumerate(t, 1))
    M2 = 3*abs(z)+sum(10*n*n*abs(v) for n, v in enumerate(t, 1))
    err = (1+mass)/10**13
    stack = [(0, 0)]
    count = depth = 0
    while stack:
        j, d = stack.pop()
        require(d < 35, ("lower row unresolved", row, j, d))
        m, u = 2*j+1, d+1
        r = Q(1, 1 << u)
        h = m*r
        a = 1-h
        if (a+r)*(M0+M1) <= 1 and 6/(a+r)**3-2*lam > required:
            count += 1
            depth = max(depth, d)
            continue
        V = 1-z*(3*h*h-1)/2
        B = h-z*(h**3-h)/2
        Vp = -3*z*h
        for n, v in enumerate(t, 1):
            c = trig(n*m, u)
            s = trig((1 << d)-n*m, u)
            V += v*c
            B += v*s/(n*PI)
            Vp -= v*n*PI*s
        # Midpoint plus a bound on the deviation over the cell.
        # Use linear minorants y^2/D >= 2 c y - c^2 D.
        F = -2*lam*h
        Fp = Q(-2*lam)
        Fpp = Q(0)
        E = Q(0)
        for w, y, yp, ypp, D, Dp, Dpp in [
                (2, V, Vp, M2, a, -1, 0),
                (6, B-h*V, -h*Vp, M1+M2, h**3, 3*h*h, 6*(h+r)),
                (24, B+a*V/2, (V+a*Vp)/2, M2/2, a**3, -3*a*a, 6*(a+r))]:
            c = y/D
            F += w*(2*c*y-c*c*D)
            Fp += w*(2*c*yp-c*c*Dp)
            Fpp += w*(2*abs(c)*ypp+c*c*Dpp)
            E += w*2*abs(c)*err*4
        if F-abs(Fp)*r-Fpp*r*r/2-E*(1+r) > required:
            count += 1
            depth = max(depth, d)
        else:
            stack.extend([(2*j, d+1), (2*j+1, d+1)])
    print("lower", left, right, "cells", count, "max depth", depth)
    return count


def lower(rows):
    pos = 50
    total = 0
    for row in rows:
        require(row[0] == pos, "range coverage")
        total += lower_row(row)
        pos = row[1]
    require(pos == 2000, "range coverage")
    print("lower PASS", total, "cells")

# Integral matrices are exact until the one directed rounding step.
GRID = 10**8
COEFF = 3*10**14
SCALE = 10**32


def gram(coords):
    require(all(x < y for x, y in zip(coords, coords[1:])), "knots")
    n = len(coords)+2
    cells = [Q(v, GRID) for v in coords]
    knots = [cells[0]]*3+cells+[cells[-1]]*3
    matrices = [[{} for i in range(n)] for k in range(3)]
    for i, (lo, hi) in enumerate(zip(cells, cells[1:])):
        dx = hi-lo
        # Cox-de Boor on this cell in the local variable (x-lo)/dx.
        polynomials = {i+3: [Q(1)]}
        for degree in range(1, 4):
            next_set = {j: [Q(0)]*(degree+1) for j in range(i+3-degree, i+4)}
            for j, p in polynomials.items():
                denom = knots[j+degree]-knots[j]
                for m, c in enumerate(p):
                    next_set[j][m] += c*(lo-knots[j])/denom
                    next_set[j][m+1] += c*dx/denom
                    next_set[j-1][m] += c*(knots[j+degree]-lo)/denom
                    next_set[j-1][m+1] -= c*dx/denom
            polynomials = next_set
        for order in range(3):
            matrix = matrices[order]
            for j, p in polynomials.items():
                for k, q in polynomials.items():
                    if j > k:
                        continue
                    z = dx*sum(u*v/(a+b+1) for a, u in enumerate(p)
                               for b, v in enumerate(q))
                    matrix[j][k] = matrix[j].get(k, Q(0))+z
                    matrix[k][j] = matrix[j][k]
            polynomials = {j: [l*p[l]/dx for l in range(1, len(p))]
                           for j, p in polynomials.items()}
    return [[[(k, int(v*SCALE//1)) for k, v in row.items()]
              for row in matrix] for matrix in matrices]


def quadratic(C, X, Y):
    # Each matrix entry lies in [a,a+1]/SCALE. Select the upper corner
    # of the product interval AFTER taking the coefficient sign into account.
    total = 0
    for i, row in enumerate(C):
        for j, v in enumerate(row):
            if not v:
                continue
            for m, a in X[i]:
                for n, b in Y[j]:
                    w = v*C[m][n]
                    if w:
                        p = a*b
                        total += p*w+max(0, a*w, b*w, (a+b+1)*w)
    return Q(total, SCALE*SCALE*COEFF*COEFF)


def upper(data):
    X, Y, C = data["X"], data["Y"], data["C"]
    N, J, offset = data["N"], data["J"], data["offset"]
    require(1 < N < len(X) and 0 < J-N and J+N < len(Y)-1, "indices")
    require(Y[0] == -GRID and Y[-1] == GRID and X[0] == 0, "box")
    require(len(C) == len(X)+2 and all(len(row) == len(Y)+2 for row in C),
            "coefficients")
    require(C[0] == C[1], "even extension")
    require(not any(C[-1]+C[-2]), "right cutoff")
    require(all(not any(row[:2]+row[-2:]) for row in C), "clamped walls")
    knots = [Y[0]]*3+Y+[Y[-1]]*3
    area = 0
    for i in range(N-1):
        low, high = J-(N-i-1), J+(N-i-1)
        area += 2*(X[i+1]-X[i])*(Y[high]-Y[low])
        for a in range(i, i+4):
            for b in range(low, high+3):
                require(C[a][b] == offset+sum(knots[b+1:b+4])*10**6,
                        ("rigid motion", i, a, b))
    # Exact horizontal normalization of the staircase to A0 = 1/16.
    scale = Q(GRID**2, 16*area)
    mx, my = gram(X), gram(Y)
    energy = sum(w*quadratic(C, mx[k], my[2-k])*scale**(1-2*k)
                 for k, w in enumerate([2, 4, 2]))
    line = quadratic([C[0]], [[(0, SCALE)]], my[2])
    slope = line*GRID/(Y[J+N-1]-Y[J-N+1])
    print("upper energy <=" , float(energy), "slope <=", float(slope),
          "horizontal scale", scale)
    require(energy < Q(945, 100) and slope < 57, "upper trial")
    print("upper PASS")


def integer_tree(x):
    if isinstance(x, dict):
        return all(integer_tree(v) for v in x.values())
    if isinstance(x, list):
        return all(integer_tree(v) for v in x)
    return type(x) is int


if __name__ == "__main__":
    dual()
    path = Path(__file__).with_name("gap.json")
    raw = path.read_bytes()
    print("certificate SHA256", hashlib.sha256(raw).hexdigest())
    data = json.loads(raw)
    require(integer_tree(data), "integer input")
    lower(data["lower"])
    upper(data["upper"])
