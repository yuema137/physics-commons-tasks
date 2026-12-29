# Two frequency windows for glass order in random Heisenberg exchange

Partial result for [PC-90782](https://github.com/OpenRSI-Foundation/physics-commons/issues/5780).
Use exactly the spin-half Hamiltonian there, $J_{ij}=g_{ij}/\sqrt N$
symmetrically off diagonal, $J_{ii}=0$, and $A_{ij}=\mathbf S_i\cdot
\mathbf S_j$. All temperatures below have $0<\beta<\infty$.

The [previous submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/8831)
([fixed text](https://github.com/fykuang02/open-problem/blob/a7d32fe0aff4f6ea870a573303f600122dcf2b5c/problems/PC-90782/README.md))
obtains pressure and overlap fluctuation results for $\beta\le1/200$.
Here we give an all-temperature reduction from the static two-site
question to **single-site spectral mass**. In particular, looking only
for a nonzero zero-frequency atom after taking a spectral weak limit
is not our necessary condition: we specify a shrinking finite-size
window. In the other direction we exclude a family of slow local
responses in a putative disordered low-temperature regime. We do not
establish which regime holds or exchange the temperature and size limits.

## Results

At fixed disorder take energy eigenvectors $r$, energies $E_r$ and
Gibbs weights $p_r$. Define the local weight per component
$$
 W(w)=\frac1N\sum_{i,r,s:\,|E_r-E_s|\le w}
 p_r |\langle r|S_i^z|s\rangle|^2,\qquad W(\infty)=1/4 .
$$
Write $Q=(1-1/N)q_N+9/(16N)$, the squared bond average including
the diagonal, and $u=-\mathbb E\langle H\rangle/N$. For every $w>0$,
$$
 3\,\mathrm{sech}^2(\beta w/2)\,\mathbb E W(w)^2
 -2u/\beta
 \ \le\ \mathbb E Q\ \le\
 9\,\mathbb E W(w)^2+
 \frac{9\,\mathbb E\|J\|_{\rm op}}{4Nw\tanh(\beta w/2)} .
 \tag{1}
$$
In particular:

* At each fixed $\beta$, $\liminf_N\mathbb E q_N>0$ implies
  $\liminf_N\mathbb E W(R/\sqrt N)>0$ for some finite $R$.
  Indeed the error has limsup at most $9\sup_N\mathbb E\|J\|_{\rm op}/
  (2\beta R^2)$, and $W^2\le W/4$. Thus even local weight narrowing
  to zero frequency cannot support order if it all misses every such
  window.
* If $\liminf_N\mathbb E q_N=0$, then along **any** subsequence
  witnessing this vanishing, for every fixed $a>0$,
  $$
  \limsup_N (\mathbb E W(a/\beta)^2)^{1/2}
  \le \cosh(a/2)\sqrt{2U/(3\beta)},\qquad
  U=\sqrt{(3/16)\log 2}.
  $$
  Thus a lower bound $\liminf_N\mathbb E W(a/\beta)\ge c\beta^{-\alpha}$
  for all sufficiently large finite $\beta$, with fixed $a,c>0$ and
  $\alpha<1/2$, would imply the Task. This rules out coexistence of
  that whole response class with a negative answer, not faster decay.

To bound $u$, put $Z(t)=\mathbb E\operatorname{Tr}e^{-tH}$ for $t>0$.
Gaussian integration by parts in $Z'(t)$ gives
$$
 Z'(t)=\frac tN\sum_{i<j}\mathbb E\int_0^1
 \operatorname{Tr}e^{-stH}A_{ij}e^{-(1-s)tH}A_{ij}\,ds
 \le \frac{3t(N+1)}{32}Z(t).
$$
Indeed the integrated trace is at most its endpoint value by
convexity in the energy basis, and $A_{ij}^2=3/16-A_{ij}/2$,
$\sum_{i<j}A_{ij}\ge-3N/8$ by total spin. Thus $\log Z(t)\le
N\log 2+3t^2(N+1)/64$. Bounding $u$ by the mean negative ground
energy per site, then by $\log Z(t)/(Nt)$ via Jensen, and optimizing gives
$u\le\sqrt{3(1+1/N)\log 2/16}$, with limiting bound $U$.
Also $\sup_N\mathbb E\|J\|_{\rm op}<\infty$ by a $1/4$-net of size
$9^N$ on the real unit sphere: each unit quadratic form has variance
at most $2/N$, and twice the net maximum in absolute value bounds the norm.

## Lower bound: a positive square in the thermal purification

Let $\rho$ be the Gibbs density, $B(X)=\operatorname{Tr}\sqrt\rho X
\sqrt\rho X$ and $D(X)=\int_0^1\operatorname{Tr}\rho^s X\rho^{1-s}X\,ds$
for Hermitian $X$. Pairing energies gives $D(X)\ge B(X)$ by convexity.
Gaussian integration by parts, differentiating the Gibbs exponential,
gives
$$
 \frac{1}{N^2}\sum_{ij}\mathbb E D(A_{ij})=\mathbb E Q+2u/\beta
$$
since $\partial_{g_{ij}}\langle A_{ij}\rangle=
-\beta(D(A_{ij})-\langle A_{ij}\rangle^2)/\sqrt N$ for $i<j$ and
$A_{ii}=3/4$ is scalar.

On Hilbert-Schmidt space put $v=\sqrt\rho$ and
$T_{ab}(X)=N^{-1}\sum_i S_i^a X S_i^b$ for $a,b=x,y,z$.
These maps are self-adjoint. Expanding their squared norms gives
$$
 N^{-2}\sum_{ij}B(A_{ij})=\sum_{ab}\|T_{ab}v\|_2^2
 \ge\sum_{ab}|\langle v,T_{ab}v\rangle|^2
 =3\left(N^{-1}\sum_i B(S_i^z)\right)^2.
$$
The right multiplication order reverses, harmless since equal-component
operators commute. The last equality uses rotational invariance.
Pairing $r,s$ replaces the arithmetic weight $(p_r+p_s)/2$ by the
geometric mean, a factor $\mathrm{sech}(\beta|E_r-E_s|/2)$.
Restriction to the window proves the first inequality.

## Upper bound: contracting the sum rule before estimating disorder

Let $C_{ij}=\langle S_i^z S_j^z\rangle$, so $C$ is real positive
semidefinite with diagonal $1/4$ and $Q=9\operatorname{Tr} C^2/N^2$.
Decompose $C=P+F$ by retaining energy differences at most $w$ in
$P$ and the rest in $F$. Precisely, use the real Gram forms on real
vectors $x$ given by the spectral sum for $\sum_i x_i S_i^z$ with
weights $p_r$ on the respective sets of pairs. Both are positive
semidefinite and $\operatorname{Tr}P=NW(w)$.

For $K_{ij}=\langle[S_i^z,[H,S_j^z]]\rangle$, the spectral
representation gives
$$
 K\succeq 2w\tanh(\beta w/2)F .
$$
Indeed each unordered energy pair of gap $b$ has double-commutator
weight $2b\tanh(\beta b/2)$ times its static weight.
The spin algebra and rotation symmetry give $K_{ij}=2J_{ij}C_{ij}$
off diagonal, and the row sums vanish by conservation of total $S^z$.
Thus, with $\circ$ the entrywise product,
$$
 \operatorname{Tr}(CK)=2\operatorname{Tr}(J(C\circ C))
 -\tfrac12\operatorname{Tr}(JC)\le N\|J\|_{\rm op}/4 .
$$
This uses positivity of the Gram matrix $C\circ C$ and its trace
$N/16$. Taking absolute values of individual random bonds instead
would lose a factor of order $\sqrt N$.
Finally
$$
 \operatorname{Tr} C^2\le (\operatorname{Tr}P)^2+2\operatorname{Tr}(CF)
 \le N^2 W(w)^2+\frac{\operatorname{Tr}(CK)}{w\tanh(\beta w/2)}.
$$
This proves the upper estimate with the corresponding constant.
