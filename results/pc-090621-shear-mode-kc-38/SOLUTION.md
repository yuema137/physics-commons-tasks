# PC-90621 — a rigorous upper bound on the critical wavenumber of the hard-sphere shear mode

**Result: `k_c <= 38`** (units of the problem page, `nu_0 = 4 sqrt(2 pi)`; in mean free paths,
`k_c l <= 38/(2 sqrt 2 pi) < 4.28`).

**Status: PARTIAL.** Problem: Physics Commons PC-90621
(https://openrsi.foundation/openrsi-physics/commons/p/PC-090621/), proposal issue
OpenRSI-Foundation/physics-commons#4227.
- Best rigorous upper bound stated on the problem page: `k_c <= 10^6` (from the review of the proposal).
  The page adds a floating-point estimate that the same method "should reach an upper bound of a few
  hundred, and not 20". The bound proved here is smaller than `10^6` by a factor `2.6 * 10^4`.
- Milestone ladder of the page: upper bound `k_c <= 20` (success) and `k_c <= 13`; lower bounds
  `k_c >= 5.5`, `>= 10` (`>= 3` partial); enclosure of width at most 1; how the branch ends.
  **None of these milestones is met.** `38 > 20`. Nothing is proved here about lower bounds or about
  how the branch ends. With the rigorous lower bound `23/20` of the page the enclosure is now
  `23/20 <= k_c <= 38`; the numerical value is about 11.9.

File names below are relative to the folder that contains this document; the certificate code is
in `schur/`. "Second agent" means the Gemini Helium agent that worked as independent checker (its files
are in `independent/`); "independent audit" means the later hostile audit by a Gemini 4 Neon agent.
`K_CERT` denotes the certified wavenumber of Section 7, `K_CERT = 38`.

---

## 1. Statement

Notation and units as on the problem page: `n = m = k_B T = 1`, `M(xi) = (2 pi)^{-3/2} e^{-|xi|^2/2}`,
`L = -nu + K` the linearized hard-sphere collision operator on `L^2(R^3)` for the collision kernel
`|(xi - xi_*) . omega|`, `omega` integrated over the whole sphere,

    nu(r) = 2 pi [ sqrt(2/pi) e^{-r^2/2} + (r + 1/r) erf(r/sqrt 2) ],   nu_0 = nu(0) = 4 sqrt(2 pi),

`B_k = L - i k xi_z`, and `S` the sector of functions `(xi_x + i xi_y) g(|xi_perp|, xi_z)`.

**Theorem.** Let `k = K_CERT` (Section 7). Then `B_k` has no eigenvalue `lambda` in `(-nu_0, 0]`
with an eigenfunction in `S`. Consequently `k_c <= K_CERT`.

The consequence is the reduction named on the page ("How an answer can be checked"): if a real branch
`lambda: [0, kappa) -> (-nu_0, 0]` existed with `kappa > K_CERT`, then `lambda(K_CERT)` would be an
eigenvalue of `B_{K_CERT}` in `S` lying in `(-nu_0, 0]`. So no real branch passes `K_CERT`, and the
supremum `k_c` of the admissible `kappa` is at most `K_CERT`.

The proof is pen-and-paper down to a finite list of inequalities between explicitly bounded numbers
(Proposition 11), which is then verified by computer with validated arithmetic (Section 6).

---

## 2. The operator: kernels and positivity

**Lemma 1 (kernels).** `K = K_2 - K_1`, where `K_1`, `K_2` are integral operators on `L^2(R^3)` with the
symmetric kernels (`u = |xi - eta|`)

    k_1(xi, eta) = C_1 u exp(-(|xi|^2 + |eta|^2)/4),                       C_1 = 1/sqrt(2 pi),
    k_2(xi, eta) = C_2 u^{-1} exp(-u^2/8 - (|xi|^2 - |eta|^2)^2/(8 u^2)),   C_2 = 4/sqrt(2 pi),

and `nu(xi) = 2 pi int |xi - eta| M(eta) d eta`, which equals the formula for `nu` above.

*Proof.* With `f = M + M^{1/2} h` the linearization of
`Q(f, f) = int int |u . omega| (f' f_*' - f f_*) d omega d xi_*` (`u = xi - xi_*`,
`xi' = xi - (u . omega) omega`, `xi_*' = xi_* + (u . omega) omega`) is
`L h = M^{-1/2} [Q(M, M^{1/2} h) + Q(M^{1/2} h, M)]`. Using `M' M_*' = M M_*`,

    L h = - nu h - K_1 h + K_2 h,
    nu(xi)  = int int |u . omega| M_* d omega d xi_* = 2 pi int |xi - xi_*| M(xi_*) d xi_*,
    K_1 h   = M^{1/2}(xi) int int |u . omega| M_*^{1/2} h_* d omega d xi_*  = 2 pi int |xi - eta| M^{1/2}(xi) M^{1/2}(eta) h(eta) d eta,
    K_2 h   = int int |u . omega| M_*^{1/2} [ M'^{1/2} h_*' + M_*'^{1/2} h' ] d omega d xi_*.

(`int_{S^2} |u . omega| d omega = 2 pi |u|`.) This gives `k_1`. The value of `nu`: for a standard
Gaussian vector `G`, `E|xi - G| = sqrt(2/pi) e^{-r^2/2} + (r + 1/r) erf(r/sqrt 2)`, `r = |xi|` (mean of
the noncentral chi distribution with three degrees of freedom); at `r = 0` it is `2 sqrt(2/pi)`, so
`nu_0 = 4 sqrt(2 pi)`, the normalization of the page.
For `K_2`: the two terms are equal. Indeed, for fixed `xi, xi_*` the pair `(xi', xi_*')` is
`(c + (|u|/2) sigma, c - (|u|/2) sigma)` with `c = (xi + xi_*)/2`, `sigma = tau - 2 (tau . omega) omega`,
`tau = u/|u|`, and `int_{S^2} |u . omega| F(sigma) d omega = (|u|/2) int_{S^2} F(sigma) d sigma` (see the
proof of Lemma 2); the substitution `sigma -> -sigma` exchanges `xi'` and `xi_*'`. Hence
`K_2 h = 2 int int |u . omega| M_*^{1/2} M_*'^{1/2} h' d omega d xi_*`. For fixed `omega` write
`u = v omega + W` with `v = u . omega` and `W` orthogonal to `omega`, so `d xi_* = dv d^2 W`, and put
`V = v omega`. The map `(omega, v) -> V`, `S^2 x R -> R^3`, is two-to-one with
`d omega dv = |V|^{-2} dV` on each sheet, so `int_{S^2} int_R F(v omega) dv d omega = 2 int_{R^3} F(V) |V|^{-2} dV`.
Since `xi' = xi - V`, `xi_* = xi - V - W`, `xi_*' = xi - W`, with `eta = xi - V`:

    K_2 h(xi) = int k_2(xi, eta) h(eta) d eta,
    k_2 = (4/|V|) int_{W perp V} (2 pi)^{-3/2} exp(-|eta - W|^2/4 - |xi - W|^2/4) d^2 W.

Since `|eta - W|^2 + |xi - W|^2 = 2 |W - zeta|^2 + |V|^2/2`, `zeta = (xi + eta)/2`, and
`|W - zeta|^2 = |W - zeta_perp|^2 + zeta_par^2` with `zeta_par = zeta . V/|V| = (|xi|^2 - |eta|^2)/(2|V|)`,
the Gaussian integral over the plane is `2 pi exp(-zeta_par^2/2)`, which gives `k_2` with
`C_2 = 4 (2 pi)^{-3/2} 2 pi = 4/sqrt(2 pi)`.
Boundedness: by Lemma 10(a),(c) below `sup_xi int (k_1 + k_2) d eta < infinity`, so `K_1`, `K_2` are
bounded on `L^2` by the Schur test. []

Numerical cross-checks of the normalization (floating point, not part of the proof): `K psi_0 = nu psi_0`
for the transverse momentum in the reduced kernel of Lemma 5 (`schur/verify1.py`, relative error at
most `4 * 10^{-5}` at ten points), and spectral gap 6.97 and viscosity 0.0896 as on the page in a
pseudo-spectral discretization (recorded in `log.md`).

**Lemma 2 (`K_2 >= 0` on `L^2(R^3)`).** For `h in L^2`, with `g = M^{-1/2} h`,

    <h, K_2 h> = (2 pi)^{-3} int_{R^3} dc int_0^infty u^3 du  e^{-|c|^2 - u^2/4} | int_{S^2} g(c + (u/2) sigma) d sigma |^2  >= 0.

*Proof.* For bounded compactly supported `h`: `<h, K_2 h> = int int int |u . omega| M M_* conj(g)
(g' + g_*') d omega d xi_* d xi` (from the formula for `K_2 h` and `M^{1/2} M_*^{1/2} M'^{1/2}
M_*'^{1/2} = M M_*`). Symmetrizing in `xi <-> xi_*` gives
`(1/2) int int int |u . omega| M M_* conj(g + g_*)(g' + g_*')`. Put `c = (xi + xi_*)/2`,
`xi = c + (|u|/2) tau`, `xi_* = c - (|u|/2) tau`, `xi' = c + (|u|/2) sigma`, `xi_*' = c - (|u|/2) sigma`
with `sigma = tau - 2 (tau . omega) omega`. For fixed `tau`, `omega -> sigma` maps each hemisphere onto
the sphere with `|tau . omega| d omega = d sigma/4`, so `int_{S^2} |u . omega| F(sigma) d omega =
(|u|/2) int_{S^2} F d sigma`. With `d xi d xi_* = dc |u|^2 d|u| d tau` and
`M M_* = (2 pi)^{-3} e^{-|c|^2 - |u|^2/4}`, the form becomes
`(1/2) (2 pi)^{-3} int dc int (u^3/2) du e^{...} conj(int (g(c + u tau/2) + g(c - u tau/2)) d tau)
(int (g(c + u sigma/2) + g(c - u sigma/2)) d sigma)`, which is the claim (each inner integral is
`2 int g(c + u sigma/2) d sigma`). All integrals converge absolutely for such `h`; the general case
follows by density, `K_2` being bounded. []

**Lemma 3 (`-K_1 >= 0` on `S`).** For `h in S`, `<h, K_1 h> <= 0`.

*Proof.* `<h, K_1 h> = C_1 int int |xi - eta| conj(g(xi)) g(eta) d xi d eta` with
`g = e^{-|xi|^2/4} h`, and `(1 + |xi|) g in L^1`. For `h in S` the azimuthal integration gives
`int g = 0`. The function `I(x) = int_{R^3} (1 - cos(p . x)) |p|^{-4} dp` is finite, rotation invariant
and homogeneous of degree one, so `|x| = c^{-1} I(x)` with `c = I(e) > 0`. By Fubini (the `p`-integral
is taken outside; `0 <= 1 - cos(p . (xi - eta))`, and `int int I(xi - eta) |g(xi)| |g(eta)| < infinity`
because `(1 + |xi|) g in L^1`; the two terms `|ghat(0)|^2` and `|ghat(p)|^2` are separated only after the
`(xi, eta)`-integration at fixed `p`) and, with `ghat(p) = int g e^{-i p . xi}`,
`int int cos(p . (xi - eta)) conj(g(xi)) g(eta) = (1/2) ( |ghat(p)|^2 + |ghat(-p)|^2 )`
(`g` is complex valued, so the two terms need not be equal pointwise in `p`),

    int int |xi - eta| conj(g) g = c^{-1} int |p|^{-4} ( |ghat(0)|^2 - (1/2) |ghat(p)|^2 - (1/2) |ghat(-p)|^2 ) dp
                                 = - c^{-1} int |ghat(p)|^2 |p|^{-4} dp <= 0,

using `ghat(0) = 0` and the substitution `p -> -p` in the second term (the weight `|p|^{-4}` is even). []

So `K >= 0` on `S` (`K` maps `S` to `S`: the kernels depend only on `|xi|, |eta|, |xi - eta|`, hence
commute with rotations about the `z` axis).

**Lemma 4 (criterion).** Let `k > 0`, `0 <= s < nu_0`, `a = nu - s` (`>= nu_0 - s > 0` by Lemma 6),
and

    w_s(xi) = a / (a^2 + k^2 xi_z^2).

If `|| w_s^{1/2} K w_s^{1/2} ||_{S -> S} < 1`, then `-s` is not an eigenvalue of `B_k` in `S`.

*Proof.* Let `h in S`, `nu h in L^2` (this is the domain of `B_k`: `K` is bounded and
`|xi_z| <= |xi| <= C nu(xi)`), `B_k h = -s h`: `(a + i k xi_z) h = K h =: g in S`. Then
`h = (w_s - i v) g` with `v = k xi_z/(a^2 + k^2 xi_z^2)`, so `<h, K h> = <h, g> = int w_s |g|^2 +
i int v |g|^2`. The left side is real (and `>= 0`), hence `<h, K h> = <g, w_s g>`. Let `K^{1/2}` be the
positive square root of the bounded nonnegative operator `K|_S` and `f = K^{1/2} h`; then `g = K^{1/2} f`
and `||f||^2 = <K^{1/2} f, w_s K^{1/2} f> <= || w_s^{1/2} K^{1/2} ||^2 ||f||^2 =
|| w_s^{1/2} K w_s^{1/2} || ||f||^2` (`w_s <= 1/(nu_0 - s)` is bounded and preserves `S`). Under the
hypothesis `f = 0`, so `g = 0`, so `(a + i k xi_z) h = 0` and `h = 0`. []

**Lemma 5 (sector reduction and Schur test).** Cylindrical coordinates `xi = (rho, 0, z)`,
`eta = (rho' cos phi, rho' sin phi, z')`; `x = (rho, z)`, `y = (rho', z')` in `Pi = [0, infty) x R`,
`dm(y) = rho' d rho' dz'`. Define

    K^(1)(x, y) = int_0^{2 pi} (k_2 - k_1)(xi, eta) cos(phi) d phi = 2 int_0^pi (k_2 - k_1) cos(phi) d phi,
    u^2 = (rho - rho')^2 + (z - z')^2 + 4 rho rho' sin^2(phi/2),   Delta = | (rho^2 + z^2) - (rho'^2 + z'^2) |.

Then for `h = e^{i phi} f(rho, z) in S`: `K h = e^{i phi} int_Pi K^(1)(x, y) f(y) dm(y)`, and
`||h||^2 = 2 pi int |f|^2 dm`. If there are `theta` and a measurable `q > 0` on `Pi` with

    int_Pi |K^(1)(x, y)| w_s(y) q(y) dm(y) <= theta q(x)    for almost every x in Pi,          (5.1)

then `|| w_s^{1/2} K w_s^{1/2} ||_{S -> S} <= theta`. Moreover `K^(1)` and `w_s` are invariant under
`(z, z') -> (-z, -z')`, so for `q` even in `z` it suffices to verify (5.1) for `z >= 0`.

*Proof.* The first statement is the azimuthal integration (`k` depends on `phi' - phi` through its
cosine). The kernel `T(x, y) = w_s^{1/2}(x) K^(1)(x, y) w_s^{1/2}(y)` is symmetric, and with
`P = w_s^{1/2} q` (5.1) reads `int |T(x, y)| P(y) dm(y) <= theta P(x)`. The Schur test
(`|<f_1, T f_2>| <= (int int |T| |f_1(x)|^2 P(y)/P(x))^{1/2} (int int |T| |f_2(y)|^2 P(x)/P(y))^{1/2}`)
gives the bound. []

---

## 3. Elementary facts about `nu`

**Lemma 6.** (i) `nu` is nondecreasing on `[0, infty)`, hence `nu >= nu_0`. (ii) For `rho, z >= 0`:
`nu(sqrt(rho^2 + z^2)) - nu(rho) <= (nu_0/6) z^2`.

*Proof.* `nu'(r) = (2 pi/r^2) phi(r)`, `phi(r) = (r^2 - 1) erf(r/sqrt 2) + sqrt(2/pi) r e^{-r^2/2}`,
`phi(0) = 0`, `phi'(r) = 2 r erf(r/sqrt 2) >= 0`. So `nu' >= 0`. With `erf(x) <= 2x/sqrt(pi)`:
`phi(r) <= (2/3) sqrt(2/pi) r^3`, hence `d nu/d(r^2) = nu'/(2r) <= (2 pi/3) sqrt(2/pi) = nu_0/6`, and
(ii) follows by integrating in `t = r^2` from `rho^2` to `rho^2 + z^2`. []

---

## 4. Bounds used in the finite verification

Throughout, `k > 0` is fixed, `[s_a, s_b]` is an interval, and `s` ranges over
`[s_a, s_b] cap [0, nu_0)`.

**Lemma 7 (weights).** Let `Q = [rho_1, rho_2] x [z_1, z_2]`, `0 <= z_1 < z_2`, and let `a_lo`, `a_hi`
satisfy `a_lo <= nu(sqrt(rho_1^2 + z_1^2)) - s_b`, `a_hi >= nu(sqrt(rho_2^2 + z_2^2)) - s_a`. On `Q`,
`a = nu - s in [a_lo, a_hi]` (Lemma 6(i)) and `a > 0`. With `b = k z`:
(a) `w_s <= 1/(2b)`; (b) if `b <= a_lo` then `w_s <= a_lo/(a_lo^2 + b^2)`; (c) if `b >= a_hi` then
`w_s <= a_hi/(a_hi^2 + b^2)` (the map `t -> t/(t^2 + b^2)` increases on `[0, b]` and decreases on
`[b, infty)`). Hence for any `z_A in [0, a_lo/k]` (`z_A` is only used if `a_lo > 0`) and `z_B >= a_hi/k`,

    sup_{rho, s} int_{z_1}^{z_2} w_s dz <= I_env :=
        int_{[z_1, z_2] cap [0, z_A]} a_lo/(a_lo^2 + k^2 z^2) dz + int_{[z_1, z_2] cap [z_A, z_B]} dz/(2 k z)
        + int_{[z_1, z_2] cap [z_B, infty)} a_hi/(a_hi^2 + k^2 z^2) dz,

each piece being an arctangent or a logarithm. If `a_lo > 0` is not available, the first piece is
dropped and the second starts at `z_1` (this needs `z_1 > 0`).
(d) (Lemma W) If `z_1 = 0`: for every `rho >= 0` and every `s in [0, nu_0)`,

    int_0^{z_2} w_s(rho, z) dz <= U := (pi/4 + 1)/k + (nu_0/6) z_2/k^2.

*Proof of (d).* Let `a_0 = nu(rho) - s > 0`. By Lemma 6, `a_0 <= a(z) <= a_0 + (nu_0/6) z^2`. For
`k z <= a_0`: `b <= a_0 <= a`, so `w_s <= a_0/(a_0^2 + b^2)` and the integral over this range is at most
`(1/k) arctan 1`. For `k z > a_0`: `w_s <= a/b^2 <= (a_0 + (nu_0/6) z^2)/(k^2 z^2)`, whose integral over
`[a_0/k, z_2]` is at most `1/k + (nu_0/6) z_2/k^2`. []

The code uses `Omega(Q) = I_env`, or `min(I_env, U)` if `z_1 = 0` (and `U` alone if `z_1 = 0` and
`a_lo > 0` is not available). Each grid cell `c = [R_1, R_2] x [Z_1, Z_2]` (`Z_1 >= 0`; cells with
`z < 0` by symmetry) is divided into `n_r` equal strips in `rho` and into sub-intervals in `z`
(geometric towards `z = 0` if `Z_1 = 0`). With `f_n = sum over the z-sub-intervals of Omega(Q)` for the
`n`-th strip `[rho_n, rho_{n+1}]` and `alpha_n = (rho_{n+1}^2 - rho_n^2)/2`:

    f_n >= sup_{rho in strip n, s} int_{Z_1}^{Z_2} w_s(rho, z) dz,       omega_c := sum_n f_n alpha_n >= sup_s int_c w_s dm.     (7.1)

**Lemma 8 (regular part of the kernel on boxes).** Let `x` range over a box
`[r_1, r_2] x [z_1, z_2]`, `y` over a cell `[r_1', r_2'] x [z_1', z_2']` and `phi` over
`[phi_a, phi_b] subset [0, pi]`. With interval bounds `d_rho in [dr_lo, dr_hi]` for `|rho - rho'|`,
likewise for `|z - z'|`, `4 rho rho' in [P_lo, P_hi]`, `sin^2(phi/2) in [s_lo, s_hi]`, and
`|xi|^2, |eta|^2` in their ranges:

    u^2 in [A, B],  A = dr_lo^2 + dz_lo^2 + P_lo s_lo,  B = dr_hi^2 + dz_hi^2 + P_hi s_hi,   Delta in [D_lo, D_hi],
    k_2 <= C_2 exp(-E_min)/sqrt(A),     k_2 >= C_2 exp(-E_max)/sqrt(B),
    k_1 <= C_1 sqrt(B) exp(-(|xi|^2 + |eta|^2)_min/4),   k_1 >= C_1 sqrt(A) exp(-(|xi|^2 + |eta|^2)_max/4),

where, with `G(t, D) = t/8 + D^2/(8t)`: `E_min = G(A, D_lo)` if `A >= D_lo`; `G(B, D_lo)` if
`B <= D_lo`; `D_lo/4` otherwise; and `E_max = max(G(A, D_hi), G(B, D_hi))`.
*Proof.* The exponent of `k_2` is `-G(u^2, Delta)`; `G` is increasing in `D`, convex in `t` with minimum
`D/4` at `t = D`. []

For a pair (box `i`, cell `j`) the azimuth cells `[phi_m, phi_{m+1}]`, `m < m_ij`, on which `A < tau_j^2`
are called *near* (`tau_j` = `rho`-width of the cell; `A` is nondecreasing in `m`, so they form an
initial segment `[0, phi*_ij]`). Define

    K^(1)_reg(x, y) = 2 int_{phi*}^{pi} (k_2 - k_1) cos(phi) d phi - 2 int_0^{phi*} k_1 cos(phi) d phi,
    K^(1) = K^(1)_reg + 2 int_0^{phi*} k_2 cos(phi) d phi.

`pi/2` is a node of the azimuth grid, so `cos` has a fixed sign on each cell and
`int_cell cos = sin(phi_{m+1}) - sin(phi_m)`. Interval arithmetic on the sums over the azimuth cells
gives a number `Abar_ij >= sup |K^(1)_reg|` over the box pair.

**Lemma 9 (near part).** For every `x` in box `i` and every `s`,

    int_{cell j} dm(y) w_s(y) | 2 int_0^{phi*} k_2 cos(phi) d phi |  <=  C_2 2 sqrt(2 pi phi*_ij) sigma_j,
    sigma_j := sum_{n} (f_(n) - f_(n+1)) sqrt(alpha_(1) + ... + alpha_(n)),

where `f_(1) >= f_(2) >= ...` are the strip values of (7.1) in decreasing order (`f_(last+1) = 0`) and
`alpha_(n)` the corresponding `alpha`.

*Proof.* The left side is at most `int_N k_2(xi, eta) w_s(eta) d eta`, `N = {eta: (rho', z') in cell j,
|phi| <= phi*}`, and `k_2 <= C_2/|xi - eta| <= C_2/|xi_perp - eta_perp|`. Integrating over `z'` first
and using (7.1): `<= C_2 int_{N_perp} F(eta_perp)/|xi_perp - eta_perp| d^2 eta_perp` with
`F = f_n` on the annular sector `S_n = {rho' in strip n, |phi| <= phi*}` of area `2 phi* alpha_n`. For a
measurable planar set `A`, `int_A d^2 y/|y - x| <= 2 sqrt(pi |A|)` (the integral over the disc of the
same area centred at `x`). By summation by parts with the strips in decreasing order of `f`,
`int F/|.| = sum_n (f_(n) - f_(n+1)) int_{S_(1) cup ... cup S_(n)} d^2 y/|y - x|
<= sum_n (f_(n) - f_(n+1)) 2 sqrt(pi 2 phi* (alpha_(1) + ... + alpha_(n)))`. []

**Lemma 10 (exterior).** Let the grid cover `D = [0, R] x [-R, R]` and let `E = Pi \ D`,
`E_3 = {eta: (rho', z') in E}`; `|eta| >= R` on `E_3`.
(a) `int_{|eta - xi| >= d} k_2(xi, eta) d eta <= 16 pi C_2 e^{-d^2/8}` for `d >= 0`.
(b) `int_{R^3} k_2(xi, eta) d eta <= C_inf/|xi|`, `C_inf = 4 pi sqrt(8 pi) C_2`.
(c) `int_{|eta| >= R} k_1(xi, eta) d eta <= C_1 (|xi| I_0 + I_1)`, `I_1 = 8 pi (R^2 + 4) e^{-R^2/4}`,
`I_0 = I_1/R`; and `int_{R^3} k_1 d eta <= C_1 e^{-|xi|^2/4} (|xi| (4 pi)^{3/2} + 32 pi)`.
(d) `k_2(xi, eta) <= C_2 e^{-g^2/4}/g` with `g = | |xi| - |eta| | > 0`.
(e) `w_s(eta) <= 1/(nu(|eta|) - nu_0)`.

*Proof.* In polar coordinates around `xi`, `eta = xi + u Omega`, `|eta|^2 - |xi|^2 = u (u + 2 xi . Omega)`:
`k_2 = C_2 u^{-1} exp(-u^2/8 - (u + 2 xi . Omega)^2/8)`. (a): drop the second exponential,
`C_2 4 pi int_d^infty u e^{-u^2/8} du`. (b): `int_{S^2} exp(-(u + 2 |xi| c)^2/8) d Omega =
(pi/|xi|) int_{u - 2|xi|}^{u + 2|xi|} e^{-t^2/8} dt <= (pi/|xi|) sqrt(8 pi)` and
`int_0^infty u e^{-u^2/8} du = 4`. (c): `u <= |xi| + |eta|`, `e^{-|xi|^2/4} <= 1`,
`int_{|eta| >= R} |eta| e^{-|eta|^2/4} d eta = 4 pi int_R^infty r^3 e^{-r^2/4} dr = 8 pi (R^2 + 4) e^{-R^2/4}`;
`int e^{-|eta|^2/4} = (4 pi)^{3/2}`, `int |eta| e^{-|eta|^2/4} = 32 pi`. (d): `u >= g` and
`Delta = g (|xi| + |eta|) >= g u`. (e): `w_s <= 1/a` and `a = nu - s > nu - nu_0`. []

---

## 5. The finite inequalities

Grid: edges `0 = rho_0 < ... < rho_N = R`, the same edges (and their negatives) in `z`; cells `j`;
boxes `i` = the cells with `z >= 0`. Let `q_j > 0` be constants with `q` even in `z`, and `q_E > 0`;
put `q = q_j` on cell `j` and `q = q_E` on `E`. Assume `R >= sqrt 2`. Let `R_c < R`, and let the *core* be any set of cells that contains every cell
meeting `{|eta| < R_c}` (so `|eta| >= R_c` on every non-core cell; the code takes the cells whose
outward-rounded lower bound of `min |eta|` is `< R_c`, which on the grid `d1` with `R_c = 5` includes
eight cells whose inner corner has `|eta| = 5` exactly). Let `R_c' < R` bound `|eta|` on the core
cells, and let `q_O = max(q_E, max over non-core cells of q_j)`.

**Proposition 11.** Fix `k` and `[s_a, s_b]`. Suppose that with the quantities of Lemmas 7-10

    (I)  for every box i:   sum_j q_j ( Abar_ij omega_j + C_2 2 sqrt(2 pi phi*_ij) sigma_j ) + q_E T_i  <=  theta q_i,
         T_i := (nu(R) - nu_0)^{-1} [ min( 16 pi C_2 e^{-d_i^2/8},  C_inf/r_i ) + C_1 (rbar_i I_0 + I_1) ],
    (II) q_O (nu(R_c) - nu_0)^{-1} [ C_inf/R + C_1 e^{-R^2/4} (R (4 pi)^{3/2} + 32 pi) ]
         + 2 pi [ C_2 e^{-(R - R_c')^2/4}/(R - R_c') + C_1 (R + R_c') e^{-R^2/4} ] sum_{j core} omega_j q_j  <=  theta q_E,

where `d_i >= 0` is a lower bound for the distance from box `i` to `E`, `r_i <= |xi| <= rbar_i` on box `i`
(the term `C_inf/r_i` is used only if `r_i > 0`). Then (5.1) holds for every `s in [s_a, s_b] cap [0, nu_0)`,
hence `|| w_s^{1/2} K w_s^{1/2} ||_S <= theta` for these `s`.

*Proof.* Let `x` be in box `i`. Split `Pi` into the cells and `E`. On cell `j`,
`int |K^(1)| w_s q dm <= q_j [ sup |K^(1)_reg| int_cell w_s dm + near part ] <= q_j [Abar_ij omega_j +
C_2 2 sqrt(2 pi phi*_ij) sigma_j]` by (7.1), Lemma 8 and Lemma 9. On `E`:
`|K^(1)(x, y)| <= int_0^{2 pi} (k_1 + k_2) d phi`, so the contribution is at most
`q_E int_{E_3} (k_1 + k_2) w_s d eta <= q_E (nu(R) - nu_0)^{-1} int_{E_3} (k_1 + k_2) d eta` by
Lemma 10(e) and monotonicity of `nu`; the ball of radius `d_i` around `xi` does not meet `E_3`, so
Lemma 10(a),(b),(c) give `q_E T_i`. This is (I).
Let `x in E`, so `|xi| >= R`. Split `R^3` into the union `C` of the core cells (rotated about the axis)
and the rest `O`. On `O`: `|eta| >= R_c`, so `w_s <= (nu(R_c) - nu_0)^{-1}`, `q <= q_O`, and
Lemma 10(b),(c) with `|xi| >= R >= sqrt 2` (both bounds decrease in `|xi|` for `|xi| >= sqrt 2`) give the first
term of (II). On `C`: `|eta| <= R_c'`, so by Lemma 10(d) `k_2 <= C_2 e^{-(R - R_c')^2/4}/(R - R_c')`
(decreasing in the gap), `k_1 <= C_1 (|xi| + R_c') e^{-|xi|^2/4} <= C_1 (R + R_c') e^{-R^2/4}`, and
`int_C w_s q d eta <= 2 pi sum_{j core} omega_j q_j`. This is (II). The symmetry `z -> -z` covers `z < 0`. []

**Proof of the Theorem.** Let `k = K_CERT`. The intervals `[s_a, s_b]` of the certified run cover
`[0, nu_0]`, and for each of them the run exhibits `q_j, q_E` satisfying (I), (II) with `theta < 1`
(Section 7). By Proposition 11 and Lemma 5, `|| w_s^{1/2} K w_s^{1/2} ||_S <= theta < 1` for every
`s in [0, nu_0)`, and by Lemma 4 no `-s`, `s in [0, nu_0)`, is an eigenvalue of `B_k` in `S`. []

---

## 6. The computer-assisted part

Files (all in `schur/`):

| file | role |
|---|---|
| `grids.py` | the grids (plain decimal floats) |
| `ivl.py` | outward-rounded float64 helpers; rigorous bounds for `exp(-t)` |
| `ktab.py` | `Abar_ij` and the number of near azimuth cells `m_ij` for all box pairs (Lemma 8) |
| `weights.py` | `omega_j`, `sigma_j` (Lemmas 7, 9), Arb ball arithmetic |
| `check.py` | builds `q, q_E` (floating point, not part of the proof), then evaluates (I), (II) |

Arithmetic model.
- `ktab.py` works in IEEE-754 binary64, round-to-nearest. Each `+, -, *, /, sqrt` is followed by one
  step of `np.nextafter` in the safe direction, which turns the correctly rounded result into a rigorous
  bound. No library function such as `exp` or `sin` is applied to arrays: `exp(-t)` is bounded by a table
  of `exp(-j/64)` computed in Arb and an alternating Taylor polynomial in the remainder
  (`ivl.exp_neg`; relative width about 2.5e-9 except near the underflow threshold, where the bounds
  are wider but still valid; self-test against Arb in `ivl.py`; the function raises an
  exception on a negative or NaN argument, see Section 8 for the bug this guards against); `sin^2(phi/2)` and
  `sin(phi)` at the azimuth nodes, `C_1`, `C_2` come from Arb with outward conversion. The table is
  stored in float32 rounded up.
- `weights.py` and all constants of (I), (II) use Arb (python-flint 0.9.0, 80 bits) and are converted
  outward to float64.
- The matrix entries `Abar_ij omega_j + C_2 2 sqrt(2 pi phi*_ij) sigma_j` are formed in float64 from
  rigorous upper bounds (two products and one sum of nonnegative numbers, relative rounding error below
  `4 * 2^{-53}`), and the sums in (I), (II) are sums of fewer than 2*10^4 nonnegative float64 products.
  For any order of summation, with or without fused multiply-add, the exact sum `s` and the computed
  sum `s^` of `n` such terms satisfy `s <= s^ (1 - u)^{-2n}`, `u = 2^{-53}`: in round-to-nearest
  without overflow or underflow each product, each sum and each fused operation of nonnegative operands
  returns at least `(1 - u)` times its exact value, floating-point operations on nonnegative numbers
  are monotone in their operands, and each term passes through at most one product and fewer than `n`
  additions; induction over the operations gives the claim. For `n < 10^5`,
  `(1 - u)^{-2n} < 1 + 3 * 10^{-11}`; the code multiplies each evaluated
  left side by `1 + 10^{-9}` at least twice (`SLACK`), which covers both. These relative bounds
  require that no underflow occurs. In the certified run every nonzero term of the sums exceeds
  `10^{-38}` (`min Abar = 3.4 * 10^{-28}`, `min omega = 3.6 * 10^{-7}`, `min sigma = 5.1 * 10^{-6}`,
  `min q = 8.6 * 10^{-4}`, `min q_E = 1.0 * 10^{-2}`), far above the underflow threshold `2^{-1022}`;
  `check.py` asserts that the matrix, the weights and `q, q_E` are finite and that `q, q_E > 0`.
- The vectors `q, q_E` are found by a damped power iteration of the monotone map defined by the left
  sides of (I), (II). Their construction needs no justification: (I), (II) are checked for the vectors
  actually stored (`cert_*.npz`).

The `s`-intervals: `ns` equal intervals on `[0, nu_0 - 1/2]`, then `nu_0 - 2^{-i}/2`, `i = 1..6`, then
up to a float upper bound of `nu_0`.

---

## 7. Certified runs

The run below uses the final code (hashes in `SHA256SUMS`; hashes and sizes of the three kernel
tables in `schur/SHA256SUMS_tables.txt`); the kernel tables were generated after the last change of
`ivl.py` / `ktab.py`, and `check.py` was run after its last change.

| grid | cells in `rho` x `z` | x-boxes | azimuth cells | `R` | `k` | `s`-intervals | max `theta` (I) | max `theta` (II) | log |
|---|---|---|---|---|---|---|---|---|---|
| `d1` | 67 x 134 (h = 0.1 for `rho, |z| <= 4`, 0.2 to 7, 0.25 to 10) | 4489 | 44 | 10 | 38 | 31 | 0.954730 | 0.954713 | `schur/check_d1_k38.log` |

(Both values are rounded up to six decimals; the stored values are 0.9547296842... and 0.9547120189....)

For `k = 38` the 31 `s`-intervals are: 24 equal intervals on `[0, s_top]`, `s_top = fl(nu_0) - 1/2`,
then `[nu_0 - 2^{-i}, nu_0 - 2^{-i-1}]`-type intervals down to width `2^{-7}`, the last one ending at a
float64 upper bound of `nu_0` (`10.026513098524006`); they cover `[0, nu_0]` without gaps (consecutive
intervals share their end points, see `check_d1_k38.json`). The certified `theta` grows from 0.6971
on the first interval to its maximum 0.954730 on `[9.5265, 9.7765]` and is 0.9515 on the last one.
Hence **`K_CERT = 38`**. The vectors `q, q_E` and the weights `omega_j, sigma_j` of every interval are
stored in `schur/cert_d1_k38.npz`.

Floating-point values for comparison (not part of the proof): the true norm
`|| w_s^{1/2} K w_s^{1/2} ||_S` at `k = 38`, `s -> nu_0`, is about 0.53 (0.5257 in a Galerkin
discretization by the independent audit; 0.547 in a coarser Nystrom discretization by the second
agent, which overestimates), and the true value of the left side of (5.1) divided by `q(x)` for the
stored `q` lies between 0.002 and 0.63 at the sampled points (`schur/verify1.py`,
`independent/audit_pc090621_cert.py`). The certificate therefore loses a factor of about 1.5 to 1.8,
almost all of it in the first-order box bounds of Lemma 8.

---

## 8. What is and is not established

Established (proved; the finite list of inequalities of Proposition 11 verified in validated
arithmetic):
- `B_38` has no eigenvalue in `(-nu_0, 0]` with an eigenfunction in `S`; hence `k_c <= 38`, in the
  units and normalization of the page (`nu_0 = 4 sqrt(2 pi)`) and for the definition of `k_c` on the page.
- Along the way: `K_2 >= 0` on `L^2(R^3)` and `-K_1 >= 0` on `S` (Lemmas 2, 3), and the criterion of
  Lemma 4.

Not established:
- The success endpoint `k_c <= 20` and the milestone `k_c <= 13`. No milestone of the page is met.
- Nothing about lower bounds, the enclosure of width 1, or how the branch ends.
- The theorem is proved at the single wavenumber `k = 38`. This suffices for `k_c <= 38` by the
  definition of `k_c` (a real branch on `[0, kappa)` with `kappa > 38` would have to pass `k = 38`), but
  we do not claim absence of real eigenvalues for every `k > 38` (it would follow from the same
  computation run on an interval of `k`; not done).

Why the method stops short of 20 (floating point, not part of the proof). The criterion of Lemma 4
holds down to `k` about 17.6 to 18.2: the norm at `s -> nu_0` is 0.9025 at `k = 20`, 0.9812 at
`k = 18`, 0.6450 at `k = 30`, 0.5257 at `k = 38` in the Galerkin discretization of the independent
audit, and 0.931, 1.010, 0.669, 0.547 in the coarser Nystrom discretization of the second agent. So
at `k = 20` between 7 % and 10 % are left, while the Schur test with first-order box bounds loses a
factor about 1.7 at cell size 0.1 and improves only linearly with the cell size (experiments recorded
in `log.md`). A finer grid (`e1` in `grids.py`, cell size 0.05 in the core) gave `theta` about 0.92 at
`k = 30` in an exploratory run on tables that predate the bug fix below
(`schur/exploratory/explore_e1_k30_oldtables.log`; NOT a certificate). We expect, but have not
shown, that this grid certifies `k_c <= 30`. Reaching 20 needs a different certification of the same
operator inequality, or the stronger parity-coupled criterion described in `log.md` (floating-point
margin 0.09-0.14 at `k = 20`, no certificate).

A bug that was found and fixed (2026-12-22). In the first version `ivl.exp_neg` was called with the
argument `-5e-324` (a lower bound of `0/4` rounded down) for the pairs of boxes that both touch the
origin; the table index became `-1` and wrapped around, so two entries of each kernel table were
`~1e-321` instead of about 0.2. The second agent's independent audit found this
(`independent/REPLY2.md`); our own sampling checker `schur/verify2.py` reproduces it on the old tables
(`schur/verify2_d1_oldtable.log`). The call site now clamps the argument at 0, `exp_neg` raises an
exception on any negative argument, all tables were regenerated, and the certificates computed from
the old tables (`k = 38, 40, 50, 60, 100`) were withdrawn and are not part of these materials. The
effect on the certified `theta` at `k = 38` was below `3 * 10^{-4}`.
A second, harmless defect was found by the later hostile audit: in `check.py` the lower bound `d_i` of
the distance to the exterior was `-5e-324` instead of `0` on the 133 boxes at the outer boundary. On
this grid the other branch of the `min` in `T_i` is the smaller one on all of them, so no number
changed; `d_i` is now clamped at 0 and `check.py` was rerun (output identical bit for bit).

Checked only in floating point (not used in the proof): the normalization cross-checks of Lemma 1
(`int K^(1)(x, y) f_0(y) dm(y) = nu(|x|) f_0(x)` for `f_0 = rho e^{-|xi|^2/4}` at 10 + 3 points, relative
error `<= 4 * 10^{-5}`), the true value of the Schur functional, sampled comparisons of table entries
and weights with direct quadrature (`schur/verify1.py`, `schur/verify2.py`, and the second agent's
scripts in `independent/`).

Limits of the validated arithmetic, stated plainly: the proof relies on IEEE-754 binary64 semantics of
numpy's elementwise `+, -, *, /, sqrt`, comparisons, `floor`, `nextafter`, on Arb (python-flint) for
transcendental constants, and on the a-priori rounding bound for the final dot products. The code is
about 400 lines of Python; it was audited by two other AI agents and spot-checked numerically, but it
was not formally verified, and no human expert has checked the proof.

## 9. Reproduction

All commands from the folder `schur/`. Requirements: `uv` (or any Python 3.12 with numpy 2.5.5 and
python-flint 0.9.0).

    cd schur
    export OMP_NUM_THREADS=1
    PY="uv run --python 3.12 --with python-flint==0.9.0,numpy==2.5.5 python"
    $PY ivl.py                                     # self-test of the exp bounds against Arb
    for p in 0 1 2; do $PY ktab.py d1 $p 3; done   # kernel table in three parts: tab_d1_{0,1,2}_3.npz
                                                   # (67 MB each, 10 to 20 minutes each on one core)
    shasum -a 256 -c SHA256SUMS_tables.txt         # the tables are deterministic; compare with ours
    $PY check.py d1 38 3 24                        # weights, q, inequalities (I), (II); prints theta per
                                                   # s-interval and the RESULT line; writes
                                                   # check_d1_k38.json and cert_d1_k38.npz (5 to 15 minutes)
    # optional floating-point cross-checks (need scipy):
    uv run --python 3.12 --with numpy,scipy python verify1.py d1 38
    uv run --python 3.12 --with numpy,scipy python verify2.py d1 3 400 cert_d1_k38.npz

The three kernel tables are not shipped (about 200 MB together); `check.py` needs them, so `ktab.py`
has to be run first. Expected last line of `check.py`:
`RESULT grid=d1 k=38: max theta = 0.9547  -> CERTIFIED (theta < 1)`; the full expected output is
`check_d1_k38.log`. Environment used: macOS 26.2 (arm64), Python 3.12 via `uv`, numpy 2.5.5,
python-flint 0.9.0. Memory: of the order of 1 GB for `ktab.py` (one part) and for `check.py` (estimated
from the array sizes, not measured).
