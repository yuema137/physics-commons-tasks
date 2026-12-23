"""Exact verification of the certificate for  p_c <= 131/200 = 0.655.

Uses only Python integers and fractions.Fraction (no floating point in any check; floats are
used only to print rounded values).  Reads certificate.json (rational data) and checks every
finite condition used in SOLUTION.md.  Exit code 0 and the line 'ALL CHECKS PASSED' mean that
all conditions hold.

usage: python verify.py [certificate.json]
"""
import json, sys, hashlib
from fractions import Fraction as Q
from exact import (f_table, true_polys, quadratic, solve_U, sqrt_coeffs,
                   padd, psub, pmul, pscale, pcoef, peval, ptrim)

path = sys.argv[1] if len(sys.argv) > 1 else "certificate.json"
cert = json.load(open(path))
pn, pd, K = cert["pn"], cert["pd"], cert["K"]
p = Q(pn, pd)
s = 1 - p
w = s * s / (p * p)
m = 1 / (p * p)
N0 = cert.get("n0", 60)            # start of the tail induction
KAPPA = Q(cert.get("kappa", "2"))  # ratio bound in the tail induction
MSER = cert.get("series_order", 40)

checks = []
def check(name, cond):
    checks.append((name, bool(cond)))
    print(("  ok   " if cond else "  FAIL ") + name)

print("p = %d/%d, K = %d layers" % (pn, pd, K))
check("1/2 < p < 1", Q(1, 2) < p < 1)

# ---------------------------------------------------------------------------------------
print("[A] layer table: phi_hat(h,h') >= 1 - f_{h,h'} (exact f, denominator %d^%d)" % (pd, K * (K + 3)))
num, den = f_table(pn, pd, K)
phi = [[None] * (K + 1) for _ in range(K + 1)]
okA, okrange = True, True
for h in range(1, K + 1):
    for hp in range(1, K + 1):
        phi[h][hp] = Q(cert["phi"][h - 1][hp - 1])
        okA &= phi[h][hp] >= 1 - Q(num[h][hp], den)
        okrange &= 0 <= phi[h][hp] <= 1
check("phi_hat >= 1 - f for all %d pairs" % (K * K), okA)
check("0 <= phi_hat <= 1", okrange)
r = phi[K][K]
check("r = phi_hat(K,K) > 0", r > 0)
f0 = Q(num[K][K], den)
print("       r = phi_hat(K,K) = %s = %.12f ; exact 1 - f_0 = %.15f" % (r, float(r), float(1 - f0)))
print("       sha256 of exact numerators of f: " +
      hashlib.sha256(json.dumps([[str(num[h][hp]) for hp in range(1, K + 1)]
                                 for h in range(1, K + 1)]).encode()).hexdigest())

# ---------------------------------------------------------------------------------------
print("[B] the quadratic  r z U^2 - Y U + Z = 0")
hats = {nm: [Q(c) for c in poly] for nm, poly in cert["hats"].items()}
X, Y, Z = quadratic(p, r, hats)
check("coefficient of U^2 is exactly r z", X == [Q(0), r])
check("Y(0) = 1", Y[0] == 1)
check("Z(0) = w", Z[0] == w)
check("the five hatted polynomials have zero constant term",
      all(pcoef(hats[nm], 0) == 0 for nm in ("J", "K", "Lam", "Lam0", "Gam")))
print("       deg Y = %d, deg Z = %d" % (len(Y) - 1, len(Z) - 1))

# ---------------------------------------------------------------------------------------
P = psub(pmul(Y, Y), pscale(4 * r, [Q(0)] + Z))
D = len(P) - 1
NA = max(N0, len(Y) - 1, MSER) + 3
U = solve_U(r, Y, Z, NA + 1)
a = [Q(0)] + U                      # a[n] = U_{n-1}, n >= 1
print("[C] the sequence a_n (exact rationals, n <= %d)" % NA)
check("a_1 = w", a[1] == w)
b = sqrt_coeffs(P, NA)
check("a_n = (Y_n + b_n)/(2r) for 1 <= n <= %d" % NA,
      all(a[n] == (pcoef(Y, n) + b[n]) / (2 * r) for n in range(1, NA + 1)))
check("a_n > a_{n+1} > 0 for 1 <= n <= %d" % (NA - 1),
      all(a[n] > a[n + 1] > 0 for n in range(1, NA)))

# ---------------------------------------------------------------------------------------
print("[D] majorants: hatted polynomials dominate the true ones coefficientwise")
tp = true_polys(p, K, phi, a)
for nm in ("J", "K", "Lam", "Lam0", "Gam"):
    n = max(len(hats[nm]), len(tp[nm]))
    check("%s_hat >= %s (coefficients 0..%d)" % (nm, nm, n - 1),
          all(pcoef(hats[nm], i) >= pcoef(tp[nm], i) for i in range(n)))

# ---------------------------------------------------------------------------------------
print("[E] the polynomial P = Y^2 - 4 r z Z = 1 - c_1 z + sum_{i>=2} c_i z^i, degree %d" % D)
c = [None, -P[1]] + [P[i] for i in range(2, D + 1)]
check("P(0) = 1", P[0] == 1)
check("c_1 > 0", c[1] > 0)
check("c_i >= 0 for 2 <= i <= %d" % D, all(c[i] >= 0 for i in range(2, D + 1)))
check("c_1 > sum_{i>=2} i c_i", c[1] > sum(i * c[i] for i in range(2, D + 1)))
P1 = peval(P, Q(1))
check("P(1) > 0", P1 > 0)
print("       c_1 = %.12f, sum i c_i = %.6f, P(1) = %.6e" %
      (float(c[1]), float(sum(i * c[i] for i in range(2, D + 1))), float(P1)))
