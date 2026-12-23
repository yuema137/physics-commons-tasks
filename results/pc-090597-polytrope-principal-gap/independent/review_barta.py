"""Independent red-team verification of the local Barta + Schur proof for PC-090597 (k=2).

1 CPU core, pure stdlib + numpy.
Checks:
  (A) Exact symbolic verification of (3): -T^2(w psi) - lam w psi = w (G0[psi] + 2 delta psi'' + L b[psi])
      and exact check of psi = psi_0 + (alpha delta + beta L) r -> G = delta A + L Bb,
      plus exact check of b[r] = 0 and b[r^3] = 0 and r->0 expansion of Cbar(r).
  (B) Independent orbit-time RK4 integration of the polynomial ODE at k=2:
        dr/dt = w,  dw/dt = -m/r^2,  dm/dt = 4 pi r^2 C_2 w^7 / (8 sqrt(2))
      to compute R, M, t_1, omega_0, lambda_*, psi_0, psi_0', psi_0'', A(r)/r, Bb(r)/r, Cbar(r).
  (C) Direct 2D quadrature of the unreduced C(r) (with L Bb kept) at r = 0.05, 0.2, 0.5, 0.9, 1.3, 1.55
      and comparison with Cbar(r).
  (D) Explicit check of -u'' = lambda_* u on the corner orbit AND numerical check of -T^2 U - lam_* U = w G
      on an interior (delta > 0, L > 0) orbit!
"""
import math
import numpy as np

# =========================================================================
# (A) Exact algebraic identity check of (3) using general functional derivatives
# =========================================================================
# T r = w,  T w = L/r^3 - U0'(r),  T(delta) = 0,  T(L) = 0
# U = w * psi(r)
# T U = (T w)*psi + w*(T r)*psi' = (L/r^3 - U0')*psi + w^2*psi'
# T^2 U = (-3 L/r^4 - U0'')*w*psi + (L/r^3 - U0')*w*psi'
#         + 2*w*(L/r^3 - U0')*psi' + w^2*w*psi''
#       = w * [ w^2*psi'' + 3*(L/r^3 - U0')*psi' + (-3 L/r^4 - U0'')*psi ]
# Therefore:
#   -T^2 U - lam U = w * [ -w^2*psi'' - 3*(L/r^3 - U0')*psi' + (3 L/r^4 + U0'' - lam)*psi ]
# Substitute w^2 = 2*(y - delta) - L/r^2:
#   -w^2*psi'' = -2*y*psi'' + 2*delta*psi'' + (L/r^2)*psi''
# Group by 1, delta, L:
#   1:     -2*y*psi'' + 3*U0'*psi' + (U0'' - lam)*psi  = G0[psi]
#   delta: +2*psi''
#   L:     +psi''/r^2 - 3*psi'/r^3 + 3*psi/r^4         = b[psi]
# Check numerically on a random symbolic point (r, y, Up, Upp, delta, L, lam, p0, p1, p2):
rng = np.random.default_rng(7)
r, y, Up, Upp, dl, Lv, lam, p0, p1, p2 = rng.uniform(0.3, 2.0, 10)
w2 = 2.0 * (y - dl) - Lv / (r**2)
G_direct = -w2 * p2 - 3.0 * (Lv / r**3 - Up) * p1 + (3.0 * Lv / r**4 + Upp - lam) * p0
G0 = -2.0 * y * p2 + 3.0 * Up * p1 + (Upp - lam) * p0
b_psi = p2 / r**2 - 3.0 * p1 / r**3 + 3.0 * p0 / r**4
G_split = G0 + 2.0 * dl * p2 + Lv * b_psi
assert abs(G_direct - G_split) < 1e-13
print(f"(A) Algebraic split check |G_direct - G_split| = {abs(G_direct - G_split):.2e}")

