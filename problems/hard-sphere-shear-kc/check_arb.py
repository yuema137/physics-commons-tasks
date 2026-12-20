# Interval-arithmetic (Arb via python-flint) check of the arithmetic in PROOF.txt.
# Only closed-form arithmetic is involved; no series are used (ctx.cap set and asserted anyway).
from flint import arb, ctx
ctx.prec = 200
ctx.cap = 64
assert ctx.cap == 64
pi = arb.pi()
# Mouhot (2006) hard-sphere bound, b=1, Phi=|z|, rho=1, T=1:  2^{g/2} (pi/24) (g/8)^{g/2} e^{-g/2} with g=gamma=1
cM = arb(2).sqrt() * pi/24 * (arb(1)/8).sqrt() * (arb(-1)/2).exp()
# our kernel |u.omega| on full sphere == sigma-representation |u|/2, i.e. b = 1/2 -> bound scales linearly in b
g = cM/2
kminus = g/2
nu0 = 4*(2*pi).sqrt()
ell = 1/(2*arb(2).sqrt()*pi)
print("Mouhot constant (b=1):        ", cM.str(15, radius=False), " encl:", cM)
print("rigorous gap bound g (b=1/2): ", g.str(15, radius=False))
print("k_minus = g/2 (thermal units):", kminus.str(15, radius=False))
print("k_minus * ell (mfp units):    ", (kminus*ell).str(15, radius=False))
print("nu0 = 4 sqrt(2 pi):           ", nu0.str(15, radius=False))
# certified sample: k = 0.0099 satisfies k^2 < g^2/4  (IVT condition at lambda* = -g/2)
k = arb("0.0099")
cond = g*g/4 - k*k
print("g^2/4 - k^2 at k=0.0099:     ", cond, " positive:", cond > 0)
# uniqueness condition |h'| <= k^2/(g/2)^2 < 1
print("k^2/(g/2)^2 at k=0.0099:     ", k*k/(g/2)**2, " <1:", k*k/(g/2)**2 < 1)
# Conditional (NON-RIGOROUS inputs g_S ~ 6.96, mu ~ 0.0896 from the Nystrom pilot)
for gS, mu in [(arb("6.96"), arb("0.0896"))]:
    print("conditional k- = gS/2:            ", (gS/2).str(6, radius=False))
    print("conditional k- = sqrt(gS/(4 mu)): ", (gS/(4*mu)).sqrt().str(6, radius=False))
print("route ceiling sqrt(nu0/(4 mu)), mu=0.0896:", (nu0/(4*arb("0.0896"))).sqrt().str(6, radius=False))
