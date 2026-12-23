# Independent Audit of PC-090621 Certificate (`cert_d1_k38.npz`, `SOLUTION.md`, `schur/`)

**Overall verdict: FAIL AS STORED — one real, live wraparound bug found in `ktab.py` / `ivl.py` invalidates 2 of 40,302,242 entries of `tab_d1_0_3.npz` (`Abar[0, 66]` and `Abar[0, 67]` are `9.634e-322` instead of `>= 0.0964`, off by `10^320x`).** All mathematics in Lemmas 4–10 and Proposition 11 is **SOUND**. The impact of the 2 bad entries on `cert_d1_k38.npz` row `ix = 0` is tiny (`<= +2.13e-4` against `q[0] = 0.4855` and true ratio `0.0955`), so fixing the bug and regenerating `tab_d1` (or patching those two entries) should easily keep `k = 38` certified below `0.955`.

---

## (1) Adversarial Audit of `SOLUTION.md` Lemmas 4–10, Proposition 11, and Code

- **Lemma 4 (criterion): SOUND.**
  - For fixed `s in [0, nu_0)`, `|N_s| >= nu_0 - s > 0`, `h in D(B_k)` gives `nu h in L^2` (since `K` is bounded and `|(nu + i k xi_z) h|^2 = |nu h|^2 + k^2 |xi_z h|^2`), `K h = N_s h != 0`, `w_s <= 1/(nu_0 - s)` is bounded positive, and `||w_s^{1/2} K^{1/2}||^2 = ||w_s^{1/2} K w_s^{1/2}||` holds strictly.
- **Lemma 5 (sector reduction & Schur test): SOUND.**
  - Symmetry of `K^(1)`, `w_s`, and `z -> -z` parity invariance hold; `P = w_s^{1/2} q > 0` gives the standard weighted Schur bound on `S`.
- **Lemma 6 (`nu` monotonicity & quadratic bound): SOUND.**
  - Re-differentiated directly: `nu'(r) = (2 pi/r^2) phi(r)` with `phi'(r) = 2 r erf(r/sqrt 2) >= 0`, `erf(x) <= 2x/sqrt(pi)` gives `phi(r) <= (2/3) sqrt(2/pi) r^3`, hence `d nu/d(r^2) <= nu_0/6`, and `nu(sqrt(rho^2+z^2)) - nu(rho) <= (nu_0/6) z^2`.
- **(a) Lemma 7 (weight envelopes & `U` near `z = 0`): SOUND.**
  - `t -> t/(t^2 + b^2)` increases on `[0, b]` and decreases on `[b, inf)`, so piecewise bounds (a)–(c) are exact on `[z_1, z_2]` when `z_A <= a_lo/k` and `z_B >= a_hi/k`.
  - Bound (d): for `z_1 = 0`, any `rho >= 0`, any `s in [0, nu_0)`, `a_0 = nu(rho) - s > 0` (by Lemma 6(i)). On `[0, min(z_2, a_0/k)]`, `k z <= a_0 <= a(z)` so `w_s <= a_0/(a_0^2 + k^2 z^2)`, integral `<= (1/k) arctan(1) = pi/(4k)`. On `[a_0/k, z_2]`, `w_s <= a/(k^2 z^2) <= (a_0 + (nu_0/6) z^2)/(k^2 z^2)`, integral `<= 1/k + (nu_0/6) z_2/k^2`. Exact.
  - Checked `weights.py` (`omega_sub`, `cell_weights`): handles `alo <= 0` with `z1 == 0` via `U` alone, handles `sb = arb_hi(NU0) >= nu_0`, and handles `sigma` layer-cake summation outward safely.
