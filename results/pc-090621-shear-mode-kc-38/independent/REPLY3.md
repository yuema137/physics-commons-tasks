# Re-Audit of Regenerated PC-090621 Certificate (`d1`, `k = 38`)

Script: `independent/reaudit_pc090621_d1_k38.py` (zero imports from `schur/`, single core, read-only).

---

## (1) Provenance, Hashes, and Residual Code Audit

- **Mtimes (all verified locally):**
  - Sources: `grids.py` (`21:26:15`), `weights.py` (`21:29:19`), `check.py` (`21:33:18`), `ivl.py` (`21:59:23`), `ktab.py` (`21:59:23`).
  - Tables (`float32`, ~67 MB each): `tab_d1_0_3.npz` (`22:41:47`), `tab_d1_1_3.npz` (`22:50:39`), `tab_d1_2_3.npz` (`23:01:35`).
  - Certificate: `cert_d1_k38.npz`, `check_d1_k38.json`, `check_d1_k38.log` (`23:07:00`).
  - **All sources strictly precede all tables and the certificate.**
- **SHA-256 (`shasum -a 256 -c SHA256SUMS_d1_k38.txt`):** all 9 files (`tab_d1_{0,1,2}_3.npz`, `cert_d1_k38.npz`, `ivl.py`, `ktab.py`, `weights.py`, `check.py`, `grids.py`) returned **OK**.
- **Completeness of fix & scan for similar pitfalls:**
  - `ivl.exp_neg(t)`: now checks `if not np.all(t >= 0): raise ValueError(...)`, which rejects both negative values and NaNs. `j = floor(tc * 64).astype(int64)` lies strictly in `[0, 47360]` (`TMAX = 740.0`).
  - `ktab.py:98`: now clamps `np.maximum(dn(dn(xr2lo + r2y_lo[None, :])/4.0), 0.0)` before `exp_neg`.
  - **Remaining `dn()`-of-zero sites (all safe, minor hygiene notes only):**
    - `ktab.py:75`: `r2y_lo = dn(dn(Rlo*Rlo) + dn(Zalo*Zalo))` can be `-4.94e-324` when `Rlo == Zalo == 0`; every consumer (`Dlo:95`, `e1hi:98`) clamps to `>= 0`, and `Dhi:96` subtracts it (conservative `+4.94e-324`).
    - `ktab.py:60`: `gfun_lo(As, Dlo)` can be slightly negative if `Dlo == 0`, caught by `Emin = np.maximum(Emin, 0.0)` at `ktab.py:112`.
    - `check.py:63`: `d_i = np.minimum(dn(R0 - Rhi[xs]), dn(R0 - Zhi[xs]))` is `-4.94e-324` on the outer boundary, then squared in `(-arb(float(d_i[i]))**2/8).exp()` -> `+2.44e-647`, invisible at 80-bit Arb precision (`~3e-648` relative difference; worth clamping `np.maximum(..., 0.0)` purely for tidiness).
  - **`sqrt` of negative:** safe (`As >= A` guarded to `1.0` when `A == 0`; `B > 0`; `A >= 0`; `weights.py:93` `cum > 0`).
  - **`uint8` overflow of `mnear`:** `M = 32 + 12 = 44 <= 255` (for `e1`: `60 <= 255`). Safe (add `assert M <= 255` if scaling further).
  - **`float32` conversion (`ktab.py:138`):** `A32 = np.nextafter(Abar.astype(np.float32), np.float32(np.inf))`, explicitly asserted `A32.astype(np.float64) >= Abar`. Confirmed `float32` in all three new `.npz` files.
  - **Other tiny nits (unchanged, non-blocking):** `ivl.arb_lo/hi` converts `x.rad()` rounded to nearest rather than up (safe at 80-bit Arb precision due to `2*r + |m|*2^-52`); `SOLUTION.md` should note `SLACK = 1 + 1e-9` covers round-to-nearest formation of `A` in `check.py:86` as well as the nonnegative dot products (combined error `< 1e-12`).

---

## (2) Formerly Broken Entries `Abar[0, 66]` and `Abar[0, 67]`

400 random interior samples + all 16 extreme corner pairs per entry (`mnear = 44`, `phi* = pi`, `K^(1)_reg = -2 int_0^pi k_1 cos(phi) dphi`):