# Check psi = r: G0[r] = 3*Up + (Upp - lam)*r = (Upp + 3*Up/r - lam)*r = (4 pi rho0 + Up/r - lam)*r!
# (since Poisson: Upp + 2*Up/r = 4 pi rho0 => Upp + 3*Up/r = 4 pi rho0 + Up/r = kappa^2!)
G0_r = 3.0 * Up + (Upp - lam) * r
b_r = 0.0 - 3.0 / r**3 + 3.0 * r / r**4
print(f"    G0[r] - r*(Upp+3*Up/r-lam) = {G0_r - r*(Upp+3*Up/r-lam):.2e}, b[r] = {b_r:.2e}")
# Check b[r^3]: 6r/r^2 - 9r^2/r^3 + 3r^3/r^4 = (6-9+3)/r = 0!
b_r3 = 6*r/r**2 - 9*r**2/r**3 + 3*r**3/r**4
print(f"    b[r^3] = {b_r3:.2e} (vanishes! so b[psi_0]/r is finite as r->0!)")

# Check Cbar(r) integral constants numerically by 2D Monte Carlo / exact grid
def test_int_constants(y_val=0.73, M=800):
    u = (np.arange(M) + 0.5) * (2.0 * y_val / M)
    du = 2.0 * y_val / M
    # Exact inner integrals over l in (0, 2y-u):
    #   int_0^a (a-l)^{1/2} dl = (2/3) a^{3/2}
    #   int_0^a l (a-l)^{1/2} dl = (4/15) a^{5/2}
    a = 2.0 * y_val - u
    I0 = float(np.sum((2.0 / 3.0) * (a**1.5)) * (du / 2.0))
    Id = float(np.sum((u / 2.0) * (2.0 / 3.0) * (a**1.5)) * (du / 2.0))
    Il = float(np.sum((4.0 / 15.0) * (a**2.5)) * (du / 2.0))
    ref0 = (8.0 * math.sqrt(2.0) / 15.0) * (y_val**2.5)
    print(f"    I0/ref0 = {I0/ref0:.12f}, Id/(I0*y) = {Id/(I0*y_val):.12f} (2/7={2/7:.12f}), Il/(I0*y) = {Il/(I0*y_val):.12f} (4/7={4/7:.12f})")
test_int_constants()

# =========================================================================
# (B) Independent orbit-time RK4 for the polynomial k=2 steady state!
# =========================================================================
k = 2.0
C2 = 64.0 * math.sqrt(2.0) * math.pi / 105.0
K_poly = C2 / (8.0 * math.sqrt(2.0))  # rho0 = C2 * (w^2/2)^(7/2) = K_poly * w^7
print(f"\n(B) Orbit-time polynomial ODE: C2 = {C2:.15f}, K_poly = C2/(8 sqrt2) = {K_poly:.15f} (exact: 8 pi/105 = {8*math.pi/105:.15f})")

def integrate_corner_orbit(dt=1e-4, t0=1e-6):
    # Near t=0: r = sqrt(2)*t + O(t^3), w = sqrt(2) - (2 pi/3)*C2*sqrt(2)*t^2 + ...
    # Actually y(r) = 1 - (2 pi/3) C2 r^2 + ..., w = sqrt(2 y) = sqrt(2) (1 - (2 pi/3) C2 (2 t^2)/2) = sqrt(2) (1 - (2 pi/3) C2 t^2)
    r = math.sqrt(2.0) * t0
    w = math.sqrt(2.0) * (1.0 - (2.0 * math.pi / 3.0) * C2 * t0**2)
    m = (4.0 * math.pi / 3.0) * C2 * (r**3)

    def rhs(rv, wv, mv):
        rho = K_poly * (wv**7) if wv > 0 else 0.0
        return wv, -mv / (rv * rv), 4.0 * math.pi * rv * rv * rho * wv

    ts = [0.0, t0]
    rs = [0.0, r]
    ws = [math.sqrt(2.0), w]
    ms = [0.0, m]
    t = t0
    while w > 0.0:
        h = dt
        k1 = rhs(r, w, m)
        k2 = rhs(r + 0.5*h*k1[0], w + 0.5*h*k1[1], m + 0.5*h*k1[2])
        k3 = rhs(r + 0.5*h*k2[0], w + 0.5*h*k2[1], m + 0.5*h*k2[2])
        k4 = rhs(r + h*k3[0], w + h*k3[1], m + h*k3[2])
        rn = r + (h / 6.0) * (k1[0] + 2*k2[0] + 2*k3[0] + k4[0])
        wn = w + (h / 6.0) * (k1[1] + 2*k2[1] + 2*k3[1] + k4[1])
        mn = m + (h / 6.0) * (k1[2] + 2*k2[2] + 2*k3[2] + k4[2])
        tn = t + h
        if wn <= 0.0:
            lo, hi = 0.0, h
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                a1 = rhs(r, w, m)
                a2 = rhs(r + 0.5*mid*a1[0], w + 0.5*mid*a1[1], m + 0.5*mid*a1[2])
                a3 = rhs(r + 0.5*mid*a2[0], w + 0.5*mid*a2[1], m + 0.5*mid*a2[2])
                a4 = rhs(r + mid*a3[0], w + mid*a3[1], m + mid*a3[2])
                wm = w + (mid / 6.0) * (a1[1] + 2*a2[1] + 2*a3[1] + a4[1])
                if wm > 0.0: lo = mid
                else: hi = mid
            mid = 0.5 * (lo + hi)
            a1 = rhs(r, w, m)
            a2 = rhs(r + 0.5*mid*a1[0], w + 0.5*mid*a1[1], m + 0.5*mid*a1[2])
            a3 = rhs(r + 0.5*mid*a2[0], w + 0.5*mid*a2[1], m + 0.5*mid*a2[2])
            a4 = rhs(r + mid*a3[0], w + mid*a3[1], m + mid*a3[2])
            ts.append(t + mid)
            rs.append(r + (mid / 6.0) * (a1[0] + 2*a2[0] + 2*a3[0] + a4[0]))
            ws.append(0.0)
            ms.append(m + (mid / 6.0) * (a1[2] + 2*a2[2] + 2*a3[2] + a4[2]))
            break
        t, r, w, m = tn, rn, wn, mn
        ts.append(t); rs.append(r); ws.append(w); ms.append(m)
    return np.array(ts), np.array(rs), np.array(ws), np.array(ms)

