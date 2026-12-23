"""Float sanity computation for PC-090597: isotropic polytrope k = 2.

Normalisation: G = 1, Delta U = 4 pi rho, y = E0 - U0, y(0) = 1, y'(0) = 0.
  y'' + 2 y'/r = -4 pi C_2 y^{7/2},   C_2 = 64 sqrt(2) pi / 105.
Single CPU core, pure numpy + stdlib (no scipy required).
"""
import math
import numpy as np

k = 2.0
n = k + 1.5  # 3.5 = 7/2
C2 = 64.0 * math.sqrt(2.0) * math.pi / 105.0
# Cross-check against Gamma formula
C2_g = 4.0 * math.sqrt(2.0) * math.pi * math.gamma(k + 1) * math.gamma(1.5) / math.gamma(k + 2.5)
print(f"k = {k}, n = {n}, C_2 = {C2:.15f} (gamma check diff = {abs(C2 - C2_g):.2e})")

# Solve ODE y' = -m/r^2, m' = 4 pi r^2 C_2 y_+^n with RK4 from r0 = 1e-5
def integrate_polytrope(dr=1e-4, r0=1e-5):
    g0 = C2 * 1.0
    gp0 = n * C2
    D = gp0 * (2.0 * math.pi / 3.0) * g0
    y = 1.0 - (2.0 * math.pi / 3.0) * g0 * r0**2 + (math.pi / 5.0) * D * r0**4 * 0.5
    m = (4.0 * math.pi / 3.0) * g0 * r0**3 - (4.0 * math.pi / 5.0) * D * r0**5 * 0.5

    def rhs(r, yv, mv):
        rho = C2 * (yv ** n) if yv > 0.0 else 0.0
        return -mv / (r * r), 4.0 * math.pi * r * r * rho

    rs = [0.0, r0]
    ys = [1.0, y]
    ms = [0.0, m]
    r = r0
    while y > 0.0:
        h = dr
        k1y, k1m = rhs(r, y, m)
        k2y, k2m = rhs(r + 0.5*h, y + 0.5*h*k1y, m + 0.5*h*k1m)
        k3y, k3m = rhs(r + 0.5*h, y + 0.5*h*k2y, m + 0.5*h*k2m)
        k4y, k4m = rhs(r + h, y + h*k3y, m + h*k3m)
        yn = y + (h / 6.0) * (k1y + 2*k2y + 2*k3y + k4y)
        mn = m + (h / 6.0) * (k1m + 2*k2m + 2*k3m + k4m)
        rn = r + h
        if yn <= 0.0:
            # Fine bisection for exact R where y(R) = 0
            lo, hi = 0.0, h
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                a1y, a1m = rhs(r, y, m)
                a2y, a2m = rhs(r + 0.5*mid, y + 0.5*mid*a1y, m + 0.5*mid*a1m)
                a3y, a3m = rhs(r + 0.5*mid, y + 0.5*mid*a2y, m + 0.5*mid*a2m)
                a4y, a4m = rhs(r + mid, y + mid*a3y, m + mid*a3m)
                ym = y + (mid / 6.0) * (a1y + 2*a2y + 2*a3y + a4y)
                if ym > 0.0:
                    lo = mid
                else:
                    hi = mid
            mid = 0.5 * (lo + hi)
            a1y, a1m = rhs(r, y, m)
            a2y, a2m = rhs(r + 0.5*mid, y + 0.5*mid*a1y, m + 0.5*mid*a1m)
            a3y, a3m = rhs(r + 0.5*mid, y + 0.5*mid*a2y, m + 0.5*mid*a2m)
            a4y, a4m = rhs(r + mid, y + mid*a3y, m + mid*a3m)
            R = r + mid
            M = m + (mid / 6.0) * (a1m + 2*a2m + 2*a3m + a4m)
            rs.append(R); ys.append(0.0); ms.append(M)
            break
        r, y, m = rn, yn, mn
        rs.append(r); ys.append(y); ms.append(m)
    return np.array(rs), np.array(ys), np.array(ms)

rs, ys, ms = integrate_polytrope(dr=1e-4)
R = rs[-1]
M = ms[-1]
E0 = -M / R
print(f"\nSteady state (k=2, y(0)=1, dr=1e-4):")
print(f"  R  = {R:.12f}")
print(f"  M  = {M:.12f}")
print(f"  E0 = -M/R = {E0:.12f}")
print(f"  y'(R) = -M/R^2 = {-M/R**2:.12f}")

