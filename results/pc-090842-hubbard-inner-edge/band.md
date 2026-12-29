# The strong-coupling Hubbard band and its inner support edge

For the [complex random hopping problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/6427), put $m=U/2$. In the specified order of limits,
$$
 g(U)=m-2+O(m^{-1/3}).
$$
Moreover the law of $|x|-m$ for every iterated spectral limit tends weakly to the radius-two semicircle as $m\to\infty$. The support assertion does not follow from weak convergence: arbitrarily light satellites below the main band must be excluded.

We use the [accepted strong-coupling result](https://github.com/bochencs/pc90842-random-hopping-hubbard-mott-phases-gap-entropy/tree/73d22d7dae6bce18c1e398853e6ab76fd0f2584b/modules) (file names below), which gives $g\ge m-6.5$ for $m\ge8$, and the elementary upper bound $\sqrt{1+m^2}$. The offset agrees with the leading Bethe-lattice perturbative prediction [Ruhl and Gebhard](https://arxiv.org/abs/1009.4100); we use neither a formal expansion nor a paramagnetic restriction. This does not address uniqueness of the transition.

## Reduction to paired, hard baths

Here and below take $m$ sufficiently large. By PROOF-90842 Theorem 2, PRESSURE-90842 Theorem 7 and GAP-90842 §4.2, we can work with sequences of physical components as $\beta\to\infty$: the baths are even matrix measures of mass $I_2$, and every limiting radial trace measure is supported on $[m-6.5,\infty)$. Normalize the radial trace by dividing by two and call its subsequential limit $\lambda$ (mass one). We detail why $\lambda$ is simultaneously a limit of positive bath traces and of zero-temperature electron-addition measures of the same hard finite impurities.

Use PROOF-90842 Lemma 3 with reflected identical columns on the two signs, splitting any zero atom equally between paired copies. This is possible by evenness: match moments on the positive half including half the zero mass, then reflect. There are $O_m(\log^2\beta)$ modes; radial input and thermal output agree in the limit. Delete all pairs with energies in absolute value below $m-7$. Their total trace tends to zero, hence the deleted coupling has norm $o(1)$ by CAR. Keep the deleted modes as free spectators for comparison. The original finite-bath Gibbs state has excess energy $o(1)$ by the mode count, hence also for the decoupled Hamiltonian by the norm bound. In the hard subsystem the ground space is an isolated doublet with gap at least $m-11$ by ENTROPY-90842 §4: the bare singly occupied vacuum doublet has gap at least $m-7$, coupling norm at most four, and the paired particle-hole antiunitary squares to $-I$. Thus the reduced state has weight $1-o(1)$ in this doublet and is trace-norm close to its normalized projection. Indeed the state is invariant under the hard antiunitary (the full symmetry restricts to it on the hard CAR algebra), so the doublet block is scalar; the off-block trace norm is bounded by the square root of the discarded weight by positivity. Real-time evolution of a unit-norm letter changes by at most $2|t|\,o(1)$ at fixed time by Duhamel. This proves agreement of the limiting spectral measures by characteristic functions. Particle-hole symmetry interchanges addition and removal, so the normalized radial law equals the spin-summed addition law averaged over the doublet. The positive input trace likewise tends to $\lambda$. This argument deletes modes only after the volume limit, not by taking zero temperature first.

## A resolvent estimate retaining the resonant channel

In each hard bath use particle and hole excitations above the filled negative sea and subtract the free sea energy. Write $H=H_0+V$ for this impurity, with atomic energy $m(n-1)^2$ and hybridization $\|V\|\le4$. The doublet energy $E$ satisfies $|E|\le C/m$ by projecting its eigenvalue equation off the bare ground space (the coupling has zero compression there and $E\le0$). Choose orthonormal ground vectors $\phi_a$ within $O(1/m)$ of the bare singly occupied vectors $\phi_a^0$, $a=1,2$, by the same projection and orthonormalization. They have the bare total charge by charge conservation and invertibility of the projection.

On the sector one charge higher put $A=H-E$, and let $d$ be the unit bare doubly occupied vacuum. Use column maps
$$
 T_{a\sigma}=c_\sigma^\dagger\phi_a,\quad J_{ak}=b_k^\dagger\phi_a,\quad
 L_{a\sigma,bk}=\delta_{ab}v_{\sigma k},\quad B_{ak,ak}=x_k,
$$
where $k$ runs over positive modes and the hybridization contains $v_{\sigma k}c_\sigma^\dagger b_k$ and its adjoint. Superscript $0$ denotes bare columns. Write $T^0=d h^*$, so $\|h\|^2=2$ and its two spin rows form a unitary matrix up to the choice of indexing (the antisymmetric two-spin tensor). Then
$$
 AJ=JB+TL,\qquad Ad=(m-E)d+J^0 L^*h .
$$
These follow from the commutator with $b_k^\dagger$ and direct action on $d$. The map $J^0$ is isometric, orthogonal to $d$, and $\|J-J^0\|+\|T-T^0\|\le C/m$ by CAR applied to arbitrary linear combinations for each $a$. On the orthogonal complement of $d,J^0$, $H_0\ge 2(m-7)$: the only one-excitation states at this charge are precisely the displayed channels.

Fix $z=m-s+i\eta$, $|s|\le 9$, $0<\eta\le1$. In the limiting measure put
$$
 S=\int (x-z)^{-1}d\lambda(x),\qquad D=\int |x-z|^{-2}d\lambda(x).
$$
In the finite baths write $Y=(A-z)^{-1}T$, $b=d^*Y$ (a row), and use the Hilbert–Schmidt norm for maps with four columns. Then $\operatorname{Tr}(T^*Y)/2\to S$, $\|Y\|_{\rm HS}^2/2\to D$ by the output law. Also $l=L^*h$ satisfies
$$
 l^*(B-z)^{-1}l\to S,\qquad \|(B-z)^{-1}l\|^2\to D
$$
by the input law, since $\sum_a|l_{ak}|^2=u_k^2:=\sum_\sigma|v_{\sigma k}|^2$. Pass to a subsequence for $b$ and use the same letter for its limit. Set $R=1+\sqrt D$. All constants below are independent of $m,s,\eta$; vanishing finite-bath errors are taken at fixed $z$.

Taking the adjoint channel equation against $Y$ gives exactly
$$
 J^*Y=(B-z)^{-1}(J^*T-L^*T^*Y).
$$
Each row of $J^*T$ is $O(u_k/m)$: anticommute $b_k$ through the impurity creator and use $\|b_k\phi_a\|\le C u_k/x_k$ from the annihilator commutator and $H-E\ge0$. Since $T^*Y=h b+O(R/m)$ in the limit, the last display yields
$$
 (J^0)^*Y=-(B-z)^{-1}l b+O(R^2/m)
$$
in limsup Hilbert–Schmidt norm. Indeed the weighted row errors cost at most $C(1+\|Y\|_{\rm HS}) (\sum_k u_k^2/|x_k-z|^2)^{1/2}/m$, and changing $J$ to $J^0$ costs $C\|Y\|_{\rm HS}/m$. The complementary projection of $Y$ is $O(R/m)$ by projecting $(H_0-E-z)Y=T-VY$ and using the high bare energy there. Testing against $d$, and separately taking the norm of the orthogonal decomposition, now gives
$$
 \begin{aligned}
 |S-bh/2|&\le C R/m,\\
 \|(m-z-S)b-h^*\|&\le C R^2/m,\\
 \left|\sqrt{2D}-\sqrt{1+D}\,\|b\|\right|&\le C R^2/m .
 \end{aligned} \tag{1}
$$
The norm estimate is on square roots, by the triangle inequality. In particular it requires no bound on the number of bath modes.

## Excluding a light inner tail

Set $K=m^{1/3}$. At any point with $D=K$, (1) gives
$$
 \|b\|=\sqrt{2K/(1+K)}+O(\sqrt K/m),\quad
 |m-z-S|=\sqrt{1+1/K}+O(K/m).
$$
Also $|S|\le\sqrt{K/(1+K)}+O(\sqrt K/m)$. Thus
$$
 s\le |m-z-S|+|S|\le 2+C(K^{-2}+K/m).
$$
At $s=9$ the original support estimate gives $D\le(9-6.5)^{-2}$. For each $\eta>0$ up to one, continuity in $s$ therefore keeps $D<K$ for $2+C' m^{-2/3}\le s\le9$ with a fixed sufficiently large $C'$. This is uniform down to $\eta=0$: the imaginary part of $S$ is $\eta D$, so Stieltjes inversion excludes mass throughout the open interval, and the bound also excludes endpoint atoms. Together with the initial support bound this proves the lower gap estimate.

## The other edge inequality and the band law

Let $\epsilon=A_0 m^{-1/3}$ with a large fixed constant $A_0$. Suppose $\lambda$ has no support below $m-2+2\epsilon$. At $s=2-\epsilon$, let $\eta\downarrow0$ in (1), extracting a limit of the bounded row. Then $S$ is real and $D\le\epsilon^{-2}$. The first two inequalities, multiplied out using $|S|\le\sqrt D$, imply
$$
 |S(2-\epsilon-S)-1|\le C(1+\epsilon^{-2})/m .
$$
But the real quadratic has maximum $(2-\epsilon)^2/4\le1-\epsilon/2$, a contradiction for large $A_0$. Thus every component limit has mass below the asserted upper cutoff.

For the band law take $z=m+w$ with $|\operatorname{Re}w|<9$, $0<\operatorname{Im}w<1$ fixed. Then $D\le(\operatorname{Im}w)^{-2}$ and (1) yields $S(-w-S)=1+o(1)$. Any vague subsequential limit of the translated probabilities has this transform there, since the integrand vanishes at infinity. The only root in the upper half-plane is the radius-two semicircle transform (the roots are reciprocal and neither is real). Analytic continuation and Stieltjes uniqueness identify the vague limit as a probability, hence convergence is weak.

Finally, at fixed $m$ the component laws have uniform second-moment bounds from PROOF-90842 (3). Their mixing distributions are therefore tight on the space of probabilities; any limiting mixing distribution is supported on subsequential component limits (by compactness, or the closed tail sets of the sequence). The common lower support bound and the positive mass below the upper cutoff pass to the barycenter, as does the uniform translated band limit when $m$ subsequently grows. For any radius strictly below the lower bound, apply the closed-set upper bound first in volume and then along temperature subsequences; for any radius above the upper cutoff apply the open-set lower bound in the same order. This gives the claimed bounds for the problem's $g$, without a uniqueness assumption.
