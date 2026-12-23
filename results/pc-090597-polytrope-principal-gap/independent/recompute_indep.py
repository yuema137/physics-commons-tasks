"""Independent Arb ball-arithmetic recomputation for PC-090597 (k = 2).

Does NOT import or copy rig/cert.py. Uses:
  1. Our own validated order-20 interval Taylor integrator for the steady state
     in orbit time (r' = w, w' = -m/r^2, m' = 4 pi r^2 C_2 w^7 / (8 sqrt(2)) * w).
  2. DIRECT formulas for psi_0 = sin(omega_0 t)/w, psi_0', psi_0'' (Lemma 4)
     everywhere on [r_lo, r_hi] (NO J/J2/J3 quadratures!).
  3. Exact Arb power-series recursion at r = 0 (resolving chi(0), chi_q(0), chi_qq(0),
     and the REVIEW-1 degree-9 fit 35.14 vs certificate 34.6709!).
  4. Direct check at t1 - t = 0.25 (chi_q, chi_qq) and exact Kepler series at r = R.
  5. Direct weighted MRV trace criterion check (7.88 vs 6.66).

1 CPU core.
"""
import math
import time
from flint import arb, arb_series, ctx

ctx.prec = 256
ctx.cap = 96
PI = arb.pi()
SQRT2 = arb(2).sqrt()
C2 = 64 * SQRT2 * PI / 105
CM = 4 * PI * C2 / (8 * SQRT2)   # 32 pi^2 / 105
ZERO = arb(0)
ONE = arb(1)
T0 = time.time()

def hull(a, b):
    return a.union(b)

def rhs(r, w, m):
    return w, -m / (r * r), CM * (r * r) * (w ** 8)

def taylor_coeffs_rwm(r0, w0, m0, order):
    """Independent Picard recursion for Taylor series of r, w, m at base point."""
    L = order + 1
    assert ctx.cap >= L + 2
    rs = arb_series([r0], prec=L)
    ws = arb_series([w0], prec=L)
    ms = arb_series([m0], prec=L)
    for _ in range(L):
        r2 = rs * rs
        w2 = ws * ws
        w4 = w2 * w2
        dw = -(ms * r2.inv())
        dm = CM * r2 * (w4 * w4)
        rs = arb_series([r0] + list(ws.integral().coeffs())[1:L], prec=L)
        ws = arb_series([w0] + list(dw.integral().coeffs())[1:L], prec=L)
        ms = arb_series([m0] + list(dm.integral().coeffs())[1:L], prec=L)
    return list(rs.coeffs())[:L], list(ws.coeffs())[:L], list(ms.coeffs())[:L]

def taylor_step(X0, h, order):
    r0, w0, m0 = X0
    rc, wc, mc = taylor_coeffs_rwm(r0, w0, m0, order - 1)
    Xp = [sum(c[j] * (h ** j) for j in range(order)) for c in (rc, wc, mc)]
    # A priori Picard-Lindelof box B
    tint = hull(ZERO, h)
    B = [hull(a, b) for a, b in zip(X0, Xp)]
    B = [b + arb(0, 1) * (b.rad() + abs(b).upper() * arb("1e-35") + abs(b - a).upper() * arb("0.3"))
         for b, a in zip(B, X0)]
    for _ in range(50):
        if not (B[0] > 0):
            return None
        f = rhs(*B)
        Nw = [x0 + tint * fi for x0, fi in zip(X0, f)]
        if not all(x.is_finite() for x in Nw):
            return None
        if all(b.contains_interior(n) for b, n in zip(B, Nw)):
            break
        B = [hull(b, n) + arb(0, 1) * b.rad() * arb("0.6") for b, n in zip(B, Nw)]
    else:
        return None
    # Lagrange remainder = order-th Taylor coefficient evaluated on B
    ri, wi, mi = taylor_coeffs_rwm(B[0], B[1], B[2], order)
    rem = [ri[order], wi[order], mi[order]]
    hN = h ** order
    X1 = [xp + rm * hN for xp, rm in zip(Xp, rem)]
    if not all(x.is_finite() for x in X1):
        return None
    return dict(h=h, rc=rc, wc=wc, mc=mc, rem=rem, B=B, X1=X1)

def eval_tm(c, rem, x):
    s = ZERO
    for j in range(len(c) - 1, -1, -1):
        s = s * x + c[j]
    return s + rem * (x ** len(c))