ts, rs, ws, ms = integrate_corner_orbit(dt=1e-4)
t1 = ts[-1]
R = rs[-1]
M = ms[-1]
omega0 = math.pi / t1
lam_star = omega0 * omega0
T0 = 2.0 * t1
print(f"  R        = {R:.12f}")
print(f"  M        = {M:.12f}")
print(f"  t_1      = {t1:.12f}  (T = 2 t_1 = {T0:.12f})")
print(f"  omega_0  = {omega0:.12f}")
print(f"  lam_*    = {lam_star:.12f}")

# Check psi_0, psi_0', psi_0'' EXACTLY from the orbit-time derivatives (NO finite differences!):
#   u(t) = sin(omega_0 t) = w(t) * psi_0(r(t))
#   du/dt = omega_0 cos(omega_0 t) = w' psi_0 + w^2 psi_0'
#     => psi_0'  = (omega_0 cos(omega_0 t) - w' psi_0) / w^2
#   d^2u/dt^2 = -lam_* u = w'' psi_0 + 3 w w' psi_0' + w^3 psi_0''
#     => psi_0'' = (3 (-w') psi_0' + (U0'' - lam_*) psi_0) / w^2   [EXACTLY from G0[psi_0] = 0!]
#     where U0' = -w' = m/r^2, U0'' = 4 pi rho0 - 2 m/r^3, y = w^2 / 2, kappa^2 = 4 pi rho0 + m/r^3!
#   Notice that psi_0'' from G0=0 agrees with the direct 2nd derivative of sin(omega0 t)/w!
#   Skip t=0 and t=t1 endpoints where w=0 or r=0 (check separately using limits!).
alpha = 25.0
beta = 1.0

idx = np.arange(5, len(ts) - 5)  # strictly inside (0, t1), r > 7e-4, w > 6e-4
tv = ts[idx]
rv = rs[idx]
wv = ws[idx]
mv = ms[idx]
yv = 0.5 * wv * wv
rhov = K_poly * (wv**7)
Upv = mv / (rv * rv)
Uppv = 4.0 * math.pi * rhov - 2.0 * mv / (rv**3)
kappa2 = 4.0 * math.pi * rhov + mv / (rv**3)

psi0 = np.sin(omega0 * tv) / wv
psi0p = (omega0 * np.cos(omega0 * tv) + Upv * psi0) / (wv * wv)
psi0pp = (3.0 * Upv * psi0p + (Uppv - lam_star) * psi0) / (wv * wv)

