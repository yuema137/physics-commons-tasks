# Request 4 — Hostile-Referee Audit of `SOLUTION.md` (Sections 1–9)

Date: 2026-12-22.
Independent script: `partner/check_lemma7.py` (exact `fractions.Fraction`, stdlib only; no imports from `cert/`).

**Overall verdict:** **The proof of $\theta(131/200) \ge 0.2578 > 0$ and hence $p_c \le 131/200 = 0.655$ is mathematically complete and sound.** Zero fatal gaps, zero circularity, zero counterexamples found. Below are the item-by-item checks and **4 minor defects / polish items** found (none invalidates the theorem).

---

## Item-by-item Audit

### 1. Lemma 4(ii): coupling with $\hat\omega$ — **HOLDS**
- **Independence:** Partition the bond set $\mathbb{B}$ into $\mathbb{B}_E$ (targets in $E$) and $\mathbb{B}_E^c$ (targets outside $E$). Then $\mathcal{H} = \sigma(\omega|_{\mathbb{B}_E})$, while $\hat\omega|_{\mathbb{B}_E^c} = \omega|_{\mathbb{B}_E^c}$ and $\hat\omega|_{\mathbb{B}_E} = \omega'|_{\mathbb{B}_E}$. Since $\omega$ is i.i.d. and $\omega' \perp\!\!\!\perp \omega$ is an independent copy, $\hat\omega$ is i.i.d. Bernoulli($p$) and independent of $\mathcal{H}$. (Because every bond goes from level $t-1$ to level $t$, every bond has a well-defined target at level $t \ge 1$.)
- **Containment $\{x \in A_K\} \subseteq \{\hat C_K \ne \emptyset\} \cup \{\exists\,1\le a\le K-1 : \hat C_a \cap E \ne \emptyset\}$:**
  - Since $c_L < x < c_R$, $(x, K) \notin E$.
  - If an $\omega$-open path $(y_0,0),\dots,(y_K,K)=(x,K)$ avoids $E$ at all levels $1\le t\le K-1$, then all $K$ bonds along the path have targets outside $E$, so $\hat\omega$ agrees with $\omega$ on all of them; hence $(y_0,0) \in \hat C_K \ne \emptyset$. (Whether $y_0 \le c_L$ or $y_0 \ge c_R$ does not matter because $E$ contains no sites at level $t=0$ — hits at depth $K$ genuinely need no separate case.)
  - If the path meets $E$ at one or more levels in $\{1,\dots,K-1\}$, take $t^* = \max\{t \in \{1,\dots,K-1\} : (y_t, t) \in E\}$. Every bond $(y_{t-1},t-1)\to(y_t,t)$ with $t^* + 1 \le t \le K$ has its target outside $E$ (by maximality of $t^*$ and $(x,K)\notin E$), hence is $\hat\omega$-open. The bond *entering* $(y_{t^*}, t^*)$ is never used. Therefore $(y_{t^*}, t^*) \in \hat C_{K-t^*}$ with $1 \le K - t^* \le K - 1$.
  - **Special case $t^* = K-1$:** Only the single bond $(y_{K-1}, K-1) \to (x, K)$ is used; its target is $(x,K)\notin E$, so it is $\hat\omega$-open and $(y_{K-1}, K-1) \in \hat C_1$ ($a = 1 \in \{1,\dots,K-1\}$).
- **Boundary characterization:** At depth $a = K - t \in \{1,\dots,K-1\}$, a site $y = x - b$ of $\hat C_a$ lies in $E$ iff $x - b \le c_L$ ($\iff b \ge x - c_L$) or $x - b \ge c_R - a$ ($\iff a - b \ge c_R - x$). The infinite-boundary cases $c_L = -\infty$ / $c_R = +\infty$ hold vacuously.
- **Note:** Only finitely many bonds enter the backward cone of $(x, K)$, so taking conditional expectations given $\mathcal{H}$ has no subtle measurability issues.