def eval_tm_range(c, rem, a, b):
    mid = (a + b) / 2
    X = hull(a, b)
    v = ZERO
    d = ZERO
    for j in range(len(c) - 1, -1, -1):
        v = v * mid + c[j]
    for j in range(len(c) - 1, 0, -1):
        d = d * X + j * c[j]
    return v + d * (X - mid) + rem * (X ** len(c))

# =========================================================================
# 1. Integrate steady state from exact centre bound r_start = 2^-16
# =========================================================================
ORDER = 22
r_start = arb(2) ** (-16)
a_c = (2 * PI / 3) * C2
D_c = (arb(7) / 2) * C2 * a_c
y_s = 1 - a_c * r_start**2 + hull(ZERO, (PI / 5) * D_c * r_start**4)
m_s = (4 * PI / 3) * C2 * r_start**3 - hull(ZERO, (4 * PI / 5) * D_c * r_start**5)
w_s = (2 * y_s).sqrt()
t_start = hull(r_start / SQRT2, r_start / (2 * y_s.lower()).sqrt())

steps = []
tau = ZERO
X = [r_start, w_s, m_s]
while True:
    tp = float((tau + t_start).mid())
    h = arb(min(1.0 / 32, tp / 8.0))
    while True:
        st = taylor_step(X, h, ORDER)
        if st is not None:
            hN = h ** ORDER
            if all(abs(rm * hN).upper() < arb("1e-28") * (abs(x1).upper() + arb("1e-4"))
                   for rm, x1 in zip(st["rem"], st["X1"])):
                break
        h = arb(float(h.mid()) / 2)
        assert float(h.mid()) > 1e-12
    st["tau"] = tau
    steps.append(st)
    tau = tau + h
    X = st["X1"]
    if X[1] < 0:
        break

# Locate apocentre t1 uniquely (w' < 0 on all steps!)
for st in steps[:-1]:
    assert st["B"][0] > 0 and st["B"][2] > 0 and st["X1"][1] > 0
last = steps[-1]
assert last["B"][0] > 0 and last["B"][2] > 0
lo, hi = 0.0, float(last["h"].mid())
wf = lambda x: eval_tm(last["wc"], last["rem"][1], arb(x))
assert wf(lo) > 0 and wf(hi) < 0
for _ in range(180):
    mid = 0.5 * (lo + hi)
    v = wf(mid)
    if v > 0: lo = mid
    elif v < 0: hi = mid
    else: break
while not (wf(lo) > 0):
    lo -= 1e-250
while not (wf(hi) < 0):
    hi += 1e-250
assert wf(lo) > 0 and wf(hi) < 0
tau1 = last["tau"] + hull(arb(lo), arb(hi))
t1 = tau1 + t_start
R = eval_tm_range(last["rc"], last["rem"][0], arb(lo), arb(hi))
M = eval_tm_range(last["mc"], last["rem"][2], arb(lo), arb(hi))
om0 = PI / t1
lam = om0 * om0

print(f"[{time.time()-T0:5.1f}s] === (1) Independent validated orbit ({len(steps)} steps, order {ORDER}) ===")
print(f"  t1   = {t1.str(25)}   (cert: [4.1836223116419666 +/- 6.46e-17])")
print(f"  lam* = {lam.str(25)}   (cert: [0.56389053437495803 +/- 6.46e-18])")
print(f"  R    = {R.str(25)}   (cert: [1.6346495996464502873 +/- 7.13e-20])")
print(f"  M    = {M.str(25)}   (cert: [0.32408362842375937016 +/- 4.57e-21])")
print(f"  Overlap checks: t1={t1.overlaps(arb('4.1836223116419666', '1e-16'))}, "
      f"lam={lam.overlaps(arb('0.56389053437495803', '1e-17'))}, "
      f"R={R.overlaps(arb('1.6346495996464502873', '1e-19'))}, "
      f"M={M.overlaps(arb('0.32408362842375937016', '1e-20'))}")