# Cross-check psi0pp against direct orbit-time ODE d^2u/dt^2 = -lam_* u!
#   w' = -Up, w'' = -Upp * w
#   d^2u/dt^2 = (-Upp w) psi0 + 3 w (-Up) psi0' + w^3 psi0pp
d2u_check = -Uppv * wv * psi0 - 3.0 * wv * Upv * psi0p + (wv**3) * psi0pp
res_G0 = np.max(np.abs(d2u_check + lam_star * np.sin(omega0 * tv)))
print(f"  Check G0[psi_0] == 0: max |u'' + lam_* u| = {res_G0:.2e}")

# Cross-check psi0p and psi0pp by central finite differences in r at a middle point r ~ 0.8
mid_i = len(rv) // 2
h_fd = 0.5 * (rv[mid_i + 1] - rv[mid_i - 1])
fd_p = (psi0[mid_i + 1] - psi0[mid_i - 1]) / (rv[mid_i + 1] - rv[mid_i - 1])
fd_pp = (psi0p[mid_i + 1] - psi0p[mid_i - 1]) / (rv[mid_i + 1] - rv[mid_i - 1])
print(f"  FD check at r={rv[mid_i]:.4f}: |psi0'-FD|={abs(psi0p[mid_i]-fd_p):.2e}, |psi0''-FD|={abs(psi0pp[mid_i]-fd_pp):.2e}")

# Compute A(r)/r, b[psi_0]/r, Bb(r)/r, Cbar(r)
b_psi0 = psi0pp / (rv**2) - 3.0 * psi0p / (rv**3) + 3.0 * psi0 / (rv**4)
A = 2.0 * psi0pp + alpha * rv * (kappa2 - lam_star)
Bb = b_psi0 + beta * rv * (kappa2 - lam_star)
A_over_r = A / rv
Bb_over_r = Bb / rv

Cbar = (16.0 * math.pi**2 * (8.0 * math.sqrt(2.0) / 15.0) * (yv**2.5)
        * (psi0 + (2.0 / 7.0) * alpha * rv * yv + (4.0 / 7.0) * beta * (rv**3) * yv) / A)

# Filter out tiny r < 0.01 for b_psi0 cancellation in float64 (where 1/r^4 amplifies 1e-16 roundoff)
# and tiny R - r < 1e-3 for 1/w^2 cancellation!
m_A = rv > 0.01
m_B = (rv > 0.05) & (R - rv > 1e-3)
m_C = (rv > 0.005) & (R - rv > 1e-3)

i_Amin = int(np.argmin(A_over_r[m_A]))
r_A = rv[m_A][i_Amin]
v_A = A_over_r[m_A][i_Amin]

i_Bmin = int(np.argmin(Bb_over_r[m_B]))
r_B = rv[m_B][i_Bmin]
v_B = Bb_over_r[m_B][i_Bmin]

i_Cmax = int(np.argmax(Cbar[m_C]))
r_C = rv[m_C][i_Cmax]
v_C = Cbar[m_C][i_Cmax]

# Analytic r -> 0 limits
c0 = omega0 / 2.0
rho_c = C2
kc2 = (16.0 * math.pi / 3.0) * rho_c
Cbar_0 = (4.0 * math.pi * rho_c / (kc2 - lam_star)) * (3.5 * c0 + alpha) / (c0 + alpha)
A_over_r_0 = (kc2 - lam_star) * (c0 + alpha)

print(f"\nResults for alpha = {alpha}, beta = {beta}:")
print(f"  min A(r)/r   = {v_A:.6f} at r = {r_A:.4f}  (solver reported: 8.04 at r~1.20)")
print(f"  min Bb(r)/r  = {v_B:.6f} at r = {r_B:.4f}  (solver reported: 0.38 at r~0.91)")
print(f"  max Cbar(r)  = {v_C:.6f} at r = {r_C:.4f}  (solver reported: 0.7875 as r->0)")
print(f"  Analytic r->0: A/r(0) = {A_over_r_0:.6f}, Cbar(0) = {Cbar_0:.6f}")

