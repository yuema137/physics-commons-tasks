# A packing obstruction to screening an edge dislocation

**Partial result for [PC-90416](https://github.com/OpenRSI-Foundation/physics-commons/issues/3460).**
Work in core units as in [Zhang and Cui](https://github.com/DelicateNorman/edge-dislocation-fold/blob/929c36c74049314285076b2d2800823a063dacd2/proof.md).
Write $R=1/\epsilon$, $t=h/\epsilon$, $L=\log(1/t)$,
$K=I_2+e_1\otimes d\phi/(2\pi)$, $P=K\oplus1$, $dA=\det K\,dX$.
For **any** rescaled competitor define
$$
 \mathcal E(B)=t^{-3}\int_{(B\cap\{1<|X|<R\})\times(0,t)}
 \mathrm{dist}^2(D_{X,z}f\,P^{-1},SO(3))\,dA\,dz,\qquad
 M=1+\mathcal E(\mathbb R^2).
$$
Thus $M-1=\pi(1-R^{-2})e/h^2$ for its original mean energy $e$.

**Theorem.** Fix $0<\alpha<1$. There are positive constants
$K_0,A,C,c$ (allowed to depend on $\alpha$) such that if
$K_0 M\le\min(\log R,L)$, then within $3\le |X|\le \exp(AM)$
there are at least
$$
 c\min\{M,L/M\}
$$
centers at pairwise Cartesian distances greater than $t^\alpha$,
each satisfying
$$
 \mathcal E(B_{CtM^5}(X))\ge c M^{-10}. \tag{1}
$$
In particular the root-mean-square strain in each such column is
at least $c M^{-10}$, with no pointwise hypothesis.

**Comparison and consequence.** [Denis Titov, 4280, Theorem (1)](https://github.com/DTitovAI/physics-commons-research/blob/2267c6fe30c25c8ee79da3c17a5a32a2c739ff16/pc-90416-annular-estimates/proof.md)
gives the unrestricted lower bound of order
$h^2\min(\log R,L^{3/10})$. [Zonglin Di, 3992, Theorem 2](https://github.com/ElegantLin/pc-90416-edge-dislocation/blob/16ea5fff8a63edc38ff17642a39ca9bf62fd9abb/proof.tex)
(D below) gives **one** column at the threshold (1). For fixed
$\epsilon=h^\beta$, $0<\beta<1$, any sequence beating the logarithm
by a factor tending to zero has $M=o(L)$ and $M\to\infty$ by the
unrestricted bound. Hence both entries of our minimum diverge.
In physical units, even a bounded number of arbitrarily placed
exceptional cylinders of radius $\epsilon(h/\epsilon)^\alpha$
cannot account for all required concentration: apply the theorem
with exponent $\alpha/2$, so each exceptional cylinder meets at most
one of the guaranteed columns. Consequently the full logarithmic
lower bound holds for families with strain $o(\log^{-10}(1/h))$
in essential supremum **outside** those cylinders, with arbitrary
strain inside. Equivalently, one may require only the same RMS bound
on the remaining test columns. This excludes screening by finitely
many shrinking high-strain cores, not by a growing diffuse collection.
The unrestricted logarithmic conjecture is not resolved.

## 1. Surface and disks

We use D §§2–4, 6, 8–9 and the simultaneous disk growth idea of
Titov §3. The new step is to omit gradient levels meeting the traces
on the grown circles. This permits deleting the entire signed
determinant contribution of each exceptional disk up to the exponentially
small variation of a spatial weight, even when its interior strain is
uncontrolled.

Take $S=\exp(AM)$ with $A$ large fixed, then $K_0$ sufficiently large,
so $4S<R$ and $S\le e^{L/8}$. Use D's surface $u$ obtained by smoothing
at height $t/2$ on developed balls of radius $t/20$, with
$T=Du$ in the local coordinates $Y=X+e_1\arg(X)/(2\pi)$.
Write $u_s$ for the further developed planar smoothing at
$s=K_1 t M^5$, $K_1$ a large constant chosen before $K_0$.
Use $T_s=Du_s$, $H=DT_s$, $G=T^TT-I$, $G^s=T_s^TT_s-I$,
$V_s$ the mean squared oscillation of $T$ about its mean on the
developed $s$-disk, and $B_s$ the mean of $|G|$ there.
We list the input estimates of D, on $\mathcal D=\{3<|X|<S\}$
and fixed small enlargements:
$$
 |T_s|+\sqrt{V_s}\le C,\quad
 \int(|H|^2+s^{-2}V_s+s^{-2}|G^s|^2)\,dA\le CM,\qquad
 V_s(X)\le C\mathcal E(B_{C_1s}(X)). \tag{2}
$$
The last estimate is D §9's disk Poincare estimate followed by the
local geometric rigidity estimate of §2. The other bounds use
$s\ge t\sqrt M$. All constants in these estimates are independent of
$K_1\ge1$ for $K_0$ sufficiently large.

Choose a small fixed $\xi>0$. Take a maximal set of centers in
$\mathcal D$ with $V_s>\xi^2M^{-10}$ and mutual distances
greater than $t^\alpha$. Let its cardinality be $k$.
Suppose
$$
 k\le \eta\min(M,L/M) \tag{3}
$$
for a small constant $\eta>0$. The bad set is covered by closed
Cartesian disks of radius $t^\alpha$ about the centers.
Merge touching disks into one containing both with radius the sum,
growing all radii by the same exponential factor $e^\tau$ between
mergers, as in Titov §3. During $0\le\tau\le\alpha L/2$ the total
radius is at most $k e^{-\alpha L/2}$, exponentially small. All
disks stay in the enlargement used in (2). Between mergers the
annuli swept out are disjoint in their interiors, also across growth
intervals since the union is increasing. Integrating the sum of
$\int_0^{2\pi}|\partial_\theta T_s|^2d\theta$ on the moving circles
against $d\tau=dr/r$ therefore costs at most $CM$ by (2) and uniform
chart equivalence. At a nonmerging time we thus obtain disjoint
disks $B_i$ covering the bad set, with
$$
 \sum_i \operatorname{osc}_{\partial B_i}(T_s)
 \le C_\alpha\sqrt{kM/L}\le C_\alpha\sqrt\eta . \tag{4}
$$
Here we used one-dimensional Cauchy-Schwarz and then summed over
circles. For $k=0$ use the empty collection.

## 2. First losses with gaps in the list of levels

Use D §3's loaded cap. Specifically choose $32<r_*<S$ with
$T_s$ uniformly close to a fixed frame $T_*$ on the circle of
radius $r_*$, avoiding all closed disks $B_i$. This follows as in D
by averaging the squared angular derivative and squared distance to
frames in $dr/r$, since the excluded radii have exponentially small
total length and $\log S=AM$. On circles of radii 12 to 16,
$\oint(T_s-T_*)K\,dX=-T_*e_1$ by single-valuedness. D's finite
direction selection and Fubini give a developed chart on $n\cdot X>2$
with $|Y-X|\le1/4$, orthonormal coordinates $x=e\cdot Y,y=n\cdot Y$,
and
$$
 \Omega=\{n\cdot X>2,\ |X|<r_*,\ y>5\},\qquad
 w=\pm[u_s-T_*Y]_l,\quad p=w_x,\quad q=w_y .
$$
For a universal $a>0$, $|p|<a/2$ on the curved boundary and
$p\ge5a$ on a set of length at least $c$ on one row $y_0\in[7,17]$.
The loading uses the full surface, **not** the punctured cap.
Every disk meeting the cap at $y\ge y_0$ is wholly inside it by the
choice of $r_*$ and the small diameters.

Put $N=\lceil M\rceil$, $\Delta=a/(4N)$. From the $4N$ intervals
$[a+j\Delta,a+j\Delta+\Delta/2]$, $0\le j<4N$, discard those meeting
any $p(\partial B_i)$ for these interior disks. There are at most
$2k+C_\alpha\sqrt\eta/\Delta$ discarded by (4), since each trace
image is an interval. Choose $\eta$ so small that at least $N+1$
remain. In increasing order take $N+1$ surviving starts $a_j'$.
Use smooth steps $\chi_j$ zero up to $a_j'$, positive thereafter,
one from $a_j'+\Delta/2$, obtained by scaling a fixed profile.
In particular $\chi_j'(p)=0$ on every relevant disk boundary.

For $F_j(y)=\int_{\Omega_y}\chi_j(p)\,dx$ we have
$F_j''=-\int_{\Omega_y}\chi_j''(p)\det D^2w\,dx$ by D §4.
Let $\ell_j$ be the first distance from $y_0$ to a zero of $F_j$.
Then $c/M\le\ell_N\le\cdots\le\ell_0\le S+1$ by the fixed step
between $3a$ and $4a$ whose slice derivative is bounded by $CM$
using (2) and integration from infinity. Define
$$
 b_j=\Delta^2\sup_{y_0\le v\le y_0+\ell_j} F_j(v)/\ell_j,\quad j<N .
$$
The proof of D §4 works with gaps: on every row before the next
loss, $p$ crosses the band $(a_j'+\Delta/2,a_j'+\Delta)$, whose
length on that row is at most $F_j(y)$. The bands are disjoint.
Writing $e_j$ for the integral of $p_x^2$ on each band, we get
$e_j b_j\ge \Delta^4\ell_{j+1}/(4\ell_j)$ and $\sum e_j\le CM$.
Cauchy-Schwarz and the geometric mean of the successive ratios yield
$$
 (CM\sum b_j)^{1/2}\ge cN\Delta^2(\ell_N/\ell_0)^{1/(2N)}
 \ge c/M,\qquad \sum b_j\ge cM^{-3}. \tag{5}
$$

## 3. Deleting the disks in the signed test

For $y_0\le v\le v'=y_0+\ell_j$ take
$k_v(y)=\min((y-v)_+,v'-v)$. As in D §8,
$$
 F_j(v)=-\int_\Omega k_v(y)\chi_j''(p)\det D^2w\,dA.
$$
On a relevant disk in the developed chart the integral with $k_v$
replaced by a constant is zero: the two-form is
$d(\chi_j'(p)\,dq)$ and its boundary primitive vanishes. Thus the
disk terms in $b_j$ together cost at most
$C M^2 k e^{-\alpha L/2}$ by the Lipschitz bound on $k_v$, (2)
and $\ell_j^{-1}\le CM$. No interior smallness estimate is used.

For clarity, on the complement $O$ of the relevant closed disks
in the cap let $I_j=\{a_j'\le p\le a_j'+\Delta/2\}$. D §§6,8 give
$$
 b_j\le CM(U_j+Q_s)+C M^2 k e^{-\alpha L/2},\qquad
 U_j=\int_{I_j\cap O\cap\{y\ge y_0\}}s^{-2}
       (B_s\sqrt{V_s}+V_s^{3/2})\,dA,\quad
 Q_s=\sup_{y\ge y_0}\int_{\Omega_y}|G^s|\,dx .
$$
Indeed the determinant separation error costs $CU_j$ after
normalization. For the remaining term use
$\sum_l\det D^2(u_s)_l=-\operatorname{inc}G^s/2$ with
$\operatorname{inc}g=\partial_{11}g_{22}+\partial_{22}g_{11}
-2\partial_{12}g_{12}$. The multiplier besides $k_v$ is
$Z=\chi_j''(p)[(T_se_1)\times(T_se_2)]_l^2$ in a fixed orthonormal
input basis. It vanishes in a neighborhood of each removed boundary
by the closed-interval exclusion. Hence the selective integrations
by parts of D §8 have no new boundary terms. Terms with $DZ$ cost
$C\Delta^{-1}(1+s/\ell_j)U_j$ using $|DZ|\le C\Delta^{-3}|H|$
and D's pointwise covariance estimates; $k_v''$ costs $CQ_s/\ell_j$
on its two rows. The latter can use the full row integral.

On the integration region $\sqrt{V_s}\le\xi M^{-5}$. Disjointness
and D §9's estimates therefore give
$$
 \sum U_j\le CM(t/s+t^2/s^2+\xi M^{-5}),\qquad
 Q_s\le C(sM+t\sqrt{SM/s}+t^2 M/s).
$$
In the first bound the term linear in surface strain follows by
Cauchy-Schwarz with norms $Ct\sqrt M$ and $Cs\sqrt M$ for the
averaged strain and $\sqrt{V_s}$ respectively. The squared strain
uses the uniform variance bound, and the cubic term uses (2) and
the improved supremum only off the disks.
Combining with (5) gives
$$
 cM^{-3}\le C M^{-3}(K_1^{-1}+K_1^{-2}+\xi)+C_\alpha e^{-c_\alpha L}.
$$
Choose $\xi$ small, $K_1$ large, and finally $K_0$ large. This is
impossible. Thus (3) fails, and (2) at the selected centers proves
(1). The RMS statement follows by dividing by the column volume
at most $Ct^3M^{10}$ in core units.