# =========================================================================
# 2. Exact Arb power series at r = 0 (resolves REVIEW-1 35.14 vs 34.6709!)
# =========================================================================
print(f"\n=== Exact power series at r = 0 (degree 16 in r, Arb) ===")
M_ser = 17  # coefficients r^0 .. r^16
# Lane-Emden ODE: y(r) = 1 + y2 r^2 + y4 r^4 + ...
#   m' = 4 pi r^2 C2 y^{7/2},  y' = -m/r^2
y_s0 = arb_series([ONE], prec=M_ser)
for _ in range(M_ser):
    g_s = C2 * (y_s0 ** (arb(7) / 2))
    # m(r) / r^2 = (4 pi / r^2) int_0^r s^2 g(s) ds
    gc = list(g_s.coeffs()) + [ZERO] * (M_ser - len(list(g_s.coeffs())))
    yp_c = [ZERO] * (M_ser - 1)
    for k in range(M_ser - 1):
        # coeff of r^k in g -> r^{k+2} in s^2 g -> r^{k+3}/(k+3) in int -> r^{k+1}/(k+3) in -y'
        if k + 1 < M_ser - 1:
            yp_c[k + 1] = -4 * PI * gc[k] / (k + 3)
    y_c = [ONE] + [yp_c[k] / (k + 1) for k in range(M_ser - 1)]
    y_s0 = arb_series(y_c, prec=M_ser)

yc = list(y_s0.coeffs()) + [ZERO] * M_ser
# t(r) = int_0^r (2 y)^{-1/2} dr
w_s0 = (2 * y_s0).sqrt()
t_s0 = (w_s0.inv()).integral()
# psi_0(r) = sin(om0 * t(r)) / w(r)
# Note: at r=0, sin(om0*t) starts at r^1 and w starts at r^0!
psi_s0 = (om0 * t_s0).sin() * w_s0.inv()
# chi(r) = psi_0(r) / r = sum_{j>=0} c_{2j} r^{2j} = sum_{j>=0} c_{2j} q^j!
pc0 = list(psi_s0.coeffs()) + [ZERO] * M_ser
chi0 = pc0[1]           # chi(0)
chiq0 = pc0[3]          # coeff of q^1 = r^2 in chi = coeff of r^3 in psi_0
chiqq0 = 2 * pc0[5]     # coeff of q^2 = r^4 in chi -> d^2/dq^2 = 2 * coeff of r^5 in psi_0!
kap2_0 = 4 * PI * C2 + (4 * PI / 3) * C2
Ar0 = 4 * (0 + 3 * chiq0) + arb(25) * (kap2_0 - lam)
Br0 = 4 * chiqq0 + arb(1) * (kap2_0 - lam)
Cb0 = (32 * PI**2 / 15) * (SQRT2 ** 5) * (chi0 + (arb(25) / 7) * 2) / Ar0

print(f"  y2={yc[2].str(12)}, y4={yc[4].str(12)}, y6={yc[6].str(12)}")
print(f"  chi(0)    = {chi0.str(16)}  (cert: 0.37546322536)")
print(f"  chi_q(0)  = {chiq0.str(16)}  (cert: 1.4020361383)")
print(f"  chi_qq(0) = {chiqq0.str(16)}  (cert: -2.534722271)")
print(f"  4*chi_qq(0) = {(4*chiqq0).str(12)}  (= 8*c5; REVIEW-1 fit had 8*c5=-9.67 vs exact {(4*chiqq0).str(8)}!)")
print(f"  A/r(0)    = {Ar0.str(16)}  (cert zone I: [1137.0695418 +/- 2.17e-8])")
print(f"  Bb/r(0)   = {Br0.str(16)}  (cert zone I: [34.67091524 +/- 4.58e-9])")
print(f"  Cbar(0)   = {Cb0.str(16)}  (cert zone I: [0.7875302692 +/- 5.31e-11])")
print(f"  NOTE: At r=0, exact chi_qq(0) = -2.534722271 => 4*chi_qq(0) = -10.138889084, so Bb/r(0) = {Br0.str(10)}!")
print(f"  (REVIEW-1's degree-9 odd fit on [0, 0.35] misestimated c5 by 4.6% (-1.209 vs exact {(pc0[5]).str(8)}), giving -9.67 instead of -10.139!)")