- **(b) Lemma 8 (`k_2` box bounds via `G(t, D) = t/8 + D^2/(8t)`): MATH SOUND; LIVE CODE BUG IN `ktab.py` / `ivl.py`!**
  - **Math:** `G` is increasing in `D >= 0` and convex in `t > 0` with minimum `D/4` at `t = D`. Case split for `E_min` (`A >= D_lo`, `B <= D_lo`, straddling) and `E_max = max(G(A, D_hi), G(B, D_hi))` is exact. Interval multiplication for `cos >= 0` (`cl >= 0`) and `cos <= 0` (`ch <= 0`) in `ktab.py` lines 121–127 is exact. `near` (`A < tau^2`) forms a contiguous prefix `0 .. m_ij - 1` because `s_lo[m]` is nondecreasing and `P4lo >= 0`.
  - **REAL BUG (found by spot-check (2)(iii)):** In `ktab.py` line 95:
    ```python
    e1hi = exp_neg(dn(dn(xr2lo + r2y_lo[None, :])/4.0))[1]
    ```
    There is **no `np.maximum(..., 0.0)` clamp**, and `ivl.exp_neg(t)` does **not** enforce its docstring precondition `t >= 0`!
    Whenever `xr2lo == 0` AND `r2y_lo == 0` (uniquely the 2 pairs `(ix=0, jy=66)` and `(ix=0, jy=67)`, i.e. `[0,0.1]x[0,0.1]` vs `[0,0.1]x[-0.1,0.1]`):
    1. `dn(dn(0.0)/4.0) = -4.9406564584124654e-324` (`-1` subnormal ULP).
    2. `j = int(np.floor(t * 64.0)) = -1`.
    3. `_U[-1]` **wraps around in Python/NumPy** to the last entry `_U[J] = exp(-740) = 4.2e-322`!
    4. That shrinks `e1hi` by `~10^321x`, yielding **`Abar[0, 66] = Abar[0, 67] = 9.63428009e-322` (`195` subnormal ULPs)**, whereas true `max |K^(1)_reg|` on `(0, 67)` is **`>= 9.635611e-02`**!
    - **Check of all other `exp_neg` and `dn` sites:** `ktab.py` line 113 (`Emin`) clamps `np.maximum(Emin, 0.0)`; line 117 (`Emax`) guards `A > 0`; line 96 (`e1low`) uses `up`; lines 85, 87, 89, 92, 93, 104 all clamp with `np.maximum(..., 0.0)`. So **only those 2 entries** in the 40,302,242-entry `d1` table are affected.
    - **Fix:** clamp `np.maximum(dn(...), 0.0)` at `ktab.py:95` **and** add `assert np.all(t >= 0)` (or clamp) in `ivl.exp_neg`.
  - **Other code/doc nits:**
    - `tab_d1_{0,1,2}_3.npz` are **`float64`**, mtime `21:16:46–48`, **10 min older than `ktab.py`** (`21:26:15`), contradicting `SOLUTION.md`'s statement that `ktab.py` saves `float32` rounded up.
    - `ivl.arb_lo`/`arb_hi`: `float(x.rad())` is rounded to nearest, not up (harmless at 80-bit Arb precision because of `2*r + |m|*2^-52`, though `x.upper()/x.lower()` is cleaner).
    - Message/shape mismatch: your message stated `q [31 x 1497]`, while `cert_d1_k38.npz` actually has `q [31 x 4489]` (`67 * 67`), `om [31 x 67 x 67]`, `sg [31 x 67 x 67]`.
    - `check.py` line 86 forms `A = Abar * omy + Sfac * sgy` in round-to-nearest `float64`; `SLACK = 1 + 1e-9` still covers this plus the `2994`-term nonnegative dot product (`< 1e-12` total), but `SOLUTION.md` should note `SLACK` covers `A` formation as well as the sums.
- **(c) Lemma 9 (near part): SOUND.**
  - `|2 int_0^{phi*} k_2 cos(phi) dphi| <= int_{-phi*}^{phi*} k_2 dphi`; `k_2 <= C_2/|xi_perp - eta_perp|`; planar rearrangement `int_A d^2 y/|y - x| <= int_{B(x, R_A)} = 2 pi R_A = 2 sqrt(pi |A|)`; annular sector area `2 phi* alpha_n`; layer-cake summation by parts with `f_(1) >= ... >= f_(last) >= 0` gives `C_2 2 sqrt(2 pi phi*) sigma_j`. `Sfac[mnear]` indexes `phi_hi[mnear] >= nodes[mnear]` properly (`0` when `mnear = 0`).
