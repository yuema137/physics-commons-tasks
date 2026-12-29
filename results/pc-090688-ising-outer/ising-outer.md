# Moving only the energy endpoints: a single-mirror domain for mixed Ising correlations

We use the exact centered six-bond observable, critical state, integer scales and coordinatewise floors of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/4789). This is a partial result building on [wwwbxy123's accepted submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/8487), specifically its [fixed proof](https://github.com/wwwbxy123/physics-commons-solutions/blob/fb54f634ea744f66d525a4c361557495300e6956/pc-90688/proof.md) (W below). We take results of that submission as premises, not as independently established peer-reviewed theorems. See also the earlier [axial-scale result](https://github.com/OpenRSI-Foundation/physics-commons/issues/5985) and [two-point improvements](https://github.com/OpenRSI-Foundation/physics-commons/issues/9042).

Let there be $\nu=1$ or $2$ energies and $2k\ge2$ spins, $n=\nu+2k$. Write $a$ for the first energy position, $b$ for the second if present, and $p_j$ for spins. Form a list $D$ of unit directions by normalizing
$$
 p_j-a,\qquad b-p_j\quad(\text{second family only for }\nu=2).
$$
Let $\mathcal N$ consist of the unit coordinate axes and normalized face diagonals, with all signs. Assume the compact separated set in the question satisfies, for a fixed $0<\lambda\le1$,
$$
 \forall u\in K,\ \forall Q\in SO(3),\quad
 \max_{e\in\mathcal N}\min_{v\in D(u)} e\cdot Qv\ge\lambda .       \tag{1}
$$
Only one mirror normal is required per orientation, not a basis.

**Theorem.** Take $5\le\gamma<9$, and set
$$
 E_R=R^{-\gamma}\max_{4\le m\le R}m^\gamma g_\varepsilon(m),
 \qquad Z_R=E_R^{\nu/2}g_\sigma(R)^k .
$$
Write $c=\min(1,c_0)$, $C=\max(1,C_0)$, $s=c\lambda/8$, $T=100 C$, $r=2^{-160}s$, and
$$
 d_*=(9-\gamma)2^{-82-11n}
 5^{-\lceil 2^{130 n^3}(110C+n)/(s/20)\rceil},
 \quad N=\nu\lceil T/r\rceil,\quad \delta=\tfrac12 d_*5^{-N}.
$$
The unnormalized rotation difference in the question is $O(Z_R R^{-2\delta})$ uniformly in $u,O$. In particular the required separately normalized bound is $O(R^{-\delta})$ on **every** scale with $E_R\le R^\delta g_\varepsilon(R)$. This retains the near-record restriction of W; it does not cover arbitrary configurations or three or more energies.

**New domains.** For two energies it suffices that the two families lie in one cone with direction cosines at least $1/\sqrt3+\eta$ about a common axis, by W Lemma 6.4(b) (take $\lambda=\eta/2$). This replaces $\sqrt3/2+\eta$ in W Theorem 1.6(b)(iii). More generally if $D$ consists of two directions with dot product $\ge-1/\sqrt3+\eta$, W Lemma 6.4(a) gives (1) with $\lambda=\min(\eta,1)/(12\sqrt2)$. Small perturbations preserve half this margin. For example take $a=0$, $b=v+w$, $p_1=v,p_2=w$, with $v,w$ unit and $v\cdot w=-1/2$. These four points are separated by at least one. The best common cone cosine is $1/2$ by averaging the two projections and taking the bisector. Thus even the enlarged circular-cone test misses this example. With one energy at zero and four spins at $v,2v,w,2w$ the same argument goes beyond W Theorem 1.6(b)(ii).

## An energy-only analytic chart

Suppose at some real configuration the projected gaps from the first energy to every spin and from every spin to the second energy, when present, along $e\in\mathcal N$ are at least $4s$, and spin separations at least $c$. Freeze all rounded sites except **one energy**. On the complex coordinate polydisk of radius $2^{-150}s$ about that energy there is a polynomial bounded by $O((\log(2R))^k)$ which equals the correlator divided by $Z_R$ at its mesh points there. Constants are uniform, and real floors of the moving energy in the half-sized disk cost $O((\log(2R))^k/R)$ relative to polynomial evaluation by Cauchy estimates.

Here are details, in particular why analyticity in the spins need not be proved on this domain. Use the primitive integer normal $v$ parallel to $e$ and a site reflection of integer height nearest the midpoint in $v$-height between the first energy and the lowest spin, in lattice units. This separates the first energy from all remaining fields by gaps to the plane at least $sR$ even allowing energy displacements of Euclidean norm $s/8$ in scaled coordinates, for large $R$. In the reflection-positive Hilbert space of W Section 2.2 write the correlation as a scalar product between the reflected first energy vector and the remaining vector. The latter contains the fixed spins and possibly the second energy.

For movement of the second energy interchange the energies and reverse the normal, choosing a new plane. Thus the variable side always consists of an isolated energy, and its Gram kernel is the energy two-point function at a variable point and the reflection of another.

For the first vector, W Lemma 4.2(b) with two points and separation $s$ gives a mesh polynomial for its Gram kernel bounded by $O(E_R)$ in coordinate radius $2^{-128}s/3$ about the central pair. Indeed in any of the three basis cut directions the only nontrivial cut separates two single energies; the norm bound follows by W Section 6.2 (outer-energy reflected-norm bound, zero spins) after moving the vectors towards the cut by the prescribed $\ell$ as in W Lemma 4.3. The unshifted bound follows by cutting along a coordinate with gap at least $sR/4$ in the neighborhood of radius $s/8$ (pair distance at least $3s/4$). Reflection is an affine signed permutation, so the same radius applies to both arguments of the Gram kernel. This argument works at **either** isolated energy using the corresponding isolating plane, reversing $v$ at the second.

At either isolating plane the *other* side has norm at most
$$
 C_1(\log(2R))^k E_R^{(\nu-1)/2}g_\sigma(R)^k .
$$
For $\nu=2$ this is precisely W Section 6.2's outer-energy reflected-norm bound with $2k$ spins (use the opposite normal if needed); the other energy is beyond all spins with gap at least $sR$. For $\nu=1$ use the pure-spin reflected estimate in W Lemma 4.3.

Put $\rho=2^{-132}s$. For a multi-index $\alpha$ of differences in **one** energy, Cauchy's estimate on the isolated Gram polynomial and integration over the unit difference steps give
$$
 |\Delta^\alpha F|\le A\,\alpha!(R\rho)^{-|\alpha|},
 \qquad A=C_2(\log(2R))^k,                                  \tag{2}
$$
where $F$ is the normalized mesh function and the stencil lies within coordinate radius $2\rho$ of the center. Indeed the squared vector norm uses order $\alpha$ in each Gram argument, giving $(\alpha!)^2(R\rho)^{-2|\alpha|}$ times $O(E_R)$, then apply Cauchy–Schwarz with the other-side bound. The second energy uses its own isolating plane; no estimate of the first plane's mixed vector differences is necessary.

Set $h=2^{-150}s$, let $x$ be the moving center and $m=\lfloor R(x-2h\mathbf1)\rfloor$, $L=\lceil4Rh\rceil+2$. Use the tensor Newton polynomial
$$
 \sum_{0\le\alpha_i\le L}(\Delta^\alpha F)(m)
                  \prod_{i=1}^3\binom{Rz_i-m_i}{\alpha_i}.
$$
It agrees on the mesh in the stated polydisk by Newton interpolation. Each numerator factor is at most $9Rh$ there for large $R$, so (2) bounds the absolute sum by $A(1-9h/\rho)^{-3}$.

## Propagation

Compare a configuration and a rotation $P$ of it with $\|P-I\|\le\lambda/4$, starting in any orientation. Choose $e$ from (1) for the starting orientation. Move $a$ to $a-t_1 e$ and, if present, $b$ to $b+t_2 e$, rotating these paths by $P$ in the comparison configuration. Spins stay fixed in each frame. For $-r\le t_i\le T+r$ the same $e$ supplies projected gaps at least $4s$ in both frames, since $e\cdot Pe\ge 3/4$. For all $|t_i-T|\le r$ the common cone in each frame (axis $e$ or $Pe$) has all direction cosines at least $(T-r-2C)/(T+r+2C)>\sqrt3/2+1/20$. All positions have norm at most $110C$ and separation at least $s$. W Theorem 1.6(b) therefore bounds the difference divided by $Z_R$ there by $O(R^{-2d_*})$.

Vary just one $t_i$. At any center in $[0,T]$ the difference is represented up to $O(A/R)$ on the real radius-$2r$ interval by the difference of the two chart polynomials evaluated on the affine paths, bounded by $O(A)$ on the complex disk of radius $8r$. By W Lemma 4.1(b)(ii), a real radius-$r$ bound $O(A R^{-p})$ for $0<p<1$ thus gives $O(A R^{-p/5})$ on the doubled real interval. Step from $T$ to zero in $\lceil T/r\rceil$ equal steps in $t_1$, starting with $p=2d_*$, uniformly for $|t_2-T|\le r$ if present. Then hold $t_1=0$ and repeat for $t_2$ if present. After $N$ steps absorbing the logarithms gives $O(R^{-2\delta})$ at zero. Finally split any rotation into at most $\lceil4\pi/\lambda\rceil$ equal axis-angle increments and telescope, using (1) anew each time. This proves the assertion including the stated floors.