| Entry | `x`-box | `y`-cell | `Abar` | `max_sample` | `max_sample / Abar` | Worst sample `(x)-(y)` | Verdict |
|---|---|---|---|---|---|---|---|
| `(0, 66)` | `[0,0.1]x[0,0.1]` | `[0,0.1]x[-0.1,0]` | `0.234349` | `0.105854` | `0.4517` | `(0.100,0.000)-(0.100,0.000)` | **PASS** |
| `(0, 67)` | `[0,0.1]x[0,0.1]` | `[0,0.1]x[0,0.1]` | `0.189216` | `0.105854` | `0.5594` | `(0.100,0.000)-(0.100,0.000)` | **PASS** |

---

## (3) Full Scan and Sampled `|K^(1)_reg| / Abar` Check

- **Full scan of all `40,302,242` entries (`4489 x 8978`):**
  - `part 0` (`1497 x 8978`, `float32`): `nonfinite=0, neg=0, zero=0, f32_subnormal=0, min=3.422e-28, max=30.61, max_mnear=44`.
  - `part 1` (`1496 x 8978`, `float32`): `nonfinite=0, neg=0, zero=0, f32_subnormal=0, min=4.169e-28, max=30.71, max_mnear=44`.
  - `part 2` (`1496 x 8978`, `float32`): `nonfinite=0, neg=0, zero=0, f32_subnormal=0, min=5.076e-28, max=30.71, max_mnear=44`.
  - `mnear == 44` count: `1102`; `min = 5.993105e-22`, `max = 0.310828`.
- **Sampled box-center lower-bound check (`3,224` pairs total, 0 violations):**
  - `global` (`n = 1500`): worst ratio `0.8043` (`ix=1755, jy=3817, mnear=0, val=9.0024e-1, Abar=1.1192`).
  - `neigh` within ±3 cells (`n = 1500`): worst ratio **`0.8480`** (`ix=2105, jy=4249, mnear=16, val=2.8180, Abar=3.3233`).
  - `origin` axis-touching (`rho<=0.4, z<=0.4`, `n = 224`): worst ratio `0.6109` (`ix=67, jy=201, mnear=31, val=10.139, Abar=16.597`).
  - **Overall worst ratio: `0.8480`, violations: `0`.**

---

## (4) Independent Recomputation of Proposition 11 (I) and (II)

All `4,489` `x`-boxes and the exterior row `(II)` rebuilt independently from `tab_d1_{0,1,2}_3.npz` and `cert_d1_k38.npz`. Note: `12` cells satisfy `sqrt(Rlo^2 + Zalo^2) == 5.0` exactly; because `check.py` uses `arb_lo(5.0) < 5.0`, it includes those 12 boundary cells in `core` (`ncore = 3604`, `Rcp = 5.2202`, strictly valid and conservative since `core` contains `{|eta| < 5.0}`). Matching that exact `core` set gives:

| `idx` | `s` interval | `theta_int` indep | `theta_int` json | diff | `theta_ext` indep | `theta_ext` json | diff |
|---|---|---|---|---|---|---|---|
| `0` | `[0.0000, 0.3969]` | `0.6970701966` | `0.6970701980` | `-1.39e-9` | `0.6970485828` | `0.6970485843` | `-1.44e-9` |
| `24` | `[9.5265, 9.7765]` | **`0.9547296823`** | `0.9547296842` | `-1.91e-9` | **`0.9547120169`** | `0.9547120190` | `-2.10e-9` |
| `30` | `[10.0187, 10.0265]` | `0.9514904175` | `0.9514904195` | `-1.90e-9` | `0.9514730904` | `0.9514730925` | `-2.09e-9` |

Every difference is `-1.4e-9` to `-2.1e-9`, matching the two `SLACK = 1 + 1e-9` factors in `check.py`. (Even with strict `< 5.0`, `ncore = 3592`, `theta_ext` stays `< 0.959` at `idx = 24`.)

---

## (5) Final Verdict

**Yes** — "B_38 has no eigenvalue in (-nu_0, 0] in S, hence k_c <= 38" is rigorously established by `SOLUTION.md` plus the regenerated `d1`/`k=38` certificate (subject only to the explicitly stated trust base: IEEE-754 binary64 arithmetic, Arb 80-bit ball arithmetic, unformalized Python implementation, and Higham's a-priori bound; and before submission, make the two trivial cleanups: clamp `d_i` at `check.py:63` / `r2y_lo` at `ktab.py:75` for tidiness and note in `SOLUTION.md` that `SLACK` covers `A` formation as well as the dot products).