- **(d) Lemma 10 & Proposition 11 row (II) (exterior): SOUND.**
  - Re-derived every constant: (a) `4 pi C_2 * 4 e^{-d^2/8} = 16 pi C_2 e^{-d^2/8}`; (b) `(pi/|xi|) sqrt(8 pi) * 4 C_2 = 4 pi sqrt(8 pi) C_2/|xi|`; (c) `I_1 = 4 pi int_R^inf r^3 e^{-r^2/4} dr = 8 pi (R^2 + 4) e^{-R^2/4}`, `I_0 = I_1/R`, full-space `(4 pi)^{3/2}` and `32 pi`; (d) `u >= g`, `Delta = g(|xi|+|eta|) >= g u` gives `C_2 e^{-g^2/4}/g`; (e) `w_s <= 1/(nu(|eta|) - nu_0)`.
  - Monotonicity for `|xi| >= R = 10 >= sqrt 2`: `d/dr[r e^{-r^2/4}] = (1 - r^2/2) e^{-r^2/4} <= 0` for `r >= sqrt 2`; `d/dr[(r + R_c') e^{-r^2/4}] = [1 - (r/2)(r + R_c')] e^{-r^2/4} <= 0` for `r >= sqrt 2`; `e^{-g^2/4}/g` decreases for all `g > 0`.
  - Code match in `check.py` lines 63–80, 106–108 (`d_i`, `WE`, `Cinf`, `I0`, `I1`, `T`, `core`, `Rcp`, `qO`, `outfac`, `corefac`, `2*PI`) matches Proposition 11 exactly.
- **(e) Does Proposition 11 imply (5.1) for a.e. `x in Pi` and all `s in [s_a, s_b] cap [0, nu_0)`? YES (once `Abar[0, 66..67]` is fixed).**
  - Boxes cover `[0, R] x [0, R]` up to measure-zero edges; `E` covers `rho > R` or `|z| > R` (hence `|xi| > R`); `z -> -z` symmetry covers `z < 0`; `s_intervals(24)` covers `[0, nu_0]` (`pts[-1] = arb_hi(W.NU0)`).
- *(Minor Lemma 3 doc nit: Fubini applies in `(xi, eta)` at fixed `p` before integrating `p`, because `|p|^{-4}` diverges at `0` if split.)*

---

## (2) Independent Floating-Point Recomputations

Script: `independent/audit_pc090621_cert.py` (single core, no imports from `schur/`).

### (i) Normalization: `int K^(1)(x, y) f_0(y) dm(y) == nu(|x|) f_0(x)`
| `x = (rho, z)` | LHS | RHS | relerr |
|---|---|---|---|
| `(0.7, 0.3)` | `6.64175321` | `6.64175188` | `2.01e-7` |
| `(1.5, 0.8)` | `10.39859318` | `10.39859103` | `2.06e-7` |
| `(2.2, 0.0)` | `10.93017941` | `10.93018052` | `1.02e-7` |
**Verdict: PASS.**

### (ii) True `I(x, s) / q(x)` at `k = 38`, worst interval `idx = 24` (`s in [9.5265130985, 9.7765130985]`, certified `theta = 0.954730`)
Verified `cert_d1_k38.npz` matches `check_d1_k38.json` exactly on `idx = 24`.
| `x = (rho, z)` | `q(x)` | `I/q` at `[s_a, mid, s_b]` | slack vs `0.95473` |
|---|---|---|---|
| `(0.05, 0.05)` | `0.48546` | `[0.0937, 0.0946, 0.0955]` | `+0.8593` |
| `(0.55, 0.02)` | `0.80046` | `[0.4611, 0.4659, 0.4707]` | `+0.4840` |
| `(1.05, 0.02)` | `0.99746` | `[0.5009, 0.5046, 0.5085]` | `+0.4463` |
| `(1.55, 0.02)` | `0.93806` | `[0.5105, 0.5134, 0.5162]` | `+0.4385` |
| `(1.85, 0.15)` | `0.79615` | `[0.5190, 0.5213, 0.5236]` | `+0.4311` |
| `(2.55, 0.05)` | `0.49156` | `[0.4998, 0.5014, 0.5031]` | `+0.4516` |
| `(1.25, 1.25)` | `0.36165` | `[0.6239, 0.6261, 0.6284]` | `+0.3263` |
| `(4.50, 0.05)` | `0.04518` | `[0.3449, 0.3455, 0.3461]` | `+0.6086` |
Max sampled `I/q = 0.62842 < 0.95473`. **Verdict: PASS** (true slack `~0.33–0.86`, consistent with Schur overestimation `~1.5x`).

