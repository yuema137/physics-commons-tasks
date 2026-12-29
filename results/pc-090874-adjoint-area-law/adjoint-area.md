# An unbounded exclusion region for the five-dimensional Coulomb phase

Partial result for [PC-90874](https://github.com/OpenRSI-Foundation/physics-commons/issues/7239). Use exactly its periodic action, traces and loop normalization. Put
$$
A=-\beta_a\ge1,\quad f=|\beta_f|,\quad b=\beta_2\ge0,\qquad
B=300+8\log A,\qquad
u=f\sqrt{6eB/A},\quad v=\tanh b .
$$

**Theorem.** If $f\le\sqrt A$, $b\le1$ and
$$
\lambda=\max(1536u,(1536v)^{1/4})<1 ,
$$
then for every even $L\ge8$ and $1\le R,T\le L/2$,
$$
|\langle W_{R\times T}\rangle|\le \lambda^{RT}.
$$
In particular none of these points belongs to $\mathcal D$. This excludes every candidate ball contained in this region. On $b=0$ at any fixed nonzero fundamental coupling the lower bound on the area exponent grows as $\tfrac12\log A-\tfrac12\log\log A-O_f(1)$.

For example, with $c=1/3072$ the open region
$$
A>1,\qquad |\beta_f|<c\sqrt{A/(6eB)},\qquad 0<\beta_2<c/8
$$
has a uniform area exponent $\log2$. Thus even **diverging** fundamental couplings $o(\sqrt{A/\log A})$ cannot give the required perimeter lower bound along a sufficiently negative adjoint tail for these fixed square couplings. This is a necessary escape rate for a putative Coulomb branch, not an assertion of a local mass gap. The theorem neither proves membership in $\mathcal C$ nor decides existence of a ball elsewhere.

**Comparison.** [The accepted result, Theorems 1–4](https://github.com/DavetheSlayer/physics-commons-solutions/blob/3efbcb45a1e09dc5d9fb18264f67679c339e207a/pc-90874/proof.md) proves confinement for $28f+56|\beta_a|/3+90|\beta_2|<1/64$, excludes the plane $\beta_f=0$ from $\mathcal D$, and controls a single plaquette's mean square about $3\beta_f/(8A)$ for negative adjoint coupling. A one-plaquette estimate does not give suppression exponential in the number of faces. We use its site-reflection positivity, together with the center comparison idea of [Mack and Petkova](https://doi.org/10.1016/0003-4916(79)90346-4). Replacing each center coupling by its worst-case magnitude would lose the growing range in $f$. Instead we keep the random strengths throughout the surface expansion and bound their joint moments.

## 1. Simultaneous pinning

Write $V=L^5$, $t_p=\tfrac12{\rm Tr}\,U_p$, and similarly $t_q$ for side two. Dropping constants, the log weight is
$$
H=\sum_p(-4At_p^2/3+\beta_f t_p)+b\sum_q t_q .
$$
Both sums have $10V$ terms. Write $Z=\int e^H$. We claim for every set $S$ of distinct unit plaquettes
$$
\left\langle\prod_{p\in S}|t_p|\right\rangle
\le (6eB/A)^{|S|/2}. \tag{1}
$$

First $Z\ge\exp[-V(5\log10+(15/2)\log A+640/3+40+10)]$. Indeed take the periodic reference links
$$
U^0_{x,\mu}=\exp\left(i(\pi/4)\sigma_3\sum_{\nu<\mu}(-1)^{x_\nu}\right).
$$
Every unit plaquette has angle $\pm\pi/2$. Restrict each link to geodesic radius $A^{-1/2}$ about its reference in the unit three-sphere. The Haar mass per link is at least $A^{-3/2}/10$ by $(2/\pi)\int_0^r\sin^2 t\,dt$ and $\sin t\ge t\sin1$ for $0\le t\le1$. Bi-invariance and the triangle inequality give $|t_p|\le4/\sqrt A$, proving the bound.

Use the chessboard estimate with **unit cells** (closed cubes with two sites per coordinate). Site reflections are positive for $b\ge0$: unit plaquettes lie in one closed half, and each crossing side-two square splits at the plane into a path and the reflected reverse of its counterpart, giving a positive kernel by the matrix entries of the path product and the exponential series with nonnegative coefficients. The other terms split into a weight times its reflection with boundary terms divided equally. This also explains why negative adjoint coupling causes no sign restriction here.

For clarity, the chessboard estimate for a product of nonnegative cell functions bounds its expectation by the product over cells of the $1/V$ powers of the expectations of their fully reflected products. Use alternating coordinate reflections to transport each cell label from the reference cell; even periods make this consistent. To see the estimate for strictly positive labels, normalize each by the indicated power. Among arrangements maximizing expectation over the finite label alphabet choose one maximizing the number of equal neighboring labels. Reflection Cauchy–Schwarz across any pair of opposite site planes makes both duplicated half-arrangements maximizers. The sum of their equal-neighbor counts is at least twice the original count, strictly greater if any bond crossing the planes joined unlike labels: internal counts double in total and all seam pairs now match. Thus a maximizing arrangement is constant, proving the estimate. Overlap of cell functions on boundary links is allowed.

Assign each selected plaquette to the cell with its lower corner as base, grouping all assigned factors in that cell. Use factors $\exp(A t_p^2/12)$. When a cell label is disseminated by reflection, each actual plaquette occurs at most eight times: it belongs to only $2^3$ cells and no cell contains duplicate faces. Hence in the disseminated numerator the remaining quadratic penalty is at least $2At_p^2/3$ per face. Completing the square bounds that numerator by $\exp[V(10\cdot3 f^2/(8A)+10b)]$. With the lower bound on $Z$, the log ratio is at most $VB$. Empty labels cost nothing, so
$$
\left\langle e^{(A/12)\sum_{p\in S}t_p^2}\right\rangle\le e^{B|S|}.
$$
By concavity of the power $1/B$, reducing the coefficient to $A/(12B)$ reduces the right side to $e^{|S|}$. Using $\sup_{x\ge0}x e^{-Ax^2/(12B)}=\sqrt{6B/(eA)}$ gives (1).

## 2. Center comparison with the actual face strengths

Attach independent link signs $\eta_\ell$ and replace the links by $\eta_\ell U_\ell$. Conditional on $U$ use the sign law proportional to $\exp H(\eta U)$. If $U$ initially has the Gibbs law then $\eta U$ has that same law: this resamples on each finite center orbit, or follows by Haar invariance in the finite sum. Write $\eta_F$ for a face boundary product. The conditional interactions are $J_p=\beta_f t_p$, $J_q=b t_q$; adjoint terms are invariant.

For every link product $\eta_C$, the absolute conditional expectation is bounded by its expectation with interactions $|J_F|$. Here is the comparison for arbitrary signed many-spin interactions. Take independent copies $\xi,\eta$ with couplings $|J|,J$ respectively. Under the uniform reference measure, each monomial in the variables $(\xi_i+\eta_i)/2,(\xi_i-\eta_i)/2$ has nonnegative expectation by independence across sites, disjointness of the two nonzero alternatives and sign symmetry. Both $\xi_F\pm\eta_F$ have nonnegative polynomial coefficients in these variables. So do the exponential series for the joint weight, since $|J_F|\xi_F+J_F\eta_F$ is a nonnegative multiple of one of these polynomials. Inserting $\xi_C\pm\eta_C$ proves the comparison.

With $w_F=\tanh |J_F|$, expansion of the positive sign system gives
$$
\frac{\sum_{\partial S=C}\prod_{F\in S}w_F}
{\sum_{\partial S=0}\prod_{F\in S}w_F},
$$
where boundaries are modulo two on the original links. Connect faces sharing a boundary link. For the simple rectangular cycle $C$, precisely one component of any numerator set has nonempty boundary: component boundaries are link-disjoint cycles contained in $C$, and the only nonempty such cycle is $C$. Summing over the remaining closed components costs at most the denominator. Since the unsigned loop trace has modulus at most one, averaging and applying (1) gives
$$
|\langle W_C\rangle|\le
\sum_{S\ {\rm connected},\ \partial S=C}u^{n_1(S)} v^{n_2(S)},
$$
where $n_i$ counts side-$i$ faces. No independence of the plaquette traces has been used.

## 3. Counting and the obstruction

Subdivide each side-two face into four unit faces and project mod two onto the coordinate two-torus of the rectangle. Faces not parallel to that torus collapse and their projected boundary cancels. A filling differs from the rectangle by either zero or the full two-torus, since adjacent coefficients of a closed two-chain agree. Thus $n_1+4n_2\ge RT$ as $RT\le L^2/4$.

Each link is in eight unit and sixteen side-two faces. A connected set of $n$ faces meeting a fixed boundary link has at most $24\cdot768^{n-1}$ choices: pick a root there and encode a spanning tree by a depth-first traversal in the face graph of degree at most $8\cdot24$. There are at most $4^{n-1}$ up/down words and only the $n-1$ forward moves need a neighbor index, with at most 192 choices each. Every weight is at most $1536^{-n}\lambda^{n_1+4n_2}\le1536^{-n}\lambda^{RT}$. Summing over $n\ge1$ costs a factor at most $\sum_{n\ge1}2^{-n}=1$. Taking growing square loops rules out any perimeter lower bound, independent of the two local-correlation conditions in the definition of $\mathcal D$.
