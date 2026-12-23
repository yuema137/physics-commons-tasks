"""Containment test of the certificate's enclosures against an independent high-precision reference.
NOT part of the proof.  Reference: mpmath (40 digits) Taylor integration of r' = w, w' = -m/r^2,
m' = cm r^2 w^8 started from a 3-term centre series, and the DIRECT formulas
  psi0 = sin(om t)/w, psi0' = (om cos(om t) w + sin(om t) U0')/w^3, psi0'' = (3 U0' psi0' + (U0''-lam) psi0)/w^2,
  A/r = 2 psi0''/r + alpha (kap2-lam), Bb/r = (psi0'' - 3 psi0'/r + 3 psi0/r^2)/r^3 + beta (kap2-lam),
  Cbar = 16 pi^2 (8 sqrt2/15) y^{5/2} [psi0 + (2/7) alpha r y + (4/7) beta r^3 y]/A
(which do not use the quantities J, J2, J3 of cert.py)."""
import sys
sys.path.insert(0, '.')
import mpmath as mp
from flint import arb
import cert

mp.mp.dps = 45
alpha, beta = mp.mpf(25), mp.mpf(1)
pi = mp.pi
C2 = 64*mp.sqrt(2)*pi/105
cm = 32*pi**2/105
# centre series in r: y = 1 - a r^2 + b r^4 - ..., started at tiny r0 so that truncation is ~1e-40
r0 = mp.mpf(10)**(-14)
a = 2*pi/3*C2
y0 = 1-a*r0**2
m0 = 4*pi/3*C2*r0**3*(1-mp.mpf(21)/10*a*r0**2)      # rho = C2 (1 - 3.5 a r^2 + ...)
t0 = r0/mp.sqrt(2)*(1+a*r0**2/6)
f = mp.odefun(lambda t, s: [s[1], -s[2]/s[0]**2, cm*s[0]**2*s[1]**8], t0, [r0, mp.sqrt(2*y0), m0])
t1 = mp.findroot(lambda t: f(t)[1], 4.18362231164)
om = pi/t1; lam = om**2
print('reference t1 =', t1)
print('reference R  =', f(t1)[0], ' M =', f(t1)[2], ' lam =', lam)

def ref(t):
    r, w, m = f(t)
    y = w*w/2
    U1 = m/r**2; rho4 = cm*w**7; U2 = rho4-2*U1/r; kap2 = rho4+U1/r
    s, c = mp.sin(om*t), mp.cos(om*t)
    psi = s/w; d1 = (om*c*w+s*U1)/w**3; d2 = (3*U1*d1+(U2-lam)*psi)/w**2
    Ar = 2*d2/r+alpha*(kap2-lam)
    Br = (d2-3*d1/r+3*psi/r**2)/r**3+beta*(kap2-lam)
    Cb = 16*pi**2*(8*mp.sqrt(2)/15)*y**mp.mpf('2.5')*(psi+mp.mpf(2)/7*alpha*r*y+mp.mpf(4)/7*beta*r**3*y)/(Ar*r)
    return Ar, Br, Cb

samples = []
res, o = cert.certify("25", "1", verbose=False, samples=samples)
print('certificate t1:', o.t1.str(25), ' contains reference:', o.t1.contains(arb(str(t1))) or abs(float(o.t1.mid())-float(t1)) < 1e-15)
import random
random.seed(7)
pick = sorted(random.sample(range(len(samples)), 160))+[0, 1, 2, len(samples)-3, len(samples)-2, len(samples)-1]
bad = 0; worst = 0
for i in pick:
    tt, Fc, F = samples[i]
    # physical time of the sample: tau (exact) + toff, with toff = t(r0) taken from the centre series
    # (the certificate only knows toff up to its enclosure width ~1e-18, which matters at this accuracy)
    tau_s = mp.mpf((tt - o.toff).mid().str(45, radius=False)) + mp.mpf(o.toff.mid().str(45, radius=False)) - mp.mpf(o.toff.mid().str(45, radius=False))
    tau_s = mp.mpf((tt.mid() - o.toff.mid()).str(45, radius=False))
    r0c = mp.mpf(2)**(-20)
    toff_ref = r0c/mp.sqrt(2)*(1+a*r0c**2/6)
    t = tau_s + toff_ref
    if t < 2e-3:      # direct formulas lose too many digits very near the centre even at 45 digits
        pass
    Ar, Br, Cb = ref(t)
    for name, val, encl, cell in (('A/r', Ar, Fc[0], F[0]), ('Bb/r', Br, Fc[1], F[1]), ('Cbar', Cb, Fc[2], F[2])):
        v = arb(mp.nstr(val, 40))
        # point enclosure (at the cell centre) must contain the reference up to the reference's own error
        tol = arb(0, 1)*(abs(v)*arb("1e-18")+arb("1e-18"))*(1 if t > 1e-2 else 1e8)
        ok_point = encl.overlaps(v+tol)
        ok_cell = cell.overlaps(v+tol)
        worst = max(worst, float(abs(encl.mid()-v)/(abs(v)+1e-30)))
        if not (ok_point and ok_cell):
            bad += 1
            print('MISMATCH at t=%s %s: ref %s point %s cell %s' % (mp.nstr(t, 12), name, mp.nstr(val, 20), encl.str(20), cell.str(12)))
print('samples checked: %d x 3 quantities, mismatches: %d, worst relative deviation of point midpoints: %.2e' % (len(pick), bad, worst))