# Check against dr=2e-4 for convergence
rs2, ys2, ms2 = integrate_polytrope(dr=2e-4)
print(f"  Convergence check |R(1e-4)-R(2e-4)| = {abs(R-rs2[-1]):.2e}, |M diff| = {abs(M-ms2[-1]):.2e}")

# Helper: evaluate y(r), m(r) by cubic Hermite interpolation (or linear — dr=1e-4 is tiny!)
def eval_ym(r):
    if r <= 0.0: return 1.0, 0.0
    if r >= R: return M / R - M / r, M
    idx = np.searchsorted(rs, r) - 1
    idx = max(0, min(idx, len(rs) - 2))
    t = (r - rs[idx]) / (rs[idx + 1] - rs[idx])
    return (1 - t) * ys[idx] + t * ys[idx + 1], (1 - t) * ms[idx] + t * ms[idx + 1]

def K_of_r(r):
    if r <= 1e-8:
        return (8.0 * math.pi / 3.0) * C2
    if r >= R:
        return M / (2.0 * r**3)
    yv, mv = eval_ym(r)
    rho = C2 * (yv ** n) if yv > 0 else 0.0
    return 2.0 * math.pi * rho + mv / (2.0 * r**3)

# Extreme radial orbit period: T(E0, L->0) = 2 int_0^R dr / sqrt(2 y(r))
# Remove the integrable sqrt(R - r) singularity by substituting r = R sin^2(theta) or u = sqrt(R - r)!
# Even better: substitute r = R * (1 - u^2), u in [0, 1], dr = -2 R u du:
#   T(E0, 0) = 2 int_0^1 (2 R u du) / sqrt(2 y(R(1-u^2)))
#   No singularity at u=0 since y(R(1-u^2)) ~ |y'(R)| R u^2!
# Use Gauss-Legendre or composite midpoint on u!
def compute_T_E0_0(npts=4000):
    u = (np.arange(npts) + 0.5) / npts
    r = R * (1.0 - u * u)
    yv = np.interp(r, rs, ys)
    # Fix exact endpoint slope if yv tiny
    return float(2.0 * np.sum(2.0 * R * u / np.sqrt(2.0 * yv)) / npts)

T_00 = compute_T_E0_0(4000)
T_00_fine = compute_T_E0_0(8000)
lam0_corner = 4.0 * math.pi**2 / (T_00**2)
print(f"\nExtreme radial orbit (E = E0, L -> 0):")
print(f"  T(E0, 0)     = {T_00:.12f}  (|diff 4k vs 8k| = {abs(T_00 - T_00_fine):.2e})")
print(f"  4 pi^2 / T^2 = {lam0_corner:.12f}")

# Circular orbit periods across [0, R]: T_circ(r) = pi sqrt(2) / sqrt(K(r))
T_circ_0 = math.pi * math.sqrt(2.0 / K_of_r(0.0))
T_circ_R = math.pi * math.sqrt(2.0 / K_of_r(R))
print(f"\nCircular orbit periods:")
print(f"  T_circ(0) = {T_circ_0:.12f}  (4 pi^2/T^2 = {4*math.pi**2/T_circ_0**2:.6f})")
print(f"  T_circ(R) = {T_circ_R:.12f}  (4 pi^2/T^2 = {4*math.pi**2/T_circ_R**2:.6f})")

# Period T(E, L) via exact q = r^2 turning points and arcsine quadrature:
#   F_E(q) = 2 q (y(sqrt q) - eps) - L,  where eps = E0 - E >= 0!
#   T = int_{q-}^{q+} dq / sqrt(F_E(q))
#   With q = (q+ + q-)/2 + ((q+ - q-)/2) cos(phi), phi in [0, pi]:
#     T = int_0^pi sin(phi) ((q+-q-)/2) dphi / sqrt(F_E(q(phi)))
#   Even better, compute K(r) for any (eps, L):
def period_eps_L(eps, L, nphi=400):
    # Find turning points of F(q) = 2 q (y(sqrt q) - eps) - L on [0, R^2]
    # Note F''(q) = -K < 0 (strictly concave!)
    qg = np.linspace(0.0, R * R, 20001)
    yg = np.interp(np.sqrt(qg), rs, ys)
    Fg = 2.0 * qg * (yg - eps) - L
    idx_max = int(np.argmax(Fg))
    if Fg[idx_max] <= 0.0:
        return None  # outside D0
    # Bisect q- in [0, qg[idx_max]] (or 0 if L == 0)
    def F_scalar(q):
        if q <= 0.0: return -L
        rr = math.sqrt(q)
        yy = float(np.interp(rr, rs, ys)) if rr < R else 0.0
        return 2.0 * q * (yy - eps) - L
    if L == 0.0:
        qm = 0.0
    else:
        lo, hi = 0.0, float(qg[idx_max])
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if F_scalar(mid) < 0.0: lo = mid
            else: hi = mid
        qm = 0.5 * (lo + hi)
    lo, hi = float(qg[idx_max]), R * R
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if F_scalar(mid) > 0.0: lo = mid
        else: hi = mid
    qp = 0.5 * (lo + hi)
    # Composite midpoint in phi in (0, pi)
    phi = (np.arange(nphi) + 0.5) * math.pi / nphi
    mid_q = 0.5 * (qp + qm)
    rad_q = 0.5 * (qp - qm)
    qs = mid_q + rad_q * np.cos(phi)
    yqs = np.interp(np.sqrt(qs), rs, ys)
    Fs = 2.0 * qs * (yqs - eps) - L
    return float(np.sum(rad_q * np.sin(phi) / np.sqrt(Fs)) * (math.pi / nphi))

