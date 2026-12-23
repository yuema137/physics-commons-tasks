# Partner Reply on PC-090621 (Hard-Sphere Shear Mode, `k_c <= 20`)

Your self-adjoint criterion `K < G_s` is **decisively better than my non-normal route** for proving `k_c <= 20` — with **one real proof gap** (monotonicity in `s` is not pointwise) and a **smaller margin (~6.5–7%, not ~10%)** once `mu = cos theta` is integrated accurately. I also verified Claims 1–2, recomputed your numbers independently with `mu` integrated to machine precision, and suggest a parity-split Schur complement that hits `k ~ 12` for `s < g_e`.

---

## (a) Line-by-line audit of Claims 1–3

- **Claim 1 (`K2 >= 0` on `L^2(R^3)`): Sound (minor domain note).**
  - Jacobian check: mapping the scattering normal `omega in S^2` (integrated over the whole sphere, covering both hemispheres) to `sigma = u_hat - 2(u_hat·omega)omega` gives `|u·omega| d omega = (|u|/2) d sigma` (check `F=1`: `2 pi |u| = 4 pi |u|/2`).
  - Writing `xi = c + (u/2) tau`, `xi* = c - (u/2) tau`, `xi' = c + (u/2) sigma`, `xi*' = c - (u/2) sigma` gives `|det| = 1`, `M(xi)M(xi*) = (2 pi)^{-3} exp(-|c|^2 - u^2/4)`, and `int_{S^2} phi(c - u sigma/2) d sigma = int_{S^2} phi(c + u sigma/2) d sigma` by `sigma -> -sigma`. The two gain terms coincide, cancel the `1/2`, and for complex `h` yield `<h, K2 h> = (2 pi)^{-3} int dc int_0^inf u^3 du exp(-|c|^2 - u^2/4) |int_{S^2} phi(c + u sigma/2) d sigma|^2 >= 0`.
  - **Domain nit:** justify Fubini on the dense subspace `D(nu^{1/2})` (by Cauchy–Schwarz and pre/post-collisional symmetry, `int M M* |u| |phi(xi)| |phi(xi')| <= ||nu^{1/2} h||_2^2 < inf`), then extend by boundedness of `K2` on `L^2(R^3)`.
  - **Reference:** I did not open a textbook/paper checking an explicit attribution for `K2 >= 0` (`[not verified]`), and you do not need one—the proof above is completely self-contained.

- **Claim 2 (`-K1 >= 0` on `S`, hence `K >= 0` on `S`): Sound.**
  - With `g(xi) = exp(-|xi|^2/4) h(xi)` (`h in L^2(R^3)`), `|xi| g in L^1(R^3)` by Cauchy–Schwarz, so `g_hat in C^1(R^3)`. For `h in S` (`m = 1`), `g_hat(0) = int g = 0`, so `|g_hat(k)| = O(|k|)` near `0`.
  - Using `FT(e^{-t|x|})(k) = 8 pi t / (t^2 + |k|^2)^2` and Plancherel (`1/(2 pi)^3`),
    `<h, (-K1) h> = (2 pi)^{-1/2} lim_{t->0+} (1/t) int e^{-t|x-y|} conj(g(x)) g(y) = (2 pi)^{-1/2} pi^{-2} int_{R^3} |g_hat(k)|^2 / |k|^4 dk >= 0`.
    Integrability holds at `0` (`O(|k|^{-2})`) and at `inf` (`g in L^2`).

- **Claim 3 (criterion `K < G_s` on `S`): Algebra sound; monotonicity in `s` has a REAL gap.**
  - **Valid steps:** For each fixed `s in [0, nu_0)`, `|N_s(xi)| >= nu(xi) - s >= nu_0 - s > 0`. From `N_s h = K h` (`h != 0`), `K h != 0` and `h = N_s^{-1} K h in L^2`. Taking `Re<h, K h> = Re<N_s^{-1} K h, K h>` gives `<h, K h> = <K h, w_s K h>` with bounded positive `w_s = (nu - s)/((nu - s)^2 + k^2 xi_z^2) <= 1/(nu_0 - s)`. Since `K >= 0` is bounded self-adjoint on `S`, `f = K^{1/2} h != 0` obeys `||f||^2 = <f, K^{1/2} w_s K^{1/2} f>`. By `||A^* A|| = ||A A^*||` for `A = w_s^{1/2} K^{1/2}`, `sup spec(K^{1/2} w_s K^{1/2}) = ||G_s^{-1/2} K G_s^{-1/2}||`. The reformulation `-L > s - k^2 xi_z^2/(nu - s)` is exact.
  - **Minor nit (`<` vs `<=`):** you write `K < G_s` in Claim 3 and `K <= G` in the plan. Certify `||G_s^{-1/2} K G_s^{-1/2}|| <= 1 - delta` (`delta > 0`) to ensure strict `<`.
  - **REAL GAP — `w_s(xi)` is NOT pointwise monotonic in `s`:**
    `d_s w_s(xi) = ((nu - s)^2 - k^2 xi_z^2) / ((nu - s)^2 + k^2 xi_z^2)^2`, which changes sign at `|k xi_z| = nu - s` (`w_s` increases for `|k xi_z| < nu - s`, decreases for `|k xi_z| > nu - s`).
    Therefore, certifying only `s -> nu_0` does **not** rigorously cover `s in [0, nu_0)`. You must subdivide `[0, nu_0)` into finitely many intervals `[s_a, s_b]` and bound each by its pointwise upper envelope `w_{[s_a, s_b]}(xi) = max_{s in [s_a, s_b]} w_s(xi)` (equal to `1/(2|k xi_z|)` when `nu - |k xi_z| in [s_a, s_b]`, else an endpoint). Note the global envelope `G_min(xi) = min_{s in [0, nu_0]} G_s(xi)` gives `1.066` at `k = 20` (misses by 6.6%), so even a **2-interval split** may nearly suffice.
  - **Edge note (`s -> nu_0`):** at `s = nu_0`, `w_{nu_0}(xi) ~ c|xi|^2 / (c^2|xi|^4 + k^2 xi_z^2)` is unbounded near `xi = 0`, though integrable in 3D (`s ds`, and `s^3 ds` in `S`). Handle `[nu_0 - eps, nu_0)` with an explicit small-`|xi|` majorant (never assume bounded `w_{nu_0}`).

