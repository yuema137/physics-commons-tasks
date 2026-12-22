# Recheck of the reviewer's argument on #4227 (hard-sphere shear mode), 2026-12-22.
# 1. Maxwell eigenvalues for the isotropic kernel B = 1/2 (sigma representation), Santos arXiv:0903.1054 Eq. (26):
#    lam_{k,l} = 2*pi * int_0^pi sin(x) (1/2) [1 + d_k0 d_l0 - cos^{2k+l}(x/2) P_l(cos(x/2)) - sin^{2k+l}(x/2) P_l(sin(x/2))] dx
# 2. Comparison D_H >= a D_M - c a^4 ||h||^2 with c = sqrt(2 pi)/3 (derivation in NOTES-4227.md).
# 3. Scalar equation s - k^2 m = 0 with 0 < m <= 1/(g_e - s), d m/ds <= 1/(g_e - s)^2.
from mpmath import mp, mpf, quad, legendre, cos, sin, pi, sqrt
mp.dps = 30
def lam(k, l):
    n = 2*k + l
    f = lambda x: sin(x)*(1 + (1 if (k == 0 and l == 0) else 0) - cos(x/2)**n*legendre(l, cos(x/2)) - sin(x/2)**n*legendre(l, sin(x/2)))
    return pi*quad(f, [0, pi])
print("eigenvalues lam_{k,l} (units: total Maxwell rate 2 pi)")
tab = {}
for l in range(0, 9):
    for k in range(0, 6):
        tab[(k, l)] = lam(k, l)
for l in range(0, 9):
    print("l=%d:" % l, "  ".join("%.6f" % tab[(k, l)] for k in range(6)))
# tail bound: |P_l| <= 1 gives lam >= pi*(2 - 8/(n+2)) for n = 2k+l, which is >= pi for n >= 6
print("tail bound at n=6:", pi*(2 - mpf(8)/8), " (= pi)")
even = min(v for (k, l), v in tab.items() if l % 2 == 0 and l >= 2)
odd = min(v for (k, l), v in tab.items() if l % 2 == 1 and (k, l) != (0, 1))
print("min over even l >= 2 :", even, " pi =", +pi)
print("min over odd l, (0,1) removed:", odd, " 2pi/3 =", 2*pi/3)
c = sqrt(2*pi)/3
print("c = sqrt(2 pi)/3 =", c)
for a in (mpf(1),):
    ge, go = a*even - c*a**4, a*odd - c*a**4
    print("a=1: g_e >=", ge, "  g_o >=", go)
# optimum over a (for information)
best = max(((a*even - c*a**4, a) for a in [mpf(i)/1000 for i in range(500, 1500)]))
print("best a for even:", best)
ge = a*even - c
# scalar equation on 0 <= s <= 23/20, 0 <= k <= 23/20
S = mpf(23)/20
print("g_e - S =", ge - S, " >= k_max =", S, "->", ge - S > S)
print("F(S,k) lower bound at k=S:", S - S**2/(ge - S), "> 0 ->", S - S**2/(ge - S) > 0)
print("g_o - S =", go - S, "> 0 ->", go - S > 0)