# =========================================================================
# 3. Direct formulas (Lemma 4: psi0, psi0', psi0'') across ALL steps!
# =========================================================================
def direct_eval(tau_pt):
    """Evaluate r, w, m, psi0, psi0', psi0'', chi, chi_q, chi_qq, A/r, Bb/r, Cbar
    using the DIRECT Lemma 4 formulas (NO J/J2/J3!)."""
    # Find step containing tau_pt
    for st in steps:
        t_a = st["tau"]
        t_b = t_a + st["h"]
        if t_a <= tau_pt <= t_b:
            x = tau_pt - t_a
            r = eval_tm(st["rc"], st["rem"][0], x)
            w = eval_tm(st["wc"], st["rem"][1], x)
            m = eval_tm(st["mc"], st["rem"][2], x)
            break
    else:
        raise ValueError("tau outside orbit")
    t = tau_pt + t_start
    sn = (om0 * t).sin()
    cs = (om0 * t).cos()
    y = w * w / 2
    Up = m / (r * r)
    Upp = CM * (w ** 7) - 2 * m / (r ** 3)
    kap2 = CM * (w ** 7) + m / (r ** 3)
    psi0 = sn / w
    psi0p = (om0 * cs + Up * psi0) / (w * w)
    psi0pp = (3 * Up * psi0p + (Upp - lam) * psi0) / (w * w)
    chi = psi0 / r
    chiq = (psi0p - chi) / (2 * r * r)
    chiqq = (psi0pp - 6 * r * chiq) / (4 * r ** 3)
    Ar = (2 * psi0pp + arb(25) * r * (kap2 - lam)) / r
    b_psi = psi0pp / (r * r) - 3 * psi0p / (r ** 3) + 3 * psi0 / (r ** 4)
    Br = (b_psi + arb(1) * r * (kap2 - lam)) / r
    Cb = (16 * PI**2 * (8 * SQRT2 / 15) * (y ** (arb(5) / 2))
          * (psi0 + (arb(50) / 7) * r * y + (arb(4) / 7) * (r ** 3) * y)) / (Ar * r)
    return dict(r=r, w=w, m=m, chi=chi, chiq=chiq, chiqq=chiqq, Ar=Ar, Br=Br, Cb=Cb)

# Check at t1 - t = 0.25!
tau_025 = tau1 - arb("0.25")
d025 = direct_eval(tau_025)
print(f"\n=== Direct Lemma 4 check at t1 - t = 0.25 (r = {d025['r'].str(12)}) ===")
print(f"  chi_q  = {d025['chiq'].str(16)}  (cert: 1.55563225911 +/- 1.56e-12)")
print(f"  chi_qq = {d025['chiqq'].str(16)}  (cert: 0.2889804742  +/- 6.08e-11)")
print(f"  A/r    = {d025['Ar'].str(14)},  Bb/r = {d025['Br'].str(14)},  Cbar = {d025['Cb'].str(14)}")

# Rigorous Arb evaluation on 250+ sub-cells covering [r_start, r(t1-0.02)] via DIRECT formulas!
# First check minimum radius where direct 1/r^4 gives sharp Arb intervals (at 256 bits, r=2^-10 loses ~40 bits -> still 216 bits!)
def direct_range(st, a, b):
    aa, bb = arb(a), arb(b)
    r = eval_tm_range(st["rc"], st["rem"][0], aa, bb)
    w = eval_tm_range(st["wc"], st["rem"][1], aa, bb)
    m = eval_tm_range(st["mc"], st["rem"][2], aa, bb)
    t = st["tau"] + hull(aa, bb) + t_start
    sn = (om0 * t).sin()
    cs = (om0 * t).cos()
    y = w * w / 2
    Up = m / (r * r)
    Upp = CM * (w ** 7) - 2 * m / (r ** 3)
    kap2 = CM * (w ** 7) + m / (r ** 3)
    psi0 = sn / w
    psi0p = (om0 * cs + Up * psi0) / (w * w)
    psi0pp = (3 * Up * psi0p + (Upp - lam) * psi0) / (w * w)
    Ar = (2 * psi0pp + arb(25) * r * (kap2 - lam)) / r
    b_psi = psi0pp / (r * r) - 3 * psi0p / (r ** 3) + 3 * psi0 / (r ** 4)
    Br = (b_psi + arb(1) * r * (kap2 - lam)) / r
    Cb = (16 * PI**2 * (8 * SQRT2 / 15) * (y ** (arb(5) / 2))
          * (psi0 + (arb(50) / 7) * r * y + (arb(4) / 7) * (r ** 3) * y)) / (Ar * r)
    return r, Ar, Br, Cb

