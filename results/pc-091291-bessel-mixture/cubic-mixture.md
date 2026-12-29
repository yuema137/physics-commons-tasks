# A positive Bessel mixture and a four-hole criterion on the cubic torus

Partial result for [PC-91291](https://github.com/OpenRSI-Foundation/physics-commons/issues/11607).
Use the even cubic tori and unit weights of the question, $V=L^3$,
$z_j=[t^{2j}]Z_G(t)$, $\Psi_L(s)=Z_G(s/V)/z_0$. The
[proposer's fixed note, Sections 3, 5 and 7](https://github.com/DelicateNorman/matching-zero-edge/blob/c5d9fab32cd09896a7c4e810d5777b90f54c0f0c/proof.md)
gives two-sided Bessel bounds and identifies $4z_2z_0/z_1^2\to1$ as
a necessary diagnostic. The finite-size ratio need not equal one.

**Theorem.** Every subsequence admits a further subsequence on which,
locally uniformly for complex $s$,
$$
 \Psi_L(s)\longrightarrow \int I_0(s\sqrt x)\,d\lambda(x)
$$
for a probability measure on $[0,1]$ (in fact $[0,1/6]$ using the
note's upper bound). More precisely for each fixed integer $j\ge1$
$$
 d_{j,L}:=\frac{4^j(j!)^2 z_j}{V^{2j}z_0}
   =\int x^j\,d\lambda_L(x)+o(1)
 \tag{1}
$$
with the **same** explicit finite-volume probability law for every $j$.
Consequently
$$
 \liminf_L 4z_2z_0/z_1^2\ge1,\qquad
 4z_2z_0/z_1^2\to1
 \quad\Longleftrightarrow\quad
 \Psi_L(s)-I_0(s\sqrt{A_L(0)})\to0
$$
locally uniformly. Thus for the first test in Section 7 it suffices
to prove just $A_L(0)\to a^2>0$ and the four-hole diagnostic; no
higher coefficients need be controlled separately. This does not
establish either numerical limit or uniformity for $Vt\to\infty$.

## Layer averages

Recall the real symmetric layer matrix $W$ of Section 3 at activity
zero. Its indices are subsets of a horizontal layer of $m=L^2$ sites.
The entry for disjoint subsets is the perfect matching count after
removing both subsets from the layer, and otherwise zero. Thus
$z_0=\operatorname{Tr}W^L$; complementing column indices gives a
triangular matrix with unit diagonal when ordered by size. Let
$b_x(S,T)=1_{\{x\notin S,\ T=S\cup\{x\}\}}$.
Replacing $W$ by $b_xW=Wb_x^*$ deletes $x$; multiple deletions in a
layer use the product, zero on repetitions. These facts follow by
gluing across the prescribed seams.

Let $B_0,B_1$ be averages of the $b_x$ over the two horizontal
parities separately, normalized by $2/m$. They are contractions,
commute, and each $B$ satisfies
$$
 BW=WB^*,\qquad \|[B,B^*]\|\le2/m,
$$
since distinct sites act on separate bits. Set $U=\operatorname{sign} W$,
$\rho=W^L/z_0$. Thus $U^2=1$ and $W/z_0^{1/L}=U\rho^{1/L}$.
We prove two estimates in unnormalized Schatten norms:
$$
 \|(UBU-B^*)\rho^{1/2}\|_2=o(1),\qquad
 \sup_{\epsilon\le a\le1}\|[\rho^a,B]\|_{1/a}=o_\epsilon(1)
 \quad(\epsilon>0).
 \tag{2}
$$
The second also holds for $B^*$ and $UBU$.

In a real orthonormal eigenbasis pair indices with $|w_i|\ge|w_j|$,
$r=w_j/w_i$, $u=|r|$, $p_i=w_i^L/z_0$. As in Section 3,
$B_{ji}=rB_{ij}$ and
$$
 \sum_{i<j}^{\rm ordered} p_i |B_{ij}|^2(1-u^L)(1-u^2)
 =\operatorname{Tr}\rho[B,B^*]\le 2/m ,
$$
where indices are sorted by decreasing absolute eigenvalue.
The first squared norm in (2) has pair contribution
$(p_i+p_j)|B_{ij}|^2(1-u)^2$ (diagonal zero), hence is at most $4/m$.
For $z=1/2+iy$ the squared Hilbert-Schmidt commutator norm has
pair contribution
$$
 p_i |B_{ij}|^2(1+u^2)|1-u^{Lz}|^2.
$$
Since $|1-v^z|\le C(1+|y|)(1-v)$ for $0<v\le1$ (split at $1/2$
and integrate the derivative above it), and $1-u^L\le L(1-u^2)$,
this norm is at most $C(1+|y|)\sqrt{L/m}$ **before squaring**.
This is where the transverse area growing faster than $L$ matters.

Interpolate $e^{z^2}[\rho^z,B]$ in the strip $0\le\Re z\le1/2$,
with operator norm at the left bounded by two and Hilbert-Schmidt
norm at the right bounded by $C\sqrt{L/m}$. The Schatten three-lines
bound at $a$ is $C(L/m)^a$ in norm $1/a$. Explicitly, for a norming
dual matrix with singular values $s_i$ in unit $\ell^{1/(1-a)}$,
keep its two unitary factors fixed and replace positive singular
values by $s_i^{(1-z)/(1-a)}$, leaving zeros zero. The trace pairing
then has boundary test norms one in trace and Hilbert-Schmidt norm,
respectively, proving the bound by scalar three-lines. For $a>1/2$
use $\rho^a=(\rho^{a/2})^2$ and Schatten Holder. This proves (2).

## Freezing finitely many insertions

Choose $j$ sites independently uniformly from each **spatial** color,
with replacement. Count repetitions as zero. The mean ratio of the
remaining perfect matching count to $z_0$ is precisely $d_{j,L}$:
each matching with $2j$ holes occurs $(j!)^2$ times in the ordered sum.
The layer indices are independent uniform on $0,\ldots,L-1$.
Conditional on them, a spatial color $c$ insertion at height $h$
is $B_{c+h\bmod 2}$ before the layer matrix.

Read the trace starting at height zero. Moving all $U$ factors to the
right conjugates each insertion by $U^h$ and leaves no final sign.
In cyclic order we therefore have a trace of alternating contractions
$X_h=U^h B_{c+h\bmod 2} U^h$ and $\rho^{a_i}$, where $a_i$ are
cyclic gaps divided by $L$, summing to one. This trace has modulus
at most one by Schatten Holder, including zero gaps.

Except with probability $O_j(\epsilon+1/L)$ all gaps are at least
$\epsilon$. There we may move all powers of $\rho$ to the right,
at total trace error $o_{\epsilon,j}(1)$: for each swap use (2)
in norm $1/a_i$ and Holder with the other powers. In the resulting
trace against $\rho$, replace each odd-height insertion by
$B_{1-c}^*$. Indeed a bounded word can be cycled past $\rho$ with
trace-norm error $o_j(1)$ by (2) at $a=1$ and the product rule.
With the difference immediately before $\rho$, its trace-norm cost
is bounded by $\|(UBU-B^*)\rho^{1/2}\|_2\|\rho^{1/2}\|_2$.
Finally reorder in the original sampling order, at cost $O_j(1/m)$
by the bit commutators. All replaced traces remain bounded by one.
Let $L\to\infty$ and then $\epsilon\downarrow0$; thus the expected
error vanishes without conditioning the final average on the gaps.

Now the independent fair height parities average the color-zero
insertions to $D=(B_0+B_1^*)/2$ and the color-one insertions to
$D^*$. Taking the sampling order alternating, the answer is
$\operatorname{Tr}((D^*D)^j\rho)+o(1)$. This proves (1) with the
spectral law of the positive contraction $D^*D$ in state $\rho$.

## Consequences

The trace bound gives $0\le d_{j,L}\le1$ even without fixing $j$.
Compactness and the summable majorant on complex disks now give the
mixture assertion. The note's real-axis upper bound
$I_0(s/\sqrt6)$ excludes mass above $1/6$ by exponential growth
($I_0(y)$ is the circular average of $e^{y\cos\theta}$).
Since $d_{1,L}=A_L(0)$ is bounded away from zero by Taggi's lower
bound cited in the question, $d_{2,L}/d_{1,L}^2=4z_2z_0/z_1^2$
has liminf at least one by nonnegative variance. Convergence to one
is equivalent to vanishing variance of $\lambda_L$. By Lipschitz
continuity of each fixed power on $[0,1]$ this gives
$d_{j,L}-d_{1,L}^j\to0$ for every fixed $j$, proving the claimed
uniform approximation; the reverse follows from coefficient extraction.

In particular on a mixture subsequence the bounded-window limit of
$A_L(s/V)$ for real $s\ge0$ is
$$
 \frac{\int x I_0(s\sqrt{x})\,d\lambda(x)}
      {\int I_0(s\sqrt{x})\,d\lambda(x)} .
$$
This follows by applying $\partial_s^2+s^{-1}\partial_s$ to the
normalized partition function as in Section 7. The ratio is strictly
increasing for positive $s$ unless the mixing law is a point mass:
the logarithmic derivative in $s$ of the weight is strictly increasing
in $x$, since $s$ times that derivative is the mean of $2j$ under
the Bessel series weights, increasing with the tilt $x^j$. Thus a
nondegenerate limiting law would itself disprove the joint limit.

There is also a constraint across the two tests. For **each** such
subsequence there is a further diagonal with $s_L\to\infty$,
$s_L/V\to0$ and $\mathbb E_{s_L/V}N/s_L\to\sqrt{\max\operatorname{supp}\lambda}$.
Indeed the displayed ratio tends to the upper support endpoint as
$s\to\infty$ by exponential tilting (compare two separated intervals
using the circular integral). Choose successive integer $s$ and sizes
with ratio approximation error below $1/s$ and $V>s^2$. The note's
inequality (4) bounds the difference between $A_L(s/V)$ and the
squared density response by $2/(\sqrt6\,s)$. Thus if the bulk test
holds with amplitude $a$, all mixing laws have upper endpoint $a^2$;
in that case just $\liminf_L A_L(0)\ge a^2$ suffices for the entire
joint limit, since a mean at the upper endpoint forces a point mass.
