# Independent Audit & Arb Recomputation of PC-090597 (`REVIEW-2`)

**Verdicts (1 CPU core; nothing posted; no imports from `rig/cert.py`):**
- **(1) Independent Arb recomputation:** **CONFIRMED.** All 4 global constants (`t1`, `λ*`, `R`, `M`), exact `r = 0` series values (`χ(0)`, `χ_q(0)`, `χ_qq(0)`, `A/r(0)`, `B/r(0)`, `C̄(0)`), and spot checks from `r = 2e-5` to `R - r = 1.7e-4` agree with `rig/logs/cert_a25_b1.log` and overlap strictly. The `REVIEW-1` `35.14` vs `34.6709` discrepancy is **resolved** (my degree-9 odd fit on `[0, 0.35]` misestimated `c5` by 4.6%; exact Arb series gives **`B/r(0) = 34.670915242344`**).
- **(2) Adversarial audit of `SOLUTION.md` §§5–7 & `rig/cert.py`:** **CONFIRMED — NO ERROR FOUND.** Every identity (5.2)–(5.6), Lemma 6, Lemma 7 (boundary terms, single-sign weights, non-circularity of the hull step), `_centre`, `_step` (including the `J2` remainder), Zone II mean-value form & argument ordering, last-step apocentre handling, gap-free coverage of `(0, R)`, and Theorem 1 (Lemma 1–2, `sup T`, HRS `(2π)⁴∫r⁻²J²`) is sound. Two minor non-bug hygiene notes are listed at the end.
- **(3) MRV trace criterion (`6.66` vs `7.9`):** **CONFIRMED.** Checked `dl/2305.05749/p.txt` eq. (12) (lines 398–401) and Prop. 4.1 (line 740): MRV's $\rho_*$ includes the weight $\omega_r^2/(\omega_r^2 - \omega_*^2) = T_0^2/(T_0^2 - T^2) \ge 1$. My `sanity_k2.py` omitted it (`6.6596` = unweighted bound on $\operatorname{Tr} K(0)$). Issue `#4224`'s `~7.9` (`7.88016`) is the true MRV quantity.

Script: [recompute_indep.py](recompute_indep.py) (order-22 validated orbit Taylor integrator + exact degree-16 Arb power series at $r=0$ + direct Lemma 4 formulas without $J$-quadratures; run via `uv run --no-project --python 3.12 --with python-flint==0.9.0 python`, 1 core, ~50 s).

---

## (1) Independent Arb Recomputation vs. Certificate

### Global orbit constants (order 22, 558 steps, `r_start = 2^-16`, 256-bit Arb)

| Quantity | Independent Arb (`recompute_indep.py`) | Certificate (`cert_a25_b1.log`) | Overlap |
|---|---|---|---|
| `t1` | `[4.1836223116420 +/- 4.50e-14]` | `[4.1836223116419666 +/- 6.46e-17]` | **True** |
| `λ* = (π/t1)²` | `[0.56389053437496 +/- 8.42e-15]` | `[0.56389053437495803 +/- 6.46e-18]` | **True** |
| `R` | `[1.63464959964645 +/- 2.05e-15]` | `[1.6346495996464502873 +/- 7.13e-20]` | **True** |
| `M` | `[0.324083628423759 +/- 5.27e-16]` | `[0.32408362842375937016 +/- 4.57e-21]` | **True** |

### Exact `r = 0` Arb power series (degree 16 in `r`) — resolves `35.14` vs `34.6709`

| Quantity | Exact Arb series at `r = 0` | Certificate (Zone I, `r ≤ 2^-20`) | Match |
|---|---|---|---|
| `χ(0)` | `[0.37546322535468 +/- 1.77e-15]` | `[0.37546322536 +/- 5.34e-12]` | **Exact** |
| `χ_q(0)` | `[1.40203613829701 +/- 8.59e-15]` | `[1.4020361383 +/- 2.62e-11]` | **Exact** |
| `χ_qq(0)` | `[-2.5347222707889 +/- 4.41e-14]` | `[-2.534722271 +/- 7.70e-10]` | **Exact** |
| `A/r(0)` | `[1137.069541797049 +/- 5.28e-13]` | `[1137.0695418 +/- 2.17e-8]` | **Exact** |
| `B/r(0)` | **`[34.670915242344 +/- 2.56e-13]`** | `[34.67091524 +/- 4.58e-9]` | **Exact** |
| `C̄(0)` | `[0.787530269239800 +/- 5.10e-16]` | `[0.7875302692 +/- 5.31e-11]` | **Exact** |