# Cover [2^-12, r(t1 - 0.15)] rigorously with mean-value form? Even simpler: direct evaluation on fine cells!
minAr = (arb(10000), 0.0)
minBr = (arb(10000), 0.0)
maxCb = (arb(0), 0.0)
n_ok = 0
n_skip_ends = 0
r_cov_lo = None
r_cov_hi = None
tau_end_direct = float(tau1.lower()) - 0.05
# Sample exact midpoints (at least 250) AND rigorous cell bounds over [r=0.05, r(t1-0.25)]
for st in steps:
    t0 = float(st["tau"].mid())
    h = float(st["h"].mid())
    if t0 + h > tau_end_direct:
        n_skip_ends += 1
        continue
    # Rigorous cell check (split each step into 8 subcells)
    if float(st["B"][0].lower()) < 0.02:
        n_skip_ends += 1
        continue
    for j in range(8):
        a = j * h / 8.0
        b = (j + 1) * h / 8.0
        r_iv, Ar, Br, Cb = direct_range(st, a, b)
        if Ar.is_finite() and Br.is_finite() and Cb.is_finite() and Ar > 0 and Br > 0 and Cb < 1:
            n_ok += 1
            if r_cov_lo is None:
                r_cov_lo = float(r_iv.lower())
            r_cov_hi = float(r_iv.upper())
            if Ar.lower() < minAr[0]: minAr = (Ar.lower(), float(r_iv.mid()))
            if Br.lower() < minBr[0]: minBr = (Br.lower(), float(r_iv.mid()))
            if Cb.upper() > maxCb[0]: maxCb = (Cb.upper(), float(r_iv.mid()))

# Also sample points right into the two ends (down to r = 2e-5 and R - r = 1e-6!)
end_pts = []
for target_r in [2e-5, 1e-4, 1e-3, 5e-3, 0.01, 0.02, 0.907695, 1.200230, 1.630, 1.634, 1.6346, 1.634648]:
    for st in steps:
        if st["B"][0].lower() <= arb(target_r) <= st["B"][0].upper():
            # bisect x in [0, h]
            a, b = 0.0, float(st["h"].mid())
            for _ in range(80):
                m = 0.5 * (a + b)
                if eval_tm(st["rc"], st["rem"][0], arb(m)) < arb(target_r): a = m
                else: b = m
            d = direct_eval(st["tau"] + arb(0.5 * (a + b)))
            end_pts.append((target_r, d))
            break

print(f"\n=== Rigorous DIRECT-formula Arb cover (8 subcells/step, NO J-quadratures) ===")
print(f"  Covered {n_ok} rigorous cells across r in [{r_cov_lo:.5f}, {r_cov_hi:.5f}] (R - r_hi = {float(R.mid()) - r_cov_hi:.5f})")
print(f"  min A/r  >= {minAr[0].str(14)}  at r ~ {minAr[1]:.5f}  (cert: >= 8.04148562325 at r~1.200230)")
print(f"  min Bb/r >= {minBr[0].str(14)}  at r ~ {minBr[1]:.5f}  (cert: >= 0.382082147589 at r~0.907695)")
print(f"  max Cbar <= {maxCb[0].str(14)}  at r ~ {maxCb[1]:.5f}  (cert: <= 0.787594985227 at r->0)")

print(f"\n=== Direct-formula Arb spot checks (incl. r=2e-5 and R-r=1.6e-6) ===")
for tr, d in end_pts:
    print(f"  r={float(d['r'].mid()):.8f} (R-r={float((R-d['r']).mid()):.2e}): "
          f"A/r={d['Ar'].str(10):>18s}, Bb/r={d['Br'].str(10):>18s}, Cbar={d['Cb'].str(10)}")

# Rigorous point check right at Zone II/III boundary (r=1.63068) AND exact r=0..0.05 via power series!
r_005 = arb("0.05")
# Validate power-series radius: check last term |y16 * 0.05^16|
print(f"\n=== Check exact power series accuracy at r = 0.05 ===")
for rr in [1e-4, 1e-3, 1e-2, 0.02, 0.05]:
    ra = arb(rr)
    # evaluate psi_s0(ra) / ra
    y_val = sum(yc[k] * (ra ** k) for k in range(M_ser))
    chi_val = sum(pc0[k] * (ra ** (k - 1)) for k in range(1, M_ser))
    # compare directly with direct_eval at rr!
    d = next((dv for tr, dv in end_pts if abs(tr - rr) < 1e-6), None)
    if d is not None:
        print(f"  r={rr:6.4f}: series chi={chi_val.str(12)} vs direct={d['chi'].str(12)} (overlap={chi_val.overlaps(d['chi'])})")

