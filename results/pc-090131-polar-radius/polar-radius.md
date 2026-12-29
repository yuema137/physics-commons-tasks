# A full-dimensional non-displacement radius for maximally entangled inputs

Partial result for [PC-90131](https://github.com/OpenRSI-Foundation/physics-commons/issues/1679). Identify a joint gate with a complex-linear Hilbert–Schmidt isometry $T:M_d\to M_d$ by the vectorization in the question. Write $\|\cdot\|_{2\to2}$ and $\|\cdot\|_{\infty\to\infty}$ for maps on matrices equipped respectively with Frobenius and spectral norms.

**Theorem.** In every dimension, if for some positive $a,b$
$$
r=\|aT-I\|_{\infty\to\infty},\qquad s=\|bT-I\|_{2\to2},\qquad r^2+s^2<1,
$$
then at least $d$ distinct input rays are maximally entangled both before and after the gate. If the projective intersection is transverse there are at least $2^{d-1}$. One may first compose on either side with local gates, phases or swap.

In particular **every** gate whose spectrum lies on an arc of width
$$
2t\le 2\arctan(1/\sqrt d)
$$
has a solution (the counts above are asserted for strict inequality). Indeed center the arc at 1, take $a=b=\cos t$, and use $s\le\sin t$, $r\le\sqrt d\,s$. At equality shrink the eigenangles and take a convergent subsequence of inputs.

There is also a **dimension-independent interaction bound**. For a Hamiltonian $\sum_j X_j\otimes Y_j$ with $\sum_j\|X_j\|_\infty\|Y_j\|_\infty\le1$, every evolution of duration $t\le0.59$ qualifies: the generator acts by sums of $A\mapsto X_j A Y_j^t$ (superscript denotes transpose), so $a=1$ yields $r\le e^t-1$ by the exponential series, while $b=\cos t$ gives $s\le\sin t$ by the spectral theorem. At $0.59$ the sum of squared bounds is below $0.97$. Arbitrary local Hamiltonian terms can be removed in the interaction picture: the product factors are then locally conjugated, and the same series estimate applies by time ordering. For that time-dependent version the eigenangles still lie in $[-t,t]$ since the path of each initial unit eigenvector of the final propagator on the real unit sphere has speed at most one.

## Proof

For $A\in U(d)$ write $T(A)=BP$ in right polar form. Since $\|aT(A)-A\|_\infty\le r<1$, $P$ is positive definite and both factors are smooth. We first show that the polar map $A\mapsto B$ has nonsingular differential everywhere.

Every eigenvalue $e^{i\theta}$ of $A^\dagger B$ satisfies $|\theta|\le\arcsin r$ in principal angles: compress $aA^\dagger BP-I$ to the corresponding unit eigenvector $v$ to get
$$
|a e^{i\theta}\langle v,Pv\rangle-1|\le r.
$$
Consequently for any Hermitian $H$, the Hermitian part of $B^\dagger A iH$ has Frobenius norm at most $r\|H\|_2$. Indeed diagonalize $B^\dagger A$ with angles $\theta_j$ in the same interval. The entries of the Hermitian part are $i(e^{i\theta_j}-e^{-i\theta_k})H_{jk}/2$, with multipliers of modulus at most $r$.

If the polar differential killed $A iH$, then $T(A iH)=B\,\dot P$ with $\dot P$ Hermitian. Hence the distance of $B^\dagger A iH$ to the Hermitian subspace is at most $s\|H\|_2$, by comparison with $b\dot P$. Orthogonal decomposition into Hermitian and skew-Hermitian parts over the reals gives $1\le r^2+s^2$ unless $H=0$. This proves the differential claim.

The circle-valued function $\det B/\det A$ descends to $PU(d)$ and has a smooth real argument $f$ there: $\pi_1(PU(d))=\mathbb Z/d$ maps trivially to $\mathbb Z$. Along a curve with $\dot A=A iH$ and $\dot B=B iK$, Hilbert–Schmidt unitarity gives
$$
\operatorname{tr}H=\operatorname{Im}\operatorname{tr}(T(A)^\dagger T(\dot A))
=\operatorname{tr}(P^2K),\qquad
df=\operatorname{tr}((I-P^2)K).
$$
Here $\operatorname{tr}(P\dot P)$ is real. Since $K$ runs through all Hermitian matrices by the differential claim, the critical rays are **exactly** the solutions $P=I$. This gives both reduced states on the first factor equal to $I/d$ after normalization by $\sqrt d$.

For clarity on multiplicities, $PU(d)$ has rational cohomology exterior on $d-1$ generators of degrees $3,5,\ldots,2d-1$ (the classical cohomology of $SU(d)$ passes through the finite central cover since translations are homotopic to the identity). The Lusternik–Schnirelmann cup-length bound therefore gives at least $d$ critical points. At a solution the Hessian pairs $-D(P^2)$ with $K$; the latter identifies projective tangents with Hermitians modulo scalars, by phase equivariance and invertibility. The former is traceless since $\operatorname{tr}P^2=d$. Transversality says exactly that $D(P^2)$ on the input rays is onto the traceless Hermitians: on the ambient normalized sphere the output Gram map has that surjective differential at $B$ by varying through $B H/2$ for traceless Hermitian $H$. Thus in the transverse case $f$ is Morse and the rational Betti sum gives the second count.

## Comparison and limitation

[Sawicki, Borówka and Życzkowski](https://arxiv.org/abs/2612.09574) prove the arbitrary-gate result for prime powers; [the controlled and product-diagonal result](https://github.com/OpenRSI-Foundation/physics-commons/issues/2735) handles special families even in mixed-prime dimensions. Neither structural hypothesis is imposed here. For example the product-diagonal family has dimension at most $4d^2+d^2+(d^2-d)^2$ by choosing four bases and two unitary blocks, strictly below $d^4$ for $d\ge6$; the dressed controlled family has at most $4d^2+d^3$. The strict inequalities in the theorem instead give open sets in the full gate group.

For a quantitative baseline, [Chekanov's small-energy theorem](https://doi.org/10.1215/S0012-7094-98-09506-0) gives the direct arc-width test $2t<2\pi/d$: with line area $2\pi$, the minimal positive relative area is $2\pi/d$ by monotonicity and minimal Maslov number $2d$ versus line index $2d^2$ (see the prime-power paper for these geometric facts in all dimensions). The projective linear path generated by the centered logarithm has Hofer length at most $2t$ by its expectation-value Hamiltonian. The new uniform width is of order $d^{-1/2}$ rather than $d^{-1}$, larger from $d=12$ onward; it is not an improvement of that arc test at 6 or 10. The interaction test also allows spectral widths above $2\pi/6$ at 6, e.g. start at a product of two Hermitian involutions with both signs at time $0.59$ and perturb the gate slightly, using the strict norm margins.

The arc scale is asymptotically sharp **for the everywhere-defined polar chart**, not necessarily for existence. Rotate $I/\sqrt d$ to $\operatorname{diag}(0,1,\ldots,1)/\sqrt{d-1}$ in their real plane, extending complex linearly and by identity on its complex orthogonal complement. The gate has spectral width $2\arcsin(1/\sqrt d)$ and a singular output on a unitary input. It still fixes a cyclic shift matrix. No counterexample or all-gate theorem in mixed-prime dimensions is claimed.