check("n0 >= 3D/2 and n0 > D", 2 * N0 >= 3 * D and N0 > D)
lower = (1 - Q(3, 2 * N0)) * c[1] - sum(c[i] * KAPPA ** (i - 1) for i in range(2, D + 1))
check("(1 - 3/(2 n0)) c_1 - sum c_i kappa^(i-1) >= 1/kappa  (n0 = %d, kappa = %s)" % (N0, KAPPA),
      lower >= 1 / KAPPA)
print("       left side = %.6f" % float(lower))
check("b_{n0-D} > 0", b[N0 - D] > 0)
check("0 < b_k <= b_{k-1} <= kappa b_k for %d <= k <= %d" % (N0 - D + 1, N0 - 1),
      all(0 < b[k] <= b[k - 1] <= KAPPA * b[k] for k in range(N0 - D + 1, N0)))
check("deg Y < n0", len(Y) - 1 < N0)

# ---------------------------------------------------------------------------------------
print("[F] rho > 0")
Y1 = peval(Y, Q(1))
check("Y(1) < 2 r", Y1 < 2 * r)
rho0 = 1 - Y1 / (2 * r)
def floor_dec(x, digits):
    """decimal string of x > 0 rounded DOWN to the given number of digits"""
    n = x.numerator * 10 ** digits // x.denominator
    return "%d.%0*d" % (n // 10 ** digits, digits, n % 10 ** digits)
print("       rho > 1 - Y(1)/(2r) >= %s (rounded down)" % floor_dec(rho0, 9))
theta0 = rho0 * (1 - f0)
print("       theta(p) >= rho * (1 - f_0) >= %s (rounded down)" % floor_dec(theta0, 9))
check("theta lower bound > 0", theta0 > 0)
if (pn, pd, K) == (131, 200, 10):
    # the constant stated in the Theorem of SOLUTION.md
    check("theta lower bound >= 2578/10000", theta0 >= Q(2578, 10000))

# ---------------------------------------------------------------------------------------
print("[G] consistency checks, not needed for the proof (series to order %d)" % MSER)
M = MSER
ser = lambda poly: [pcoef(poly, i) for i in range(M + 1)]
def smul(A, B):
    return [sum(A[i] * B[n - i] for i in range(n + 1)) for n in range(M + 1)]
def sadd(*As):
    return [sum(A[n] for A in As) for n in range(M + 1)]
def ssc(c_, A):
    return [c_ * x for x in A]
def sinv(A):
    out = [1 / A[0]]
    for n in range(1, M + 1):
        out.append(-sum(A[i] * out[n - i] for i in range(1, n + 1)) / A[0])
    return out
Ls = [Q(0)] + [s * a[g] + p * a[g + 1] for g in range(1, M + 1)]
es = [Q(0)] + [a[g] - a[g + 1] for g in range(1, M + 1)]
Gs = [Q(0)] + [p * p * a[g + 1] - s * s * a[g] for g in range(1, M + 1)]
one = [Q(1)] + [Q(0)] * M
Hhat = smul(ssc(m, sadd(ssc(r, Ls), ser(hats["J"]))),
            sinv(sadd(ssc(m, one), ssc(-r, es), ssc(-1, ser(hats["K"])))))
Nhat = ssc(1 / m, sadd(smul(ser(hats["Lam"]), Ls), ser(hats["Lam0"]),
                       smul(sadd(ssc(1 / m, smul(ser(hats["Lam"]), es)), ser(hats["Gam"]), Ls), Hhat)))
check("G_n = Nhat_n for 1 <= n <= %d (the quadratic encodes G = Nhat)" % M,
      all(Gs[n] == Nhat[n] for n in range(1, M + 1)))
# direct chain-sum bound Nb_n from its definition
def ph(h, hp):
    return phi[min(h, K)][min(hp, K)]
okN, minslack = True, None
for n in range(1, M + 1):
    H = {}
    for x in range(n - 1, 0, -1):
        tot = ph(x, n - x) * Ls[n - x]
        for g in range(1, n - x):
            tot += ph(x, g) * es[g] * H[x + g] / m
        H[x] = tot
    Nb = sum(Ls[x] * H[x] for x in range(1, n)) / m
    okN &= Nb <= Gs[n]
    if n >= 2:
        sl = (Gs[n] - Nb) / Gs[n]
        minslack = sl if minslack is None else min(minslack, sl)
check("direct chain-sum bound Nb_n <= G_n for 1 <= n <= %d" % M, okN)
print("       smallest relative slack (G_n - Nb_n)/G_n over 2 <= n <= %d: %.3e" % (M, float(minslack)))

print()
bad = [nm for nm, ok in checks if not ok]
if bad:
    print("FAILED CHECKS:", bad)
    sys.exit(1)
print("ALL CHECKS PASSED  (%d checks)" % len(checks))
print("Conclusion: theta(%d/%d) >= %s > 0, hence p_c <= %d/%d = %s" %
      (pn, pd, floor_dec(theta0, 6), pn, pd, float(p)))