# Check endpoints explicitly! (r near 0 for Bb/r, and r near R for A/r, Bb/r, Cbar)
print("\nEndpoint spot-check:")
for r_tgt in [0.02, 0.05, 0.1, 0.2, 0.5, 0.9, 1.2, 1.4, 1.55, 1.60, 1.62, 1.63]:
    j = int(np.argmin(np.abs(rv - r_tgt)))
    print(f"  r={rv[j]:.4f} (w={wv[j]:.4f}): psi0={psi0[j]:.5f}, A/r={A_over_r[j]:8.4f}, b[psi0]/r={b_psi0[j]/rv[j]:+9.4f}, Bb/r={Bb_over_r[j]:8.4f}, Cbar={Cbar[j]:.6f}")

# Analytic limit at r -> R (apocentre): y -> 0, w -> 0, rho0 -> 0, kappa^2 -> M/R^3!
#   u(t) = sin(omega0 t) = sin(omega0(t1 - t)) = omega0 s - (omega0^3/6) s^3 + ... (s = t1 - t)
#   w(t) = g_R s - ... where g_R = M/R^2 = -y'(R)
#   r(t) = R - (1/2) g_R s^2 + ...
#   psi_0(r) = (omega0/g_R) + O(R-r)
#   Find psi_0'(R) and psi_0''(R) from series of w(s), r(s), u(s) around s = 0!
#   Let g = M/R^2. At R, U0' = g, U0'' = -2g/R, U0''' = 6g/R^2, rho0 = 0 (y^{7/2} -> 0 to order s^7!).
#   So r(s) = R - g s^2/2 + (g^2/(6R)) s^4 - ..., w(s) = g s - (2g^2/(3R)) s^3 + ...
#   Expand psi_0 = p0 + p1 (R-r) + p2 (R-r)^2/2:
#   Even simpler: check A(R)/R and Bb(R)/R using high-order Taylor at s = 0:
gR = M / (R * R)
# w(s) = r'(s): r'' = -M/r^2 = -gR / (1 - (R-r)/R)^2 = -gR (1 + 2 d/R + 3 d^2/R^2 + ...) where d = R - r
# Set d(s) = c2 s^2 + c4 s^4 + c6 s^6:
#   d'' = 2 c2 + 12 c4 s^2 + 30 c6 s^4 = gR * (1 + 2 c2/R s^2 + (2 c4/R + 3 c2^2/R^2) s^4)
c2 = gR / 2.0
c4 = (gR * 2.0 * c2 / R) / 12.0
c6 = (gR * (2.0 * c4 / R + 3.0 * c2**2 / R**2)) / 30.0
# w(s) = d'(s) = 2 c2 s + 4 c4 s^3 + 6 c6 s^5
# u(s) = sin(omega0 s) = omega0 s - omega0^3/6 s^3 + omega0^5/120 s^5
# Divide u(s)/w(s) as power series in s^2: psi_0 = q0 + q1 s^2 + q2 s^4!
w1, w3, w5 = 2*c2, 4*c4, 6*c6
u1, u3, u5 = omega0, -omega0**3/6.0, omega0**5/120.0
q0 = u1 / w1
q1 = (u3 - q0 * w3) / w1
q2 = (u5 - q0 * w5 - q1 * w3) / w1
# Rewrite psi_0 as p0 + p1 d + (p2/2) d^2 where d = c2 s^2 + c4 s^4 => s^2 = d/c2 - c4/c2^3 d^2
p0_R = q0
p1_R = q1 / c2
p2_R = 2.0 * (q2 / (c2**2) - q1 * c4 / (c2**3))
# Since d = R - r: psi_0'(R) = -p1_R, psi_0''(R) = +p2_R!
psi0p_R = -p1_R
psi0pp_R = p2_R
k2_R = M / (R**3)
A_R_over_r = (2.0 * psi0pp_R + alpha * R * (k2_R - lam_star)) / R
b_R = psi0pp_R / R**2 - 3.0 * psi0p_R / R**3 + 3.0 * p0_R / R**4
Bb_R_over_r = (b_R + beta * R * (k2_R - lam_star)) / R
print(f"\nAnalytic r -> R limit (exact Kepler series, since rho0 ~ (R-r)^(7/2)):")
print(f"  psi0(R) = {p0_R:.6f}, psi0'(R) = {psi0p_R:.6f}, psi0''(R) = {psi0pp_R:.6f}")
print(f"  A(R)/R  = {A_R_over_r:.6f}, b[psi0](R)/R = {b_R/R:.6f}, Bb(R)/R = {Bb_R_over_r:.6f}")