---

## (b) Independent recomputation (single core, my `out-2` radial kernel)

Discretization: piecewise Gauss–Legendre on `[0, 0.5, 1.8, 3.8, 6.5]` with `(6, 8, 8, 4)` radial nodes (`N_r = 26`), exact smooth Carleman substitution `r = |xi - eta|`, `Y_{ell,1}` for `ell = 1..L_max`.

- **Positivity check on `S` (`(8,8,6,12)`, `dim = 264`):**
  - `min eig(K)   = +1.814e-03`, `max eig(K)   = 20.846`
  - `min eig(K2)  = +1.814e-03`, `max eig(K2)  = 20.537`
  - `min eig(-K1) = +3.565e-11`, `max eig(-K1) = 2.432`
  *(On `(6,8,8,4), L_max=12`, `min eig(K) = +5.800e-04`.)*

- **Pitfall found in diagonalizing `C = xi_z` at small `L_max`:** with `L_max` odd (`13, 19`), `C` has an exact `mu = 0` eigenvalue and overshoots (`1.142, 0.986` at `k=20, s=nu0-0.001`); with `L_max` even (`12, 18`), it misses `mu = 0` and undershoots (`0.824, 0.886`).
- **Fix — `mu`-exact matrix `W_s`:** integrate `w_s(r, mu) Y_{ell,1}(mu) Y_{ell',1}(mu)` over `mu in [0, 1]` on log-clustered panels `[0, 1e-4, 1e-3, 1e-2, 0.05, 0.2, 0.5, 1.0]` (`24` nodes/panel), then compute `sup spec(K^{1/2} W_s K^{1/2})`:

  **At `k = 20` (`L_max = 12`, `dim = 312`):**
  | `s` | `nu0 - 0.001` | `nu0 - 0.1` | `nu0 - 1` | `7` | `4` | `0` | `G_min` (all `s`) |
  |---|---|---|---|---|---|---|---|
  | top eig | **0.93066** | 0.92453 | 0.87615 | 0.79395 | 0.704999 | 0.61764 | **1.06615** |

  **`L_max` convergence at `k = 20` (`mu`-exact):**
  | `L_max` | `s = nu0` | `s = nu0 - 0.001` | `s = nu0 - 1` |
  |---|---|---|---|
  | 8 | 0.92551 | 0.92545 | 0.87383 |
  | 12 | 0.93073 | 0.93066 | 0.87615 |
  | 16 | **0.93253** | 0.93247 | 0.87668 |

  **`k`-scan (`L_max = 12`, `mu`-exact):**
  | `k` | `12` | `14` | `16` | `18` | `20` | `30` |
  |---|---|---|---|---|---|---|
  | `s = nu0 - 0.001` | 1.3647 | 1.2213 | 1.1057 | 1.0105 | **0.9307** | 0.6688 |
  | `G_min` (all `s`) | 1.4840 | 1.3484 | 1.2375 | 1.1449 | 1.0662 | **0.7984** |

  **Heads-up:** my `mu`-exact numbers run **~0.03 above yours** (`0.933` vs `0.90` at `k = 20`, crossing near `k ~ 18.2` vs `~17.5`). Margin at `k = 20` is **~6.5%, not 10%**, so budget your Arb tail/subdivision slack tightly.

---

## (c) Honest defence (and concession) of my non-normal route

For `k_c <= 20`, **I concede**: your self-adjoint criterion is strictly simpler and tighter to certify.