### (iii) Spot-check of 8 entries of `tab_d1_{0,1,2}_3.npz` (`Abar >= sup |K^(1)_reg|`)
| `(ix, jy)` | `mnear` | `phi*` | `max_sample` | `Abar` | ratio | Verdict |
|---|---|---|---|---|---|---|
| `(0, 67)` | `44` | `3.1416` | `9.6356e-02` | **`9.6343e-322`** | **`inf`** | **FAIL (bug above!)** |
| `(1122, 2261)` | `19` | `7.1748e-2` | `4.3322e+00` | `5.1962e+00` | `0.8337` | OK |
| `(1122, 2262)` | `19` | `7.1748e-2` | `3.0121e+00` | `5.2540e+00` | `0.5733` | OK |
| `(1122, 2264)` | `0` | `0` | `1.1405e-01` | `3.7240e-01` | `0.3063` | OK |
| `(1122, 2395)` | `19` | `7.1748e-2` | `4.1380e+00` | `5.0472e+00` | `0.8199` | OK |
| `(100, 1000)` | `0` | `0` | `5.0641e-03` | `6.7675e-02` | `0.0748` | OK |
| `(500, 2000)` | `0` | `0` | `1.3412e-07` | `7.6082e-07` | `0.1763` | OK |
| `(1200, 2500)` | `0` | `0` | `8.1415e-09` | `2.4349e-08` | `0.3344` | OK |
Full scan of all `40,302,242` entries confirms `(ix=0, jy=66)` and `(ix=0, jy=67)` are the **only** two entries with `Abar < 1e-300` and `mnear > 0` (both `9.63428009e-322`, `0x0.00000000000c3p-1022`). True upper bound on `|K^(1)_reg|` there is `<= 4 C_1 sqrt(0.08) = 0.4514`, adding at most `+2.13e-4` to row `ix = 0`.

### (iv) Spot-check of 6 entries of `om` (`om[n, ir, iz] >= sup_s int_cell w_s dm`)
| `(n, ir, iz)` | `s` interval | cell | `max_true` | `om` | ratio | Verdict |
|---|---|---|---|---|---|---|
| `(0, 0, 0)` | `[0.000, 0.397]` | `[0,0.1]x[0,0.1]` | `4.9393e-05` | `4.9419e-05` | `0.9995` | OK |
| `(30, 0, 0)` | `[10.019, 10.027]` | `[0,0.1]x[0,0.1]` | `2.0697e-04` | `2.9212e-04` | `0.7085` | OK |
| `(24, 10, 0)` | `[9.527, 9.777]` | `[1.0,1.1]x[0,0.1]` | `3.0020e-03` | `3.0570e-03` | `0.9820` | OK |
| `(24, 15, 0)` | `[9.527, 9.777]` | `[1.5,1.6]x[0,0.1]` | `3.1736e-03` | `3.2020e-03` | `0.9911` | OK |
| `(24, 15, 5)` | `[9.527, 9.777]` | `[1.5,1.6]x[0.5,0.6]` | `1.5399e-04` | `1.5615e-04` | `0.9862` | OK |
| `(30, 45, 20)` | `[10.019, 10.027]` | `[5.0,5.2]x[2.0,2.1]` | `3.8930e-04` | `3.9135e-04` | `0.9947` | OK |
**Verdict: PASS.**

---

## (3) Independent `mu`-exact Estimate of `||w_s^{1/2} K w_s^{1/2}||_S` (`s = nu_0 - 0.001`, `L_max = 12`)

| `k` | `18` | `20` | `30` | `38` | `40` |
|---|---|---|---|---|---|
| top eig | `1.01049` | `0.93066` | `0.66877` | **`0.54674`** | `0.52295` |

Matches your `~0.55` estimate at `k = 38`: far inside the valid range (`k ~ 18.2` crossing).
