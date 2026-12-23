# Red-Team Review of Local Barta + Schur Proof for PC-090597 (`REVIEW-1`)

**Bottom line: I tried hard to break (1)–(6) and found NO error in the mathematics, constants, domain argument, or conclusion.** Every constant matches exactly, every numerical value matches my independent orbit-time code to 4+ significant figures, and the bound sits in the exact required hierarchy above my independent Birman–Schwinger kernel norm (`0.641–0.644 < 0.737 [HS] < 0.7875 [yours] < 0.853 [Schur(1)] < 1`).

Script: [review_barta.py](review_barta.py) (1 CPU core, pure stdlib + `numpy`). Nothing posted anywhere.

---

## A. Logic audit of (1)–(6)

1. **Constants & Jacobian — NO error.**
   - $\langle \mathcal{R}f, f\rangle_H = 4\pi \int |j_f(x)|^2 dx = 16\pi^2 \int_0^R r^2 (\int w f\,dv)^2 dr$. Cauchy–Schwarz at fixed $r$ with $dx\,dv = 4\pi r^2 dr\,dv$ gives $\langle \mathcal{R}f, f\rangle_H \le \int_{\Omega_0} C(r) Q f^2 / |\phi'|\,dx\,dv$ with $C(r) = 4\pi \int |\phi'| w^2 / Q\,dv$. Exact.
   - Velocity element: $dv = 2\pi v_t\,dv_t\,dw$, $L = r^2 v_t^2 \implies dL = 2r^2 v_t\,dv_t \implies dv = (\pi/r^2)\,dw\,dL$. Exact.
   - Change $(w, L) \to (\delta, l)$ with $l = L/r^2$, $w > 0$ and $w < 0$ (integrand even in $w$): $d\delta = w\,dw$, $dL = r^2 dl \implies dv = (2\pi/w)\,d\delta\,dl$. With $|\phi'| = 2\delta$, $Q = G/\psi$:
     $$C(r) = 4\pi \iint (2\delta) w^2 \frac{\psi}{G} \cdot \frac{2\pi}{w}\,d\delta\,dl = 16\pi^2 \iint_{\delta>0,\,l>0,\,2\delta+l<2y} \frac{\delta\,\psi\,w}{G}\,d\delta\,dl.$$
     Exact.
   - Closed-form $\bar C(r)$ integrals (checked numerically in `review_barta.py`): $I_0 = \frac{8\sqrt{2}}{15} y^{5/2}$, $I_\delta = \frac{2}{7} y I_0$, $I_l = \frac{4}{7} y I_0$. Exact.
   - Note $L = r^2 l$ gives $\beta L r = \beta r^3 l$, matching your bracket $[\psi_0 + \frac{2}{7}\alpha r y + \frac{4}{7}\beta r^3 y]$. Exact.
   - Note the $r \to 0$ limit: $C_2 = \frac{64\sqrt{2}\pi}{105} = \frac{8}{7}\cdot\frac{8\sqrt{2}\pi}{15}$, so $16\pi^2\frac{8\sqrt{2}}{15}\cdot\frac{2}{7} = 4\pi\rho_c$. From $G_0[\psi_0] = 0$ at $O(r)$, $12 c_3 = (\kappa_c^2 - \lambda_*)c_0$ ($c_0 = \omega_0/2$), so $A(r)/r \to (\kappa_c^2-\lambda_*)(c_0+\alpha)$ and $\bar C(0) = \frac{4\pi\rho_c}{\kappa_c^2-\lambda_*}\frac{3.5 c_0+\alpha}{c_0+\alpha} = 0.787530$. Exact.

2. **Algebra of (3)–(5) — NO error.**
   - Symbolic check: $|G_{\text{direct}} - G_{\text{split}}| = 0.00\times 10^0$ (`G = G0[psi] + 2 delta psi'' + L b[psi]`).
   - Sanity $\psi = r$: $G_0[r] = r(U_0'' + 3U_0'/r - \lambda) = r(4\pi\rho_0 + U_0'/r - \lambda) = r(\kappa^2 - \lambda)$, and $b[r] = 0$ identically (confirmed `0.00e+00`). Also $b[r^3] = (6 - 9 + 3)/r = 0$ identically (confirmed `-8.88e-16`), so $b[\psi_0] = 8 c_5 r + O(r^3)$ and $B_b(r)/r$ has a finite limit at $r = 0$.
   - Direct orbit check of $-\ddot U - \lambda_* U = w G$ on an interior orbit ($r=0.8000, \delta=0.05, L=0.05$, local degree-5 polyfit of $\psi_0, m$):
     - $h = 10^{-2}$: `|LHS - RHS| = 1.870e-5`
     - $h = 5\times 10^{-3}$: `4.674e-6` ($\div 4.00$)
     - $h = 10^{-3}$: `1.863e-7` ($\div 25.09$)
     - $h = 5\times 10^{-4}$: `4.689e-8` ($\div 3.97$) — textbook $O(h^2)$ convergence to 0.
   - Note that `PLAN.md` step 4 indeed double-counted $(L/r^2)\psi_0''$; your revised formula (3) fixes it cleanly.