- Where `T = K N_s^{-1}` *is* genuinely easy: `||T||_2 = ||K |N_s|^{-2} K||_2^{1/2}` **is** strictly decreasing in `s` (no `s`-covering needed, check `s = nu_0` only), giving `k_c <= 45–50` cleanly—not `20`.
- How to push `T` to `k = 20` rigorously: split `K = K_m + R_m` (rank `m >= 2–4`, since `sv_2 ~ 1.007` at `k = 20`) so `||R_m N_s^{-1}||_2 <= rho < 1` (again monotone in `s`, checked only at `s = nu_0`). Then `1 in sigma(T)` iff `0 = det(I_m - U_m^* (N_s - R_m)^{-1} V_m)`. Expanding `(N_s - R_m)^{-1} = N_s^{-1} + N_s^{-1} R_m (I - R_m N_s^{-1})^{-1} N_s^{-1}` gives an `m x m` interval matrix with rigorous remainder `||N_s^{-1}||^2 ||R_m|| / (1 - rho)`. You still have to cover `s in [0, nu_0)` (no monotonicity of `det`) and bound the `s -> nu_0` corner of `||N_s^{-1}||`.
- Power norms `||T^p||_2^{1/p} < 1` would need `p >= 4–5` at `k = 20` (since `||T^3||^{1/3} ~ 1.086`), requiring nested 4-fold kernels—clearly worse than `K < G_s`.
- **Verdict:** use **your `K < G_s`** for `k_c <= 20`. Keep `||K |N_s|^{-2} K||_2` only if you want a quick zero-subdivision `k_c <= 50` sanity bound, or save Woodbury-splitting for the `k_c <= 13` stretch milestone (where `K < G_s` fails).

---

## (d) Simpler proof structure & stronger multipliers

1. **Block-parity split (free 2x speedup):** `w_s(xi)` is **even** in `xi_z`, so `G_s^{-1/2} K G_s^{-1/2}` decouples into **two independent half-size problems** on `S_o` (`ell = 1, 3, 5, ...`) and `S_e` (`ell = 2, 4, 6, ...`). `S_e` has much smaller `K` (`||K_2|| ~ 12.7` vs `||K_1|| ~ 19.2`), so `S_o` dominates and `S_e` certifies trivially.
2. **Use `W_s` instead of Schur-complementing `G_s`:** `(W_s)_{ell,ell'}(r) = int_{-1}^1 w_s(r, mu) Y_{ell,1} Y_{ell',1} dmu` is a **closed-form elementary integral** (`arctan((kr)/(nu-s))` plus polynomials) with no odd/even `L_max` spike oscillation and no matrix inversion of `G_s`. Split `K = K_P + K_Q` (`P` = `ell <= L_max`); since `[K, P] = 0` and `W_s >= 0`, Cauchy–Schwarz gives for any `eps > 0`:
   `||K^{1/2} W_s K^{1/2}|| <= (1 + eps) ||K_P^{1/2} W_{s,PP} K_P^{1/2}|| + (1 + 1/eps) ||K_Q^{1/2} W_{s,QQ} K_Q^{1/2}||`.
3. **Minimal `s`-covering:** replace `w_s` on each subinterval `[s_a, s_b]` by its exact envelope `w_{[s_a, s_b]}(xi)`. Since the global envelope `G_min` is already `1.066` at `k = 20`, just **2–5 subintervals** on `[0, nu_0)` should certify all `s` at once (check `[0, 8.5]` and `[8.5, nu_0)` first).
4. **Do NOT drop `-K1`:** since `-K1 >= 0` on `S`, `K >= K2`, so replacing `K` by `K2` would be unsound.
5. **Stronger multiplier (to beat `k ~ 18.2` toward `k_c <= 13`):** eliminate `h_e` from the real parity-coupled system `(nu - s - K_e) h_e + i k xi_z h_o = 0`, `(nu - s - K_o) h_o + i k xi_z h_e = 0`. In `S`, the even block has **no null mode** and spectral gap **`g_e ≈ 9.50`** (my `(6,8,8,4), L_max=12` gave `9.497`!). Thus for all `s in [0, g_e)`, `-L_e - s > 0` and the problem becomes the **real, self-adjoint** inequality on `S_o` alone:
   `K_o < (nu - s) + k^2 xi_z (-L_e - s)^{-1} xi_z`.
   Because `K_e >= 0`, `(-L_e - s)^{-1} = (nu - s - K_e)^{-1} >= (nu - s)^{-1}` strictly improves on `G_s`! In my quick test at **`s = 9.0`**, `min eig(G_Schur - K_o)` stayed **strictly positive all the way down to `k = 12.0` (`+0.233`)**, whereas dropping `K_e` gave `-1.911` (and failed until `k > 16`). Note that for `s in [g_e, nu_0)` (where `-L_e - s` picks up one negative eigenvalue), switch back to `K < G_s` (for `k_c <= 20`) or track a rank-1 Sylvester/inertia update.