print("\nRadial orbits T(E0 - eps, L = 0) vs eps:")
for eps in [0.0, 1e-4, 5e-4, 1e-3, 5e-3, 1e-2, 5e-2, 0.1, 0.2, 0.4, 0.6, 0.8]:
    Tval = T_00 if eps == 0.0 else period_eps_L(eps, 0.0, nphi=600)
    slope = (T_00 - Tval) / eps if eps > 0 else float("nan")
    print(f"  eps={eps:8.1e}: T={Tval:.10f}, T_00 - T = {T_00 - Tval:+.10f}, (T_00-T)/eps = {slope:.6f}")

print("\nBoundary orbits T(E0, L > 0) vs L:")
for L in [1e-6, 1e-4, 1e-3, 1e-2, 5e-2, 0.1, 0.2, 0.5, 1.0]:
    Tval = period_eps_L(0.0, L, nphi=600)
    if Tval is not None:
        print(f"  L={L:8.1e}: T={Tval:.10f}, T_00 - T = {T_00 - Tval:+.10f}, (T_00-T)/sqrt(L) = {(T_00-Tval)/math.sqrt(L):.6f}, /L = {(T_00-Tval)/L:.6f}")

print("\nGrid check of T(eps, L) across D0 (max over interior):")
# Recall Phi(q) = 2 q y(sqrt q); max L at eps=0 is max Phi(q)
qg = np.linspace(0, R*R, 5001)
Phi = 2.0 * qg * np.interp(np.sqrt(qg), rs, ys)
Lmax = float(np.max(Phi))
print(f"  max Phi(q) = {Lmax:.6f} at q* = {qg[int(np.argmax(Phi))]:.6f} (r* = {math.sqrt(qg[int(np.argmax(Phi))]):.6f})")
best = (0.0, None, None)
for eps in [0.0, 1e-3, 1e-2, 0.05, 0.1, 0.2, 0.4, 0.6]:
    for fracL in [0.0, 0.01, 0.05, 0.1, 0.3, 0.6, 0.9]:
        L = fracL * Lmax
        tv = period_eps_L(eps, L, nphi=400)
        if tv is not None and tv > best[0]:
            best = (tv, eps, L)
print(f"  Grid max T = {best[0]:.10f} at eps={best[1]}, L={best[2]} (vs T(E0,0) = {T_00:.10f})")
print(f"  CHECK: Is T(E0, 0) > T_circ(R)? {T_00:.6f} vs {T_circ_R:.6f} (diff = {T_00 - T_circ_R:+.6f})")

# Also verify the Moreno-Rioseco-Van Den Bosch trace criterion: || r^{-1} rho_* ||_{L^1}
# where rho_*(r) = int (phi'(E)) dv? Wait: rho_*(r) = C_{k-1} y^{k+1/2} = k * C_{k-1} y^{k+1/2}!
# Check: phi(E) = (E0-E)_+^k, |phi'(E)| = k (E0-E)_+^{k-1}, so rho_* = int |phi'| dv = k C_{k-1} y^{k+1/2}!
Ck1 = 4.0 * math.sqrt(2.0) * math.pi * math.gamma(k) * math.gamma(1.5) / math.gamma(k + 1.5)
rho_star = k * Ck1 * (ys ** (k + 0.5))
# || |x|^{-1} rho_* ||_{L^1(R^3)} = 4 pi int_0^R r rho_*(r) dr
trace_crit = float(np.trapezoid(4.0 * math.pi * rs * rho_star, rs)) if hasattr(np, "trapezoid") else float(np.trapz(4.0 * math.pi * rs * rho_star, rs))
print(f"\nTrace criterion || |x|^-1 rho_* ||_L1 = {trace_crit:.6f} (issue #4224 notes ~7.9 at k=2)")