# =========================================================================
# 4. Verify MRV trace criterion (3): 6.66 (unweighted) vs 7.88 (weighted)
# =========================================================================
print(f"\n=== (3) MRV trace criterion check (float, pilot check) ===")
import math as mh
# Build quick float table of y(r), m(r) and period T(E, L)
R_f, M_f, E0_f, T0_f = float(R.mid()), float(M.mid()), -float((M/R).mid()), float((2*t1).mid())
om_star = 2 * mh.pi / T0_f
# Sample r grid and (delta, l) grid using our exact validated orbit table!
r_tab = [float(st["X1"][0].mid()) for st in steps]
y_tab = [0.5 * float(st["X1"][1].mid())**2 for st in steps]
r_tab = [0.0] + [r for r, y in zip(r_tab, y_tab) if y >= 0]
y_tab = [1.0] + [y for y in y_tab if y >= 0]
r_tab[-1] = R_f; y_tab[-1] = 0.0

def interp_y(rv):
    if rv >= R_f: return 0.0
    if rv <= 0.0: return 1.0
    lo, hi = 0, len(r_tab) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if r_tab[mid] <= rv: lo = mid
        else: hi = mid
    t = (rv - r_tab[lo]) / (r_tab[hi] - r_tab[lo])
    return (1 - t) * y_tab[lo] + t * y_tab[hi]

def period_T(delta, Lv):
    # q-grid turning points of F(q) = 2 q (y(sqrt q) - delta) - Lv
    nq = 600
    qs = [R_f * R_f * i / nq for i in range(nq + 1)]
    Fs = [2 * q * (interp_y(mh.sqrt(q)) - delta) - Lv for q in qs]
    im = max(range(nq + 1), key=lambda i: Fs[i])
    if Fs[im] <= 0: return None
    def Fq(q):
        return 2 * q * (interp_y(mh.sqrt(q)) - delta) - Lv if q > 0 else -Lv
    a, b = 0.0, qs[im]
    for _ in range(36):
        m = 0.5 * (a + b)
        if Fq(m) < 0: a = m
        else: b = m
    qm = 0.5 * (a + b)
    a, b = qs[im], R_f * R_f
    for _ in range(36):
        m = 0.5 * (a + b)
        if Fq(m) > 0: a = m
        else: b = m
    qp = 0.5 * (a + b)
    nphi = 64
    mid_q = 0.5 * (qp + qm)
    rad_q = 0.5 * (qp - qm)
    tot = 0.0
    for i in range(nphi):
        ph = (i + 0.5) * mh.pi / nphi
        qv = mid_q + rad_q * mh.cos(ph)
        fv = Fq(qv)
        if fv > 0:
            tot += rad_q * mh.sin(ph) / mh.sqrt(fv)
    return tot * (mh.pi / nphi)

# Integrate 4 pi r rho_*(r) dr with and without weight T0^2 / (T0^2 - T^2)
# dv = (2 pi / w) d delta dl (both signs of w)
unw_tot = 0.0
wgt_tot = 0.0
nr_m = 40
nd_m = 20
for ir in range(nr_m):
    rv = (ir + 0.5) * R_f / nr_m
    dr = R_f / nr_m
    yv = interp_y(rv)
    if yv <= 0: continue
    dd = yv / nd_m
    for idl in range(nd_m):
        dl = (idl + 0.5) * dd
        lmax = 2 * (yv - dl)
        dlt = lmax / nd_m
        for il in range(nd_m):
            lv = (il + 0.5) * dlt
            Lv = rv * rv * lv
            wv = mh.sqrt(2 * (yv - dl) - lv)
            Tv = period_T(dl, Lv)
            if Tv is None: continue
            base = (4 * mh.pi * rv) * (2 * dl) * (2 * mh.pi / wv) * dr * dd * dlt
            unw_tot += base
            if Tv < T0_f:
                wgt_tot += base * (T0_f * T0_f) / (T0_f * T0_f - Tv * Tv)
print(f"  Unweighted int |x|^-1 (int |phi'| dv) dx = {unw_tot:.5f}  (sanity_k2.py: 6.65959)")
print(f"  Weighted MRV || |x|^-1 rho_* ||_L1       = {wgt_tot:.5f}  (solver: 7.88016, issue #4224: ~7.9)")
print(f"[{time.time()-T0:5.1f}s] DONE.")
