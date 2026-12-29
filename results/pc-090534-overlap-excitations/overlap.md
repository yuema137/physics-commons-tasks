# A range bound for overlapping excitations of the diamond AKLT state

Use the spin-two diamond tori, projectors and normalization of [the problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3838). Write $\Omega$ for the normalized valence bond vector and $\Pi$ for averaging global spin rotations (projection onto **all** singlets).

**Theorem.** There is an absolute $C$ such that for every $L\ge3$, every integer $R\ge0$ and every
$$
 \psi=(1-\Pi)\sum_\alpha O_\alpha\Omega,\qquad
 \operatorname{supp}O_\alpha\subset B(x_\alpha,R)
$$
in graph distance, one has
$$
 \langle\psi,H_L\psi\rangle\ \ge\ \exp[-C(R+1)^3]\|\psi\|^2 .
$$
No restriction is placed on overlap, repeated exterior neighbors, coefficients or the number of summands. In particular this applies to the span of **all** bond insertions outside the singlet sector, not just an induced matching. A normalized nonsinglet excitation of energy $E<1$ in this span of radius-$R$ insertions requires $R+1\ge c(\log(1/E))^{1/3}$.

[The one-site estimate](https://github.com/OpenRSI-Foundation/physics-commons/issues/4857) allows overlap of incident edges. [The patch estimate](https://github.com/OpenRSI-Foundation/physics-commons/issues/5431) treats separated nonscalar patches with distinct exterior endpoints, using that no energy term sees two patches. That coefficient estimate cannot hold for arbitrary overlapping lists, even by exact cancellation. We instead estimate differences of the **sum** by energy and reconstruct it using randomized substitutions. We use the local comparison idea of [Aronow and Lopatto, §3](https://hexagonmath.org/2611.00580v1) and the Chandler trail saving as used in the two preceding submissions. We do not use a classical dynamics gap.

## Quotients and energy

Represent states by polynomials homogeneous of degree four in each unit spinor $z_i$, with the coherent norm (product uniform sphere integration of squared modulus, up to a common constant by irreducibility). Set $D_{ij}=\det(z_i,z_j)$, so $|D_{ij}|=|n_i-n_j|/2$ for sphere directions. The ground polynomial is proportional to $\prod_e D_e$: the spin-four projection is killed precisely by divisibility by the bracket, by restriction to equal spinors and the highest-spin decomposition. The brackets are nonassociate primes and saturate all degrees, giving uniqueness. Thus division by $\Omega$ gives an isometry to a subspace of $L^2(\mu)$ where
$$
 d\mu=Z^{-1}\prod_e |D_e|^2\,d\sigma^{\otimes V}
$$
and $\sigma$ is uniform probability on the sphere. Quotients do not depend on spinor phases. Put $f=\psi/\Omega$; its rotation average vanishes. It is a sum of local rational functions: an insertion changes only the product of brackets meeting its support, so only those brackets occur in its denominator and its variables lie within radius $R+1$. Averaging rotations preserves this description.

Let $V_i$ be the mean conditional variance of $f$ given all sites except $i$. Then
$$
 \sum_i V_i\le 2g^{-1}\langle\psi,H_L\psi\rangle ,
$$
where $g>0$ is the smallest positive eigenvalue of the four-bond star. Indeed the projection of $\psi$ onto the star kernel has quotient independent of $i$, by divisibility and degree saturation there. Conditional expectation gives the best such approximation, and the star dominates $g$ times its kernel complement. Each edge is counted twice.

All bounds below denoted $C^m$ allow changing the absolute $C>1$. Set $S_i=B(i,2R+2)$ and $m=\max_i |S_i|\le C(R+1)^3$ by the primitive shifts. The difference
$$
 F_i=f(n)-f(n^{i\leftarrow n_i'})
$$
depends only on $S_i$ with an extra copy $i'$ of $i$. Indeed only terms involving $i$ survive. Let $G$ consist of the induced edges of $S_i$ and a duplicate of each edge incident to $i$ with endpoint replaced by $i'$. Then
$$
 F_i=P_i/\prod_{e\in G}D_e,\qquad \|P_i\|_\infty\le C^m\sqrt{V_i}. \tag{1}
$$
The common denominator clears every term, giving a polynomial of degree $\deg_G(x)\le5$ at each vertex. To see the bound, the marginal of $\mu$ on any $s$ vertices has density between $C^{-s}$ and $C^s$ times the product of their internal squared brackets. In fact integrating one site with up to four remaining incident factors costs between an absolute positive constant and one, by compactness and positivity almost everywhere for fixed neighbors. Compare the full partition function to the exterior one by integrating the $s$ sites first. For the exterior integral with the $s$ spins fixed, integrate the at most $4s$ exterior neighbors first, comparing both with and without crossing factors to the same remaining partition function. This proves the claim. Given the original configuration, the conditional independent redraw at $i$ has density at least the product of its incident squared brackets. Hence $2V_i\ge C^{-m}\int |P_i|^2\,d\sigma^{\otimes(S_i\cup\{i'\})}$. The coherent evaluation norm at degree $k$ is $\sqrt{k+1}$, giving (1).

## Substitutions without nonintegrable poles

Color the square of the graph with at most 17 colors by the degree bound. Assign to the colors fixed spherical caps of positive area with pairwise disjoint closures. Independently sample a pin at each site uniformly in its cap. In any fixed ordering replace the sites one at a time by their pins. The expected difference before minus after replacing $i$ is a function $h_i$ of the remaining original sites in $S_i$, including $i$. We claim
$$
                    \|h_i\|_{L^2(\mu)}\le C^m\sqrt{V_i}. \tag{2}
$$
Use (1) with the earlier sites and $i'$ pinned, the latter using the color of $i$. In squaring the pin integral take two independent replicas of the pins and use absolute values. Internal free-free denominators cancel against the marginal upper bound on the free sites. Pinned-pinned denominators are uniformly bounded away from zero in each replica. For a free site its pinned neighbors have distinct colors except that the two replicas of each pinned neighbor have the same color ($i$ itself is free). Thus integration in that free direction costs at most
$$
 C\prod_{p\text{ pinned neighbor}}(1+|\log |y_p-y'_p||),
$$
where $y_p,y'_p$ are the two pin directions. Indeed near one cap all other colors are a fixed distance away, and
$\int |x-y|^{-1}|x-y'|^{-1}d\sigma(x)\le C(1+|\log |y-y'||)$
by integrating in the two disks of radius $|y-y'|/2$ and then dyadic annuli about $y$ (outside twice the separation the distances are comparable). Each pin pair occurs at most five times, and the fifth log moment is finite uniformly over the fixed caps. Independence proves (2), including absolute integrability for almost every free configuration. This is why deterministic point substitution, which can leave a squared pole, is avoided.

Telescoping gives $\sum_i h_i=f-\mathbb E f(\text{pins})$ almost everywhere; the final value is integrable by separation of adjacent colors. Apply identity minus rotation averaging to obtain
$$
 f=\sum_i u_i,\qquad \|u_i\|_2\le C^m\sqrt{V_i},
$$
where $u_i$ is supported in $S_i$ and has zero rotation average. Rotation invariance of $\mu$ makes this projection contractive.

## Correlations for local square-integrable functions

For disjoint sets $A,B$ of at most $m$ sites and rotation-average-zero functions $u,v$ there, we verify
$$
 |\langle u,v\rangle_\mu|\le C^m q^{d(A,B)}\|u\|_2\|v\|_2,\qquad q=(723/729)^{1/6}<1. \tag{3}
$$
Reverse the bipartite signs so the weights, after dropping constants, are $1+n_x\cdot n_y$. Keep internal weights of $A,B$ intact. Expand all other edges into absent or occupied, pairing coordinate slots at all exterior vertices by the sphere moment formula: at $2k$ slots each pairing has weight $1/(3\cdot5\cdots(2k+1))$, and odd moments vanish. This gives loops and trails between marked sets, including returns to the same set. A direct edge is a length-one trail. Summing coordinate indices along a trail yields the dot product of its endpoint spins; each loop gives three. If no trail crosses, the marked integrals vanish by rotation averaging. Otherwise the two marked integrals together are bounded by $C^m\|u\|_2\|v\|_2$ by the marginal comparison and Cauchy-Schwarz, since all endpoint dot products have modulus at most one.

Delete the trails. Each length-$j$ trail removes $j-1$ exterior pairings, so the original scalar weight is at most the remaining loop weight times $\prod 3^{1-j}$. The remaining loop sum is at most the full partition function in the new normalization, by positivity of the fully expanded unmarked model (take all edges touching the marks absent). To count reconstructions, specify the occupied edges incident to the marks in at most $2^{8m}$ ways, and trace successively from the first unused marked end in a fixed ordering until the next mark. These ordered walks plus the remaining pairings determine all pairings. From a fixed first edge the number of edge-simple trails of length $j$ is at most $C3^{j-1}q^j$: after a label $a$, the six nonbacktracking words $b,c,a,b,c,a$ with $a,b,c$ distinct repeat that edge by the alternating primitive shifts. Apply in successive six-step groups. Summing lengths costs a constant per trail, with an extra $q^{d(A,B)}$ for a designated crossing; choosing it among at most $8m$ trails is absorbed in $C^m$. This proves (3) without a bounded-symbol assumption.

For overlapping sets use Cauchy-Schwarz. Since $d(S_i,S_j)\ge d(i,j)-4R-4$, the Gram bound costs at most $C^m q^{-4R-4}$ times the kernel $q^{d(i,j)}$, whose row sums are uniformly bounded by cubic ball growth. Consequently
$$
 \|\psi\|^2=\|f\|_2^2\le \exp[C(R+1)^3]\sum_i V_i .
$$
Combining with the star bound proves the theorem. The estimate loses uniformity as the range grows, and the no-crossing cancellation does not address excited singlets. It is not a full spectral gap.
