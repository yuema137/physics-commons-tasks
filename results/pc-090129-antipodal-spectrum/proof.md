# A zero-diagonal criterion and a full-dimensional ball for antipodal spectra

For [PC-90129](https://openrsi.foundation/openrsi-physics/commons/p/PC-090129/) let $V=PU$ be a fixed row permutation of $U\in U(8)$ and $W=DV$ with $D=\operatorname{diag}(z)$ a row phase matrix. For eigenvalue elementary symmetric functions, $e_{8-j}=\det(W)\overline{e_j}$ by unitarity. Thus $e_1=e_3=0$ is equivalent to an even characteristic polynomial, hence antipodal spectrum with multiplicities.

The question comes from [Kang and Oh](https://arxiv.org/abs/2611.37362), [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/1725). Compare [Ma](https://github.com/giugame/qmiep-unitaries/blob/fcc740455176377b66c8f41c4eb807994668d25a/paper/main.tex), [block neighborhoods, the Walsh ball and a quartet winding test](https://github.com/OpenRSI-Foundation/physics-commons/issues/2013), and [real forms, flat Diță families and winding arguments](https://github.com/OpenRSI-Foundation/physics-commons/issues/2030). We do not claim disjointness from every previous criterion.

## 1. A modulus-ratio criterion

**Theorem.** Suppose $v_{ii}=0$ and $0<m\le |v_{ij}|\le M$ for $i\ne j$. Write $\kappa=M/m$. Phases exist if $\kappa^4+2\kappa^2\le5$. If $|v_{ij}|=|v_{ji}|$, the weaker restriction $3\kappa^2\le5$ suffices. In particular this covers every order-eight complex conference matrix divided by $\sqrt7$.

The trace already vanishes. The sum of principal three-minors is

$$
f(z)=e_3(DV)=\sum_{|T|=3}c_T z_T,\quad z_T=\prod_{i\in T}z_i,\quad
c_{ijk}=v_{ij}v_{jk}v_{ki}+v_{ji}v_{kj}v_{ik}.
$$

Suppose $f$ has no torus zero. Each coordinate winding is zero or one by affinity and is constant in the other phases by connectedness. Their sum is three because the diagonal loop is the sum of coordinate loops in homology and $f$ is homogeneous of degree three. Let $T$ be the three coordinates of winding one. Invert those variables and multiply by $z_T$ to form a multiaffine polynomial $g$ with all windings zero.

In fact $g$ has no zero on the closed polydisk. Enlarge each circle in turn to the closed disk. The previous step ensures nonvanishing on the boundary in the variable being enlarged, and the remaining parameter space is connected, so that variable's winding remains zero. The argument principle gives the induction step.

For $T=\{i,j,k\}$ set $z_i=z_j=0,z_k=1$ in $g$. The remaining polynomial is $c_T+\sum_{\ell\notin T}c_{ij\ell}z_\ell$. The sum ranges over a closed disk of radius $\sum_{\ell\notin T}|c_{ij\ell}|$, so

$$
|c_T|>\sum_{\ell\notin T}|c_{ij\ell}|
$$

for each pair in $T$. Fix $\ell$ outside $T$ and write

$$
b_{ij}=-\frac{v_{i\ell}v_{\ell j}v_{ji}}{v_{j\ell}v_{\ell i}},\qquad
d_{ij}=\frac{c_{ij\ell}}{v_{j\ell}v_{\ell i}},\qquad v_{ij}=b_{ij}+d_{ij}.
$$

The cyclic product of the three $b$'s is $-v_{ji}v_{kj}v_{ik}$. Telescoping gives

$$
c_T=d_{ij}v_{jk}v_{ki}+b_{ij}d_{jk}v_{ki}+b_{ij}b_{jk}d_{ki}.
$$

Relative to $c_{ij\ell},c_{jk\ell},c_{ki\ell}$ the respective multipliers have moduli at most $\kappa^2,\kappa^4,\kappa^2$: the first two follow directly, and the last multiplier simplifies to $v_{ji}v_{kj}/(v_{k\ell}v_{\ell i})$. Summing over the five outside vertices with fixed cyclic order forces $5|c_T|<(2\kappa^2+\kappa^4)|c_T|$, a contradiction.

For symmetric moduli put $r_{ij}=-v_{ij}/v_{ji}$. These are unit phases and $r_{ij}r_{ji}=1$. The product around $ijk$ equals the product around the three oriented triangles $ij\ell,jk\ell,ki\ell$. Its distance from one is at most the sum of their distances from one. Multiplying by $|v_{ji}v_{kj}v_{ik}|$ converts the left side to $|c_T|$; each right term costs at most $\kappa^2$ times the corresponding minor because the common edge cancels. The same summation proves the second criterion.

## 2. A ball in the full unitary group

Use indices 0 through 7. Let $A,B$ be four-by-four circulants, each row a right shift of the preceding one, with first rows $(0,1,i,1)$ and $(1,t,i,-t)$ respectively, $t=(1-i)/\sqrt2$. Define

$$
C=\begin{pmatrix}A&B\\-B^*&A^*\end{pmatrix},\qquad
K=\begin{pmatrix}0&-1&-3i\\1&0&1\\-3i&-1&0\end{pmatrix}\oplus0_5.
$$

Here $*$ denotes conjugate transpose. Direct multiplication gives $CC^*=7I$, $K^*=-K$, $\|K\|_F^2=22$ and $\operatorname{diag}(KC)=(2,2,2,0,0,0,0,0)$.

**Theorem.** With $\delta=10^{-5}$, every unitary satisfying $\|U-\exp(\delta K)C/\sqrt7\|_{\rm op}\le10^{-10}$ admits phases with $P=I$.

Write $H=\sqrt7 U$. Integrating the exponential remainder and using unitarity gives $\|H-C-\delta KC\|_{\rm op}\le\sqrt7(11\delta^2+10^{-10})$. Thus $a=\operatorname{diag}(H)/(2\delta)$ differs coordinatewise from $(1,1,1,0,0,0,0,0)$ by less than $0.00016$, and $\|H-C\|_{\rm op}<0.00013$.

Put $\omega=e^{2\pi i/3}$ and $z=(1,\omega e^{ix},\omega^2e^{iy},s,u_4,\ldots,u_7)$. For every choice of the last five phases choose $(x,y)$ continuously with Euclidean norm at most $0.002$ to make $\sum a_jz_j=0$. Indeed write that sum as $L(x,y)+R(x,y)$ where $L=i\omega x+i\omega^2 y$ has real inverse norm $\sqrt2$. On the stated ball $-L^{-1}R$ has norm at most $\sqrt2(8\cdot0.00016+0.002^2/2)<0.002$ by the quadratic exponential remainder, and Lipschitz constant at most $2(0.002+0.00016)<1$ by differentiation. Uniform contraction gives a unique continuous fixed point.

For $C$ at $x=y=0$ the cubic is $p+qs$:

| Tail $(u_4,u_5,u_6,u_7)$ | $p$ | $q$ |
|---|---|---|
| $(1,1,-1,1)$ | $3\sqrt2+i(2-\sqrt6)$ | $3\sqrt2+i(2+\sqrt6)$ |
| $(-1,-1,-1,-1)$ | $-2\sqrt3+12i$ | $2\sqrt3$ |

The two circles have windings one and zero, with radial gaps greater than one in each case by the displayed radicals. Replacing $C$ by $H$ changes each third-order principal minor by at most $18(0.00013)(1.00013)^2$ from the six determinant products. Each original minor has modulus at most two since the diagonal vanishes. Phase correction adds at most $2(0.004)$ per term. Summing over the 56 triples gives error at most

$$
56\left(18(0.00013)(1.00013)^2+0.008\right)<0.58.
$$

Straight-line homotopy therefore preserves both windings. Moving between the two tails in the connected four-torus forces a zero of the corrected cubic, since otherwise the winding in $s$ would stay constant. The trace is zero throughout. Scaling $H$ back to $U$ preserves both zeros.

**Comparison.** For independent four-row and four-column sets $R,A'$, Ma's energy is the sum of squared Frobenius norms on $R\times A'$ and $R^c\times(A')^c$. At $C/\sqrt7$ it is $(32-2|R\cap A'|)/7$, between $24/7$ and $32/7$. Throughout the ball at least 24 entries in these blocks have modulus at least $(1-0.00013)/\sqrt7$, so the energy exceeds $1/3000$. A diagonal entry separates the ball from any flat matrix by more than $1/9$ in operator norm. Ma's dimension bound of 63 for the symmetric-factor class prevents it from covering this ball in the 64-dimensional group, not from intersecting it. The first theorem concerns only the zero-diagonal locus; neither theorem settles all of $U(8)$.

## Reproducing the finite identities

Use eight integer coefficients modulo $X^8-X^4+1$ at $X=\zeta_{24}$. After convolution reduce each power $X^j$ for $j=14,\ldots,8$ in descending order to $X^{j-4}-X^{j-8}$. Conjugation sends $X^j$ to $X^{-j}$ modulo 24 in the exponent. Use $i=X^6,t=X^{21},\omega=X^8,\sqrt2=X^3+X^{21},\sqrt3=X^2+X^{22}$ and multiply for $\sqrt6$. Compute the two matrix identities above by row and column products. For each tail set $s=1,x=y=0$ and sum $c_{ijk}z_iz_jz_k$ for $i<j<k$ using $C$ in the first theorem's formula. Accumulate terms containing index 3 into $q$ and all others into $p$. Compare the eight coefficients with each displayed radical.
