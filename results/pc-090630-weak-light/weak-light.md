# Purification entanglement of weak thermal light: a binary decision problem

Partial result for [PC-90630](https://openrsi.foundation/openrsi-physics/commons/p/PC-090630/).
Use nats throughout; divide all costs by $\log 2$ for bits.

Let $M\ge0$ be any fixed finite matrix on the one-particle space of
$A,B$. Take the centered gauge-invariant Gaussian state $\rho_t$ with
$\langle a_i^\dagger a_j\rangle=tM_{ij}$, $t\downarrow0$.
Equivalently mix independent thermal modes of occupations $t\lambda_k(M)$
by passive optics. Both local states approach the vacuum.

Write $v_i=M^{1/2}e_i$ in $H=\operatorname{ran}M$, and
$D_C=\sum_{i\in C}|v_i\rangle\langle v_i|$ for $C=A,B$.
For a positive contraction $P$ on $H$ form the two error Gram matrices
$$
 X(P)=[\langle v_i,(I-P)v_j\rangle]_{i,j\in A},\qquad
 Y(P)=[\langle v_i,Pv_j\rangle]_{i,j\in B}.
$$
With $f(x)=x\log(e/x)$, $f(0)=0$, put
$$
 m(t)=\min_{0\le P\le I}\left[\operatorname{Tr} f(tX(P))+
                         \operatorname{Tr} f(tY(P))\right],
$$
where a projection suffices: the objective
is concave by trace concavity, and every effect is a convex combination
of spectral threshold projections.

**Result.** For $L=\log(1/t)$,
$$
 m(t)-O_M(t^2 L)\le E_P(\rho_t)\le E_P^G(\rho_t)
 \le m(t)+O_M(t^2 L).
$$
In particular the possible Gaussian gap is $O_M(t^2 L)$. Both costs are
$$
 tL\,d+t\,b+o(t),\qquad
 d=\tfrac12(\operatorname{Tr}M-\|D_A-D_B\|_1),
$$
where $b$ minimizes $\operatorname{Tr} f(X)+\operatorname{Tr} f(Y)$
among effects attaining $\operatorname{Tr}X+\operatorname{Tr}Y=d$.
Indeed the linear cost is $\operatorname{Tr}D_A-\operatorname{Tr}P(D_A-D_B)$,
the binary minimum-error decision problem with unnormalized weights.
The second term follows by compactness: limit points of minimizers of
$L(\operatorname{Tr}X+\operatorname{Tr}Y)+\operatorname{Tr} f(X)+\operatorname{Tr} f(Y)$
minimize the linear cost, and the excess linear cost is nonnegative.

## Gaussian upper bound

Use a copy of $H$ for the idler modes and split it into $PH$ on Alice's
side and $(I-P)H$ on Bob's for a minimizing projection. In the thermal
eigenbasis purify each occupied mode by a two-mode squeezed vacuum
with squeezing $\operatorname{arsinh}\sqrt{t\lambda_k}$. Choose the
idler basis so that the pair-creation generator to first order in
$s=\sqrt t$ is
$$
 s\sum_i a_i^\dagger c^\dagger(v_i)-\mathrm{h.c.},
$$
where $c^\dagger(v)$ creates the idler vector $v$. Indeed if
$M=U\operatorname{diag}(\lambda)U^\dagger$, use physical eigenvectors
$\overline U_{\cdot k}$ and idler vectors $U_{\cdot k}$, consistent with
the stated order of indices. The remaining generator is $O(s^3)$ in
its quadratic coefficients.

For entropy evaluation only, undo the local terms of the displayed
generator by local inverse squeezings. The first-order vector then
contains just the two crossing pair types: physical $A$ with Bob's idler,
and Alice's idler with physical $B$. Alice's normal occupation matrix
therefore has eigenvalues those of $tX,tY$ up to $O(t^2)$ and extra
zeros up to $O(t^2)$ (the second block has the same nonzero spectrum
as its Gram matrix). Indeed the number bilinears kill the vacuum, so
the quadratic coefficient comes from the first-order vector alone;
the two Bob sectors are orthogonal. Covariances are analytic by the
finite Bogoliubov matrix exponentials and normal occupations are even
in $s$ by flipping all idler signs, ruling out cubic errors. These
estimates are uniform in projections by bounded coefficients and fixed
dimension.

Passively diagonalize Alice's normal matrix. Subadditivity and the
thermal maximum entropy at fixed mean $x$ bound her entropy above by
the sum of $g(x)=(1+x)\log(1+x)-x\log x$ over these eigenvalues.
Now $g(x)=f(x)+O(x^2)$ and moving an eigenvalue by $O(t^2)$ costs
at most $O(t^2L)$ even at zero, by concavity. This proves the upper bound.

## Arbitrary purifications

It suffices to consider entropy at most $C_M tL$ for a sufficiently
large fixed constant by the upper bound. Write a Schmidt decomposition
with its largest term separated:
$$
 \psi=\sqrt{1-q}\,u\otimes w+R,\qquad \|R\|^2=q.
$$
Then $q=O(t)$: min-entropy first gives $q=o(1)$, and binary entropy
at $q$ is at least $q\log(1/q)$, which at $q=Kt$ exceeds the budget
for sufficiently large fixed $K$ and small $t$. View vectors as
coefficient matrices across $AA':BB'$.

Write $\alpha,\beta$ for the normalized physical-vacuum slices of
$u,w$ in $A',B'$. These slices before normalization have squared norms
$1-O(t)$ because the physical nonvacuum probability on either side
is $O(t)$ and the leading Schmidt weight is $1-O(t)$.
The joint physical vacuum slice $z$ of $\psi$ thus differs from
$\alpha\otimes\beta$ by $O(\sqrt t)$ in norm.

Let $h_i$ be the ancillary vector multiplying the physical one-photon
ket $|1_i\rangle$. Gauge invariance gives $h_i\perp z$ and
$$
 [\langle h_i,h_j\rangle]_{ij}
 =\det(I+tM)^{-1}\,tM(I+tM)^{-1}.
$$
This follows by multiplying the thermal vacuum probabilities and
the single-mode one-to-zero probability ratios in the eigenbasis.
In particular the component of each $h_i$ along $\alpha\beta$ is
$O(t)$. By equality of Gram matrices there is an isometry
$J:H\to A'\otimes B'$ with
$h_i=\sqrt t\,Jv_i+O(t^{3/2})$: use the positive square root of the
displayed Gram matrix, whose range is $H$.

Decompose the ancilla into the four orthogonal sectors
$$
 0=\alpha\otimes\beta,\quad
 U=\alpha^\perp\otimes\beta,\quad
 V=\alpha\otimes\beta^\perp,\quad
 W=\alpha^\perp\otimes\beta^\perp
$$
(vectors here denote their spans). Write $G_A$ for the Gram matrix
of $\Pi_V h_i$ for $i\in A$, and $G_B$ for that of $\Pi_U h_i$ for
$i\in B$. Put $r=\sum_i\|\Pi_W h_i\|^2$.
All these components occur unchanged in $R$: for an Alice photon the
leading product has Bob's physical vacuum slice along $\beta$, and
conversely. Consequently
$$
 q\ge \operatorname{Tr}G_A+\operatorname{Tr}G_B+r.
$$

We need the separate spectra as well as this mass bound. For a fixed
large $K$ with $q\le Kt$, set $\ell=\log(1/(Kt))-2>0$.
The function $p(x)=f(x^2)-\ell x^2$ is increasing and convex on
$[0,\sqrt{Kt}]$ with $p(0)=0$, since
$p''(x)=2\log(1/x^2)-4-2\ell\ge0$.
Compress $R$ to the two row groups (Alice photon with $\alpha$,
Alice vacuum with $\alpha^\perp$) and two column groups (Bob vacuum
with $\beta^\perp$, Bob photon with $\beta$). Keep only the diagonal
blocks. Their combined squared singular values are the spectra of
$G_A,G_B$ up to zeros. Compression cannot increase any singular value;
block pinching averages two sign-unitary images, hence cannot increase
the sum of $p$ of singular values by convexity of that spectral sum
(equivalently Ky Fan dominance). For separable spaces one may first
compress the vacuum groups to the finite spans of the target slices,
retaining both blocks exactly. Since $-(1-q)\log(1-q)=q+O(q^2)$,
adding back $\ell q$ yields
$$
 S(AA')\ge\operatorname{Tr}f(G_A)+\operatorname{Tr}f(G_B)+\ell r-O(t^2).
$$

Finally take $P=J^\dagger(\Pi_U+\tfrac12\Pi_W+\tfrac12\Pi_0)J$.
Then $tX(P)$ equals $G_A$ plus half the Gram matrix of the Alice
$W$ slices, up to $O(t^2)$ in norm; likewise for $tY(P)$ and Bob.
Here the sector $0$ costs only $O(t^2)$ by vacuum orthogonality, and
the isometry approximation also costs $O(t^2)$ in the Gram matrices.
The positive additions have combined trace $r/2$. In total dimension
$n$ their increase in trace cost is at most
$(r/2)\log(2en/r)$ by eigenvalue monotonicity, scalar subadditivity
of $f$ and Jensen's inequality on the eigenvalue increments. But
$$
 \sup_{r\ge0}\left\{\tfrac r2\log(2en/r)-\ell r\right\}
 = n e^{-2\ell}=O(t^2).
$$
Thus the lower bound pays for these additions, with $O(t^2L)$ left
for the norm errors. This proves the claim without any ancillary
dimension or energy bound on the competitors.

## Example and scope

For $M_{11}=M_{22}=1/2$, $M_{12}=M_{21}=3/10$ the two thermal
occupations are $4t/5,t/5$, both strictly positive. Represent the two
vectors as $(\sqrt{9/20},\sqrt{1/20})$ and its coordinate swap.
The decision operator is diagonal with entries $2/5,-2/5$, so the
unique leading projection selects the first coordinate. Both errors
are $1/20$: the common expansion is
$t\log(1/t)/10+t\log(20e)/10+o(t)$ in nats.

This is the one-copy question of [Windt et al., Sec. VI.1](https://arxiv.org/abs/2009.11884)
and [the proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/5028).
The [passive splitting](https://github.com/OpenRSI-Foundation/physics-commons/issues/5351)
and [pair](https://github.com/OpenRSI-Foundation/physics-commons/issues/5398)
results include exact vacuum-eigenvalue cases; the example has none.
The [faithful-product analysis](https://github.com/OpenRSI-Foundation/physics-commons/issues/5855)
also uses small-singular-value entropy convexity and gives a stronger
gap estimate for its fixed strictly physical local blocks. Its constants
are not asserted uniform as both local blocks tend to vacuum. Here the one-photon
decision problem replaces a fixed faithful covariance chart. No strict
gap or exact equality at nonzero brightness is established.
