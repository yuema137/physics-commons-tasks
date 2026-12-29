# A near-isotropic Euler moment bound and rigidity for the XXZ wall

Partial result for [PC-90751](https://github.com/OpenRSI-Foundation/physics-commons/issues/5784). Use its open-chain normalization, take infinite volume first, and put $u=\sin\gamma$, $n_x=s^z_x+1/2$, $r_x=x+1/2$. Write
$$
A(t)=\sum_x r_x(\langle n_x\rangle_t-{\bf1}_{x<0}),\qquad
N(t)=\sum_{x\ge0}\langle n_x\rangle_t .
$$
Both are nonnegative; $N$ is the integrated current across the initial cut.

**Theorem.** Along every sequence $u\to0$ from the easy plane and $u^3 T\to\infty$, put $R=uT$. Then
$$
\limsup A(T)/R^2\le 1/6,\qquad \limsup N(T)/R\le 1/\sqrt6 .
$$
If $A(T)/R^2\to1/6$, then for every continuous compactly supported $f$,
$$
\frac1R\sum_x f(x/R)m(x,T)\longrightarrow
\int f(z)\left[-\tfrac12\max(-1,\min(z,1))\right]\,dz,
\qquad N(T)/R\to1/4 .
$$
In particular the bounds apply to the iterated near-endpoint limit of fixed-anisotropy Euler limsups, by diagonal selection. The first bound excludes, for example, any sequence of Euler profiles retaining a nonzero first moment on the unscaled velocity axis as $|\Delta|\to1$. On the shrinking velocity scale it rules out even a linear ramp of half-width $(1+\epsilon)u$ for fixed $\epsilon>0$ and all sufficiently small $u$: one can test its excess first moment with a compact cutoff.

**Comparison.** [The accepted ray bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/8828) gives $N(T)/T\le 1/\pi-c_0\Delta^2+O(T^{-1/2})$, with a conservative constant, not a vanishing ceiling. [The XXX mobility result](https://github.com/OpenRSI-Foundation/physics-commons/issues/5438) uses symmetric blocks at the isotropic point on the $T^{2/3}$ scale. We use that replacement idea for expectations, but here the singlet budget grows with the wall itself. [Misguich et al., §3](https://arxiv.org/abs/1905.08756) give a heuristic energy argument for semiclassical behavior. Below, a self-consistent moment estimate closes the growing budget; a time-dependent quadratic inequality retains the profile deficit.

For the [predicted profile](https://arxiv.org/abs/1707.06218), writing $\theta=\pi/P$, the rescaled magnetization inside $|z|\le1$ is $-\arcsin(z\sin\theta)/(2\theta)$. As $u\to0$ necessarily $P\to\infty$, so this tends uniformly to $-z/2$. Its limiting excess moment is $2\int_0^1 z(1-z)/2\,dz=1/6$. Thus the upper coefficient matches the prediction, **not** a proved lower bound. We prove neither saturation nor convergence at fixed interacting anisotropy.

## Energy and a preliminary bound

We may assume $\Delta\ge0$ by staggered rotation about $z$ followed by complex conjugation, which preserves the occupations. Let $d_x$ be the probability of unequal spins across bond $x$, $D=\sum d_x$, and $b_x$ the expectation of its transverse Hamiltonian term. The two-by-two one-particle block gives $b_x^2+J(x,t)^2\le d_x^2/4$ by positivity. Subtracting the aligned energy on every bond gives
$$
\sum b_x=\Delta(D-1)/2,\qquad
E:=\sum\langle P_x^{\rm singlet}\rangle=D/2-\sum b_x=((1-\Delta)D+\Delta)/2 .
$$
These equalities follow by energy conservation since initially exactly one bond is unequal. By the triangle inequality on the vectors $(b_x,|J(x,t)|)$,
$$
|A'|\le \sum |J(x,t)|\le \tfrac12\sqrt{D^2-\Delta^2(D-1)^2}
\le uD/2+\sqrt{D/2}. \tag{1}
$$
Here $A'=\sum J$ by continuity. These computations hold in finite volume with no external currents and pass at each fixed time to infinite volume: comparison with the stationary aligned states on the two sides by Lieb–Robinson locality gives exponentially summable tails outside a fixed-time cone, uniformly in the open ends and on compact time intervals.

In each measured configuration the numbers of particles on the right and holes on the left agree, say $k$. The smallest total distance is $k^2$ by filling the nearest sites. Each defect affects at most two bonds. Hence $N^2\le A$ and $D\le1+4N$. From (1),
$$
\sqrt{1+A(t)}\le C(1+ut+t^{2/3}).
$$
Indeed $B=\sqrt{1+A}$ satisfies $B'\le C(u+B^{-1/2})$; on the set $B>(1+t)^{2/3}$ integrate from the last crossing using $B^{-1/2}\le(1+t)^{-1/3}$.

Set $a(s)=A(Ts)/R^2$ for $0\le s\le1$. Uniformly along the stated sequences, $D=O(R)$, $E/R=O(u^2+1/R)=o(1)$ and
$$
a(s)\le C s^2+o(1),\qquad
\sum |J(x,Ts)|/(uR)\le D/(2R)+o(1). \tag{2}
$$
Indeed $T^{2/3}/R=(u^3T)^{-1/3}$ and $1/(u\sqrt R)=(u^3T)^{-1/2}$. Thus $a$ is uniformly Lipschitz, as are the scaled occupation pairings against each fixed Lipschitz compact test, by the continuity equation.

## Block replacement

On the cells $[x/R,(x+1)/R)$ let $q$ be the expected defect density (particle on the right, hole on the left). Then $\int |z|q\,dz=a(s)$. Partition each half into blocks of $\ell$ sites from the cut and write $p$ for the block average of $q$. Choose $\ell\to\infty$ so slowly that $\ell/R\to0$ and $\ell^{5}(u^2+1/R)\to0$. Uniformly in $s$,
$$
\frac D{2R}\le \int p(1-p)\,dz+o(1),\qquad
\int |z|p\,dz=a(s)+o(1). \tag{3}
$$
The second estimate follows by moving mass at most $\ell/R$, since $\int q=2N/R=O(1)$.

For the first, work initially in a window of radius $K R$ rounded out to whole blocks, with fixed $K$. In a block with internal singlet sum $e$, every adjacent swap differs from the identity on the state vector by at most $2\sqrt e$ in norm. Any permutation uses at most $\ell^2$ swaps, so by telescoping its expectation change on any norm-one observable is at most $4\ell^2\sqrt e$ (one may purify the block state). Average over all permutations. Conditional on $k$ defects, the permuted expected number of internal unequal bonds is $2k(\ell-k)/\ell$. By concavity its expectation is at most $2\ell p(1-p)$. Applying the error estimate to the internal count divided by $\ell$ and summing by Cauchy–Schwarz costs $O_K(\ell^{5/2}\sqrt{E/R})$ after normalization. Omitted block boundaries cost $O_K(1/\ell)$. Outside the window the normalized unequal count costs $O(1/K)$ by the defect moment, since an unequal bond there has a defect endpoint. Taking $K$ large proves (3).

## The profile deficit

For $s>0$ put $h_s(z)=(1-|z|/s)_+/2$. For $0\le p\le1$,
$$
p(1-p)-|z|p/s\le h_s^2-(p-h_s)^2 .
$$
This is completion of the square inside the ramp and an inequality outside. Since $\int h_s^2=s/6$, (1)–(3) imply uniformly on each $[\delta,1]$, $\delta>0$,
$$
(a(s)/s)'\le 1/6-\|p(\cdot,s)-h_s\|_2^2/s+o_\delta(1).
$$
Integrate and use $a(\delta)/\delta\le C\delta+o_\delta(1)$. Letting $\delta\downarrow0$ gives the bound. If the endpoint tends to $1/6$, the integrated squared discrepancy on every fixed $[b,1]$, $b>0$, tends to zero: first use any $\delta<b$ and then send it to zero.

For Lipschitz tests supported away from the cut, pairing with $p$ instead of $q$ costs $o(1)$ uniformly by block size. The discrepancy therefore implies convergence of the defect pairings in time mean on $[1/2,1]$ to those of $h_s$. By (2) these pairings for $q$ are equi-Lipschitz in time (use the test with sign reversed on the left for occupations), so convergence holds at $s=1$. Bounded densities allow removing a neighborhood of zero and approximating continuous tests; cell integration and site evaluation differ by $o(1)$. Restoring the step gives the claimed magnetization. Finally $\int_{|z|>K}q\le a(1)/K$ gives convergence of the right mass to $\int_0^1 h_1=1/4$. Together with $N^2\le A$ this proves all assertions.