# Also check Kunze (2021) criterion: sup U0'/r < 4 pi^2 / T_max^2
U0p_over_r = np.where(rs > 0, ms / np.maximum(rs, 1e-30)**3, (4.0 * math.pi / 3.0) * C2)
print(f"Kunze criterion: sup(U0'/r) = {float(np.max(U0p_over_r)):.6f} vs lambda_0 = {lam0_corner:.6f}")

# Check Birman-Schwinger / Mathur operator norm K_{lambda_0} on a coarse (E, L) + r grid!
# Derive EXACT formula:
#   <R g, g>_H = 4 pi int_0^inf |j_g(x)|^2 dx = 16 pi^2 int_0^R r^2 j_g(r)^2 dr = ||B g||_{L^2(0,R)}^2
#   where (B g)(r) = 4 pi r j_g(r) = 4 pi r int w g(x, v) dv.
#   Adjoint B^*: <Bg, u>_{L^2(0,R)} = int 4 pi r u(r) w g dx dv / (4 pi r^2) = int (w u(r)/r) |phi'(E)| g dx dv / |phi'(E)|.
#   Check: (4 pi r) j_g(r) u(r) dr = (1/r) u(r) [4 pi r^2 dr int w g dv] = int (w u(r)/r) g dx dv!
#   So (B^* u)(x, v) = |phi'(E)| * w * u(r) / r!
#   Now check <B (-T^2 - lam)^-1 B^* u, u>_{L^2(0,R)} = <(-T^2 - lam)^-1 f, f>_H where f = B^* u!
#   In (r, E, L): dx dv = 4 pi^2 / |w| dr dE dL * 2 (for sign of w).
#   Wait: check Jacobian of (|v|, theta_v) -> (E, L):
#     dv = 2 pi v_t dv_t dw, L = r^2 v_t^2 => dL = 2 r^2 v_t dv_t => 2 pi v_t dv_t dw = (pi/r^2) dL dw.
#     E = w^2/2 + U0 + L/(2r^2) => dE = w dw => dw = dE / |w|.
#     Multiply by 4 pi r^2 dr (volume element in x) and factor 2 for w > 0 / w < 0:
#     dx dv = 8 pi^2 / |w| dr dE dL = 8 pi^2 dt dE dL (for t in [0, T/2])!
#   Check integral of 1 over Omega_0:
#     4 pi int_0^R r^2 (4 sqrt(2) pi / 3 y^{3/2}) dr == 8 pi^2 int (T/2) dE dL = 4 pi^2 int T dE dL!
#   Now verify K_lam(u) = <(-T^2 - lam)^-1 B^* u, B^* u>_H:
#     Along an orbit of period T, write f(t) = B^* u(t) = |phi'(E)| (w(t)/r(t)) u(r(t)), odd in t with period T.
#     Fourier series: f(t) = sum_{n>=1} b_n sin(2 pi n t / T), where
#       b_n = (2 / (T/2)) int_0^{T/2} f(t) sin(2 pi n t / T) dt
#           = (4 / T) |phi'(E)| int_{r-}^{r+} (u(r)/r) sin(2 pi n t(r) / T) dr !
#     Parseval over t in [0, T] (both w>0 and w<0!):
#       int_0^T |f(t)|^2 dt = (T/2) sum_{n>=1} b_n^2.
#     Apply (-T^2 - lam)^-1: divides b_n^2 by ((2 pi n / T)^2 - lam)!
#     Divide by |phi'(E)| (from H-norm weight 1/|phi'(E)|) and multiply by 8 pi^2 (Jacobian!):
#       <K_lam u, u>_{L^2} = 8 pi^2 int_{D0} dE dL * (T/2) * (16 / T^2) |phi'(E)| * sum_{n>=1} |a_n[u](E,L)|^2 / ((2 pi n / T)^2 - lam)
#                          = 64 pi^2 int_{D0} (|phi'(E)| / T(E,L)) sum_{n>=1} |a_n[u](E,L)|^2 / ((2 pi n / T)^2 - lam) dE dL !
#   CHECK CONSTANT against trace / simple case!
#     Check units: [u]=1, [r]=R, [a_n]=1, [T]=T, [lam]=T^-2, [phi']=y^{k-1}, [E]=y, [L]=R^2 y.
#     Wait: RHS has [phi' / T * dE * dL / lam] = y^{k-1} * T^-1 * y * R^2 y * T^2 = R^2 T y^{k+1}.
#     Wait: [R g, g] = 4 pi int |j|^2 dx = 4 pi int r^2 (int w g dv)^2 dr.
#     [B^* u] = |phi'| w u / r -> [B^* u]^2 / |phi'| * dx dv = |phi'| (w^2/r^2) u^2 R^3 v^3.
#     Multiply by 1/lam = T^2 = R^2 / v^2 => |phi'| u^2 R^3 v^3 = |phi'| u^2 R^3 y^{3/2}.
#     Compare RHS: R^2 T y^{k+1} = R^2 (R y^{-1/2}) y^{k+1} = R^3 y^{k+1/2} = |phi'| R^3 y^{3/2}!! EXACT MATCH!!
#   WAIT: check factor of 4 pi!
#     Remember <R g, g>_H = 4 pi int |j_g|^2 dx = 16 pi^2 int r^2 j_g^2 dr.
#     If (B g)(r) = sqrt(16 pi^2) r j_g(r) = 4 pi r j_g(r), then ||Bg||^2 = 16 pi^2 int r^2 j_g^2 dr = <R g, g>_H!
#     Now check adjoint: <Bg, u>_{L^2(0,R)} = int_0^R 4 pi r j_g(r) u(r) dr = int_0^R 4 pi r^2 (int w g dv) (u(r)/r) dr = int_{R^6} (w u(r)/r) g dx dv!
#     So (B^* u)(x, v) = |phi'(E)| w u(r)/r (no extra 4 pi!).
#   CHECK numerical constant by computing K_{lam0} norm AND verifying against issue #4224 pilot (~0.64)!
def estimate_K_norm(lam, neps=30, nL=20, nr=40, nphi=120, nmodes=8):
    # Discretize u on nr midpoint nodes in (0, R) with weight sqrt(dr)
    dr = R / nr
    rg = (np.arange(nr) + 0.5) * dr
    # Evaluate K_lam as symmetric nr x nr matrix via weighted quadrature on (eps, L)
    Kmat = np.zeros((nr, nr))
    # Use log-like / quadratic clustering near eps=0 and L=0? Uniform in u = sqrt(eps) works great!
    eps_edges = np.linspace(0.0, 1.0, neps + 1)
    qg_full = np.linspace(0.0, R * R, 5001)
    yg_full = np.interp(np.sqrt(qg_full), rs, ys)
    for ie in range(neps):
        eps = 0.5 * (eps_edges[ie] + eps_edges[ie + 1])
        deps = eps_edges[ie + 1] - eps_edges[ie]
        phi_p = k * (eps ** (k - 1.0))  # |phi'(E)| = k (E0 - E)^{k-1}
        # Find Lmax(eps) = max_q 2 q (y(sqrt q) - eps)
        F0 = 2.0 * qg_full * (yg_full - eps)
        Lmax_e = float(np.max(F0))
        if Lmax_e <= 0.0:
            continue
        dL = Lmax_e / nL
        for iL in range(nL):
            Lv = (iL + 0.5) * dL
            Fg = F0 - Lv
            im = int(np.argmax(Fg))
            if Fg[im] <= 0.0:
                continue
            # Find q-, q+
            def Fs(q):
                if q <= 0.0: return -Lv
                rr = math.sqrt(q)
                yy = float(np.interp(rr, rs, ys)) if rr < R else 0.0
                return 2.0 * q * (yy - eps) - Lv
            lo, hi = 0.0, float(qg_full[im])
            for _ in range(40):
                mid = 0.5 * (lo + hi)
                if Fs(mid) < 0.0: lo = mid
                else: hi = mid
            qm = 0.5 * (lo + hi)
            lo, hi = float(qg_full[im]), R * R
            for _ in range(40):
                mid = 0.5 * (lo + hi)
                if Fs(mid) > 0.0: lo = mid
                else: hi = mid
            qp = 0.5 * (lo + hi)
            # Orbit quadrature in phi in (0, pi)
            phi = (np.arange(nphi) + 0.5) * math.pi / nphi
            dphi = math.pi / nphi
            mid_q = 0.5 * (qp + qm)
            rad_q = 0.5 * (qp - qm)
            qs = mid_q + rad_q * np.cos(phi)  # goes from qp down to qm!
            # Reverse so phi=0 starts at qm (t=0) and phi=pi ends at qp (t=T/2)
            qs = qs[::-1]
            r_orb = np.sqrt(qs)
            y_orb = np.interp(r_orb, rs, ys)
            F_orb = 2.0 * qs * (y_orb - eps) - Lv
            dt_arr = (rad_q * np.sin(phi) / np.sqrt(np.maximum(F_orb, 1e-30))) * dphi
            T_val = float(np.sum(dt_arr))
            t_mid = np.cumsum(dt_arr) - 0.5 * dt_arr
            # Wait: int_{r-}^{r+} (u(r)/r) sin(2 pi n t / T) dr; dr = w dt = sqrt(F_orb / q) * dt!
            # Or substitute r directly: (u(r)/r) dr = (u(r)/r) * (dq / (2 r)) = (u(r)/(2 q)) dq!
            # And dq = rad_q * sin(phi) dphi!
            # Wait: T_val above is int_{q-}^{q+} dq / sqrt(F) = T(E, L)!
            # So t_mid runs from 0 to T_val (i.e. 2 * t_physical, wait: check!).
            # T = 2 int_{r-}^{r+} dr / |w| = int_{q-}^{q+} dq / sqrt(F) => t_physical = (1/2) int_{q-}^q dq / sqrt(F)!
            # So 2 pi n t_physical / T = pi n * (t_mid / T_val)!
            # Check: at qm, t_mid=0 -> sin=0; at qp, t_mid=T_val -> sin(pi n) = 0! EXACT!
            dq_arr = rad_q * np.sin(phi) * dphi
            # Map each r_orb to nearest bin in rg (or linear interp hat)
            r_pos = (r_orb / dr) - 0.5
            bin_i = np.clip(np.floor(r_pos).astype(int), 0, nr - 1)
            # Weight of a_n[u] = int (u(r)/(2 q)) sin(pi n t_mid / T_val) dq
            # Convert from u_i to orthonormal L^2 vector v_i = u_i * sqrt(dr) => divide by sqrt(dr)
            w_base = (dq_arr / (2.0 * qs)) / math.sqrt(dr)
            pref = 32.0 * math.pi**2 * (phi_p / T_val) * deps * dL
            for mode in range(1, nmodes + 1):
                denom = (2.0 * math.pi * mode / T_val)**2 - lam
                if denom <= 0.0:
                    continue
                s = np.sin(math.pi * mode * t_mid / T_val)
                a_vec = np.zeros(nr)
                np.add.at(a_vec, bin_i, w_base * s)
                Kmat += (pref / denom) * np.outer(a_vec, a_vec)
    evs = np.linalg.eigvalsh(Kmat)
    # Also compute Hilbert-Schmidt norm, trace, and Schur row-sum!
    hs = float(np.sqrt(np.sum(evs**2)))
    tr = float(np.sum(evs))
    row_max = float(np.max(np.sum(np.abs(Kmat), axis=1)))
    return float(evs[-1]), hs, tr, row_max, Kmat