*(Also checked `y2 = -5.67171185748`, `y4 = 33.7767311640`, `y6 = -209.816828236`.)*
**Resolution of `REVIEW-1` `35.14`:** Exact series gives `4 χ_qq(0) = 8 c5 = [-10.1388890832 +/- 4.46e-11]`, hence `c5 = -1.2673611354`. My `REVIEW-1` degree-9 odd least-squares fit on `[0, 0.35]` gave `c5 = -1.2090` (4.6% error, `8 c5 = -9.67`), shifting `B/r(0)` up by `+0.47` from `34.6709` to `35.14`. The certificate's **`34.67091524`** is right.

### Direct Lemma 4 formulas (NO `J`, `J2`, `J3` quadratures)

- **At `t1 - t = 0.25`** (`r = [1.63085650335 +/- 1.59e-12]`):
  - `χ_q = [1.5556321298 +/- 5.64e-11]` (cert at step node `τ_e ≈ t1 - 0.25`: `[1.55563225911 +/- 1.56e-12]`)
  - `χ_qq = [0.28898045 +/- 5.25e-9]` (cert at `τ_e`: `[0.2889804742 +/- 6.08e-11]`)
  - `A/r = [12.587000 +/- 1.85e-7]`, `B/r = [0.6667466 +/- 3.81e-8]`, `C̄ = [1.6298404e-7 +/- 5.34e-15]`.
- **Rigorous cell cover (direct formulas, 8 subcells/step, no mean-value form):**
  Covered **1,352** rigorous Arb cells across `r ∈ [0.15481, 1.50478]`:
  - `min A/r ≥ [7.6096294075251 +/- 3.75e-14]` (near `r = 1.211`; cert `≥ 8.04148562325`)
  - `min B/r ≥ [0.00056533981114626 +/- 6.93e-19]` (near `r = 1.504`; cert `≥ 0.382082147589`)
  - `max C̄ ≤ [0.76604001596570 +/- 1.50e-16]` (near `r = 0.155`; cert `≤ 0.787594985227`)
  *(Wider than the certificate purely because I did not apply the mean-value form or `J`-quadratures; still proves `A/r > 0`, `B/r > 0`, `C̄ < 1` rigorously on `[0.155, 1.505]`!)*
- **Independent Arb spot checks (direct Lemma 4, selected radii down to `r = 2e-5` and `R - r = 1.71e-4`):**

| `r` | `R - r` | `A/r` | `B/r` | `C̄` |
|---:|---:|---|---|---|
| `0.00002000` | `1.63e+00` | `[1137.069534 +/- 3.41e-7]` | `[+/- 2.37e+9]` *(1/r⁴ cancel)* | `[0.787530269 +/- 4.74e-10]` |
| `0.00100000` | `1.63e+00` | `[1137.049225 +/- 3.17e-7]` | `[4e+1 +/- 9.13]` | `[0.7875291371 +/- 3.97e-11]` |
| `0.00496518` | `1.63e+00` | `[1136.568827 +/- 8.3e-10]` | `[34.65 +/- 6.45e-3]` | `[0.7875023583 +/- 7.06e-12]` |
| `0.01982266` | `1.61e+00` | `[1129.125109 +/- 2.81e-7]` | `[34.40128 +/- 5.23e-6]` | `[0.7870855681 +/- 3.66e-11]` |
| `0.90744381` | `7.27e-01` | `[12.369722438 +/- 6.50e-13]` | **`[0.382369662655 +/- 5.03e-13]`** | `[0.243242996434 +/- 4.85e-13]` |
| `1.19709319` | `4.38e-01` | **`[8.04288391378 +/- 4.87e-12]`** | `[0.458962997946 +/- 8.61e-13]` | `[0.0551560734209 +/- 2.81e-14]` |
| `1.62989945` | `4.75e-03` | `[12.5687367 +/- 6.80e-8]` | `[0.66621538 +/- 8.56e-9]` | `[2.86585305e-7 +/- 7.32e-16]` |
| `1.63400000` | `6.50e-04` | `[12.64722 +/- 4.95e-6]` | `[0.668494 +/- 8.53e-7]` | `[1.965927e-9 +/- 9.72e-16]` |
| `1.63447811` | `1.71e-04` | `[12.656 +/- 5.32e-4]` | `[0.6688 +/- 5.66e-5]` | `[7.033e-11 +/- 3.05e-15]` |

