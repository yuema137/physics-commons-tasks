"""Search step (not part of the proof): produce certificate.json.

Chooses the rational table phi_hat >= 1 - f (rounded up to 12 decimals) and rational
polynomials J, K, Lam, Lam0, Gam slightly above the 'true' ones.  Floating point is used only
to find a starting point; the output is plain rational data that verify.py checks exactly.

usage: python make_certificate.py [pn pd K [output.json [n0]]]
"""
import json, sys
from fractions import Fraction as Q
from exact import f_table, true_polys, quadratic, solve_U, pcoef

pn, pd, K = (int(x) for x in sys.argv[1:4]) if len(sys.argv) >= 4 else (131, 200, 10)
DIG_PHI, DIG_HAT = 12, 15
p = Q(pn, pd)
s = 1 - p
w = s * s / (p * p)
m = 1 / (p * p)

def ceil_q(x, digits):
    sc = 10 ** digits
    n = x.numerator * sc
    return Q(-((-n) // x.denominator), sc)

num, den = f_table(pn, pd, K)
phi = [[None] * (K + 1) for _ in range(K + 1)]
for h in range(1, K + 1):
    for hp in range(1, K + 1):
        phi[h][hp] = ceil_q(1 - Q(num[h][hp], den), DIG_PHI)
r = phi[K][K]

def phi_at(h, hp):
    return phi[min(h, K)][min(hp, K)]

# --- float starting point: direct recursion  p^2 a_{n+1} - s^2 a_n = Nb_n -------------------
def float_start(nterms):
    pf, sf, mf = float(p), float(s), float(m)
    ph = lambda h, hp: float(phi_at(h, hp))
    a = [0.0, float(w)]
    L, e = {}, {}
    for n in range(1, nterms + 1):
        g = n - 1
        if g >= 1:
            L[g] = sf * a[g] + pf * a[g + 1]
            e[g] = a[g] - a[g + 1]
        Nb = 0.0
        if n >= 2:
            H = {}
            for x in range(n - 1, 0, -1):
                tot = ph(x, n - x) * L[n - x]
                for gg in range(1, n - x):
                    tot += ph(x, gg) * e[gg] * H[x + gg] / mf
                H[x] = tot
            Nb = sum(L[x] * H[x] for x in range(1, n)) / mf
        a.append((sf * sf * a[n] + Nb) / (pf * pf))
    return a

af = float_start(K + 2)
a = [None] + [Q(x).limit_denominator(10 ** 18) for x in af[1:K + 2]]
a[1] = w

def hats_from(tp):
    out = {}
    for name, poly in tp.items():
        hat = []
        for c in poly:
            if c == 0:
                hat.append(Q(0))
            else:
                hat.append(ceil_q(c + abs(c) * Q(1, 10 ** 9) + Q(1, 10 ** 14), DIG_HAT))
        out[name] = hat
    return out

for it in range(6):
    tp = true_polys(p, K, phi, a)
    hats = hats_from(tp)
    X, Y, Z = quadratic(p, r, hats)
    U = solve_U(r, Y, Z, K + 1)
    a_new = [None] + U[: K + 1]
    tp_new = true_polys(p, K, phi, a_new)
    ok = all(pcoef(hats[nm], i) >= pcoef(tp_new[nm], i)
             for nm in tp_new for i in range(max(len(hats[nm]), len(tp_new[nm]))))
    print("iteration", it, "majorants valid:", ok)
    a = a_new
    if ok:
        break
assert ok

cert = dict(
    pn=pn, pd=pd, K=K, digits_phi=DIG_PHI,
    phi=[[str(phi[h][hp]) for hp in range(1, K + 1)] for h in range(1, K + 1)],
    hats={nm: [str(c) for c in poly] for nm, poly in hats.items()},
)
out = sys.argv[4] if len(sys.argv) >= 5 else "certificate.json"
if len(sys.argv) >= 6:
    cert["n0"] = int(sys.argv[5])
with open(out, "w") as fh:
    json.dump(cert, fh, indent=1)
print("wrote", out, "; r =", float(r))
