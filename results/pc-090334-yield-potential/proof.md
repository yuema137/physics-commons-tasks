# A quadratic-denominator yield potential for Gaussian distillation

Partial result for [PC-90334](https://openrsi.foundation/openrsi-physics/commons/p/PC-090334/).
For a finite-energy two-mode Gaussian state in vacuum-$I$ units with
smallest partially transposed symplectic eigenvalue $\nu<1$, put
$$
 z=\frac{1-\nu}{1+\nu},\quad \xi=1-z,\quad
 p=\frac{1+2\xi+2\xi^2}{(1+\xi)^3},\quad
 d=\frac{z}{(1+\xi)^2 p}.
$$
With $x\in(0,1)$ solving $2(1-x)=\sqrt2(1+x^2)$ and
$\alpha=2\log_2(4/(1+x^2))$, the state-level two-way yield satisfies
$$
 D_2(\rho)\ \ge\ p d^\alpha/8\ \ge\ (5/64)(2z/5)^\alpha .
$$
This is a factor **75** in the proved uniform lower bound of
[Qian and Yu, 3996](https://github.com/OpenRSI-Foundation/physics-commons/issues/3996),
not a factor in the performance of the protocol. We change the analysis
of the same recurrence. No improvement to the individual witnesses in
[3974](https://github.com/OpenRSI-Foundation/physics-commons/issues/3974)
is claimed. No channel capacity or PPT-assisted equality is used
(see [the citation challenge](https://github.com/OpenRSI-Foundation/physics-commons/issues/11372)).
There is no matching general converse here.

## State reduction and recurrence inputs

Use the [fixed 3996 reduction, Section 1](https://github.com/QingyunQian/OpenProblemHunter/blob/e48810b94b304a01d90ff74ffe49f46bbced0a6f/problems/PC-090334-gaussian-uniform-gap/README.md).
Specifically, local preprocessing and unit-gain teleportation using
one copy, with added local displacement noise if necessary, transfer
one half of a locally prepared $(|00\rangle+|11\rangle)/\sqrt2$
through additive Gaussian noise of covariance $2\xi I$. Bob's
projection onto levels zero and one succeeds with probability $p$.
Indeed the diagonal after projection is
$(1/(1+\xi),\xi/(1+\xi)^2,\xi/(1+\xi)^2,(1+\xi^2)/(1+\xi)^3)/2$
and the corner coherence is $1/[2(1+\xi)^2]$. After normalization
and bilateral Pauli twirling the Bell excess $2F-1$ is $d$.
Both $p\ge5/8$ and $d/z\ge2/5$ follow by differentiation for
$0\le\xi\le1$. This is an LOCC preparation, not a capacity identity.

We show that any Bell diagonal state of excess $h=2F-1>0$ yields
at least $h^\alpha/8$. Use [Zhang and Cui, 3234, Section 4](https://github.com/DelicateNorman/pc-90334/blob/6e3ba8109553bc74d74d04c0c4090d4f2de63b6b/submission/proof.md).
For first normalized error fraction $a$, let
$$
 P=1+(a+(1-a)h)^2,\quad N=1-a+ah,\quad m_a=P/4,\quad
 R_a=2N/P,\quad T_a=hR_a .
$$
Here $m_a$ is the retained fraction per input, including the use
of two copies per attempt, and $T_a$ is the new excess. The entry
round uses equal errors, $a=1/3$. After entry and each subsequent
round the three errors can be randomized back to
$(x,1-x-w,w)$, $w=2x/(1+x^2)$, so use $a=x$ thereafter. Indeed
the zero-excess error triples after those two types of rounds are
$(1,1,3)/5$ and the stationary triple respectively. Positive excess
increases the largest component relative to the other two, allowing
the reset by mixing permutations as proved in that section.

## A potential up to the hashing threshold

Use $U(h)=h^\alpha/(1-h^2)$ instead of the denominator $(1-h)^2$
in 3996. For $0<h\le7/10$ we claim
$$
 m_x U(T_x)\ge U(h),\qquad m_{1/3} U(T_{1/3})\ge (12/25)U(h).
 \tag{1}
$$
All polynomial checks below are reproduced in `check.py` with rational
Bernstein coefficients. We have $0.249038<x<0.249039$ and
$15/4<\alpha<31/8$.

For $a=x$ set $A=1+xh/(1-x)$, $B=P/(1+x^2)$. Then
$R_x=\sqrt2 A/B$, $A\le B$, and
$$
 m_xR_x^\alpha=B(A/B)^\alpha
 \ge B(A/B)^4[1+(1-A/B)/8]
$$
by the tangent bound on $u^{-1/8}$ at one. Hence it suffices that
$$
 A^4(9B-A)(1-h^2)\ge 8B^2(B^2-2h^2 A^2).
$$
For a rational lower check replace $A$ on both sides by
$1+0.33162h$, replace $B$ on the left by
$1+0.35219h+0.53100h^2$ and on the right by
$1+0.35220h+0.53102h^2$. These changes decrease the left side
and increase the right by monotonicity ($A\le B$, $h<1$).
For entry $R_{1/3}\ge1$ by direct expansion, so replacing $\alpha$
by three in $m_{1/3}R_{1/3}^\alpha$ reduces the check to
$$
 2N^3(1-h^2)\ge (12/25)(P^2-4h^2N^2).
$$
In both checks the difference has zero constant coefficient;
after division by $h$ all Bernstein coefficients on $[0,7/10]$
are positive. For a polynomial $\sum_i c_i h^i$ of degree $n$ these
coefficients are $\sum_{i\le j} c_i(7/10)^i\binom ji/\binom ni$,
$0\le j\le n$. This certifies (1) without sampling.

## Stopping and hashing

Hash immediately at $h\ge7/10$. Otherwise use entry and then stationary
rounds until first reaching $H\ge7/10$. This is finite for each fixed
input by (1), since $m_x\le1/2$ and $U$ is bounded below threshold.
Also $H\le81/100$: $T_a$ decreases in $a$ and increases in $h$
(for $h/P$ the derivative numerator is $1+a^2-(1-a)^2h^2$);
substitute $a=0.249038$ and $h=7/10$.

The standard Bell hashing guarantee is
$g(h)=1-h_2((1+h)/2)-(1-h)\log_2(3)/2$ by maximizing the error
entropy at fixed fidelity. On $[0.7,0.81]$,
$$
 g(h)\ge0.257+2.2(h-0.75)
 \ge 0.27\,\frac{h^3(1+3h)}{4(1-h^2)}
 \ge 0.27\,U(h).
$$
The first bound uses convexity, $g(0.75)>0.258$ and
$2.195<g'(0.75)=\log_2(21)/2<2.2$. The second follows at the
two endpoints and hence throughout by convexity of the rational
function (expand the denominator geometrically). The last uses
$h^{\alpha-3}\le h^{3/4}\le(1+3h)/4$. For immediate hashing,
monotonicity gives $g(h)\ge g(0.7)>1/8$.

Otherwise telescope (1) and hash, giving at least
$(12/25)(0.27)U(h)\ge h^\alpha/8$. Multiplying by the projection
probability proves the stated bound. As in 3234, pool successes
with fixed quotas slightly below each mean, discard extras and
return a fixed output on any shortfall. At fixed positive excess
there are finitely many stages, so the total failure probability
tends to zero; hashing with slack gives vanishing trace error.
Taking the supremum over slack gives the claimed trace-preserving
rate in the sense of [the proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/3034).