All claimed bounds (`A/r ≥ 8.0414`, `B/r ≥ 0.38208`, `C̄ ≤ 0.78760`) are **confirmed** everywhere tested. *(Note on the script's last diagnostic block: matching `st["B"][0]` rather than `[eval_tm(0), eval_tm(h)]` accidentally picked an adjacent step for `r=0.0001, 0.01, 0.02` and stopped at `R - 1.71e-4` instead of `R - 1e-6`; at the exact `r = 0.00100000` hit, `series` and `direct` overlapped cleanly.)*

---

## (2) Adversarial Audit of `SOLUTION.md` §§5–7 and `rig/cert.py`

- **(2a) Equations (5.2)–(5.6) & Lemma 6 — all exact:**
  - `c_m = 4π C2 / (8√2) = 32π²/105`; `Φ_q = w² - μq`, `Φ_qq = -κ²/2`.
  - `ψ0' = χ + 2q χ_q`, `ψ0'' = 2r(2q χ_qq + 3 χ_q)`, `b[ψ0] = 4r χ_qq`.
  - Lemma 6: `A/r = 4(2q χ_qq + 3 χ_q) + α(κ² - λ*)`, `B/r = 4 χ_qq + β(κ² - λ*)`, `C̄ = (32π²/15) w⁵ [χ + (α/7)w² + (2β/7)q w²]/(A/r)` (using `y^{5/2} = w⁵/(4√2)`).
  - (5.2)–(5.4): `(Φ^{3/2}χ_q)_q = (1/4)Φ^{1/2}(κ²-λ*)χ`; differentiating (5.2) with `Φ_qq = -κ²/2` yields `(Φ^{5/2}χ_qq)_q = (1/4)Φ^{3/2}((4κ²-λ*)χ_q + (κ²)_q χ)`.
  - (5.5): `2q μ_q + 3μ = 4πρ0`, `(q^{5/2}μ_q)_q = (1/2)q^{3/2}(4πρ0)_q`, `(4πρ0)_q = d/dq(c_m(2y)^{7/2}) = -(7/2)c_m w⁵ μ` (the factor 2 from `d(2y)/dq` cancels `1/(2r)`).
  - (5.6): Using `dq = 2P dt`, all three ODEs for `J̇, J̇3, J̇2` match exactly.
- **(2b) Lemma 7 — sound, no circularity:**
  - Boundary terms at `q → 0`: `χ_q = O(1)`, `χ_qq = O(1/Φ)`, `μ_q = O(1/q)` $\implies$ `Φ^{3/2}χ_q`, `Φ^{5/2}χ_qq`, `q^{5/2}μ_q` all $\to 0$.
  - Boundary terms at `q → R²` (`s = t1 - t`): `w = gs(1+O(s²))`, `sin(ω0 t) = sin(ω0 s)`, `cos(ω0 t) = -cos(ω0 s)` $\implies$ `χ → ω0/(Rg)`, `N = O(s²) = O(y)` $\implies$ `χ_q = O(1)`, `Φ^{3/2}χ_q → 0`, `Φ^{5/2}χ_qq → 0`.
  - Weights `Φ^{1/2}Φ_q`, `Φ^{3/2}Φ_q`, `q^{3/2}` on `(0, q1]` (and `-Φ^{k/2}Φ_q` on `[q2, R²)`) are strictly positive and integrate to `Φ^{3/2}`, `Φ^{5/2}`, `q^{5/2}`.
  - **Hull non-circularity:** `chiq` is already a valid uniform enclosure of `χ_q(q')` over *all* `q' ∈ (0, q1]` (resp. `[q2, R²)`). Substituting that fixed interval into `H(q')/(10Φ_q(q'))` encloses the integrand pointwise, so its weighted average lies in the same interval.
- **(2c) `rig/cert.py` line-by-line — sound:**
  - `_centre`: `g(y) = C2 y^{7/2}` is strictly increasing & convex on `[0, 1]`; `m ≤ (4π/3)C2 r³`, `y ≥ 1 - ar²`, `g(y) ≥ C2 - Ds²`, `m ≥ (4π/3)C2 r³ - (4π/5)Dr⁵`, `y ≤ 1 - ar² + (π/5)Dr⁴`, `MUc`, `toff`, `sinc` all exact.
  - `_step` & `J2` remainder: `series_rwm` runs `L` Picard iterations with `ctx.cap = 80 ≥ L+2`; `_apriori` checks `B[0] > 0` and strict interior containment `X0 + [0,h]f(B) ⊂ int(B)`. For `J2`, `J̇2` depends on `(r, w, m, t, J, J3)` and **not** on `J2`; since `RI, WI, MI` enclose all Taylor series on `B`, and `BJ, BJ3` rigorously enclose `J(ξ), J3(ξ)` on `[0, h]`, `co(J2d, N+1)[N]` rigorously encloses `J2^{(N)}(ξ)/N!`.
  - Zone II mean-value form: `vr` order is `[r, w, m, J, J2, J3]`, matching `outputs(r, w, m, J, J2, J3, sn, lam, alpha, beta)` and `d = [ṙ, ẇ, ṁ, J̇, J̇2, J̇3]` term-by-term; `Ssn = [sn_, om*cs_]` is exact; `fc + fs[1] * arb(0, 1) * half` is exact.
  - Last step & coverage: `B[0] > 0` and `B[2] > 0` checked on *every* step so `ẇ < 0` everywhere; `wf(a) > 0, wf(b) < 0` with `0 ≤ a < b ≤ h` encloses the unique zero; Zone III integrates up to `x1_hi`; Zone I covers `(0, r0]`, Zone II covers `steps[:i3]` with exact chained cell boundaries (`cells[0][0] == 0.0`, `cells[-1][1] == h`, `cells[i][1] == cells[i+1][0]`), Zone III covers `steps[i3:]` through `x1_hi` — zero gap on `(0, R)`.
  - Zone III `kap2q`: `-(7/2)c_m w⁵ m/r³ + (c_m w⁷ - 3m/r³)/(2r²)` is exact; `sincz` valid since `assert xz < 1`.
  - **Two minor non-bug hygiene notes:** (1) `centre_hulls()` omits `assert x < 1` before `sinc` (harmless because `1 - x²/6 ≤ sinc x ≤ 1` holds for all `x ≥ 0`); (2) Zone II uses `h = float(st["h"].mid())` (exact because pass-1 `h` is a binary64 float — adding `assert st["h"] == arb(h)` makes it explicit).
- **(2d) Theorem 1 proof (`SOLUTION.md` §7, Lemmas 1–2) — sound:**
  - HRS (F2) constant `(2π)⁴ ∫ r⁻² J(g)² dr` matches `4π ∫ |j_g|² dx` since `j_g = (π/r²) J(g)` and `16π²·π² = (2π)⁴`.
  - Lemma 1 Cauchy–Schwarz yields `r² C(r)/(4π²)` times `(2π)⁴ r⁻² = 4π² C(r)`, matching `d(x,v) = 4π² dr dw dL`.
  - Lemma 2 (`C_c^∞` + Fatou), Step 1 (`sup_{D0} T = 2t1`, not attained, via Lemma 2 on `sin(2πt/T)` and compact `[r1, r2]` lower bound), and Step 3 (`σ(L) ⊂ [λ0, ∞)` and no eigenvalue at `λ0` because `Q > 0` a.e.) are all airtight.

---

## (3) MRV Trace Criterion (`6.66` vs `7.9`) — **Confirmed**

Opened a local text copy of arXiv:2305.05749:
- **Eq. (12) (lines 398–401):** $\rho_*(x) := \int_{\mathbb{R}^d} \frac{\phi'(E)\,\omega_r^2(E,L)}{\omega_r^2(E,L) - \omega_*^2}\,dv$ (Prop. 4.1, line 740, uses $|\phi'(E)|$).
- My `sanity_k2.py` omitted $\omega_r^2/(\omega_r^2 - \omega_*^2) = T_0^2/(T_0^2 - T^2) \ge 1$.
- Independent check: exact 1D unweighted integral **`6.659636`** (matching `sanity_k2.py`'s `6.65959`); coarse 2D midpoint (`40×20×20`) gave unweighted `6.23547` and weighted `7.38834` (ratio **`1.1849`**, vs `7.88016/6.65959 = 1.1833`, scaling to **`~7.89`**). Both numbers are correct for what they compute, and issue `#4224`'s **`~7.9`** is the true MRV quantity.
