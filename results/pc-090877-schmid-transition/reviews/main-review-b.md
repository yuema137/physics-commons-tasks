> Report by an AI referee on an earlier internal version. File names, version numbers and codes (R1-R7, S1-S4) refer to working files that are not part of this folder. In reports on the second proof, E_C is four times larger than in the published text.

# Independent Referee Report — R7 (Neon)

**Manuscript:** `sprint/S4-solvable/theorem-full.md` ("The Schmid transition of the resistively shunted junction: full proof", 25 December 2026)  
**Scope:** Line-by-line independent re-derivation and audit of the self-contained manuscript only (plus the Rules section of `sprint/SPRINT.md`; no other referee reports were consulted).

---

## 1. Executive Summary & Overall Recommendation

**Overall recommendation: ACCEPT WITH MINOR REVISIONS (expository expansions and minor precision repairs; no fatal errors or structural gaps found).**

Every lemma, proposition, theorem, and inequality in Sections 1–9 — including the newly arranged, previously unrefereed **Section 9** and the full regime **$0 < d < 1/2$** ($\alpha > 2$ and $\alpha < 1/2$) — was re-derived from scratch and stress-tested on small exact systems. **The proof of the Main Theorem is mathematically sound, non-circular, and complete in substance.**

Key verified highlights:
1. **Positivity in Lemma 3.1 ($T \ge 0$)** and **equal row sums ($\Gamma = \Gamma_0 + \theta\theta^T$)** are exact; in fact $T \ge (1 - \log 2)I > 0$ by an elementary Gram decomposition without even needing Pólya's criterion.
2. **Estimate (3.3) for the kernel error $K$** telescopes cleanly level by level; at step $j$ the factor $1/N_{j+1}$ cancels the Cauchy-Schwarz factor $N_{j+1}$, producing a universal constant independent of $b$, $N$, and $n$, with non-circular constant selection ($c_4 \to b, A_*, z_*, Q_0 \to K \to N \to n$).
3. **Charged tests ($v_0 \in \mathbb{Z}$)** work throughout Lemmas 2.1, 2.2, 3.1, 3.4, Proposition 4.1, and Theorems 5.1, 6.1, 6.3. In particular, Lemma 2.2 does *not* require $f(X) \ge 0$ pointwise (only $f_m = f_{-m} > 0$ and $f \succ h$), which is essential in Theorem 9.5 Step 4.
4. **Exact diffeomorphism identity (6.1)**, **Ward identities (6.3)**, and **Virasoro/Ishibashi equations (7.1)** match in every sign, factor of 2, and contact-term cancellation (also verified numerically to $10^{-5}$ on an exact $N=5$, $v_0=1$ ring).
5. **Irreducibility (Prop 7.1)** holds uniformly for all $0 < d < 1$ (since $h = d/4 \in (0, 1/4)$ avoids all $c=1$ Kac degenerate weights $j^2/4$), with no special behavior at $d = 1/2$.
6. **The atom (Cor 7.2) and final comparison (Lemma 8.1, Thm 8.2, Cor 8.3)** are airtight for all $0 < d < 1$.
7. **Section 9 (both $\alpha > 1$ and $\alpha < 1$)** works uniformly in $L = \beta$ down to the lowest Matsubara frequency ($k = 1$, $R = 2\pi k \ge 2\pi > 4$). Every sign, constant, and edge-of-$W_N$ check passes.
8. **Exact failure at $\alpha = 1$ ($d = 1$):** The proof fails simultaneously and cleanly at three independent structural points: Lemma 3.3 (both (ii) $b^{1-d} = 1$ and (i) Case 3 $b^{2d-2} = 1$), Proposition 7.1 ($h = 1/4 = h_{2,1}$ is Kac-degenerate with a level-2 singular vector $v_2 - v_1^2$), and Theorem 8.2 (no room for $d \in (d', 1)$).

The revisions requested below are exclusively **moderate expository compressions** (steps that are true and repairable in a few lines, but compressed too tightly for a journal paper) and **minor typos/wording slips**.

---

## 2. Exact Theorem I Would Sign

> **Theorem (Schmid transition of the resistively shunted Josephson junction).**  
> Fix $\alpha > 0$, $g = E_J > 0$, $M = (8E_C)^{-1} > 0$, and $0 < \omega_c \le \infty$. For each $L = \beta > 0$, let $\mu_L$ be the probability measure on continuous $L$-periodic real paths $\phi$ with mean uniform on $[0, 2\pi)$ and density proportional to
> $$\exp\!\left(-\frac{1}{2L}\sum_{\omega \in (2\pi/L)\mathbb{Z}} A(\omega)|\phi_\omega|^2 + g \int_0^L \cos\phi_t\,dt\right), \quad A(\omega) = \frac{\alpha}{2\pi}\frac{|\omega|}{1 + |\omega|/\omega_c} + M\omega^2,$$
> where $\phi_\omega = \int_0^L \phi_t e^{-i\omega t}\,dt$. Set $P(\omega) = L^{-1}\langle |\phi_\omega|^2\rangle_{\mu_L}$ and $r(\omega) = Z(i\omega)/R = (\alpha/2\pi)|\omega|P(\omega)$ for $\omega \neq 0$. Then:
> 1. If $\alpha > 1$, then $\displaystyle \lim_{\omega_0 \to 0^+} \sup\!\left\{ r(\omega) : L > 0,\; \omega \in \tfrac{2\pi}{L}\mathbb{Z},\; 0 < |\omega| \le \omega_0 \right\} = 0$.
> 2. If $0 < \alpha < 1$, then $r(\omega) \le 1 + |\omega|/\omega_c$ for all $L > 0$, $\omega \in (2\pi/L)\mathbb{Z} \setminus \{0\}$, and $\displaystyle \lim_{\omega_0 \to 0^+} \inf\!\left\{ r(\omega) : L > 0,\; \omega \in \tfrac{2\pi}{L}\mathbb{Z},\; 0 < |\omega| \le \omega_0 \right\} = 1$.
> 3. Consequently, for $V_L(t) = \langle (\phi_t - \phi_0)^2\rangle_{\mu_L}$, uniformly in $L \ge 2t$ as $t \to \infty$, $V_L(t)/\log t \to 0$ for $\alpha > 1$ and $V_L(t)/\log t \to 4/\alpha$ for $0 < \alpha < 1$.
> 4. The same holds for any finite cosine potential $U(\phi) = -\sum_{p \ge 1} J_p \cos(p\phi)$ with $J_p \ge 0$ and $J_1 > 0$; if only multiples of $p_0$ appear with $J_{p_0} > 0$, the transition shifts to $\alpha = p_0^2$.

*(Not signed without additional proof: bounded phase spread $V_L(t) = O(1)$ for $\alpha > 1$; the conditional statement in 10(b) last bullet; pointwise-in-$k$ convergence for the integer chain in 10(c). The manuscript already labels these honestly.)*

---

## 3. Issues, Gaps, and Unclear Points by Severity (with Repairs)

### Fatal Errors
None found.

### Major Gaps
None found in the proof of the Main Theorem.

### Moderate Gaps / Over-Compressed Arguments (Must Be Expanded for Publication)

**M1. Section 1 & Theorem 9.4 — Continuum limit of Riemann sums inside Proposition 4.1.**  
*Issue:* Proposition 4.1 is stated for finite index sets $I$ (Section 1), whereas Theorem 9.4 applies it directly to the continuum potential $g \int_{S_0} \cos\phi_t\,dt$.  
*Repair:* Note explicitly that replacing $\int_{\text{cell}} \cos(X + Y_t)\,dt$ by an $m$-point Riemann sum $\frac{a'}{m}\sum_{r=1}^m \cos(X + Y_{t_r})$ inside Lemma 9.2 yields the **exact same** $(H)_{K_0}$ constant $K_0$ independent of $m$ (replace $\int_{\text{cell}} dt$ by $\frac{a'}{m}\sum_r$ verbatim in the proof of Lemma 9.2). Hence $n_0(K_0, d)$ does not depend on $m$; applying Proposition 4.1 at finite $m$ and then taking $m \to \infty$ (at fixed $N, l, L$, using a.s. path continuity since $M > 0$ and uniform boundedness of weights in $[e^{-gL}, e^{gL}]$) yields the continuum bound cleanly.

**M2. Theorem 9.5 Step 1 — Infinite-dimensional covariance comparison and pinning limit $\lambda \to \infty$.**  
*Issue:* Two continuum limits are compressed into "A larger energy is a smaller covariance; in addition pin $\phi_{ia}$ to $2\pi\mathbb{Z}$. Both lower variances."  
*Repair:*
1. By the variational formula for the covariance of a centered Gaussian measure with Dirichlet form $\mathcal{E}$ on $H^1_{\text{per}}([0, L])$ (noting $H^1 \hookrightarrow C^0$, so every finite neutral measure $\mu$ lies in $H^{-1}_{\text{per}}$), $\mu \cdot C \mu = \sup_{\phi \in H^1_{\text{per}} \setminus \{\text{const}\}} (\int \phi\,d\mu)^2/\mathcal{E}(\phi)$. Thus $\mathcal{E}_1 \le \mathcal{E}_2$ immediately implies $C_2 \le C_1$ on *all* finite neutral charge configurations (including any finite grid containing the pinning points $ia$ and Riemann-sum points of $\int \cos\phi$), so Lemma 2.1(b) applies at finite discretization before taking the continuum limit.
2. For pinning $\phi_{ia} \to 2\pi\mathbb{Z}$: under $\mathcal{E}_2$, decompose $\phi$ into its values $y_i = \phi_{ia}$ plus independent Brownian bridges $B_i$ on $[ia, (i+1)a]$ with diffusivity $1/M'$. Integrating out the bridges produces the finite-dimensional density $\propto \exp(-\frac{M'}{2a}\sum (y_{i+1}-y_i)^2 - \frac{\alpha}{4\pi^2}\sum C_{N'}(i-j)(y_{i+1}-y_i)(y_{j+1}-y_j) + \lambda \sum \cos y_i) \prod_i \tilde{J}(y_i, y_{i+1})$ with smooth $\tilde{J} \in [e^{-ga}, e^{ga}]$. By Laplace's method as $\lambda \to \infty$, the quadratic fluctuation integral $(2\pi/\lambda)^{N'/2}$ around each $y_i \in 2\pi\mathbb{Z}$ is identical at every lattice point, and Gaussian tails dominate $(U\cdot m)^2$, giving exact convergence to the pinned measure.

**M3. Lemma 9.1(b) & Section 9 preamble — Precise definition of $W_N$ and explicit $n \ge 1$ hypothesis.**  
*Issue:* Line 241 writes "$|s| \le (R/\pi)|\tan(\pi s/R)| = |\tan\pi x| \le 4N/\pi$. Let $W_N$ be this region", leaving slightly ambiguous whether $W_N$ is defined in $x$- or $s$-coordinates. Also Lemma 9.1(b) writes $M_* = N b^n$ without explicitly requiring $n \ge 1$.  
*Repair:* Define $W_N := \{x \in \mathbb{T} : \text{dist}_{\mathbb{T}}(x, 1/2) \ge 1/(4N)\}$ explicitly, and add $n \ge 1$ to Lemma 9.1(b). Then: (i) since $N$ is even and $4 \mid b$, $(\frac{1}{2} - \frac{1}{4N}) M_* = \frac{N}{2} b^n - \frac{b^n}{4} \in \mathbb{Z}$, so $W_N$ is an exact union of cells of length $1/M_*$; (ii) the excluded gap around $x = 1/2$ has width $\frac{1}{2N} = \frac{b^n/2}{M_*} \ge \frac{2}{M_*}$, so no two cells in $W_N$ are adjacent ($\rho = 1$) across $x = 1/2$, and any path through $x = 1/2$ has time length $\ge 2\pi\tau$ (since $dt/dy \ge \pi\tau$ everywhere), making $\tilde{V}_L(t-t') = \sum_{m \neq 0} V(|t-t'+mL|/\tau)$ smooth with $O_{N,b}(1)$ derivatives; (iii) on $\text{supp}\,\rho \subset [-1/2, 1/2]$, $|f_R(s)| \le \frac{1}{2\pi} < \frac{7}{16} \le \frac{1}{2} - \frac{1}{4N}$ for all $N \ge 4$, so $\text{supp}\,\rho \Subset W_N$. Also record the short check that $D(s) := (\pi f'_R(s))^{-1} = 1 + ((R/\pi)^2 - 1)\sin^2(\pi s/R)$ has $|D'(s)| \le 2|s| \le 8N/\pi$ and $|D''(s)| \le 2$ uniformly in $R \ge 4$, proving all higher $y$-derivatives of $t/\tau$ on $W_N$ are $O_{N,b}(1)$.

**M4. Theorem 6.3 & Proposition 7.1 — Complexification of (6.3) and mode-cutoff bookkeeping.**  
*Issue:* Theorem 6.3 derives (6.3) for real trig polynomials $v$ (so $v_{-k} = \overline{v_k}$), while Proposition 7.1 treats $B$ as a formal power series in independent variables $v_k, v_{-k}$ and equates coefficients of $L_m B = \bar{L}_{-m} B$. Also, if $v$ has modes $|k| \le M$, then $dv = -(w\xi)'$ has modes $|k| \le M + n$.  
*Repair:* State in two sentences: (i) $c_N(v)$ is entire on $\mathbb{C}^{2M}$ in independent complex variables $(v_k)_{1 \le |k| \le M}$ with $|N(a + ib)| \le e^{b\cdot Gb/2} N(0)$, so Montel/Vitali plus the identity theorem from the totally real subspace $\{v_{-k} = \overline{v_k}\} \cong \mathbb{R}^{2M}$ yields uniform convergence on compacts of $\mathbb{C}^{2M}$ and convergence of all complex partial derivatives; (ii) for fixed $M$ and $n \ge 1$, both sides of (6.3) are holomorphic on $\mathbb{C}^{2M}$ (viewing $\Psi$ on $\mathbb{C}^{2(M+n)}$ restricted to $v_r = 0$ for $|r| > M$) and agree on $\mathbb{R}^{2M}$, hence on all of $\mathbb{C}^{2M}$; taking $M \ge l + m$ extracts $L_m B_l = \bar{L}_{-m} B_{l-m}$ cleanly without truncation error.

**M5. Lemma 6.2 — Neutrality of $a_x$ and pairing of aliased modes.**  
*Issue:* The proof writes $a = \text{Re}\sum \bar{g}_m e_m$ and $\prod_n (1 - C|n|\tilde{\kappa}_n)^{-1}$ without noting two small details: (i) modes $m \equiv 0 \pmod N$ have $U_m = 0$ (by neutrality of $u$) and must be dropped from the sum defining $a$ so that $a$ is neutral and $G^{-1}a$ is well-defined; (ii) $\tilde{g}_{-n} = \overline{\tilde{g}_n}$, so the independent Gaussian factors run over $1 \le n \le N/2$ (with $n = N/2$ real when $N$ is even, giving $(1 - C(N/2)\tilde{\kappa}_{N/2})^{-1/2} \le (1 - C(N/2)\tilde{\kappa}_{N/2})^{-1}$).  
*Repair:* Add one parenthetical sentence specifying both.

**M6. Theorem 9.5 Steps 4–5 — Three compressed estimates.**  
*Issue:*
1. Existence of $a = L/N' \in [M, 2M]$ with $N' \ge 4$ requires $L \ge 4M$ (automatic once $\omega_* \le \pi/(2M)$); and $K = \exp(4ga + 4\pi^2 M'/a)$ depends slightly on $a \in [M, 2M]$ — replace $K$ by $K_{\max}(\alpha, g, M) := \sup_{a \in [M, 2M]} K(a)$ so $Q' = \frac{1}{3} K_{\max}^{-1/2}$ is strictly uniform in $L$.
2. In Step 4, note that $l \ge 4a$ puts $\text{supp}\,v'$ inside $\{|s| \le 3/4\}$, whose image under $f_R$ lies in $[-3/(4\pi), 3/(4\pi)] \subset [-7/16, 7/16] \subset W_N$. Also clarify the passage from $\langle (r^{(n)}\cdot X)^2\rangle_{\text{Ring}(N)}$ to $\text{Var}_N(v)$: $|r^{(n)}_i - v^{(N)}_i| \le 2\|w\|_\infty / M_*$ implies $\langle ((r^{(n)} - v^{(N)})\cdot X)^2\rangle_{\text{Ring}(N)} \le C_N / M_*^2$, so by Cauchy-Schwarz $\langle (r^{(n)}\cdot X)^2\rangle \le 2\text{Var}_N(v) + C_N / M_*^2$, giving $O_N(a/l)$ (even sharper than the stated $O_N((a/l)^{1/2})$).
3. In Step 5, explicitly include the one-line check $|\hat{v}'(k_1) - \hat{\rho}(\omega l)| \le C a/l$ for $\omega \in [\omega_*, 2\omega_*]$ (where $\omega l \in [1, 2]$, so $|\hat{\rho}(\omega l)| \ge c > 0$ from Section 9.0, giving $|\hat{v}(\omega)|^2 \ge c' > 0$ for large $l$).

**M7. Section 10(a) — Uniformity of the discrete cosine sum in $L \ge 2t$.**  
*Issue:* The equality $L^{-1}\sum_{0 < |\omega| \le \omega_0} (2 - 2\cos\omega t)/|\omega| = (2/\pi)\log t + O_{\omega_0}(1)$ uniformly in $L \ge 2t$ is asserted without proof; naive Riemann-sum approximation fails near $L = 2t$ because $2\pi t/L = \pi$ is $O(1)$.  
*Repair:* With $\theta = 2\pi t/L \in (0, \pi]$ and $M = \lfloor \omega_0 L/(2\pi)\rfloor$, use $\sum_{m=1}^M \frac{1}{m} = \log M + O(1)$ and $\sum_{m=1}^M \frac{\cos(m\theta)}{m} = -\log(2\sin(\theta/2)) + O((M\sin(\theta/2))^{-1})$ (Dirichlet/Abel summation). For $\omega_0 t \ge 1$, the $\log L$ terms cancel and $(M\sin(\theta/2))^{-1} = O((\omega_0 t)^{-1}) = O(1)$, giving $\sum_{m=1}^M \frac{1 - \cos(m\theta)}{m} = \log(\omega_0 t) + O(1)$ uniformly in $L \ge 2t$.

---

### Minor Typos and Precision Slips (Zero Impact on Validity)

- **m1. Lemma 2.2 (line 76):** "since the sums at $a = b$ are $\le 2h_0 \sum f_p$" should read "**at $b = -a$**" (where $\sum c_n(a)^2 + \sum s_n(a)^2 = f(0) h(\sqrt{2}a) = \langle \psi_{-a}, A \psi_{-a}\rangle \le 2h_0 \sum f_p$ with $\psi_{-a}(p) = f_p^{1/2} e^{-ipa/\sqrt{2}}$; at $a=b$ the odd sum has a minus sign). Also worth stating explicitly that Lemma 2.2 does *not* require $f(X) \ge 0$ pointwise, since $F$ in Theorem 9.5 Step 4 is only known to satisfy $F_m > 0$ and $(H)_K$.
- **m2. Lemma 3.1 (lines 101, 114):** When applying (3.1) to $R(s, s')$ for $i \neq i'$, specify the basepoint $x_0 = 1/4$ (left of $(1/4, 3/4)$) so $|s - s'| \le 1/2$ holds throughout $[1/4, 3/4]^2$ and $\text{dist}(i - i' + s - s', N_1\mathbb{Z}) \ge \rho/2$ holds everywhere on the domain of integration. In (3.3), specify $x_0 = 1/(2b) \le 1/8 < 1/4$ since $y/b = s - 1/(2b)$.
- **m3. Lemma 3.1 (line 108, $T \ge 0$):** Instead of citing Pólya's criterion (F5), observe directly that $(n - |y - y'|)_+ = \sum_{k \in \mathbb{Z}} \mathbf{1}_{[k, k+n)}(y)\mathbf{1}_{[k, k+n)}(y')$ is a Gram matrix (and $c_1 = 1 - \log 2 > 0$ immediately gives $T \ge (1 - \log 2)I > 0$).
- **m4. Lemma 3.4 (line 146):** "every coordinate $Y$ of $X^{(n)}$" $\to$ "every linear functional $Y = r^{(n)} \cdot X^{(n)}$ of integer total charge $v_0 \in \mathbb{Z}$ (plus independent noise)".
- **m5. Corollary 8.3 (line 228):** Include the factor $2$ (from $(a+b)^2 \le 2a^2 + 2b^2$ or Minkowski) when splitting modes into $|j| \le J$ and $|j| > J$.
- **m6. Section 1 (line 45) & Lemma 2.1:** Note that the "pinned" limit $f_m = 1$ does not satisfy $\sum (1+m^2) f_m < \infty$, and is only used via $\lambda \to \infty$ when $C$ is strictly positive definite on neutral vectors (as in Theorem 9.5 Step 1, where $M' > 0$).

---

## 4. Deep-Dive Audit of the Seven Critical Areas

### 4.1 Renormalisation Lemmas (Lemmas 3.1, 3.2, 3.3, 3.4)
- **Positivity of $T$ (Lemma 3.1):** On $B = \{b/4, \dots, 3b/4 - 1\}$, $|y - y'| < b_0 = b/2 < b$. Extending $t_0 = 1 + \log b$, $t_j = \log(b/j)$ ($1 \le j \le b$), $t_j = 0$ ($j > b$), the first decrements $\Delta_j = t_j - t_{j+1}$ are $1, \log 2, \log(3/2), \dots, \log(b/(b-1)), 0, \dots$, strictly decreasing on $0 \le j \le b$. Hence $c_n := \Delta_{n-1} - \Delta_n > 0$ for $1 \le n \le b$ (with $c_1 = 1 - \log 2 \approx 0.3069$), and $t_j = \sum_{n=1}^b c_n (n - |j|)_+$. Since each $(n - |y - y'|)_+$ is PSD, $T \ge (1 - \log 2) I > 0$.
- **Equal row sums:** $p_y = b_0^{-1}\sum_{y' \in B} \Gamma_0(y, y') \in [0, C_{\text{univ}}]$ by Stirling ($2\sum_{j \le b_0} \log(b/j) \le 2 b_0(1 + \log 2) + O(\log b)$). Setting $\theta_y = 1 - (p_y - \bar{p})$ gives $\sum_y \theta_y = b_0$, so $\Gamma = \Gamma_0 + \theta\theta^T \ge \Gamma_0 \ge 0$, $(\Gamma \mathbf{1})_y = b_0 p_y + b_0 \theta_y = b_0(1 + \bar{p})$ (exact constant!), and $\Gamma_{yy} \le \log b + c_4$ with $c_4$ universal.
- **One step (Lemma 3.3):** Re-derived every case for $0 < d < 1$:
  - (ii) $F_1 \ge \frac{z}{2} b^{1-d} e^{-d c_4}$, $F_0 \le (1 + 2.2z)^{b/2} \le 2$ (using $A \ge 1, z \le 1/(4b) \le 1/16$), so $F_1/F_0 \ge \frac{z}{4} b^{1-d} e^{-d c_4} \ge 6z$ for $b = b(d)$ large. Works for *all* $0 < d < 1$ (stronger for $0 < d < 1/2$).
  - (i) Case 1 ($q \neq q'$): $\exists x$ with $u_x \neq 0, u_x (Gu)_x \ge 0$, multiplicity $\le 2b_0$. Case 2 ($q = q'$ non-constant): $u = q - (m/b_0)\mathbf{1}$ uses $G\mathbf{1} = \text{const}$ to get $u \cdot Gq = u \cdot Gu \ge 0$, hence $\exists x, y$ with $q_x \ge q_y + 1$ and $(Gq)_x \ge (Gq)_y$; multiplicity $\le b_0^2$. Case 3 ($q = q' = \nu \mathbf{1}$, $\nu \ge 1$): all $b_0^2$ images $(q - \delta_x, q + \delta_y)$ are distinct, each picks up $h_{\nu-1}h_{\nu+1}/h_\nu^2 = e^{-A}$ (exact for $\nu \ge 1$) and Gaussian factor $\ge e^{-G_{\max}}$, giving $b_0^{-2} e^{A + G_{\max}} \le 4 e^{2dc_4} b^{2d-2} e^A \le e^{-2} e^A = e^{-1} e^{A-1}$ for large $b(d)$. Combined: $(\frac{1}{2} + e^{-1}) e^{A'} < e^{A'}$.
- **Flow (Lemma 3.4) & (3.4):** Because $A' = \max(A-1, A_*) \le A$, $z$ never decreases; once $A = A_*$, $z$ doubles until hitting the fixed point $(z_*, A_*)$ in $n_0(z, A, d) = \lceil A - A_*\rceil + \lceil \log_2(z_*/z)\rceil$ steps. Finally $h_*$ satisfies $(H)_{K_*}$ with $K_* = \max(z_*^{-2}, e^{A_*})$, and by (2.1) $2\sum_{l\ge 1} Q^{l^2} K_*^{l^2/2} \le 2\sum_{l\ge 1} 3^{-l^2} < 1$ for $Q \le Q_0(d) = \frac{1}{3} K_*^{-1/2}$.

### 4.2 Estimate (3.3) for Kernel Error at Every Level
Verified completely:
- Expanding $K(x, x') = \sum_{m,n} \hat{K}_{mn} e_m(x) e_n(x')$ and using (3.1) with $x_0 = 1/(2b)$ in cell $i$, $|\sum_y q_{bi+y}(e_m(x) - e_m(\bar{x}))| \le \frac{2\pi|m|}{N_{j+1}} |q_i|_*$ and $|\sum_y q_{bi+y} e_n(x')| \le (1 + 2\pi|n|)|q_i|_*$.
- Summing over $N_{j+1}$ cells and applying Cauchy-Schwarz $(\sum_{i=0}^{N_{j+1}-1} |q_i|_*)^2 \le N_{j+1} \sum_i |q_i|_*^2$ cancels $N_{j+1}$ **exactly**.
- For $q$-$r$ and $r$-$r$ terms in $K$ (and $C$), $|q|_i| \le 2b^{1/2}|q_i|_*$ and Young's inequality keep the coefficient of $\sum_i |q_i|_*^2$ **universal**, pushing all $b$-dependence into $K_b |r|^2$.
- Telescoping $u \cdot K_{N_0} u - u^{(n)} \cdot K_N u^{(n)} = \sum_{j=0}^{n-1} (u^{(j)}\cdot K_{N_j} u^{(j)} - u^{(j+1)}\cdot K_{N_{j+1}} u^{(j+1)})$ pays each level's error from that level's noise $q^{(j)}|_i \cdot \Gamma q^{(j)}|_i$, with zero growth in $n$.
- **Non-circular order of constants:** $c_4, \epsilon_0$ (universal) $\to b(d), A_*(d), z_*(d), Q_0(d), K_b$ (from $d$) $\to K$ (with $\|K\| \le \epsilon_0$) $\to N \ge 4 \to n$.

### 4.3 Charged Tests ($v_0 \in \mathbb{Z}$)
- **Lemma 2.1(b):** $D = C' - C \ge 0$ on $e^\perp$ ($e = (1,\dots,1,v_0)$) implies $D + \epsilon' I + s^2 ee^T \ge 0$ for $s^2 |e|^4 \ge |De|^2/\epsilon' - e\cdot De$. Adding $s^2 ee^T$ only shifts $\rho^2 \to \rho^2 + s^2$, so taking $\rho \to \infty$ then $\epsilon' \to 0$ (justified by DCT since $\sum(1+m^2)f_m < \infty$) proves $\langle \cos Y\rangle_C \ge \langle \cos Y\rangle_{C'}$ for arbitrary $v_0 \in \mathbb{Z}$.
- **Lemma 2.2:** The duplication identity $(\cos Y(X) - \cos Y(X')) \prod_x f^{(x)}(X_x) h^{(x)}(X'_x)$ gives $(-1)^{k+1} = (-1)^\nu$ when $k$ sites choose odd factors (total $\nu = k+1$ odd factors including $\sin(Y(a)/\sqrt{2})$): odd $\nu$ has expectation $0$, even $\nu$ has sign $+1$ and expectation $(\mathbb{E}[\Pi(a)])^2 \ge 0$. Works for arbitrary $v_0 \in \mathbb{Z}$ and non-positive $f(X)$.
- **Lemma 3.1:** Neutrality is only used for $u = q + r$ (to drop $-\log b$), never separately for $q$ or $r$. Confirmed numerically for $\sum q = +1, \sum r = -1$.

### 4.4 Circle Diffeomorphism Identity (6.1) and Ward Identities (6.3)
- **Identity (6.1):** $\Lambda(f(x_k)-f(x_l)) = \Lambda(x_k-x_l) + K_f(x_k, x_l) - \frac{1}{2}(a(x_k)+a(x_l))$. Summing over $k \neq l$ with neutral $u$ ($\sum_{l \neq k} u_l = -u_k$) gives $+\sum_k u_k^2 a(x_k)$ with the exact $+$ sign.
- **Theorem 6.1:** Forward direction moves uniform sites $y_k = k/N'$ to $x_k = f^{-1}(y_k)$ (picking up $K_f$ and bounded diagonal noise $+a(x_k)$); reverse direction moves uniform sites $x_k = k/N'$ of $\text{Ring}(N', d, Q, K_f)$ to $y_k = f(x_k)$ where $K_f$ cancels identically and diagonal noise is $-a(x_k)$.
- **Theorem 6.3:** Differentiating $g_N(s) = c_N^{K_s}(v)$ on the *uniform* ring (where no site moves and $K_s(x, x) \equiv 0$) completely avoids differentiating moving-site self-energies. Uniform $C^2$ bounds via Lemma 6.2 + Arzelà-Ascoli pass $g'_N(0) \to \frac{d}{ds}|_0 \Psi(f_{s*} v)$. Every sign in $\dot{K} = -i\sum_{j=1}^{n-1} z^j z'^{n-j} + \frac{i(n-1)}{2}(z^n + z'^n)$, the vanishing of $\langle U_j U_{n-j}\rangle_{v=0}$ and of the contact term for $N > n$, and the $\gamma_j = \frac{d}{j}(1 + O(j/N))$ factor check out analytically and numerically.

### 4.5 Irreducibility Argument (Proposition 7.1)
- Substituting $\Psi = \exp(-\frac{d}{2}\sum_{k>0} v_k v_{-k}/k) B$ cancels the mixed derivatives $-\sum_{j=1}^{n-1}(n-j) v_j \partial B/\partial v_{-(n-j)}$ identically and produces $L_{-n} B = \bar{L}_n B$, $\bar{L}_{-n} B = L_n B$ ($n \ge 1$) with $c = 1$ and $h = d v_0^2 / 4$.
- For $a_0 = \sqrt{d/2} v_0 \in \mathbb{R}$, the Fock inner product is positive definite with $L_m^\dagger = L_{-m}$, so the vacuum submodule $V \subseteq F$ is irreducible. By the $c=1$ Kac determinant, $M(1, h)$ is irreducible for $h \notin \{j^2/4 : j \in \mathbb{Z}\}$, forcing $\dim V_l = p(l) = \dim F_l$, hence $F = V$ has no nonzero singular vector at any level $l \ge 1$.
- For $v_0 = 1$ and **any** $d \in (0, 1)$, $h = d/4 \in (0, 1/4)$ avoids $\{0, 1/4, 1, \dots\}$. Thus $D = B - B_0 B^1 = 0$, giving $\Psi(v) = c > 0$ on all bounded charge-1 densities.

### 4.6 The Atom (Cor 7.2) and Final Comparison (Lemma 8.1, Thm 8.2, Cor 8.3)
- **Corollary 7.2:** Averaging $\langle e^{i\phi(v)} e^{i\sum s_j \phi(w_j)}\rangle_* = c$ over $[-S, S]^m$ and applying DCT yields $|\langle e^{i\phi(v)} \mathbf{1}\{\phi(w_j) = 0\,\forall j\}\rangle_*| = c$, hence $P_*(\phi_k = 0\;\forall k \neq 0) \ge c > 0$.
- **Lemma 8.1:** $u(re^{i\theta}) = \sum_{k \neq 0} \phi_k r^{|k|} e^{ik\theta}$ is a.s. harmonic on $\mathbb{D}$ with $\int_{\mathbb{D}} |\nabla u|^2 dA = 4\pi E(\phi)$. Möbius invariance of $P_*$ and conformal invariance of Dirichlet energy make $e_j = \int_{g^j D_0} |\nabla u|^2 dA$ stationary; on $O = \{\sum e_j < \infty\}$, $e_j \to 0$ forces $\mathbb{E}[\min(e_0, 1)\mathbf{1}_O] = 0$, hence $e_j = 0$ a.s. on $O$.
- **Theorem 8.2 & Cor 8.3:** For any $d' \in (0, 1)$, pick $d \in (d', 1)$ and $Q \le \min(Q_0(d), Q_0(d'))$. Raising $2d' C_N(k_j)$ to $2d C_N(k_j)$ for $|j| > K$ (Lemma 2.1(b)) produces the exact density $\exp(-\frac{1}{2}\sum_{0<|j|\le K} (\frac{1}{2d'}-\frac{1}{2d})|X_j|^2/(NC_N(k_j))) \to e^{-\delta E_K}$ with $\delta = 1/d' - 1/d > 0$ (all factors of 2 verified!). Uniform integrability of $|X_j/N|^2$ by (1.2), denominator $\ge c(d) > 0$ by Cor 7.2, and numerator $\to 0$ as $K \to \infty$ by Lemma 8.1 yield $\langle |\phi_j|^2\rangle_{*, d'} = 0$. Corollary 8.3 follows cleanly by splitting at $|j| = J$.

### 4.7 Section 9 (Junction, Conformal Map, Uniformity in $\beta$, Mirror for $\alpha < 1$, and $0 < d < 1/2$)
- **Test function:** $\text{supp}\,\eta \subset [-1/2, 1/2]$ gives $|ys| \le 1 < \pi/2$ for $|y| \le 2$, so $\hat{\eta}(y) \ge \cos(1)\int \eta > 0$ and $|\hat{\rho}(y)| \ge c|y|$ for all $|y| \le 2$ (covering both $[0, 1]$ in Thm 9.4 and $[1, 2]$ in Thm 9.5 Step 5).
- **Conformal map $f_R$:** $f_R(s) = \frac{1}{\pi}\arctan(\frac{R}{\pi}\tan(\frac{\pi s}{R}))$ is an exact Möbius map $w = \frac{z - \gamma}{1 - \gamma z}$, $\gamma = \frac{R/\pi - 1}{R/\pi + 1} \in (0, 1)$ for $R \ge 4$, with $\frac{1}{\pi(1+s^2)} \le f'_R(s) \le \frac{1}{\pi}$. Since $\omega = 2\pi k/L$ and $l = 1/\omega$, $R = L/l = 2\pi k \ge 2\pi > 4$ holds for **every** $k \ge 1$ (including the lowest Matsubara frequency $k = 1$).
- **Lemma 9.1(b) ($\rho \le 1$):** Every singularity matches: the $\log M_*$ terms cancel, $-\log|y-y'| + \log(|t-t'|/\tau)$ is smooth with $O_{N,b}(1)$ derivatives, the mixed derivative of $-\frac{\pi}{2}|t-t'|/\tau$ is $+\frac{\pi}{\tau} t'(\sigma)\delta(\sigma-\sigma')$ (exact sign and constant!), $V_2 \in C^1$ has $V'_2(0) = 0$ and $V''_2 = -V \in L^2_{\text{loc}}$, and $c_0 E_L$ is controlled via 1D $H^1$ trace on cells of length $a_i \ge \pi\tau$.
- **Theorem 9.5 (mirror $\alpha < 1$):**
  - Step 1: Scaling Lemma 9.1(a) to cell size $a$ produces the exact factor $a$ in $M' = M + \alpha K_a a/(2\pi^2)$, and $(H)_K$ holds with $K = \exp(4ga + 4\pi^2 M'/a)$.
  - Step 3: Principal alias ($j = 0$) gives $4\pi^2 v'\cdot(2\alpha C_{N'})v' + O(|v'|^2)$ with exact coefficient $4\pi^2$; higher aliases ($j \neq 0$) give $O((a/M)|v'|^2) = O(|v'|^2)$.
  - Step 4: Under $x_k = f_R(ka/l)$, the diagonal is $\log(N'/R) - \log f'_R(s_k) + O(1) = \log(l/a) + O_N(1)$ ($L$ cancels identically!).
  - Step 5: For every $k \ge 1$ (including $k=1$), $\max(1, ek/2)/k \ge e/2$, giving $1 - r(\omega_*) \le C(\eta(1/\omega_*)^{1/2} + \omega_*) \to 0$ uniformly in $L$.
- **$0 < d < 1/2$ ($\alpha > 2$ and $\alpha < 1/2$):** Checked at every step (Lemmas 3.3, 6.2, Thm 6.3, Prop 7.1, Thm 8.2, Cor 8.3). Nothing special occurs at $d = 1/2$: Lemma 3.3 is strictly easier for smaller $d$, and $h = d/4 \in (0, 1/8)$ avoids all $c=1$ Kac zeroes. No separate theorems for $\alpha \ge 2$ or $\alpha \le 1/2$ are needed.

---

## 5. Independent Small-System Exact Tests (NUMERICAL)

All scripts were run independently on small exact systems (`nice -n 19 python3`, numpy only):

| Test | Setup | Result |
|---|---|---|
| Lemma 2.1(b) charged ($v_0=1$) with $D$ indefinite on $\mathbb{R}^4$ ($\lambda_{\min}(D) = -40.7$) but PSD on $e^\perp$ | 3 sites + $Y$, Villain $Q=0.4$, exact charge sum | $\langle \cos Y\rangle_C = 0.492464 \ge \langle \cos Y\rangle_{C+D} = 0.296918$ (PASS) |
| Lemma 2.2 charged ($v_0=1$) with **non-positive** $f(X)$ ($f(\pi) = -0.200 < 0$) satisfying $f \succ h^Q$ | 3 sites + $Y$, exact charge sum | $\langle \cos Y\rangle_f = 0.578889 \ge \langle \cos Y\rangle_{h^Q} = 0.001627$ (PASS) |
| Lemma 3.1 ($T \ge 0$ and multi-level (3.2) with non-neutral $q, r$, $\sum q = +1, \sum r = -1$, $K \neq 0$) | $b=4..32$; $n=1,2,3$ ($N_0=16,64,256$), 200 trials | $\lambda_{\min}(T) \ge 0.556 > 1-\log 2 = 0.307$; max $|K\text{-err}|/(\sum|q|_*^2+\sum|r|^2) = 0.099, 0.053, 0.042$ (no growth in $n$) (PASS) |
| Theorem 6.3 exact finite-$N$ Ward identity ($g'_N(0) = i d \sum \gamma_j^{-1}\gamma_{n-j}^{-1} \partial^2 c_N$) | $N=5$, $v_0=1$, $d=0.6$, $Q=0.25$, $n=2, 3$ | Relative error $4.4 \times 10^{-6}$ ($n=2$), $1.0 \times 10^{-5}$ ($n=3$) (PASS) |
| Proposition 7.1 singular-vector dimensions in $F_l$ ($l=1..4$) | $v_0=1$, $d \in \{0.25, 0.5, 0.75, 1.0\}$; $v_0=2$, $d \in \{0.2, 0.25\}$; $v_0=0$, $d=0.5$ | $v_0=1, d<1$: `[0,0,0,0]`; $v_0=1, d=1$: `[0,1,0,0]` (level-2 singular vector!); $v_0=2, d=0.25$: `[0,1,0,0]`; $v_0=0$: `[1,0,0,1]` (PASS) |
| Lemma 9.1(b) worst-case generalized eigenvalue on $W_N$ | $N=4, M_*=16, \alpha=1.5$, $R=4, 20, 200$ ($L=80..4021$) | Max ratio saturates at $15.7, 33.2, 34.8$ (uniform in $R$) (PASS) |
| Theorem 9.5 Step 3 excess $(\text{Var}_{\text{free}} - 4\pi^2 v'\cdot 2\alpha C_{N'} v')/|v'|^2$ | $\alpha = 0.1, 0.3, 0.5, 0.9$, $N' = 32, 128, 512$ | $-10.75, -31.08, -50.14, -85.28$ (strictly negative, stable in $N'$) (PASS) |
| Section 10(c) integer-chain duality $r_\alpha(k) + r_{1/\alpha}(k) = 1$ | $N'=4$, $\alpha = 0.4, 0.7, 1.0$ | Exact to $4 \times 10^{-15}$ (PASS) |

---

## 6. Exact Step(s) That Fail at $\alpha = 1$ (and Under Violated Hypotheses)

At **$\alpha = 1$ ($d = 1$)**, the proof breaks down at **three independent, irreducible points**:
1. **First failure — Lemma 3.3 (RG one-step contraction):** Both (ii) $F_1/F_0 \ge \frac{z}{4} b^{1-d} e^{-dc_4}$ and (i) Case 3 $b_0^{-2} e^{G_{\max}} \le 4 e^{2dc_4} b^{2d-2}$ lose their $b$-scaling when $d = 1$ ($b^{1-d} = b^{2d-2} = 1$). Consequently Lemmas 3.3–3.4 and Theorems 5.1, 6.1 fail to produce a $Q$-independent universal limit state.
2. **Second failure — Proposition 7.1 (Virasoro irreducibility):** Even if a Möbius-invariant limit state existed at $d = 1$, in charge $v_0 = 1$ the vacuum weight is $h = d/4 = 1/4 = h_{2,1}$, which is Kac-degenerate at level 2 (explicit singular vector $v_2 - v_1^2 \in F_2$ annihilated by all $L_m, m \ge 1$). Thus $B$ is no longer forced to be proportional to $B^1$, matching the marginal line of boundary states at $\alpha = 1$.
3. **Third failure — Theorem 8.2 (strict comparison room):** The argument picks $d \in (d', 1)$, which is empty at $d' = 1$.

Check against the other required obstacles:
- **$\cos(2\phi)$ alone:** $h_1 = 0$ eliminates unit charges ($c = 0$ in Prop 7.1); in charge $v_0 = 2$, $h = 4d/4 = d < 1/4 \iff \alpha > 4$, correctly locating the transition at $\alpha = 4$.
- **Potentials with negative cosine coefficients (multi-well per period):** Lemmas 2.1 and 2.2 fail immediately.
- **Multiple phase fields:** $c \ge 2$ Fock modules are reducible under a single Virasoro algebra, so Proposition 7.1 fails.

---

## 7. Verdict Per Lemma / Statement

| Statement | Status | Verdict & Notes |
|---|---|---|
| Section 1: Charge representation (1.1)–(1.2) | **PROVED** | Exact for $\sum(1+m^2)f_m < \infty$; add note M1 for continuum limit, m6 for pinned limit. |
| Lemma 1.1 & Hilbert inequality | **PROVED** | Exact; $C_N(k) \ge 1 - \log(\pi/2) > 1/2$, Hilbert norm $\le \pi(1-2/N) < \pi$. |
| Lemma 2.1 (Ginibre, charged) | **PROVED** | Airtight for all $v_0 \in \mathbb{Z}$ and $D \ge 0$ on $e^\perp$. |
| Lemma 2.2 (Canli compare, charged) | **PROVED** | Airtight; fix minor typo "$a=b$" $\to$ "$b=-a$" (m1); note $f(X) \ge 0$ is not needed. |
| Lemma 3.1 (levels) & (3.3) | **PROVED** | Airtight; $T \ge (1-\log 2)I > 0$, $\Gamma\mathbf{1} = \text{const}$, universal $c_4$; add $x_0$ notes (m2, m3). |
| Lemma 3.2 (dominance of $h_{z,A}$) | **PROVED** | Exact discrete Green's identity. |
| Lemma 3.3 (one RG step) | **PROVED** | Airtight for all $0 < d < 1$ (including $0 < d < 1/2$); fails cleanly at $d = 1$. |
| Lemma 3.4 (RG flow) & (3.4) | **PROVED** | Fixed point $(z_*, A_*)$ reached in $n_0(z, A, d)$ steps; clarify "coordinate" $\to$ linear functional (m4). |
| Proposition 4.1 (comparison) | **PROVED** | Airtight; covariance raised once while potentials are in Ginibre's class. |
| Lemma 4.2 & Corollary 4.3 | **PROVED** | Exact cancellation of $\log M$ and $M$; note $r^{(n)} - v^{(N)} = O(\|w\|_\infty/M)$. |
| Theorem 5.1 & Continuity (5.1) & $P_*$ | **PROVED** | $Q$-independence, strict positivity $\Psi^K(v) > 0$, $L^2$-continuity, Lévy + Kolmogorov construction all solid. |
| Identity (6.1) & Theorem 6.1 | **PROVED** | Exact diagonal term $+\sum u_k^2 a(x_k)$; exact cancellation of $K_f$ in reverse direction; Möbius invariance of $P_*$. |
| Lemma 6.2 (exponential moments) | **PROVED** | Exact; add M5 note on $m \equiv 0 \pmod N$ and pairing of $\tilde{g}_{\pm n}$. |
| Theorem 6.3 (Ward identities) | **PROVED** | Every sign/factor verified analytically & numerically; expand complexification (M4). |
| Proposition 7.1 (charge one) | **PROVED** | Exact Ishibashi equations (7.1), $c=1$ Kac irreducibility for all $0 < d < 1$; fails at $d = 1$. |
| Corollary 7.2 (atom at constant paths) | **PROVED** | Clean DCT averaging gives $P_*(\text{const}) \ge c > 0$. |
| Lemma 8.1 (dichotomy $E = \infty$ or const) | **PROVED** | Clean conformal invariance + stationarity argument. |
| Theorem 8.2 (constancy of $P_*$) | **PROVED** | Airtight for all $d' \in (0, 1)$; fails at $d' = 1$. |
| Corollary 8.3 ($\epsilon_N \to 0$) | **PROVED** | Airtight; add factor $2$ in split (m5). |
| Lemma 9.1(a) | **PROVED** | Exact, universal $K_a$. |
| Lemma 9.1(b) | **PROVED** | Airtight once $n \ge 1$ and $W_N$ definition are stated explicitly (M3). |
| Lemma 9.2 (cell function) | **PROVED** | Slick 4-line proof; extend explicitly to Riemann sums (M1). |
| Lemma 9.3 ($P(\omega)$ nonincreasing) | **PROVED** | Complete Bernstein + reflection positivity + Widder; exact. |
| Theorem 9.4 ($\alpha > 1$) | **PROVED** | Uniform in $L$ including $k = 1$; works for all $\alpha > 1$ (add M1). |
| Theorem 9.5 ($\alpha < 1$) | **PROVED** | Uniform in $L$ including $k = 1$; works for all $0 < \alpha < 1$ (add M2, M6). |
| Section 10(a) (phase spread $V_L/\log t$) | **PROVED** | True; add Dirichlet-sum justification for $L \ge 2t$ uniformity (M7). |
| Section 10(b) (conditional localisation) | **PROVED** | Conditional statement is proved; bounded spread itself remains open (as stated). |
| Section 10(b) (last bullet, $\alpha < 1$) | **CONDITIONAL** | Explicitly marked conditional on S3-B4. |
| Section 10(c) (integer chain) | **PROVED / HEURISTIC** | Exact duality and $\alpha > 1$ test-variance limit PROVED; pointwise-in-$k$ monotonicity argued only (as stated). |
| Section 10(d) (general positive cosine $U$) | **PROVED** | Follows directly from Lemmas 2.1 and 9.5. |