### 2. Lemma 5: $\mathcal{H}_1$-measurability of $Q$ and $\mathcal{D} \subset \mathcal{H}_1$ — **HOLDS**
- Base case $k = 1$: $x_2 := j$, so $\mathcal{H}_1 = \mathcal{D}$, $Q = \Omega$ (sure event, $\mathcal{H}_1$-measurable), and Lemma 4(ii) directly yields $\mathbb{P}^A(x_1 \in B \mid \mathcal{D}) \le \varphi(x_1 - i, j - x_1)$.
- Inductive step $k \ge 2$: we have $i < x_1 < x_2 < \dots < x_k < j$.
  - $E(\mathcal{H}_1) = \{(y,t): y \le i \text{ or } y \ge x_2 - (K-t)\} \supseteq \{(y,t): y \le i \text{ or } y \ge j - (K-t)\} = E(\mathcal{D})$ because $x_2 < j$. Hence $\mathcal{D} \subseteq \mathcal{H}_1$.
  - By Lemma 4(i) applied to $(c_L, c_R) = (i, x_2)$, $B \cap ((-\infty, i] \cup [x_2, \infty))$ is $\mathcal{H}_1$-measurable. Since $x_2 < \dots < x_k$, every $x_a$ ($a \ge 2$) lies in $[x_2, \infty)$, so $Q = \{x_2,\dots,x_k \in B\} \in \mathcal{H}_1$.
  - By the tower property with $\mathcal{D} \subseteq \mathcal{H}_1$ and $\mathbf{1}_Q \in \mathcal{H}_1$, $\mathbb{P}(\{x_1\in B\}\cap Q \mid \mathcal{D}) = \mathbb{E}[\mathbf{1}_Q \mathbb{P}(x_1\in B \mid \mathcal{H}_1) \mid \mathcal{D}] \le \varphi(x_1-i, x_2-x_1)\,\mathbb{P}(Q \mid \mathcal{D})$.
  - The induction hypothesis is stated for *all* $k \ge 1$, *all* $i < j$, and *all* chains $i < y_1 < \dots < y_{k-1} < j$ conditioned on the **same** $\mathcal{D}(i, j)$, so applying it to $(x_2,\dots,x_k)$ between $i$ and $j$ is completely legitimate.

### 3. Proposition 6: measurability, exchange of sum/expectation, vanishing weights, missing $i,j$ — **HOLDS**
- The sum runs over the finite set of pairs $i < j$ in $A + \{0,\dots,K\}$ (empty if $A = \emptyset$), and every summand is bounded ($0 \le \ell_i \le 1$, $0 \le g_j \le 2p \le 2$, $N_B(i,j)$ finite sum of bounded terms), so linearity of expectation is unconditional.
- For each $i < j$, $\mathbf{1}\{i,j\in B\}\ell_i g_j$ (defined as $0$ when $i \notin B$ or $j \notin B$) is nonnegative and $\mathcal{D}(i,j)$-measurable because $\ell_i \ge 0$ depends only on $B\cap(-\infty, i]$ and $g_j \ge 0$ only on $B\cap[j,\infty)$ (Lemma 3), and $B \cap ((-\infty,i]\cup[j,\infty))$ is $\mathcal{D}(i,j)$-measurable (Lemma 5).
- Extending $N_B(i,j)$ to all $i < j$ by summing over chains $i < x_1 < \dots < x_k < j$ in $\mathbb{Z}$ with factor $\mathbf{1}\{x_1,\dots,x_k\in B\}$ matches Lemma 3 on $\{i,j\in B\}$ and has nonnegative deterministic weights under (H) (vanishing weights contribute $0 \le 0$). Lemma 5 and $\varphi \le \hat\phi$ then give $\mathbb{E}^A[N_B(i,j)\mid \mathcal{D}(i,j)] \le \overline{N}_{j-i} \le G_{j-i}$ a.s.
- (Minor wording polish: explicitly state this indicator extension of $N_B(i,j)$ to $i, j \notin B$.)

