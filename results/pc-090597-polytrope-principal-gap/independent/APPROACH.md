# Independent Approach to PC-090597 ($k = 2$, no principal-gap eigenvalues)

Written independently before seeing the solver's plan. All float checks below were run on 1 CPU core in [sanity_k2.py](sanity_k2.py). No GitHub posts or submissions made.

---

## 1. Exact inequality & rigorous proof architecture

By the scaling symmetry in `PROOF.txt` §0, fix $y(0) = 1$, $y = E_0 - U_0$, $y' = -m/r^2$, $m' = 4\pi r^2 C_2 y_+^{7/2}$ with $C_2 = 64\sqrt{2}\pi/105$. Write $\mathcal{R} = B^*B$ with
$$(Bg)(r) = 4\pi r \int w\,g(x,v)\,dv \in L^2((0,R), dr), \qquad (B^*u)(x,v) = |\phi'(E)|\,\frac{w}{r}\,u(r),$$
where $|\phi'(E)| = k(E_0 - E)_+^{k-1} = 2\varepsilon$ ($\varepsilon := E_0 - E$). *Verified analytically on the 3D harmonic oscillator:* $(BB^*u)(r) = 4\pi\rho_0(r)u(r)$ (using $\int |\phi'|w^2 dv = \rho_0(r)$ via integration by parts in $v$), giving the exact mode eigenvalue $4 - 4\pi\rho_0 = U_0'/r = 1$.

By Birman–Schwinger / Mathur (HRS 2022, Thm 8.11 [cited, not opened]) and monotonicity of $K_\lambda := B(-\mathcal{T}^2 - \lambda)^{-1}B^*$ in $\lambda \in (0, \lambda_0)$ (nonnegative operator inequality, since $(a - \lambda)^{-1}$ increases with $\lambda$), **it suffices to prove a single operator-norm bound at the gap edge $\lambda_0 = 4\pi^2 / T_{\max}^2$:**
$$\|K_{\lambda_0}\|_{\mathcal{L}(L^2(0,R))} < 1.$$
*(Even using any certified lower bound $\lambda_0^{\mathrm{lo}} \le \lambda_0$ does NOT suffice on the right side — we need an **upper bound** on $\lambda_0$, i.e. a certified **lower bound** $T_{\mathrm{lo}} \le \sup_{D_0} T$! Since $\sup_{D_0} T \ge T(E_0, 0)$, enclosing $T(E_0, 0)$ from below gives $\lambda_0 \le \lambda_0^{\mathrm{up}} := 4\pi^2 / T_{\mathrm{lo}}^2$. Because $K_\lambda$ is operator-increasing in $\lambda$, showing $\|K_{\lambda_0^{\mathrm{up}}}\| < 1$ requires $\lambda_0^{\mathrm{up}} < (2\pi/T(E,L))^2$ on all of $D_0$, i.e., **we actually need $T_{\mathrm{up}} \ge \sup_{D_0} T$** to bound the denominator $(2\pi/T)^2 - \lambda_0 \ge (2\pi/T)^2 - \lambda_0$ from below! In practice, proving a sharp two-sided enclosure $T_{\mathrm{lo}} \le T(E_0, 0) = \sup_{D_0} T \le T_{\mathrm{up}}$ settles both simultaneously, and note the positivity of $(2\pi/T)^2 - \lambda_0$ requires $\lambda_0 = 4\pi^2 / T_{\mathrm{up}}^2$ only if we use $\lambda \le 4\pi^2/T_{\mathrm{up}}^2$; to cover the **entire** gap $(0, 4\pi^2/(\sup T)^2)$, we need $\|K_\lambda\| \le c < 1$ uniformly for all $\lambda < 4\pi^2/T_{\mathrm{lo}}^2$ — i.e. using **$\lambda_0 = 4\pi^2/T(E_0,0)^2$** exactly, with $T_{\mathrm{lo}} \le T(E_0,0) = \sup T$!)*

