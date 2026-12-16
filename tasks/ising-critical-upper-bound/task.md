## Field

Statistical physics; planar Ising models; rigorous network optimization.

## Statement

Every bond has the same ferromagnetic strength. Can a planar periodic Ising network in which **no spin has more than seven neighbours** order at a higher temperature than the Apollonian curve allows? Equivalently, is the smallest neighbour count that beats the Apollonian curve equal to 7 or 8?

Joseph, Walsh and Boettcher conjectured that an explicit Apollonian curve $\theta^*(q)$ bounds the critical temperature of every planar periodic Ising network of maximum degree $q\ge 6$. The conjecture holds at $q=6$ (Joseph–Boettcher). He (30 Nov 2026) refuted it at $q=192$. Two independent preprints posted on 14 Dec 2026 lowered the first failing degree to $8$ (Gowda) and $10$ (Newton), and Gowda claims a failure at every $q\ge 8$. Degree $7$ is the only undecided case.

### Model and design space

Zero-field uniform ferromagnet

$$H=-J\sum_{\{i,j\}\in E}s_is_j,\qquad J>0,\quad s_i\in\{-1,+1\}.$$

The infinite graph $G$ is simple and connected. It is embedded in the Euclidean plane and is periodic under two independent translations, with finitely many vertices and edges per cell. Edges meet only at common endpoints, and faces are bounded topological disks. Physical self-loops and repeated physical bonds are forbidden. A bond to a translate of the same vertex orbit is not a loop. Bends do not create spins, and coupling does not depend on drawn length. Cell size, geometry and topology are free. The graph need not be regular or a triangulation.

Let $\Delta(G)$ be the actual largest number of distinct physical neighbours. Let $\theta(G)=k_BT_c(G)/J$, where $T_c$ is the infinite-volume spontaneous-magnetization transition with plus boundary conditions. Write $t_c(G)=\tanh(1/\theta(G))$.

### The curve (exact definition, arXiv:2605.10017v2)

$$t_0=t_\triangle=2-\sqrt3,\qquad A=\frac{2}{\ln 2},$$

$$g(t)=\frac{2t}{1+t+\sqrt{1+6t-7t^2}},\qquad h(t)=g^{-1}(t)=\frac{t(1+t)}{1-t+2t^2}\qquad(0<t<1).$$

$g$ is the exact star–triangle map of one iterative triangulation. It doubles the maximum degree, and the Apollonian lattices have critical weights $g^n(t_0)$ at degree $6\cdot 2^n$. Define (JWB Eq. (76))

$$\kappa_\triangle=\kappa(t_0)=\lim_{n\to\infty}\left(\frac{1}{g^n(t_0)}-2n+2\ln n\right),$$

and (JWB Eq. (84) with $q_{\max}^{\triangle}=6$)

$$K_\triangle=A\ln 6-\kappa_\triangle-2\ln\ln 2 .$$

For integer $q\ge 6$ (JWB Eqs. (14), (93))

$$t^*(q)=\lim_{n\to\infty}h^{n}\!\left(\Bigl[A\ln(2^nq)-2\ln\ln(2^nq)-K_\triangle\Bigr]^{-1}\right),\qquad
\theta^*(q)=\frac{1}{\operatorname{artanh} t^*(q)} .$$

$K_\triangle$ is the **exact limit** above. Numerically $\kappa_\triangle=4.8793126894\ldots$ and $K_\triangle=1.0236381531650\ldots$. It is **not** the rounded value $K_\triangle=1.024$ printed in JWB Eq. (93). That value lowers the curve by about $2.3$–$3.1\times10^{-4}$ and puts $\theta^*(6)\approx 3.640723$ below the exact triangular-lattice temperature $4/\ln 3=3.640957$, and $\theta^*(12)$ below Laves-Star. With the exact constant, $\theta^*(6\cdot2^k)$ equals the Apollonian lattice temperatures exactly: $\theta^*(6)=4/\ln3$, $\theta^*(12)=5.0070496905\ldots$ (Laves-Star).

An equivalent form, used by the checker with a proved error bound, is

$$\frac{1}{t^*(q)}=\lim_{n\to\infty}\eta^{n}\!\Bigl(Y_n+A\ln\tfrac q6\Bigr),\quad Y_0=2+\sqrt3,\quad Y_{n+1}=\frac{Y_n+1+\sqrt{Y_n^2+6Y_n-7}}{2},\quad \eta(y)=y-2+\frac{4}{y+1},$$

with $0\le \eta^n(Y_n+C)-1/t^*(q)\le 4C/(Y_n+1)$ for $C=A\ln(q/6)$. Certified values: $\theta^*(7)\in[3.932253,\,3.932299]$ and $\theta^*(8)\in[4.190748,\,4.190832]$.

### Completion target

Let

$$q_{\min}=\min\{\Delta(G):\ \Delta(G)\ge 6,\ \theta(G)>\theta^*(\Delta(G))\}.$$

Published bounds: $7\le q_{\min}\le 8$. The value $q=6$ is excluded by the Joseph–Boettcher theorem. The upper bound $8$ comes from Gowda's explicit 16-vertex degree-8 triangulation ($\theta=4.2234612738\ldots>\theta^*(8)$), which our checker independently reproduces. **Decide whether $q_{\min}=7$ or $q_{\min}=8$.** Either answer is complete:

- **$q_{\min}=7$:** an explicit allowed network with **actual** maximum degree $7$ and $\theta(G)>\theta^*(7)$. The best published degree-7 value is $3.910668$ (the $(7,7,7,3)$ lattice), $0.0216$ below the curve.
- **$q_{\min}=8$:** a proof that every allowed network with actual maximum degree $7$ (and $6$) satisfies $\theta(G)\le\theta^*(\Delta(G))$, with no cell-size cutoff. A finite unsuccessful search is not a proof. Results inside restricted classes, such as Newton's uniform upward-face decorations, are partial progress only.

### Submission and verification

`claim.json` is `{"schema":1,"q0":7}` or `{"schema":1,"q0":8}`, together with `network.json` (rational periodic-polyline format, `q_budget` = q0 = actual maximum degree) and `Solution.lean`.

The checker recomputes the periodic drawing, simplicity, infinite-cover connectivity, disk faces and actual degree. It derives the signed critical polynomial of the torus quotient (Cimasoni–Duminil-Copin), isolates its unique root in $(0,1)$ exactly, and compares it with a certified enclosure of $t^*(q_0)$. Overlapping intervals are never accepted. The Lean target is the frozen `IsingUpperBound.NoCounterexampleBelow q0`. It quantifies over every allowed network of each actual degree $6\le q<q_0$, and the frozen definition of `candidateWeight` uses the exact `kTriangle` above. Proofs are checked in isolated trusted/untrusted/sealed containers with kernel replay. For $q_0=8$ the paired checker combines the proof with the published degree-8 witness. For $q_0=7$ it combines a degree-7 witness with the degree-6 exclusion. Partial results (a witness alone, or a proof alone) are reported as bounds, with `minimum_degree_verified:false`.

## Best known result

- Joseph and Boettcher (2026): $q=6$ is sharp, so $\theta\le 4/\ln3=\theta^*(6)$.
- He, v1.0, 30 Nov 2026: degree-192 counterexample.
- **Gowda, 14 Dec 2026** (v1.0 https://doi.org/10.5281/zenodo.25177556, v1.1 https://doi.org/10.5281/zenodo.25194727): explicit counterexamples at $q=8,9,10,11$ and $12$, and a claimed counterexample at every $q\ge 8$. The degree-8 lattice has 16 vertices per cell and $\theta=4.2234613$ against $\theta^*(8)=4.19075$–$4.19083$. Degree $7$ is stated open.
- **Newton, 14 Dec 2026** (https://doi.org/10.5281/zenodo.25183412): independent counterexamples at $q=10$ (56 sites), $q=11$ (6 sites, $\theta=4.857117$) and $q=12$ (7-site triangulation, $\theta=5.016024$). Within the class of identical upward-face decorations of the triangular lattice, $q=7,8,9$ cannot violate the curve. That is a restricted result, not a general lower bound.
- Our exact checker reproduces Gowda's $q=8$–$12$ lattices and Newton's $q=11$, $12$ lattices from the paper descriptions. It also confirms that the best known degree-7 lattice ($\theta=3.9106681$) stays below $\theta^*(7)$.
- **Current range: $7\le q_{\min}\le 8$. Only "is degree 7 enough?" remains.**

## Why it matters

Fixing the neighbour count at seven tests whether one spare bond per site, beyond the optimal triangular lattice, is enough to break the Apollonian design limit. Both 14 Dec preprints point to a one-edge bottleneck at seven, but neither proves it. The answer is a crisp yes/no: either a single exact lattice or a universal exclusion theorem.

## How an answer can be checked

A "yes" answer is one rational periodic network checked exactly: geometry, degree, signed critical polynomial, certified root, and the exact-$K_\triangle$ curve. A "no" answer is a Lean proof of the frozen `NoCounterexampleBelow 8`, checked in isolated containers with kernel replay. The correspondence between topology, the Ising model and the critical polynomial is source-backed (Cimasoni–Duminil-Copin), not formalized in Lean.

## Materials

Revised package (local draft, to be pinned after approval): statement, checker, exact-curve tests (`trials/test_exact_curve.py`), the reproduced Gowda degree-8 witness and the degree-7 below-curve control.

## Sources

- Joseph and Boettcher, *Exact critical-temperature bounds for two-dimensional Ising models* (2026), https://arxiv.org/abs/2601.02502 .
- Joseph, Walsh and Boettcher, *Families of planar lattices with arbitrarily high Tc for the ferromagnetic Ising model*, arXiv:2605.10017v2, Phys. Rev. E 114, 024133 (2026). Eqs. (14), (76), (84), (93).
- Zixuan He, *Periodic planar triangulations beyond an Apollonian Ising bound*, v1.0, 30 Nov 2026, https://doi.org/10.5281/zenodo.24699098 .
- Nathan Orlando Gowda, *Refuting Apollonian Ising Optimality for Every Coordination Number q_max ≥ 8*, 14 Dec 2026, v1.0 https://doi.org/10.5281/zenodo.25177556 ; v1.1 https://doi.org/10.5281/zenodo.25194727 .
- Tony Newton, *Counterexamples to the Apollonian Ising Temperature Bound*, 14 Dec 2026, https://doi.org/10.5281/zenodo.25183412 .
- Cimasoni and Duminil-Copin, *The critical temperature for the Ising model on planar doubly periodic graphs* (2013), https://doi.org/10.1214/EJP.v18-2352 .
