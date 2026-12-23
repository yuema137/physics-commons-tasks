# Request 3 — Independent Exact Verification of `cert/certificate.json`

Date: 2026-12-22.
Script: `partner/verify_cert_independent.py` (stdlib only: `json`, `fractions.Fraction`, `time`; does **not** import `cert/exact.py` or `cert/verify.py`).

| Item | Check | Result |
|---|---|---|
| (a) | Exact $f_{h,h'}$ table ($p=131/200$, $K=10$) and $0 \le \hat\phi_{h,h'} - (1-f_{h,h'}) < 10^{-12}$ | **PASS** |
| (b) | Exact quadratic extraction ($X = [0, r]$) and $a_1,\dots,a_{45}$ from defining identity | **PASS** |
| (c) | Independent left-to-right DP: $\overline{N}_n \le G_n$ for all $n=1,\dots,40$ | **PASS** |
| (d) | $a_n > a_{n+1} > 0$ ($n\le 44$), $P$ sign/domination/$P(1)>0$, $Y(1)<2r$ | **PASS** |
| (e) | Tail recurrence & induction lemma (mathematical audit) | **PASS** (minor $D\ge 2$ note) |

---

## (a) Exact $f_{h,h'}$ table — **PASS**

Recomputed independently with exact integer DP (`D = 200^2 = 40000`, `C = (40000, 13800, 4761)`) in **0.07 s**:
- Symmetry: `symmetry(f) = True`, `symmetry(phi_hat) = True`.
- `min_{h,h'} (phi_hat - (1 - f)) = 0.000000e+00` ($\ge 0$).
- `max_{h,h'} (phi_hat - (1 - f)) = 9.617820e-13` ($< 10^{-12}$).
- Exact 15-digit rounded values:
  - $1 - f_{10,10} = 0.673098847716788$ (`phi_hat = 0.673098847717000`)
  - $1 - f_{1,1} = 0.880975000000000$ (`phi_hat = 0.880975000000000`)
  - $1 - f_{3,7} = 0.735430818054389$ (`phi_hat = 0.735430818055000`)

## (b) Quadratic extraction and $a_1,\dots,a_{45}$ — **PASS**

With $r = \hat\phi_{10,10} = 673098847717/10^{12}$ and the five `hats` polynomials (`J, K, Lam, Lam0, Gam`), expanding
$$G(m - re - K) = \frac{1}{m}\bigl[\Lambda(mL - KL + eJ) + \Lambda_0(m - re - K)\bigr] + (\Gamma + L)(rL + J)$$
in $U$ yields $X U^2 - Y U + Z = 0$ with:
- `X == [0, r]` (exact polynomial equality).
- $\deg Y = 19$, $\deg Z = 27$, $Y_0 = 1$, $Z_0 = w = 4761/17161$.
- Sample coefficients from formal solution with $U_0 = w$:
  - $a_1 = 0.277431385117$
  - $a_2 = 0.076968173448$
  - $a_{10} = 0.006365342363$
  - $a_{44} = 6.101483788105\times 10^{-4}$
  - $a_{45} = 5.879696783226\times 10^{-4}$

## (c) Left-to-right DP check $\overline{N}_n \le G_n$ ($n=1,\dots,40$) — **PASS**

Using the capped symmetric table $\hat\phi(\min(h,10),\min(h',10))$ and the left-to-right DP
$$S_d = p^2\Bigl(L_d + \sum_{h=1}^{d-1} e_h\,\hat\phi(h, d-h)\,S_{d-h}\Bigr), \qquad \overline{N}_n = \sum_{d=1}^{n-1} L_{n-d}\,\hat\phi(n-d, d)\,S_d,$$
we verified exact inequality $\overline{N}_n \le G_n = p^2 a_{n+1} - s^2 a_n$ for **all $n = 1,\dots,40$**:
- $n=1$: $\overline{N}_1 = 0$, $G_1 = 0$ (exact equality).
- $\min_{2 \le n \le 40} (G_n - \overline{N}_n)/G_n = \mathbf{9.297419921737\times 10^{-10}}$ (attained at $n = 40$).
- Spot values of $(G_n - \overline{N}_n)/G_n$: $n=2$: `1.961254264399e-09`; $n=10$: `2.165917957510e-09`; $n=20$: `1.098901763543e-09`; $n=40$: `9.297419921737e-10`.

## (d) Monotonicity and polynomial $P = Y^2 - 4rzZ$ — **PASS**

All exact rational checks pass:
- $a_n > a_{n+1} > 0$ for all $1 \le n \le 44$: `True`.
- $\deg P = 38$.
- $P(0) = 1$: `True`.
- $P_1 = -1.024402045722130 < 0$: `True`.
- $\min_{2 \le i \le 38} P_i = 2.844666\times 10^{-27} \ge 0$: `True`.
- $-P_1 - \sum_{i=2}^{38} i P_i = 0.941214120836061 > 0$: `True`.
- $P(1) = \mathbf{0.002997566375296} > 0$: `True`.
- $Y(1) = 0.830438109028536 < 2r = 1.346197695434000$: `True`.
- $1 - Y(1)/(2r) = \mathbf{0.383123212998213}$.

*(Additional reference for (e): $c_1 = -P_1 = 1.024402045722$, $\sum_{i=2}^{38} 2^{i-1} c_i = 0.271837542991$; at $n_0 = \lceil 3D/2\rceil = 57$, $(1 - 3/(2n_0))c_1 - \sum_{i=2}^{38} 2^{i-1} c_i = 0.725606554160 \ge 1/2$.)*

## (e) Audit of the tail recurrence and induction lemma — **PASS**

### 1. Recurrence (exact for all $n > D$)
Write $P(z) = 1 - c_1 z + \sum_{i=2}^D c_i z^i$ and $S(z) = \sqrt{P(z)} = 1 - \sum_{k\ge 1} b_k z^k$, so $P'(z) = -c_1 + \sum_{i=2}^D i c_i z^{i-1}$ and $S'(z) = -\sum_{k\ge 1} k b_k z^{k-1}$. Differentiating $S^2 = P$ and multiplying by $S$ gives $2 P S' = P' S$. For any $n > D$, we have $n - 1 \ge D > \deg P'$, so $[z^{n-1}] P'(z) = 0$ and $n - i \ge 1$ for all $1 \le i \le D$. Equating $[z^{n-1}]$ of both sides:
- LHS: $-2n b_n + 2(n-1) c_1 b_{n-1} - 2\sum_{i=2}^D (n-i) c_i b_{n-i}$.
- RHS: $c_1 b_{n-1} - \sum_{i=2}^D i c_i b_{n-i}$.

Solving for $b_n$ and setting $t = 3/(2n)$:
$$b_n = \frac{2n-3}{2n} c_1 b_{n-1} - \sum_{i=2}^D \frac{2n-3i}{2n} c_i b_{n-i} = (1-t) c_1 b_{n-1} - \sum_{i=2}^D (1-it) c_i b_{n-i}.$$
**Exact; no missing term or off-by-one.**

### 2. Induction step (sound; one trivial edge-case note)
Hypotheses: $c_i \ge 0$ ($i \ge 2$), $c_1 > \sum_{i=2}^D i c_i$ (which also implies $c_1 > 0$), $P(1) = 1 - c_1 + \sum_{i=2}^D c_i > 0$, $n_0 \ge 3D/2$, $(1 - 3/(2n_0)) c_1 - \sum_{i=2}^D c_i 2^{i-1} \ge 1/2$, and $0 < b_k \le b_{k-1} \le 2 b_k$ for $n_0 - D + 1 \le k \le n_0 - 1$.

- **Minor edge case ($D \ge 2$):** If $D = 1$, the base range $[n_0 - D + 1, n_0 - 1] = [n_0, n_0 - 1]$ is empty, so $b_{n_0 - 1} > 0$ would need to be stated explicitly. (For all $D \ge 2$, the range has $D - 1 \ge 1$ entries, giving $b_{n_0 - 1} > 0$.) Also $n_0 \ge 3D/2 > D$ ensures the recurrence applies at every $n \ge n_0$.
- **Inductive hypothesis at $n \ge n_0$:** $0 < b_k \le b_{k-1} \le 2 b_k$ for $n - D + 1 \le k \le n - 1$. Multiplying these $i - 1$ inequalities gives
  $$b_{n-1} \le b_{n-i} \le 2^{i-1} b_{n-1} \qquad (2 \le i \le D), \qquad b_{n-1} > 0.$$
  (At $i = D$, the index $n - D$ appears as $k - 1$ for $k = n - D + 1$, so all indices are inside the base window.)
- **Range of $t$:** Since $n \ge n_0 \ge 3D/2$, we have $0 < t = 3/(2n) \le 3/(2n_0) \le 1/D$, hence $0 \le 1 - it \le 1$ for every $1 \le i \le D$.
- **Lower bound:** Using $c_i \ge 0$, $0 \le 1 - it \le 1$, $b_{n-i}/b_{n-1} \le 2^{i-1}$, $t \le 3/(2n_0)$, and $c_1 > 0$:
  $$\frac{b_n}{b_{n-1}} \ge (1 - t) c_1 - \sum_{i=2}^D c_i 2^{i-1} \ge \left(1 - \frac{3}{2n_0}\right) c_1 - \sum_{i=2}^D c_i 2^{i-1} \ge \frac{1}{2}.$$
  Hence $b_n \ge b_{n-1}/2 > 0$, i.e. $0 < b_n$ and $b_{n-1} \le 2 b_n$.
- **Upper bound:** Using $c_i \ge 0$, $1 - it \ge 0$, and $b_{n-i}/b_{n-1} \ge 1$:
  $$\frac{b_n}{b_{n-1}} \le (1 - t) c_1 - \sum_{i=2}^D (1 - it) c_i = \Bigl(c_1 - \sum_{i=2}^D c_i\Bigr) - t\Bigl(c_1 - \sum_{i=2}^D i c_i\Bigr) < c_1 - \sum_{i=2}^D c_i = 1 - P(1).$$
  The strict inequality uses $t > 0$ and $c_1 - \sum_{i=2}^D i c_i > 0$. Since $P(1) > 0$, $1 - P(1) < 1$, so $b_n < b_{n-1}$ as well. (And $1/2 \le b_n/b_{n-1} < 1 - P(1)$ automatically forces $P(1) < 1/2$.)
- **Propagation:** Combining $0 < b_n < b_{n-1} \le 2 b_n$ with the hypothesis for $n - D + 2 \le k \le n - 1$ establishes the hypothesis for $n + 1$.

**Verdict:** No gap and no counterexample (with the trivial requirement $D \ge 2$ so the base window is nonempty). Note that for the actual certificate ($D = 38$), $n_0 = 57$ uses base window $b_{20},\dots,b_{56}$ (not just $b_1,\dots,b_{46}$).