### Exact angle-action expansion of $K_\lambda$
With $dx\,dv = 8\pi^2 (dr/|w|)\,dE\,dL$ (both signs of $w$; *verified on 3D HO: $\int_{\Omega_0} dx\,dv = 4\pi^2\int_{D_0} T\,dE\,dL = 4\pi^3/3$*) and $f = B^*u$ odd in $t$ of period $T(E,L)$:
$$\langle K_\lambda u, u\rangle_{L^2(0,R)} = 32\pi^2 \iint_{D_0} \frac{|\phi'(E)|}{T(E,L)} \sum_{n=1}^\infty \frac{|a_n[u](E,L)|^2}{(2\pi n/T(E,L))^2 - \lambda}\,dE\,dL,$$
$$a_n[u](E,L) = \int_{r_-}^{r_+} \frac{u(r)}{r}\,\sin\!\Bigl(\frac{2\pi n t(r)}{T(E,L)}\Bigr)\,dr = \int_{q_-}^{q_+} \frac{u(\sqrt q)}{2q}\,\sin\!\Bigl(\pi n\,\frac{t(q)}{T(E,L)}\Bigr)\,dq,$$
where $q = r^2$, $t(q) = \int_{q_-}^q \frac{dq'}{\sqrt{F_E(q')}} \in [0, T]$. The prefactor $32\pi^2$ is confirmed both analytically (3D HO) and numerically ($\|K_{\lambda_0}\|_{\mathrm{op}} = 0.6413$, matching issue `#4224`'s `~0.64`).

### Three-piece decomposition eliminating ALL singularities without a 100× blow-up

Decompose $K_{\lambda_0} = K_{\mathrm{bulk}}^{\le N_0} + K_{\mathrm{corner}}^{(1)} + K_{\mathrm{tail}}^{> N_0}$ and use the triangle inequality $\|K_{\lambda_0}\| \le \|K_{\mathrm{bulk}}^{\le N_0}\| + \|K_{\mathrm{corner}}^{(1)}\| + \|K_{\mathrm{tail}}^{> N_0}\|$:

1. **High-mode tail $K_{\mathrm{tail}}^{> N_0}$ (modes $n > N_0$, 1-line analytic Parseval bound — zero quadrature):**
   Replace $(2\pi n/T)^2 - \lambda_0 \ge ((N_0+1)^2 - 1)\lambda_0$ uniformly on $D_0$, then apply Parseval $\frac{8}{T}\sum_{n\ge 1}|a_n[u]|^2 = \int_0^T (w/r)^2 u(r)^2 dt$ and undo the phase-space Jacobian:
   $$\langle K_{\mathrm{tail}}^{> N_0} u, u\rangle \le \frac{1}{((N_0+1)^2 - 1)\lambda_0} \int_0^R 4\pi \rho_0(r)\,u(r)^2\,dr \implies \|K_{\mathrm{tail}}^{> N_0}\|_{\mathrm{op}} \le \frac{4\pi \rho_0(0)}{((N_0+1)^2 - 1)\lambda_0}.$$
   At $k = 2$: $4\pi\rho_0(0)/\lambda_0 \approx 60.35$, so $N_0 = 40$ gives $\le \mathbf{0.036}$ and $N_0 = 60$ gives $\le \mathbf{0.016}$. (Sharper if we keep $r$-dependence or $T(E,L)^2$ inside the integral.)

2. **Corner piece $K_{\mathrm{corner}}^{(1)}$ (mode $n = 1$ on $S = \{0 \le \varepsilon \le \varepsilon_0,\; 0 \le L \le L_0\}$ around $(E_0, 0)$):**
   **Key observation for $k = 2$:** $|\phi'(E)| = 2\varepsilon$ vanishes *linearly* at $E = E_0$, and our float check shows $T(E_0, 0) - T(E_0 - \varepsilon, L) \approx 61.32\,\varepsilon + 2.23\,L$ is strictly linear in *both* $\varepsilon$ and $L$! Therefore the ratio $\frac{|\phi'(E)|}{(2\pi/T)^2 - \lambda_0}$ is **uniformly bounded** on $S$:
   $$C_S := \sup_{(E,L)\in S} \frac{2\varepsilon}{\frac{4\pi^2}{T(E,L)^2} - \frac{4\pi^2}{T_{\max}^2}} \le \frac{T_{\max}^3}{4\pi^2 c_1} \approx 0.242 \quad (\text{if } T_{\max} - T \ge c_1 \varepsilon + c_2 L,\; c_1 \approx 61, c_2 \approx 2.2).$$
   Applying Parseval on $S$ alone (keeping $C_S$ outside and using $dx\,dv = 8\pi^2 (dr/|w|)d\varepsilon\,dL$):
   $$\langle K_{\mathrm{corner}}^{(1)} u, u\rangle \le C_S \int_0^R u(r)^2 \left[\frac{8\pi^2}{r^2} \int_0^{\varepsilon_0} d\varepsilon \int_0^{\min(L_0, 2r^2 y(r))} \sqrt{2(y(r)-\varepsilon) - L/r^2}\,dL\right] dr.$$
   The inner integral is bounded **uniformly in $r \in (0, R)$** by $\frac{2}{3}(2)^{3/2}\varepsilon_0 \cdot 8\pi^2$ (actually $8\pi^2 \cdot 2\sqrt{2}\varepsilon_0$ trivially), giving $\|K_{\mathrm{corner}}^{(1)}\|_{\mathrm{op}} = O(\varepsilon_0)$! At $\varepsilon_0 = 10^{-4}$ this is $\lesssim \mathbf{0.01\text{--}0.03}$ — **completely killing the 100× interval-division blow-up at the corner!**
   - **Analytic lemma needed for $C_S$:** prove (a) $T_{\max} = T(E_0, 0)$ (either globally via interval cover of $D_0 \setminus S$ plus monotonicity on $S$), and (b) $-\partial_\varepsilon T(E_0 - \varepsilon, L) \ge c_1 > 0$ and $-\partial_L T(E_0 - \varepsilon, L) \ge c_2 > 0$ on $S$. Using the $q = r^2$ representation from `PROOF.txt` Lemma 3.1,
     $$T(\varepsilon, L) = \int_0^1 \frac{d\tau}{\sqrt{\tau(1-\tau) H(\tau; q_-, q_+)}}, \qquad H(\tau; a, b) = \frac{1}{2}\int_0^1 \Delta_\tau(s)\,K(\sqrt{a + (b-a)s})\,ds,$$
     $H$ is **strictly decreasing** in both $a = q_-$ and $b = q_+$ (since $K' < 0$), and $q_-$ increases with $L$ and $\varepsilon$, while $q_+$ **decreases** with $\varepsilon$ (and $L$)! Wait — $q_-$ increasing *increases* $T$, while $q_+$ decreasing *decreases* $T$, so you must differentiate $T$ (with Arb interval arithmetic on the $s$-integral of $K'$, which is smooth on $(0, R)$ except $y^{5/2}$ at $R$ — integrable!). Differentiating $\tilde T$ in $(q_-, q_+)$ and checking $-\partial_\varepsilon T \ge c_1 > 0$, $-\partial_L T \ge c_2 > 0$ on the small box $S$ is completely nonsingular because $K \in C^2([0, R])$ for $k = 2$ ($\rho_0 \propto y^{7/2}$!). *(Crucial subtle check: watch the $r = R$ boundary where $q_+ \to R^2$; $K(r) = 2\pi C_2 y^{7/2} + m/(2r^3)$ is $C^3$ up to $R$, so $K'$ is completely bounded on $[0, R]$!)*
   - Also check the **exact edge** $\lambda_0$: to ensure $T_{\max} = T(E_0, 0)$ (not achieved at some interior point), we must show $\partial_\varepsilon T < 0$ and $\partial_L T < 0$ on $S$ (not just $T \le T_{\mathrm{up}}$), **and** on $D_0 \setminus S$ show $T \le T_{\mathrm{lo}} - \delta$ strictly using `PROOF.txt` Corollary 3.2! (If $T_{\max}$ happened to be achieved strictly *inside* $D_0$, the problem wouldn't even need a corner lemma — wait, for $k=2$ our sanity check indicates it IS at $(E_0, 0)$.)

3. **Bulk piece $K_{\mathrm{bulk}}^{\le N_0}$ (modes $1 \le n \le N_0$ on $D_0 \setminus S$, plus modes $2 \le n \le N_0$ on $S$):**
   On $D_0 \setminus S$, $(2\pi/T)^2 - \lambda_0 \ge \delta_S > 0$ is **strictly bounded below**. For modes $n \ge 2$ on $S$, $(2\pi n/T)^2 - \lambda_0 \ge 3\lambda_0 > 0$ is also strictly bounded below.
   - **Cheaper sufficient criterion:** we do **NOT** even need the operator norm! Either:
     - **Hilbert–Schmidt norm** $\|K_{\mathrm{bulk}}^{\le N_0}\|_{\mathrm{HS}}$ (in float, the *full* $\|K_{\lambda_0}\|_{\mathrm{HS}} \approx \mathbf{0.737} < 1$, **26% margin**!), OR
     - **Constant-weight Schur test** $\sup_r \int_0^R k_{\lambda_0}(r, r')\,dr'$ (in float, **`0.848`–`0.853` < 1**, **15% margin**!), OR
     - **Galerkin / finite-rank approximation + HS error** (if `HS` ever tightened, e.g. for Milestone 2 $k=1.3$).
   - At $k = 2$, **`HS` + Parseval corner + Parseval tail** should close comfortably around $0.74 + 0.02 + 0.03 = \mathbf{0.79 < 1}$ with **~20% headroom**!
   - **Wait — watch out for the exact `r = 0` check in `HS`:** in the kernel $k(r, r') = \sum_{E,L,n} w_n(E,L) \frac{s_n(r) s_n(r')}{r r'}$, each $s_n(r) = \sin(\pi n t(r)/T)$ vanishes like $O(r)$ at $r = 0$ for $L=0$ and identically on $r < r_-$ for $L > 0$, so `k(r,r)` vanishes at $r = 0$ (`K[0,0] = 0.0033` at `nr = 80`, row sum peaks around $r \approx 0.25$). Rigorously enclosing $\frac{\sin(\pi n t(r)/T)}{r}$ near $r = 0$ uses $|\sin x| \le |x|$ and $t(r) \le c r$, eliminating $1/r$ cleanly!
   - **Interval arithmetic ingredients:** Arb (`python-flint`) validated steady state (reuse Moore Taylor integrator from `PROOF.txt` §4), two-sided enclosure of $T(E_0, 0)$ and proof that $T_{\max} = T(E_0, 0)$ (Corollary 3.2 on $D_0 \setminus S$ + monotonicity on $S$), explicit interval bounds for $c_1, c_2$ on $S$, and 2D $(E, L)$ interval quadrature for $\|K_{\mathrm{bulk}}^{\le N_0}\|_{\mathrm{HS}}$ (or the constant-weight Schur test).

---

## 2. Main risks & cheaper sufficient criteria

- **Risk 1 (Subtle gap-edge ordering of $\lambda_0$):** The corner bound needs $\lambda_0 = 4\pi^2 / T_{\max}^2 \le 4\pi^2 / T(E,L)^2$ on $S$, i.e. proving $T(E, L) \le T(E_0, 0)$ *strictly* on $S$ (not just $T \le T_{\mathrm{up}}$). Because $q_+$ drops like $R^2 - O(\varepsilon)$ while $q_-$ grows like $O(L)$, checking $\partial_\varepsilon T < 0$ and $\partial_L T < 0$ rigorously on $S$ is essential — note that $L$ moves $q_-$ *right* (which tends to raise $T$), competing with $q_+$ moving *left* (which lowers $T$)! Our float check gave $-\partial_L T(E_0, 0) \approx +2.23 > 0$, comfortably positive, and verifying it via the divided-difference / Peano-kernel integral for $T(\varepsilon, L)$ is the single most delicate analytic lemma.
- **Risk 2 (Overestimation in `HS` quadrature):** A crude 2D cell-by-cell interval bound of $\iint_{D_0} \dots$ for $\|K_{\mathrm{bulk}}^{\le N_0}\|_{\mathrm{HS}}$ could still lose a factor of 2 near $q_- \approx q_+$ (circular orbits) or near $r = 0$ if $1/r$ isn't factored out using $|\sin(\pi n t/T)/r| \le \pi n (t/r)/T$. Mitigated by adaptive refinement (and using $\frac{1}{r}$ cancellation + exact `arcsine` change of variables on $q$).
- **Risk 3 (Exactness of the trace / Birman–Schwinger identification):** Must carefully verify the convention matches HRS 2022 Thm 8.11 (especially the sign and $4\pi$ factor in $\mathcal{R} = B^*B$) and cover all $\lambda \in (0, \lambda_0)$ via monotonicity of $K_\lambda$ (since $0 \le K_\lambda \le K_{\lambda_0}$ for $0 < \lambda < \lambda_0$, proving $\|K_{\lambda_0}\| < 1$ automatically covers the entire gap).
- **Cheaper sufficient criteria (exploiting the 36% margin):**
  1. **Hilbert–Schmidt norm** (`~0.737 < 1`, checked): **recommended!** Works seamlessly with the 1-line Parseval corner and tail bounds.
  2. **Constant-weight Schur test** ($\psi \equiv 1$: `~0.848–0.853 < 1`, checked): even simpler linear bound (no squaring of kernel), though tighter margin (`~15%`) than HS (`~26%`).
  3. **Ruled out:** `Tr(K_{lam0}) ≈ 1.40–1.53 > 1` (too loose, and grows slowly with $n_{\max}$), Kunze (`sup U0'/r ≈ 11.34 >> 0.564`), and Moreno–Rioseco–Van Den Bosch trace criterion (`6.66 >> 1`).

---

## 3. Float sanity computation ($k = 2$, $y(0) = 1$, RK4 `dr = 1e-4`, 1 core)

Script: [sanity_k2.py](sanity_k2.py). Checked vs `dr = 2e-4` (`|ΔR| = 8.18e-8`, `|ΔM| = 3.24e-9`).

| Quantity | Value (float) | Notes |
|---|---:|---|
| $C_2 = 64\sqrt{2}\pi/105$ | `2.708042933735` | Gamma formula diff `1.33e-15` |
| $R$ | `1.634649620921` | support radius |
| $M$ | `0.324083629267` | total mass |
| $E_0 = -M/R$ | `-0.198258773697` | $y'(R) = -0.121285180114$ |
| $T(E_0, 0)$ | `8.367243721268` | `4k vs 8k` midpoint diff `9.53e-9` |
| $\lambda_0 = 4\pi^2/T(E_0,0)^2$ | `0.563890655953` | gap edge (if $\sup T = T(E_0,0)$) |
| $\max\Phi(q) = L_{\max}(E_0)$ | `0.262729` | at $q^* = 0.699550$ ($r^* = 0.836391$) |
| $T_{\text{circ}}(0)$ / $T_{\text{circ}}(R)$ | `0.932777` / `23.066853` | $r=R$ circular orbit is **outside** $D_0$ |
| $-\partial_\varepsilon T(E_0, 0)$ | `~61.32` | `(T_00-T)/eps = 61.316` at $\varepsilon=10^{-4}$ |
| $-\partial_L T(E_0, 0)$ | `~2.23` | `(T_00-T)/L = 2.229` at $L=10^{-4}, 10^{-3}$ |
| Trace criterion $\||x|^{-1}\rho_*\|_{L^1}$ | `6.659587` | *(note: differs from issue `#4224`'s `~7.9`; check $\rho_*$ normalization)* |
| Kunze $\sup U_0'/r$ | `11.343424` | $\gg \lambda_0 = 0.564$ |
| $\|K_{\lambda_0}\|_{\mathrm{op}}$ | `0.64125`–`0.64406` | matches `#4224` pilot `~0.64` |
| $\|K_{\lambda_0}\|_{\mathrm{HS}}$ | `0.72682`–`0.73694` | `nr=40,80`, `nmodes=8,16,30` |
| $\operatorname{Tr}(K_{\lambda_0})$ | `1.40337`–`1.53221` | exceeds 1 |
| Schur test ($\psi \equiv 1$) | `0.84820`–`0.85334` | peaks near bin 6/40 ($r \approx 0.25$) |

**Is $\sup_{D_0} T$ attained at $(E_0, 0)$?** *Numerically yes* on our grid (`max T = 8.367244` at $\varepsilon=0, L=0$, with strictly negative numerical slopes in both $\varepsilon$ and $L$). **Not yet proved rigorously** — proving $\partial_L T < 0$ and $\partial_\varepsilon T < 0$ near $(E_0, 0)$ plus the Corollary 3.2 cover on $D_0 \setminus S$ is Step 1 of the proof.

**What I checked vs. assumed:**
- *Checked:* exact `32 pi^2` prefactor on 3D HO; steady-state ODE, $R, M, T(E_0,0)$, slopes, and coarse convergence of `op`/`HS`/`Tr`/`Schur(1)`.
- *Assumed / cited without opening:* HRS 2022 Thm 8.11 (exact self-adjointness and Birman–Schwinger equivalence); exact formula for $\rho_*$ in Moreno–Rioseco–Van Den Bosch (hence the `6.66` vs `7.9` discrepancy to check).