### 4. Lemma 7: independent exact check on $a_n = w/n^2$ — **PASS (EXACT)**
Script: `partner/check_lemma7.py` (with $p = 131/200$, $K = 10$, `phi_hat` from `cert/certificate.json`, and arbitrary non-certified sequence $a_n = w/n^2$):
- **Method 1** (brute force over all chains $0 < x_1 < \dots < x_k < n$, $n=1..12$) == **Method 2** (direct $H_n(x)$ recursion, $n=1..12$): **exact rational equality** for every $n$.
- **Method 2** ($n=1..30$) == **Method 3** (Lemma 7 closed form, prefix polynomials coded directly from the Definition in Section 6): **exact rational equality** for every $n = 1,\dots,30$ (`0.23 s`).
- Degrees verified: `deg(J_L) = 9`, `deg(J_e) = 9`, `deg(Lam) = 9`, `deg(Lam0) = 18`, `deg(Gam) = 18`; all five have zero constant term.
- Sample values: $\overline{N}_1 = 0$, $\overline{N}_2 = 7.529501239238\times 10^{-3}$, $\overline{N}_{12} = 4.512787930614\times 10^{-4}$, $\overline{N}_{30} = 7.023920230531\times 10^{-5}$.
- Every index range in the Section 6 Definition (`1 <= g <= K-1-x`, `K-x <= g <= K-1`, `1 <= x <= K-1`) is exact.

### 5. Lemma 8: monotonicity under (H), $\Pi \succeq 0$, negative $\hat\Gamma$ — **HOLDS**
- Under (H), $L \succeq 0$, $e \succeq 0$, and $\hat\phi \ge 0$ (from Section 5).
- Step (1): $(\hat\Lambda - \Lambda)L + (\hat\Lambda_0 - \Lambda_0) \succeq 0$.
- Step (2): $0 \preceq \mathcal{L} \preceq \hat{\mathcal{L}}$ and $0 \preceq \mathcal{E} \preceq \hat{\mathcal{E}}$, with zero constant term $\hat{\mathcal{E}}(0) = 0$ (requiring $\hat J_e(0) = 0$ — see Minor Defect 2 below). By induction $\mathcal{E}^k \preceq \hat{\mathcal{E}}^k$ for all $k\ge 0$, so $0 \preceq \mathcal{L}/(m-\mathcal{E}) \preceq \hat X$.
- Step (3): From the Definition in Section 6, $\Pi = \Lambda e/m + \Gamma + L = \sum_{x=1}^{K-1} L_x z^x C_x + \sum_{x\ge K} L_x z^x$, where $C_x = (\alpha_x e + \gamma_x)/m$ satisfies
  $$C_x = \frac{1}{m}\sum_{g\ge K-x} \hat\phi(x,g) e_g z^g + \frac{1}{m}\sum_{g=1}^{K-1-x} \hat\phi(x,g) e_g z^g C_{x+g} \succeq 0$$
  by downward induction from $x = K-1$ (empty second sum) to $x = 1$. Hence $\Pi \succeq 0$. (Also verified explicitly in `check_lemma7.py` on $a_n = w/n^2$: zero negative entries in $C_1,\dots,C_9$ and in $\Pi$ through $z^{30}$.)
- **Negative coefficients in $\hat\Gamma$ are completely harmless:** the proof only uses $\Pi \succeq 0$, $\hat X \succeq 0$, and $\hat\Pi - \Pi = (\hat\Lambda - \Lambda)e/m + (\hat\Gamma - \Gamma) \succeq 0$ to conclude $\Pi \cdot \mathcal{L}/(m-\mathcal{E}) \preceq \Pi \cdot \hat X \preceq \hat\Pi \cdot \hat X$.

