# Frozen-orbital relaxation cost and a necessary condition on quadratics for PC-91282

For [PC-91282](https://github.com/OpenRSI-Foundation/physics-commons/issues/11283) suppose both requirements hold. I prove:

1. For some open dimer with potentials $(h,-h)$, $0<h<1$, a two-electron minimizer has rank-one blocks $P,Q$ and (after spin relabelling) the **unrelaxed** energy obeys
$$
 \tfrac12[{\cal E}_h(P,0)+{\cal E}_h(P,Q)]-E_h^*(3/2)>1/64 ,
$$
where the star denotes the relaxed minimum. This compares a frozen endpoint chord with a relaxed value, not with the energy at the frozen midpoint.
2. If the energy is polynomial of degree at most two in the real matrix coordinates on chains of one, two and three sites, its homogeneous quadratic part on these chains can contain only mixed up-down terms. We withdraw the previous exclusion of all quadratics.

This is partial: the general nonlinear $C^1$ existence question remains open. The motivation is the distinction between the [PPLB condition](https://doi.org/10.1103/PhysRevLett.49.1691) and testing prescribed orbitals. For background on the asymmetric Hubbard dimer see [Cohen and Mori-Sánchez](https://arxiv.org/abs/1506.02230). All dimer bounds used here are derived below.

## Vacuum and integer constraints

Subtract the empty energy and a universal multiple of total trace, choosing the latter to remove the diagonal part of the internal derivative at vacuum. This changes neither assertion nor the gap tests. By site additivity and spin symmetry the remaining derivative is $\alpha T_G$ for a real universal $\alpha$: $d$ has linear part $n$, and $c$ starts at second order. Write $a=|\alpha|$. At trace $s\downarrow0$ the feasible matrices are exactly $s$ times the compact trace-one set. Thus the right slope is the lowest eigenvalue of $\operatorname{diag}(v)-\alpha A_G$ with $A_G$ the adjacency matrix. By linearity this is also the one-electron minimum. On the dimer it is
$$
 e(h)=-\sqrt{a^2+h^2}.
$$
At any integer with strictly positive computed gap every minimizer consists of projections: varying a strictly fractional eigenvalue up and down would give an upper supporting differentiable curve through an upward corner, impossible by the two one-sided derivatives.

Put $\epsilon=1/16$. On the atom at zero potential the one-electron minimum is zero and the full energy $b$ satisfies $|b-4|\le\epsilon$. The one-electron projector therefore has energy zero in either spin. The dimer at full occupancy has energy $2b$. For any four-step energy sequence starting at zero, its final value is four times its first increment plus the three gaps weighted by $3,2,1$. Applying this at $h=0$ to both computed and exact energies gives
$$
 |4(a-1)|\le 2\epsilon+6\epsilon,\qquad 7/8\le a\le9/8 .
$$

## Dimer drift

Let $s=\sqrt{1+h^2}$. The exact sector energies are $0,-s,D(h),4-s,8$ by one-particle diagonalization and the one-hole transformation. The two-particle triplets have energy zero; the singlet matrix has diagonal $4+2h,0,4-2h$ and successive off-diagonals $-\sqrt2$. For $0\le h\le1$,
$$
 -0.97<D(h)\le D(0)=2-2\sqrt2.
$$
The upper bound follows by even concavity; adding $0.97 I$ gives positive outer entries and middle Schur complement at least $0.97-2/6.97-2/2.97>0$. Hence all discrete gaps are positive (the middle is $4-2s-2D$), so no convexification changes these energies.

Write $g(h)=E_2(h)-2e(h)$ for the computed first gap, with $E_2$ the relaxed two-electron value. The middle gap stays positive after tolerance, so all two-electron minimizers are projections. A fully polarized one is the identity in one block, of energy zero by the atomic result. But
$$
 E_2(h)\le D(0)+2(s-\sqrt{a^2+h^2})+\epsilon
 \le 2-2\sqrt2+1/4+\epsilon<0.
$$
Thus each spin has rank one. Also
$$
 g(1)-g(0)>4\sqrt2-4.97-2\epsilon>0.561 .
$$
The relaxed energies are Lipschitz in $h$ by the uniform bound on the bias operator. At some differentiability point $0<h<1$ we have $g'(h)>0.561$. There every minimizing pair has total bias $p+q=E_2'(h)$, where $p=P_{11}-P_{22}$ and similarly for $q$: its affine trial line touches from above. Relabel so $p-e'(h)>0.2805$.

For any $t>0$ with $h-t$ allowed, the same one-electron trial at $h-t$ implies
$$
 {\cal E}_h(P,0)-e(h)\ge e(h-t)+tp-e(h)
 \ge t(p-e'(h))-t^2/(2a).
$$
Taking $t=1/4$ gives
$$
 {\cal E}_h(P,0)-e(h)>0.2805/4-1/28>1/32 .
$$
Relaxed linearity gives $E_h^*(3/2)=(e(h)+E_2(h))/2$.
Subtracting this from the frozen chord gives exactly half the last
excess, proving assertion 1. The trial at $(P,Q/2)$ is bounded below
by the relaxed value, not by the chord. It could equal the chord.

## Necessary restriction on matrix quadratics

Assume the polynomial property in assertion 2. The homogeneous quadratic part on a single spin block $X$ has the form
$$
 W(X)=A\sum n_i^2+B\sum\tau_i^2+C\sum n_i\tau_i-D\operatorname{Tr}X^2 ,
$$
with universal constants. Here is a justification allowing even a merely $C^1$ site function. Include the Hartree and linear terms in the site function and set $D$ to its vacuum derivative in the occupied spin's defect argument. Along $sX$, replacing the defect $sn_i-s^2(X^2)_{ii}$ by $sn_i$ changes the site value by $s^2D(X^2)_{ii}+o(s^2)$ in the direction of the replacement. The resulting site function along $(sn,s\tau,sn)$ has a quadratic coefficient for $n>|\tau|$: use a dimer with equal diagonals $n$ and real off-diagonal $-\tau$, scaled by $s$, so both sites are identical. The coefficient is a homogeneous quadratic in $(n,\tau)$ since the dimer energy is polynomial. Thus the displayed formula holds on the open set of positive definite matrices with $n_i>|\tau_i|$ and extends by polynomial identity. Spin symmetry gives the same $W$ in both slots.

For a chain with simple lowest one-body orbital $\phi$, let $X=\phi\phi^\dagger$. Exact linearity on $[0,1]$ implies that the minimum of the quadratic term over $(rX,(1-r)X)$, $0\le r\le1$, is zero. Indeed the quadratic is nonnegative there by small-trace trials. Conversely, normalized minimizers as trace tends to zero have limit points on this lowest face, with quadratic term nonpositive because their linear part cannot beat the first slope. By spin symmetry this quadratic on the face is affine in $r(1-r)$. If the computed first gap is positive, the midpoint cannot give zero: scaling that midpoint to trace two would give energy exactly twice the first slope. Hence $W(X)=0$.

Apply this to all dimers above. With $u=a/(2\sqrt{a^2+h^2})$, the two diagonal populations have product $u^2$, and both kinetic features equal the same signed $u$. Thus
$$
 A(1-2u^2)+2Bu^2\pm Cu-D=0
$$
on an interval with fixed sign, forcing $A=B=D$ and $C=0$.

Finally the uniform open trimer has a strictly positive first gap even after tolerance. In the two-electron sector the kinetic operator above $-2\sqrt2$ dominates $\sqrt2(I-|b_0\rangle\langle b_0|)$ where $b_0$ doubly fills the lowest spatial orbital. The interaction is four times the doublon projection $R$, with $\|Rb_0\|^2=3/8$. Thus the energy excess is at least $1-\sqrt{5/8}$: replace both coefficients by one and diagonalize $I-|b_0\rangle\langle b_0|+R$ on the span of $Rb_0,(I-R)b_0$ (the complement costs at least one). For sectors $m\ge3$ the kinetic excess above $-m\sqrt2$ is at least $(m-2)\sqrt2$ by Pauli exclusion. Therefore every chord from one to $m\ge2$ exceeds the first slope by more than $\epsilon$, including after taking the lower convex envelope.

The trimer lowest orbital has absolute entries $(1/2,1/\sqrt2,1/2)$, so $\sum n_i^2=3/8$ and $\sum\tau_i^2=3/4$. Hence $W(X)=D/8=0$. With the single-spin quadratic gone, only mixed bilinear terms remain at degree two. The energy is then affine along the frozen path $(P,tQ)$, which is compatible with assertion 1: this path need not minimize at intermediate traces. Whether the remaining mixed terms can meet both requirements is not settled here.
