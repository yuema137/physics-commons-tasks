"""Run with Python 3, alongside pass-{5,7,9}.json. No external packages."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json

S = 10**15
A = 2*S*S
L = 96
M = 10**10


def check(ok):
    if not ok:
        raise ArithmeticError("certificate failed")


def sine(j, n):
    # Machin's identity with alternating remainder.
    def atan(d):
        return sum(F((-1)**k, (2*k+1)*d**(2*k+1)) for k in range(24))
    pi = 16*atan(5)-4*atan(239)
    x = j*pi/n
    return sum((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(20))


def mul(p, q):
    r = {}
    for i, x in p.items():
        for j, y in q.items():
            r[i+j] = r.get(i+j, 0) + x*y
    return {k: v for k, v in r.items() if v}


def norm(p):
    return sum(map(abs, p.values()))


def residual(p, scale):
    p[0] = p.get(0, 0)-scale
    return F(norm(p), scale)


def even(v):
    return {k: v[abs(k)] for k in range(1-len(v), len(v)) if v[abs(k)]}


def positive(B):
    # Lower Schur complements in units of 1/M.
    for k, row in enumerate(B):
        check(row[k] > 0)
        for i in range(k+1, len(B)):
            for j in range(i, len(B)):
                B[i][j] -= row[i]*row[j]//row[k]
            B[i][i] -= len(B)


def verify(n):
    coeff, ws, hs = json.loads(Path(__file__).with_name(f"pass-{n}.json").read_text())
    modes = [k for k in range(1, L+1) if k % n]
    check(len(coeff) == len(modes) and len(ws) == len(hs) == n//2)
    b = dict(zip(modes, coeff))
    check(all(type(x) is int for x in coeff+sum(ws+hs, [])))
    check(sum(map(abs, coeff)) < 3*S and b[1]*100 > 124*S and abs(b[2])*10 > 3*S)
    kin = [F(sum((k*b[k])**2 for k in modes if k%2 == i), 2*S*S) for i in range(2)]
    check(kin[1] < F(81, 100) and F(118, 100) < sum(kin) < 2)
    s = [sine(j, n) for j in range(1, n//2+1)]
    check(min(s) > F(34, 100))
    weights = [round(S/x/sum(1/y for y in s)) for x in s]
    terms = []
    grad = {k: k*k*x*S*S*A//2 for k, x in b.items()}
    for j, (w, v, u) in enumerate(zip(weights, ws, hs), 1):
        def a(k):
            i = k*j % (2*n)
            sign = 1 if i < n else -1
            i %= n
            if i == 0:
                return 0
            return sign*round(S*s[min(i, n-i)-1]/s[j-1])
        W, H = even(v), even(u)
        check(norm(W) < 150*S and norm(H) < 5000*S and sum(W.values()) > 0 and sum(H.values()) > 0)
        X = [{i: a(k)*b[k] for k in modes if k%2 == c for i in (k, -k)} for c in range(2)]
        check(norm(X[1])-2*abs(X[1][1]) < F(19, 100)*A)
        R = {}
        for x in X:
            for k, v0 in mul(x, x).items():
                R[k] = R.get(k, 0)+v0
        R2 = mul(R, R)
        R3 = mul(R2, R)
        e = residual(mul(R3, mul(W, W)), A**6*S**2)
        f = residual(mul(mul(R3, R2), mul(H, H)), A**10*S**2)
        check(e < F(1, 10**10) and f < F(1, 10**8))
        for c in range(2):
            for k, val in mul(X[c], W).items():
                if k > 0 and k%n and k%2 == c:
                    grad[k] = grad.get(k, 0)-w*a(k)*val
        radial = {(c,d): mul(mul(X[c], X[d]), H) for c in range(2) for d in range(2)}
        terms.append((w, {k:a(k) for k in modes}, W, radial))
    check(2*sum(F(v, k*S**3*A)**2 for k,v in grad.items()) < F(1, 10**16))
    for block in range(7):
        hess = block == 4
        ix = modes if hess else [k for k in modes if k%2 == block%2 and
                                 (k > 2 or block in (2,5,6))]
        # blocks: even sine, odd sine, even cosine, odd cosine, joint sine Hessian
        # then full odd and even sine blocks for the mixed tail estimate
        B = [[0]*len(ix) for k in ix]
        for i,k in enumerate(ix):
            for l in range(i,len(ix)):
                m = ix[l]
                v = 0
                for w,a,W,radial in terms:
                    def entry(r):
                        z = -A*A*W.get(r,0) if k%2 == m%2 else 0
                        if hess:
                            z += 3*radial[k%2,m%2].get(r,0)
                        return z
                    v += w*a[k]*a[m]*(entry(k-m)+(-1 if block in (2,3) else 1)*entry(k+m))
                B[i][l] = M*v//(k*m*S**4*A*A)
            B[i][i] += (M//5 if hess else 2*M if block >= 5 else 85*M//100)-len(ix)
        positive(B)
    check(sum(w*norm(W)*max(abs(v) for v in a.values())**2 for w,a,W,_ in terms)
          < 50*S**4)
    print(n, "PASS")


for n in (5,7,9):
    verify(n)