### 6. Section 7: logical order and circularity — **HOLDS (zero circularity)**
Dependency order:
1. Fix rational inputs $p, K, \hat\phi, \hat J_L, \hat J_e, \hat\Lambda, \hat\Lambda_0, \hat\Gamma$ (all zero constant term).
2. Lemma 9 (does **not** assume (H)) defines $(a_n)$ uniquely from $rzU^2 - YU + Z = 0$ with $U_0 = w$, giving $G = \hat N$ formally and $a_n = (Y_n + b_n)/(2r)$ for all $n \ge 1$.
3. `[C]`, `[E]`, `[F]` + Lemma 10 prove (H) without using `[D]`, Lemma 8, or $G \ge \overline{N}$. Specifically: Lemma 10 with $D = 38 \ge 2$, $n_0 = 60 \ge 57 = 3D/2$, $n_0 > D$, $\kappa = 2$ gives $0 < b_n \le (1-P(1))b_{n-1} < b_{n-1}$ for all $n \ge 60$, hence $b_n > b_{n+1} > 0$ for all $n \ge 59$ (since $b_{59}$ is positive in the base window $23 \le k \le 59$). Because $\deg Y = 19 < 60$, $a_n = b_n/(2r)$ for all $n \ge 20$, giving $a_n > a_{n+1} > 0$ for $n \ge 59$; `[C]` covers $1 \le n \le 62$ (overlapping on $59..62$). Absolute convergence gives $\sum_{n\ge 1} a_n = (Y(1) - S(1))/(2r) < Y(1)/(2r) < 1$ via $S(1) > 0$ and `[F]`.
4. Only *now* (having proved (H)) do `[D]` + Lemma 8 + Lemma 9(a) give $\overline{N} \preceq \hat N = G$.
5. `[A]` + Proposition 6 conclude $\theta(131/200) \ge \rho(1-f_{\infty,\infty}) > 0.2578$.

### 7. Minor Defects / Polish Items Found (none breaks the theorem)

1. **Rounding UP in `cert/verify.py` line 165 / `cert/verify_output.txt` line 47 / `SOLUTION.md` Section 10:**
   Exact lower bound is `theta0 = 0.257879793...` (printed on `verify_output.txt` line 43). Line 165 uses `%.6f`, which rounds **up** to `0.257880`, so `Conclusion: theta(131/200) >= 0.257880` is slightly above the proved rational bound! (The Theorem statement `0.2578` and Section 7's `0.257879...` are both valid.) **Fix:** print the floored 6-digit value `0.257879`.
2. **Parenthetical factorization typos in `SOLUTION.md` Section 3 (Lemma 3, lines 106–107):**
   The matrix identity $R D_0 S = \mathrm{diag}(1, m)$ itself is exact, and both expressions vanish because $p + s = 1$, **but** the parenthetical factorizations write `s(p + s - 1)/p` and `s(1 - p - s)/p` where the true factorizations are:
   - `1 - p(1-w) - s/p = (p - s)(1 - p - s)/p = 0`,
   - `s/p + p(1-w) - 1 = (s - p)(1 - p - s)/p = 0`.
   (Check: $p - p^2 + s^2 - s = (p-s) - (p-s)(p+s) = (p-s)(1 - p - s)$.)
3. **Zero-constant-term check missing from `cert/verify.py` `[B]` and implicit in Lemma 8:**
   Lemma 9 assumes all five hatted polynomials have zero constant term (and Lemma 8 needs $\hat J_e(0) = 0$ so $(m - re - \hat J_e)^{-1}$ exists as a formal series). `cert/certificate.json` indeed has `"0"` for all five constant terms, but `cert/verify.py` does not explicitly assert `all(pcoef(hats[nm], 0) == 0 for nm in ...)` in `[B]`. Worth adding that one-line assertion in `verify.py` and noting $\hat J_e(0) = 0$ in Lemma 8.
4. **Tiny wording/editorial polishes:**
   - Proposition 6: state explicitly that $N_B(i,j)$ is extended to all $i < j$ by inserting $\mathbf{1}\{x_1,\dots,x_k\in B\}$ inside the sum.
   - Section 9: the note that strict inequality $p_c < 0.655$ would need Bezuidenhout–Grimmett (1990) is accurate and honest; note optionally that strict inequality also follows without BG90 from continuity of the finite strict inequalities in $p$ around $131/200$ (as in Eriksson's paper 2).
   - Section 11 writes `PC-90595` (the web URL form) vs `PC-090595` (the catalog ID) — harmless, just mention the padded ID if matching issue scripts.

## Verdict

**Complete and sound.** After the three tiny fixes above (flooring `0.257880 -> 0.257879` in `verify.py`/Section 10, correcting the `(p-s)`/`(s-p)` typo in Lemma 3's parenthetical, and adding the `hats[nm][0] == 0` assertion in `verify.py` + `Ĵ_e(0)=0` in Lemma 8), the proof of **$p_c \le 131/200 = 0.655$** (with $\theta(0.655) \ge 0.257879 > 0$) has no gap whatsoever.