3. **Barta, turning points, domain & measure-zero sets — NO error (two small write-up items to make airtight).**
   - On any non-circular orbit $(E, L) \in D_0$, $0 < r_- < r_+ < R$, $\dot w(0) = L/r_-^3 - U_0'(r_-) > 0$, $\dot w(T/2) < 0$, and $\psi(r) > \psi_0(r) > 0$ on $(0, R)$ (since $\omega_0 t(r) \in (0, \pi)$ and $\alpha, \beta, \delta, L > 0$). Thus $U(t) = w(t)\psi(r(t)) > 0$ on $(0, T/2)$ and vanishes linearly at both endpoints.
   - **Write-up item 1 (avoid boundary terms / Hardy inequality):** For any $f \in D(\mathcal{T}) \cap H$, along a.e. orbit $(E, L) \in D_0$ we have $f \in H^1(0, T)$ and oddness forces $f(0) = f(T/2) = 0$, hence $f|_{(0, T/2)} \in H^1_0((0, T/2))$. Prove Barta first for $f_n \in C_c^\infty((0, T/2))$ (where $h_n = f_n/U \in C_c^\infty$ and $[UU'h_n^2]_0^{T/2} = 0$ trivially), then take $f_n \to f$ in $H^1_0((0, T/2))$ and pass to the limit on the left by $H^1$ convergence and on the right by **Fatou's lemma** (valid unconditionally since $Q = G/\psi > 0$).
   - **Write-up item 2 (measure-zero orbits & Tonelli):** $L=0$, circular orbits ($E = E_{\min}(L)$), $E = E_0$, and $r = 0$ all have 6D Lebesgue measure zero in $\Omega_0$. Since $Q \ge 0$, Tonelli/Fubini applies unconditionally to integrate the orbitwise inequality against $dE\,dL/|\phi'(E)|$. Also verify explicitly that $\lim_{(E,L)\to(E_0,0)} T(E, L) = T(E_0, 0)$ (from the `PROOF.txt` Lemma 3.1 representation $\tilde T(q_-, q_+)$ as $(q_-, q_+) \to (0, R^2)$) so that $T(E, L) < T(E_0, 0)$ on $D_0$ implies $\sup_{D_0} T = T(E_0, 0)$ (equality, not just $\le$).
   - **Spectral conclusion — NO error.** For $c \le 0.79 < 1$, $\langle(L - \lambda_0)f, f\rangle_H \ge (1-c)(\|Tf\|_H^2 - \lambda_0\|f\|_H^2) \ge 0$ for all $f$ in the form domain $D(\mathcal{T}) \cap H$. Hence $\sigma(L) \subset [\lambda_0, \infty)$ (no spectrum in $(-\infty, \lambda_0)$, so none in $(0, \lambda_0)$), and $\inf\sigma(L) = \lambda_0$ since $\sigma_{\text{ess}}(L) = [\lambda_0, \infty)$. Moreover, if $Lf = \lambda_0 f$, then $\|Tf\|^2 = \lambda_0\|f\|^2$, so $\int Q f^2/|\phi'|\,dx\,dv = 0$; since $Q = G/\psi > 0$ **strictly** everywhere on $D_0$, $f = 0$ a.e. — **no eigenvalue at $\lambda_0$ either**.
   - **Implicit assumption worth citing:** $U_0 \in C^5([0, R])$ (since $\rho_0 = C_2 y^{7/2} \in C^3([0, R])$), so $\psi_0 \in C^5((0, R))$ and $\psi_0''$, $b[\psi_0]$ are continuous on $(0, R)$. Note also the polynomial orbit ODE $m' = 4\pi r^2 (8\pi/105) w^7$ matches $|w|^7$ on $[0, t_1]$ where $w \ge 0$.

---

## B. Independent float recomputation (orbit-time RK4, `dt = 1e-4`, $\alpha=25, \beta=1$)

Steady state & corner orbit:
- $R = 1.634649660490$, $M = 0.324083630836$, $t_1 = 4.183622529650$ ($T = 8.367245059300$), $\omega_0 = 0.750926411579$, $\lambda_* = 0.563890475606$.
- `G0[psi_0] == 0`: $\max |u'' + \lambda_* u| = 1.78\times 10^{-15}$.

Key extrema (matching yours cleanly):
- **`min A(r)/r = 8.042711`** at `r = 1.1994` (yours: `8.04` at `r~1.20`). Analytic $r\to 0$: `1137.069542`; exact Kepler $r\to R$: **`12.659705`**.
- **`min Bb(r)/r = 0.382367`** at `r = 0.9086` (yours: `0.38` at `r~0.91`). Analytic $r\to 0$: `b[psi0]/r ≈ -9.67`, `Bb/r ≈ +35.14` (degree-9 odd fit on $[0, 0.35]$); exact Kepler $r\to R$: `b[psi0](R)/R = +1.158549`, **`Bb(R)/R = +0.668855`**.
- **`max Cbar(r) = 0.787501`** at `r = 0.0051` (yours: `0.7875` as $r\to 0$); analytic $\bar C(0) = \mathbf{0.787530}$.

**Important implementation warnings for the Arb certificate (NOT proof flaws):**
1. *Near $r = R$:* naive float division by $w^2$ blew up to `min A/r = -98101.86` at $r = 1.6346$ ($w = 6\times 10^{-4}$). Use the exact power series in $s = t_1 - t$ (where $r, w, m$ are analytic) on a neighborhood of $t_1$; exact Kepler series gives `A(R)/R = +12.659705`, `Bb(R)/R = +0.668855`.
2. *Near $r = 0$:* `b[psi_0]/r(0) ≈ -9.67` is **negative** and suffers $1/r^4$ cancellation of $c_1 r$ and $c_3 r^3$ unless evaluated via the validated Taylor series in $t$ (or $r$) on $[0, r_0]$.
3. *Margin check on $\beta$:* `min Bb/r = 0.382` is the smallest positive margin of the three checks; increasing $\beta$ (say $\beta = 2$) raises `Bb/r` near $r=0.91$ while leaving $\bar C(0)$ completely unchanged (since the $\beta r^3 y$ term vanishes as $r^3$).

Unreduced 2D integral $C(r)$ (keeping $L B_b$) vs. $\bar C(r)$ (`150×150` midpoint):

| $r$ | $C(r)$ (unreduced) | $\bar C(r)$ | $C(r)/\bar C(r)$ |
|---:|---:|---:|---:|
| `0.0499` | `0.784618` | `0.784713` | `0.9999` |
| `0.2000` | `0.741931` | `0.743980` | `0.9972` |
| `0.5000` | `0.553008` | `0.561256` | `0.9853` |
| `0.9000` | `0.229001` | `0.249232` | `0.9188` |
| `1.2000` | `0.042786` | `0.053994` | `0.7924` |
| `1.4000` | `0.005812` | `0.007907` | `0.7351` |
| `1.5500` | `0.000321` | `0.000452` | `0.7101` |

$C(r) \le \bar C(r)$ holds at every radius, approaching equality as $r\to 0$ (where $L = r^2 l$ is negligible).

---

## C. Falsification & consistency tests

- **Consistency with my kernel bound (`APPROACH.md`):**
  $$\|K_{\lambda_0}\|_{\mathrm{op}} \approx 0.641\text{–}0.644 \;<\; \|K_{\lambda_0}\|_{\mathrm{HS}} \approx 0.727\text{–}0.737 \;<\; \sup_r \bar C(r) \approx 0.7875 \;<\; \text{Schur}(1) \approx 0.848\text{–}0.853 \;<\; 1.$$
  No inconsistency.
- **Additional sanity test to run when certifying:** check $\alpha \to \infty$ gives $\bar C(0) \to 4\pi\rho_c / (\kappa_c^2 - \lambda_*) = 0.759438$ (exact Antonov centre value), and test that for $k = 1$ (where an eigenvalue exists) the analogous bound fails to get below 1 for any $(\alpha, \beta)$ with $A > 0, B_b \ge 0$ (already noted by you: `> 1.29` at $r=0$). Also note that the solver's proof gives **no need** to touch the 2D Birman–Schwinger operator at all — it is strictly cleaner and much easier to audit than my kernel route!
