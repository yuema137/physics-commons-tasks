# Casimir rigidity or extra low multiplets on the square antiferromagnet

Use [PC-90723](https://github.com/OpenRSI-Foundation/physics-commons/issues/5715), $V=L^2$, $K=V(H_L-E_0)$, $a_L=V(E_1-E_0)$ and $Q=(\pi,\pi)$. In the spin-$j$, magnetic-number-zero, momentum $jQ$ block let $b_j(L)$ be the **second** eigenvalue of $K$, counted with multiplicity, or infinity if absent. Restricting to magnetic number zero counts a spin multiplet once. Work along any sequence of even sizes with $\liminf m_s(L)>0$.

**Theorem.** Suppose $b_j(L)\to\infty$ just for $j=0,1,2$. Then for every fixed $S\ge1$ there is a spin-$S$ eigenvalue in momentum $SQ$ whose gap divided by $E_1-E_0$ tends to $S(S+1)/2$. In fact the entire normalized degree-$S$ staggered harmonic applied to the singlet has spectral weight tending to one in every fixed-width window of $K$ about $a_L S(S+1)/2$. Thus
$$
 \limsup_L\frac{E_S-E_0}{E_1-E_0}\le S(S+1)/2 .
$$
If also $b_S(L)\to\infty$, the ratio converges to equality. In particular the usual hypothesis of just one tower-scale multiplet in each indicated block implies **Milestone 1**, without any prescribed rotor coefficients, radial concentration assumption or spin-wave dispersion. Conversely under long-range order, a failure of the ratio at fixed $S$ forces an additional $O(L^{-2})$ multiplet along a subsequence in one of the four specified blocks $0,1,2,S$. Nothing is required of the other momenta.

The [question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5715) and [submission 6386](https://github.com/OpenRSI-Foundation/physics-commons/issues/6386) bound the gaps from both sides (upper bounds conditional on order), but do not force the ratios. The new input here is a uniform short-imaginary-time displacement estimate, followed by reconstruction of all harmonics from the first two. Merely knowing the number of low levels does not prescribe their spacings for a general rotation-invariant Hamiltonian. The order and isolation hypotheses are **not proved here**. Nor does this identify a limit of $a_L$ or relate it to the thermodynamic field curvature.

## Kinematics and the first two harmonics

In the Marshall basis, multiply each spin configuration by $(-1)^{N_{\downarrow,A}}$ on one sublattice. The off-diagonal matrix elements of $H_L$ are then nonpositive. In a fixed magnetic sector the spin-exchange graph is connected, so the lowest vector is strictly positive in this basis. Translation interchanges the sublattices, changing the sign convention by $(-1)^{V/2-j}=(-1)^j$ at magnetic number $j$. By Lieb–Mattis as in the question and lowering with the translation-invariant total spin, the spin-$j$ minimum therefore occurs at momentum $jQ$ also at magnetic number zero. In particular the bottom singlet $\Phi$ has zero momentum. The bounds in the question give
$$
 4\le a_L\le 4|e_0(L)|/m_s(L)^2 .
$$

Write $n=\mathbf O_L/V$, $m=m_s(L)$ and $X=n_z/m$. The components of $n$ have bounded norms and commutators of norm $O(1/V)$. Any fixed polynomial $B$ in them with bounded coefficients satisfies
$$
 \langle B\Phi,K B\Phi\rangle=O_B(1).
$$
Indeed it is bounded above by the ground expectation of $[B^\dagger,[K,B]]$ by positivity. For individual components the double commutator is bounded by summing over bonds, with two factors $1/V$ and the prefactor $V$. For products, $[H_L,n_i]=O(1)$ in norm, and commuting another component through a polynomial factor costs $O(1/V)$, giving the same bound by Leibniz.

The scalar $n^2=\sum_i n_i^2$ has zero momentum. Hence
$\|(n^2-m^2)\Phi\|^2\le C/b_0(L)=o(1)$.
By asymptotic commutation and singlet invariance, $X$ in $\Phi$ converges in moments to the uniform law on $[-1,1]$. Explicitly average $(u\cdot n)^{2k}$ over unit $u$: reordering at cost $O_k(1/V)$ gives $(n^2)^k/(2k+1)$ by the commuting polynomial identity, and odd moments vanish.

Let $P_j$ be the Legendre polynomials. Up to $o(1)$ in norm, $P_j(X)\Phi$ is a pure spin-$j$ vector of momentum $jQ$: take the fully symmetrized homogeneous harmonic polynomial
$$
 B_j(n)=m^{-j}\operatorname{Sym}\big[|n|^jP_j(n_z/|n|)\big].
$$
This is a polynomial before symmetrization. The equivariant symmetrization of the traceless symmetric tensor is a rank-$j$ tensor operator with the displayed component of weight zero. Applied to a singlet it has precisely that spin if nonzero. Moving factors $n^2$ to the right and using radial concentration gives the asserted approximation, and the limiting squared norm is $1/(2j+1)$. The polynomial energy estimate and $b_j\to\infty$ for $j=1,2$ imply norm concentration on the respective lowest vectors and bounded scaled gaps (the Rayleigh quotients are bounded).

Pass to any subsequence on which $a_L\to a$ and $V(E_2-E_0)\to b$. For fixed $t>0$ and $j=1,2$ we thus have
$$
 \|(e^{-tK}-e^{-\lambda_j t})P_j(X)\Phi\|\to0,
 \qquad (\lambda_1,\lambda_2)=(a,b).
$$

## No jumps on the rescaled time axis

In the magnetic-zero Marshall basis take the ground-state transform of $e^{-tK}$, namely $T_t f=\Phi^{-1}e^{-tK}(\Phi f)$ pointwise. This is Markov and reversible with stationary weights $\Phi^2$. The diagonal observable $X$ is unchanged by the Marshall signs. Write $X_0,X_t$ for its values in this stationary chain. Uniformly for fixed $0<t\le1$,
$$
 \limsup_L\mathbb E|X_t-X_0|^6\le C t^3 .
$$
Indeed exchanging antiparallel neighbors reverses their contribution to the staggered sum from $+1$ to $-1$ or conversely, so $|\Delta X|=2/(Vm)$. Before the ground-state transformation, the absolute off-diagonal row sums of $K$ are at most $2V\cdot V/2=V^2$. Thus the Hermitian part of $e^{-sX}K e^{sX}$ differs from $K$ by an operator of norm at most $V^2(\cosh(2s/(Vm))-1)\le C s^2$ for $|s|\le Vm/2$, using $\liminf m>0$. By differentiating the squared norm under this conjugated semigroup,
$$
 \mathbb E e^{s(X_t-X_0)}
 =\langle\Phi,e^{-sX}e^{-tK}e^{sX}\Phi\rangle\le e^{Ct s^2}.
$$
Take both signs of $s=t^{-1/2}$ for sufficiently large $L$ and use the sixth term of the cosh series. The order of limits is important; we need no uniform diffusion approximation at microscopic times.

## Recovering the generator

Condition on the *entire* initial configuration, not only $X_0=x$. In the varying stationary $L^2$ spaces the conditional first and second displacement moments are, up to errors tending to zero at fixed $t$,
$$
 (e^{-at}-1)x,\qquad
 (e^{-bt}-1)(x^2-1/3)-2(e^{-at}-1)x^2,
$$
respectively, by the first two harmonic estimates. Taylor expansion of a fixed polynomial $f$ on the common bounded range of $X$ therefore gives
$$
 \limsup_L\|T_t f(X)- f(X)-t(\mathcal D f)(X)\|_2\le C_f t^{3/2},
$$
where
$$
 \mathcal D f=-a x f'+\tfrac12[b/3+(2a-b)x^2]f''.
$$
The norm of the conditional cubic remainder is bounded by the square root of the sixth displacement moment by conditional Jensen. Stationarity, moment convergence and then $t\downarrow0$ give $\int_{-1}^1\mathcal D f\,dx=0$. With $f=x^4$ this reads $(8a-6b)/5+2b/3=0$ after division by two, hence $b=3a$. Thus $\mathcal D$ is exactly $a/2$ times the Legendre operator.

For fixed $j$, let $\lambda=a j(j+1)/2$. The last semigroup estimate gives a one-step error against $e^{-\lambda t}P_j(X)$ of limiting norm at most $C_j t^{3/2}$. For fixed $T>0$ iterate $k$ times with step $T/k$ by contraction. Taking $L\to\infty$ first bounds the limiting error by $C_j T^{3/2}/\sqrt k$; now let $k\to\infty$. Undoing the ground-state transform and replacing $P_j(X)\Phi$ by $B_j(n)\Phi$ proves norm concentration for $e^{-TK}$ at $e^{-T\lambda}$. Since $e^{-Tx}$ is strictly decreasing on $[0,\infty)$, spectral weight outside every fixed neighborhood of $\lambda$ tends to zero. The subsequence was arbitrary, proving the moving-window assertion and, by the momentum identification, the stated consequences for the actual minima.