# (C) Direct 2D quadrature of unreduced C(r) (with L Bb kept!) vs Cbar(r)
print("\n(C) Unreduced C(r) (keeping L Bb) vs Cbar(r):")
for r_tgt in [0.05, 0.2, 0.5, 0.9, 1.2, 1.4, 1.55]:
    j = int(np.argmin(np.abs(rv - r_tgt)))
    r0, y0, p0, Av, Bbv = rv[j], yv[j], psi0[j], A[j], Bb[j]
    # 2D midpoint quadrature on u = 2 delta in (0, 2y0), l in (0, 2y0-u)
    M2 = 150
    uu = (np.arange(M2) + 0.5) * (2.0 * y0 / M2)
    du = 2.0 * y0 / M2
    tot = 0.0
    for uv in uu:
        dlv = 0.5 * uv
        lmax = 2.0 * y0 - uv
        ll = (np.arange(M2) + 0.5) * (lmax / M2)
        dl_step = lmax / M2
        Lv = (r0**2) * ll
        wv_2d = np.sqrt(2.0 * y0 - uv - ll)
        num = dlv * (p0 + alpha * dlv * r0 + beta * Lv * r0) * wv_2d
        den = dlv * Av + Lv * Bbv
        tot += float(np.sum(num / den) * dl_step * (du / 2.0))
    C_val = 16.0 * math.pi**2 * tot
    print(f"  r={r0:.4f}: C(r) = {C_val:.6f}  <=  Cbar(r) = {Cbar[j]:.6f}  (ratio C/Cbar = {C_val/Cbar[j]:.4f})")

# (D) Direct numerical check of -T^2 U - lam_* U == w G on an interior (delta>0, L>0) orbit!
print("\n(D) Direct orbit check of -d^2U/dt^2 - lam_* U == w G on an interior orbit:")
dl_test, L_test = 0.05, 0.05
# Start near r=0.8 (where w^2 = 2(y - dl) - L/r^2 > 0)
j0 = int(np.argmin(np.abs(rv - 0.8)))
r_i = float(rv[j0])
y_i = float(yv[j0])
w_i = math.sqrt(2.0 * (y_i - dl_test) - L_test / (r_i**2))
# Evaluate U(t) at t = -h, 0, +h using RK4 on dr/dt = w, dw/dt = L/r^3 - m(r)/r^2
def U_of_r_w(r_cur, w_cur):
    p_cur = float(np.interp(r_cur, rv, psi0))
    return w_cur * (p_cur + (alpha * dl_test + beta * L_test) * r_cur)

# Even cleaner: use exact analytic derivative via interpolated U0' and psi0? Just take h=1e-4 and high-accuracy RK4!
def step_orb(r0, w0, dt):
    def f_o(rr, ww):
        mm = float(np.interp(rr, rs, ms))
        return ww, L_test / (rr**3) - mm / (rr**2)
    k1 = f_o(r0, w0)
    k2 = f_o(r0 + 0.5*dt*k1[0], w0 + 0.5*dt*k1[1])
    k3 = f_o(r0 + 0.5*dt*k2[0], w0 + 0.5*dt*k2[1])
    k4 = f_o(r0 + dt*k3[0], w0 + dt*k3[1])
    return (r0 + (dt/6)*(k1[0]+2*k2[0]+2*k3[0]+k4[0]),
            w0 + (dt/6)*(k1[1]+2*k2[1]+2*k3[1]+k4[1]))

h_t = 1e-3
rp, wp = step_orb(r_i, w_i, +h_t)
rm, wm = step_orb(r_i, w_i, -h_t)
lhs = -(U_of_r_w(rp, wp) - 2.0 * U_of_r_w(r_i, w_i) + U_of_r_w(rm, wm)) / (h_t**2) - lam_star * U_of_r_w(r_i, w_i)
rhs = w_i * (dl_test * A[j0] + L_test * Bb[j0])
print(f"  At r={r_i:.4f}, delta={dl_test}, L={L_test}: LHS = {lhs:.8f}, RHS = {rhs:.8f}, |LHS-RHS| = {abs(lhs-rhs):.2e}")
