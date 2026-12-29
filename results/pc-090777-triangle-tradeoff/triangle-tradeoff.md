# A joint bound on the two triangular-lattice orders and the kinetic energy

Use the two ground-space traces and order parameters of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5776), $N=L^2$, $v=V/t$, and write $T=\sum_{\langle i,j\rangle}(b_i^\dagger b_j+b_j^\dagger b_i)$, $k_L=\omega(T)/N$. For the constrained problem use the physical observables in the embedded ground state, not products of separately projected spin operators.

**Partial result.** Along $6\mid L$, with $\kappa=16/117$ from [Kuang's variational bound](https://github.com/fykuang02/open-problem/blob/386087aaff67bfdc9f9c00e258f3c895348abee5/problems/PC-90777/README.md), one has
$$
\limsup_L\left(m_z^2+\tfrac12 m_{xy}^2+\tfrac1{12}k_L^2\right)\le\tfrac19,
\qquad \limsup_L m_{xy}^2\le\tfrac1{18} \tag{1}
$$
in the constrained model. At finite $v$ the same upper bounds hold with additive $O(v^{-1/2})$ errors uniform as $v\to\infty$. In both cases $k_L\ge\kappa$, so the bound on $m_z^2+\tfrac12m_{xy}^2$ is strictly below $1/9$ at sufficiently strong repulsion. These are restrictions on coexistence, **not** positive lower bounds or a proof of either order. The earlier work excludes extreme total densities and directional sectors. Here the Fourier density and transverse moments themselves enter together.

## A triangle with its exterior fixed

Take any elementary triangle and its nine external nearest neighbors. Let $P$ impose nonmonochromaticity on the thirteen triangles meeting at least one of the three central sites. Label the central sites by the three phases $\xi_i=e^{i\mathbf K\cdot\mathbf r_i}$. On them put
$$
Z=\sum_i\xi_i S_i^z,\qquad U=\sum_i S_i^+,\qquad
J=\sum_{\text{three edges }ij}(b_i^\dagger b_j+b_j^\dagger b_i).
$$
For any patch density matrix $\rho$ supported on $P$,
$$
|\rho(Z)|^2+\tfrac12|\rho(U)|^2+\tfrac34\rho(J)^2\le1,
\qquad |\rho(U)|^2\le\tfrac12 . \tag{2}
$$
Here $\rho(O)=\operatorname{Tr}\rho O$. It suffices by convexity to fix all exterior bits since the observables act only on the center.

For each central edge mark its third vertex on the exterior side. Two of the three marks have the same bit $b$. At their common central corner the four exterior neighbors form a path of three bonds between these two marked sites. They cannot alternate, so some consecutive equal pair forces the corner bit. If all marks agree, this pins every corner. Otherwise, suppose the two equal marks are on edges $12,13$ and the third is $1-b$. If site 1 is pinned to $b$, sites 2 and 3 must both be $1-b$, forbidden by the third mark. Thus site 1 is $1-b$ and the possible pairs at sites 2 and 3 are a subset of
$$
(1-b,b),\qquad (b,b),\qquad (b,1-b).
$$
The outer two possibilities are joined by exchange; each is joined to the middle by a single flip. No other internal exchange survives. A singleton with all marks equal costs nothing to check since $|Z|=1$ on any nonmonochromatic triple.

Denote the three diagonal probabilities in this order by $a,d,c$, padding by zeros. The three $Z$ values are on the unit circle, with squared distances $1,1,3$ for the two successive pairs and the outer pair respectively. Thus
$$
|\rho(Z)|^2=1-d(a+c)-3ac .
$$
Positivity of the two-by-two minors gives $|\rho(J)|\le2\sqrt{ac}$ and $|\rho(U)|\le\sqrt d(\sqrt a+\sqrt c)$. The latter squared is at most $2d(a+c)\le1/2$. These prove (2).

## From local expectations to macroscopic squares

For clarity, no factorization of the ground state is assumed. Take any subsequence on which the order parameters, $k_L$ and mean patch failure probability converge. Sample $r$ elementary triangles uniformly and independently from the $2N$ triangles, conditioning on disjoint twelve-site patches. At each patch order the central sites by phase, then the exterior by the induced triangle geometry. Rotations and reflections of an elementary triangle realize all permutations, so this identifies $P,Z,U,J$ with the same operators at each sample. Average the joint reduced state in this ordering.

For fixed $r$ the discarded collision probability is $O(r^2/N)$ by bounded patch size and degree. By compactness and a diagonal subsequence the averaged states have limits for all $r$, symmetric and consistent under restriction: dropping the disjointness test against the last patch changes averages of norm-one observables by $O(r^2/N)$. By the infinite quantum de Finetti theorem for finite-dimensional sites (Størmer, *Symmetric states of infinite tensor products of C*-algebras*, 1969), these limits are $\int\rho^{\otimes r}\,d\nu(\rho)$ for a common probability measure on patch states.

Each site occurs six times and each edge twice. Consequently averaging the three operators over triangles gives respectively $3\sum_i\xi_i S_i^z/N$, $3\sum_i S_i^+/N$, and $T/N$. Products of independent averages agree in the limit with the two-sample calculation, since intersecting pairs have vanishing fraction and the operators are bounded. Therefore
$$
9\lim m_z^2=\int|\rho(Z)|^2d\nu,\qquad
9\lim m_{xy}^2=\int|\rho(U)|^2d\nu,\qquad
\lim k_L=\int\rho(J)d\nu .
$$
For the transverse identity the same-site commutator contributes at most $O(1/N)$, and cancels exactly in the spin-flip invariant trace. The mean patch failure tends to $\int\rho(1-P)d\nu$. In the constraint this vanishes, so (2) and Jensen's inequality give (1). The argument works on every convergent subsequence.

## Finite repulsion

Let $D$ count monochromatic triangles. The shifted Hamiltonian divided by $t$ is $vD/2-T$. The independent-set trial of the cited work is in the constraint and has $\langle T\rangle\ge\kappa N$, so in either model $k_L\ge\kappa$ and at finite $v$,
$$
\omega(D)/N\le2(k_L-\kappa)/v\le6/v
$$
by the bond norm. Each defective triangle spoils at most thirteen patches, so the mean failure is at most $39/v$. For $\delta=\rho(1-P)<1$, the normalized projection onto $P$ is within trace norm $2\sqrt\delta$ of $\rho$, by projecting a purification and taking the partial trace. At $\delta=1$ use any allowed patch state. All expressions in (2) are Lipschitz in trace norm with absolute constants, hence the integrated errors are $O(\int\sqrt\delta\,d\nu)=O(v^{-1/2})$. This proves the finite-coupling assertion directly without interchanging thermodynamic and strong-coupling limits.