op_norm, hs_norm, tr_norm, row_max, Kmat = estimate_K_norm(lam0_corner, neps=30, nL=20, nr=40, nphi=120, nmodes=8)
print(f"\nBirman-Schwinger operator K_{{lam0}} (coarse float check, lam0={lam0_corner:.6f}):")
print(f"  ||K_{{lam0}}||_op   = {op_norm:.6f}  (issue #4224 pilot reports ~0.64)")
print(f"  ||K_{{lam0}}||_HS   = {hs_norm:.6f}  (upper bound on op norm!)")
print(f"  Tr(K_{{lam0}})      = {tr_norm:.6f}  (upper bound on op norm!)")
print(f"  sup_r int k dr'     = {row_max:.6f}  (naive Schur test, psi=1)")
# Check Schur test with simple weight psi(r) = sqrt(r) and psi(r) = r and psi(r) = y(r)
rg = (np.arange(40) + 0.5) * (R / 40)
for nm, psi in [("r^{1/2}", np.sqrt(rg)), ("r", rg), ("r^{3/2}", rg**1.5), ("K_eig", None)]:
    if psi is None:
        _, evecs = np.linalg.eigh(Kmat)
        psi = np.abs(evecs[:, -1]) + 1e-12
    schur = float(np.max((Kmat @ psi) / psi))
    print(f"  Schur test psi={nm:7s}: {schur:.6f}")
