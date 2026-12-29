# Convexity and global supporting lines away from saturation for large half-odd-integer spins

Partial result for [PC-91306](https://github.com/OpenRSI-Foundation/physics-commons/issues/11828). Use the question's normalization and put $H_J(Y)=J G_J(Y)$, so $H_J(x^2)$ is the minimum variance at polarization $x=\langle J_z\rangle/J$.

**Theorem.** For each $0<b<1$ there are $J_b<\infty$ and $\kappa_b>0$ such that for **all** half-odd-integer $J\ge J_b$:

1. $H_J$ is real analytic on $[0,b]$ (with local extensions at the ends), and $H_J''\ge\kappa_b$ there.
2. Every tangent there supports the **whole** graph on $[0,1]$, with strict inequality away from the contact. In particular replacing $G_J$ by its lower convex envelope changes nothing on $[0,b]$, even allowing mixtures with points arbitrarily close to saturation.

One can choose minimizing states with positive transverse mean $\langle J_x\rangle\to1/2$ uniformly on each such interval. The result does not cover a shrinking layer at saturation, including the possible branch merger, or all fixed small spins. It does not settle the full conjecture.

[Vitagliano et al., Appendix B.3](https://doi.org/10.1088/1367-2630/19/1/013027) report numerical convexity for half-odd-integer spin. The question certifies finitely many triples for four spins and explains why a fixed-center Lee-Yang argument does not directly handle the moving minimum. We use that argument only on an auxiliary **integer** sequence. The key is that its limit has *strictly positive curvature* and is also the limit of the optimized half-odd-integer branch with derivatives.

## 1. Folding the center

Write $t=J\lambda$ and let $E_J(c,t/J)$ be the lowest eigenvalue of
$$
 (J_x-c)^2-t J_z/J.
$$
For every $t>0$ all minimizing centers satisfy $|c|\le1/2$. To see this, choose phases giving positive off-diagonals for $J_z$. A ground vector is strictly positive by irreducibility. Extend it by zeros on the half-integer lattice. For $c>1/2$ reflect about $1/2$, sending $m$ to $1-m$, and put the larger entry of each pair on the left. This stays in the allowed interval since the sole extra unpaired site in the spin interval is the leftmost one. The diagonal expectation at center $1-c$ is no larger than before at $c$, by sorting the smaller squared distance with the larger squared amplitude. It is strictly smaller at the pair containing $-J$, whose reflected site is empty.

The hopping weight on an edge with midpoint $r$ is proportional to $\sqrt{(J+1/2)^2-r^2}$ inside the chain and zero outside. On each reflected edge pair the left weight is at least the right weight since $|r|\le|1-r|$ for $r<1/2$. Sorting increases or preserves both the left product and the sum of the two products (ordinary two-term rearrangement), including edges incident to the fixed site. Thus the hopping energy cannot increase. This excludes $c>1/2$; symmetry excludes $c<-1/2$. For $t=0$ one can still minimize on $[0,1/2]$, although other minimizing centers exist.

## 2. Limiting operator and a nondegenerate minimum

Shift $m=n+1/2$, put $\delta=c-1/2$, and embed into $\ell^2(\mathbb Z)$. Extend the hopping $B_J=J_z/J$ by zero, using diagonal $(n-\delta)^2$ also on the exterior sites. The hopping entries converge at every fixed edge to $1/2$ and $\|B_J\|=1$. The limit is
$$
 A(\delta,t)=(n-\delta)^2-tB,\qquad
 (Bv)_n=(v_{n-1}+v_{n+1})/2.
$$
Fourier transformation gives $(-i\partial_\theta-\delta)^2-t\cos\theta$ on the periodic circle. Write $r(t)$ for its ground energy at $\delta=0$. The periodic zero-flux ground function $\phi_t$ is simple and strictly positive by the one-dimensional ground-state theorem. For a periodic test function $\phi_t g$, integration by parts gives
$$
 \langle\phi_t g,(A(\delta,t)-r(t))\phi_t g\rangle
 =\int\phi_t^2|(-i\partial_\theta-\delta)g|^2.
$$
Consequently the energy above $r(t)$ is at least
$$
 (\min\phi_t/\max\phi_t)^2\operatorname{dist}(\delta,\mathbb Z)^2 .
$$
Thus on $[-1/2,0]$ the minimum is unique at zero and has strictly positive second derivative in $\delta$. The coefficient is bounded below on compact $t$ intervals by continuity (the simple normalized eigenfunction varies continuously in $H^2$).

Here are details on passage of derivatives. On any fixed $|t|\le T$, real $\delta\in[-1/2,0]$, the extended eigenvalue equals the spin ground energy for large $J$ because the exterior levels diverge. The ground energies converge uniformly: finitely supported trials give the upper bound along any converging parameter sequence, and normalized ground vectors have bounded $\sum n^2|v_n|^2$, hence norm-precompactness, giving the lower bound by lower semicontinuity and strong convergence of $B_J$. This does not need simplicity at the far end of the interval.

Near $(0,t_0)$ for each real $|t_0|\le T$, take a small contour around the simple limiting eigenvalue. The limiting resolvent is compact and depends analytically in operator norm on both complex parameters nearby: multiplication by $n$ is relatively bounded with relative bound zero against $n^2$. The perturbation $-t(B_J-B)$ times that resolvent converges to zero in norm uniformly on the contour and a smaller closed parameter polydisk, by bounded strong convergence times compactness and a finite net. Neumann inversion gives convergence of the resolvents and hence of the rank-one projections and their first spectral moments. Taking matrix elements against a fixed vector not annihilated at the base point and dividing gives analytic eigenvalue convergence with all derivatives on smaller disks. For nearby real parameters these are the lowest levels by the preceding variational argument (also valid slightly past zero).

By compactness, for all large $J$ the positive minimizing center for $0<t\le T$ is uniformly close to $1/2$ by folding and the flux bound. In that neighborhood the second center derivative is uniformly positive, so the minimizer is unique there and is an unconstrained stationary point, even if it equals $1/2$. At $t=0$ choose $c=1/2$. The analytic implicit function theorem gives a branch converging to $1/2$ with all derivatives. More explicitly, on a small complex $\delta$ circle around zero the limiting center derivative has one simple zero and is bounded away from zero for nearby complex $t$; the same zero count holds for the approximants by Rouché, and the roots converge by the contour formula. A finite cover suffices. Sign reversal of $t$ is a diagonal unitary conjugation, so the branch and optimized energy are even.

It follows that
$$
 f_J(t)=e_J(t/J),\qquad P_J(s)=f_J(\sqrt s)
$$
converge with all derivatives on $[0,T]$ and $[0,T^2]$ respectively to $r(t)$ and $P(s)=r(\sqrt s)$. At zero this follows from the even analytic expansions on a common disk, not division by powers of $t$ in a pointwise limit.

## 3. Strictness in squared field

To prove $P''>0$ everywhere, use the integer-spin fixed-center Lee-Yang construction in the question. For integer $j$ at $c=0$ the scaled spin energy tends to $r(t)$ by the same lattice embedding, now $m=n$. For completeness, take $2j$ spins one-half with collective operators $J_\alpha$ and Hamiltonian
$$
 j(j+1)-J_y^2-J_z^2-(t/j)J_z.
$$
At $t>0$ the off-diagonals in suitable single-spin $x$ bases are nonpositive: the quadratic terms exchange opposite spins and the field flips single spins, giving connectivity. The unique positive ground vector is permutation symmetric, giving precisely the desired spin-$j$ energy; continuity covers zero.

At any inverse temperature $\tau>0$, the [Suzuki–Fisher theorem](https://doi.org/10.1063/1.1665583) applies to the full product trace since the pair coefficients satisfy $J^z=J^y>0$, $J^x=0$, with no transverse field. Thus its zeros in $t$ are imaginary. The partition function is even by rotation and of exponential type by the matrix norm bound. As a function of $s=t^2$ it has order at most $1/2$, so Hadamard factorization gives a constant times $\prod_k(1+s/a_k)$ with $a_k>0$. The negative logarithm divided by $\tau$ has nonnegative second and nonpositive third derivatives on $s\ge0$. The corresponding forward finite-difference inequalities survive first $\tau\to\infty$ and then $j\to\infty$. Since $P$ is analytic, $P''\ge0$ and $P'''\le0$.

If $P''$ vanished anywhere, monotonicity would make $P$ affine on a tail. But $r(t)/t\to-1$: the lower bound is $-t$, while smooth normalized trials supported near $\theta=0$ give the upper limit by first sending $t$ to infinity and then shrinking the support. No affine function of $t^2$ has this asymptotic. Hence $P''>0$, including at zero. On every compact interval this gives a uniform positive lower bound for $P_J''$ for all sufficiently large half-odd-integer $J$.

## 4. Polarization and the full convex envelope

The function $x(t)=-r'(t)$ starts at zero and increases strictly to one. Indeed $r''<0$ by the simple-eigenvalue second derivative formula: the reduced inverse of $A(0,t)-r(t)$ is positive on the orthogonal complement, and $\cos\theta\,\phi_t$ is not proportional to $\phi_t$. The limit follows by concavity and $r(t)/t\to-1$. Thus for any $b<1$ choose finite $T$ with $x(T)>\sqrt b$. For all sufficiently large $J$, $x_J=-f_J'$ also has strictly positive derivative on $[0,T]$, starts at zero and covers $[0,\sqrt b]$.

At $t>0$ the optimizing ground vector has transverse mean equal to the minimizing center by stationarity, and polarization $x_J(t)$ by differentiation. For every density matrix the variational definition gives $\mathrm{Var}(J_x)-t\langle J_z\rangle/J\ge f_J(t)$, with equality on this vector. Therefore
$$
 H_J(x_J(t)^2)=f_J(t)+t x_J(t),\qquad
 H_J'=\frac{t}{2x_J},\qquad
 H_J''=\frac{t^3 P_J''(t^2)}{x_J^3 x_J'} .
$$
The expressions extend analytically at zero since $x_J$ is odd with positive derivative and $x_J^2$ has nonzero derivative in $t^2$ there. The uniform bounds on $x_J'$ and $P_J''$ prove the first assertion. At zero an eigenstate with $m=1/2$ realizes the selected branch.

Finally on $[0,b]$ the values and slopes are uniformly bounded by the preceding convergence, so all those tangents are bounded above on $[0,1]$ by some $M_b$ independent of large $J$. Robertson's inequality and the spin Casimir give, for all states,
$$
 H_J(Y)\ge \frac{Y}{4(1+1/J-Y)} ,
$$
since $\mathrm{Var}(J_y)\le J(J+1)-J^2Y$. Choose $b<b'<1$ sufficiently near one that the right side at $b'$ exceeds $M_b$ for all large $J$. Apply the first assertion again on $[0,b']$. Strict convexity handles every distinct comparison point up to $b'$, and the last lower bound handles the rest. This proves global support without presuming anything about convexity in the final layer.
