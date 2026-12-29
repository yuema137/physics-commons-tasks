# Uniform inverse moments on magnetic strips with complex site disorder

**Partial result.** Fix $W>0$ and a finite connected simple graph $D$ with $d$ vertices and maximum degree at most six. On $P_n\square D$ (open path times cross section), use the independent uniform reciprocal phases and independent uniform complex square potentials of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/8774). Write $G=(H-zI)^{-1}$, and index its $d$ by $d$ blocks by layer. There exist $0<q<1$, $C,c>0$ depending only on $D,W$ such that for all $n,z$,
$$
\mathbb E\|G_{ij}\|^q\le C e^{-c|i-j|},\qquad
\frac1{nd}\mathbb E\sum_\ell s_\ell(H-zI)^{-q}\le C.
$$
Thus $F_z(u)\le C u^q$. Disjoint unions with bounded cross-section size follow by taking a finite minimum of exponents and using Jensen. No claim is made for growing cross sections or arbitrary bounded-degree graphs.

Even the two-row ladder has unbounded cycle rank in one block after any bounded number of vertex deletions (there remains an untouched long interval), and has paths consisting entirely of branch vertices. Compare [Soga's block condition](https://github.com/OpenRSI-Foundation/physics-commons/issues/9613) and [the long-chain condition](https://github.com/OpenRSI-Foundation/physics-commons/issues/12227). Here we exploit independent flux inside each layer, not localization on long degree-two chains.

## Transfer matrices

Gauge the longitudinal phases to one along the disjoint paths. Conditional on those phases, the intra-layer phases remain independent Haar, so the diagonal blocks $H_i$ of the gauged Hamiltonian are iid. This gauge preserves block norms. All contiguous restrictions are invertible almost surely at fixed $z$, since the determinant has a nonzero full diagonal monomial. It suffices to treat $|z|\le R=10+W$: outside, $\|H\|\le8+W/\sqrt2$ and the Neumann series for block $ij$ starts at power $|i-j|$.

Set
$$
T_i=T(B_i)=\begin{pmatrix}B_i&-I\\I&0\end{pmatrix},\quad B_i=zI-H_i,\qquad P_l=T_l\cdots T_1.
$$
These matrices and their inverses have norms bounded by $K$ on the compact parameter disk. For a $2d$ by $d$ isometry $X$, write $m(PX)$ for its image's least singular value. For a square matrix of size $2d$ use decreasing singular values $\sigma_1,\ldots,\sigma_{2d}$.

## A fixed-length smoothing estimate

There exist $k$ and $a>0$ such that uniformly in $|z|\le R$ and isometries $X,Y:\mathbb C^d\to\mathbb C^{2d}$,
$$
\mathbb E\,|\det(Y^*P_k X)|^{-a}\le C. \tag{1}
$$
We give the algebraic details since reciprocal hoppings do not supply arbitrary complex matrices as individual samples.

In polynomial identities in the matrix entries (no conjugated entries), the support of $B$ can be extended to arbitrary complex diagonal and arbitrary nonzero complex edge parameters paired with their reciprocals. Indeed a Laurent polynomial vanishing on the product of circles vanishes identically, and the diagonal variables have interior. The affine span of these parameters as matrices is the space $\mathcal S$ of matrices supported on the diagonal and the two orientations of each edge, since the functions $1,t,t^{-1}$ are independent. The support itself need not contain zero. The following argument uses **differences**, not an assumption that zero belongs to that support.

Let $\rho=\bigwedge^d$ and $V=\bigwedge^d\mathbb C^{2d}$. For any nonzero $v\in V$ let $E_l$ span all $\rho(P_l)v$ from support words of length exactly $l$, with $E_0=\mathbb Cv$. The dimensions are nondecreasing, and whenever two consecutive dimensions agree, $\rho(T(B))E_l=E_{l+1}$ for every support value. In particular $E_{l+1}$ is invariant under the upper shears $U(B-B')=T(B)T(B')^{-1}$, and $E_l$ under the lower shears $T(B)^{-1}T(B')$ with lower block $B-B'$. Invariance extends to every shear parameter in $\mathcal S$: integer multiples by powers, complex multiples by polynomial continuation, then sums by multiplication. The differences span $\mathcal S$ by the affine span assertion.

If three consecutive dimensions agree, the middle space is invariant under both families. These generate $\mathrm{SL}_{2d}(\mathbb C)$: the elementary shears in both directions link top and bottom copies of equal or adjacent vertices, a connected undirected graph; elementary commutators along simple paths supply all off-diagonal positions. Its exterior representation is irreducible (the determinant-one diagonal torus separates the coordinate wedge lines, and signed permutations act transitively). Thus the middle space is full. Consequently $k=2\dim V$ suffices for $E_k=V$ for every $v\ne0$. This also holds with each phase restricted to any open arc, by the same affine span argument.

Apply this spanning fact to the wedge of $X$ and the functional given by $Y^*$. On every product of semicircles the determinant in (1) is not identically zero. On each semicircle write the phase as $\pm(1+it)/(1-it)$, $-1\le t\le1$. The parameter density is bounded. Clearing powers of $1+t^2$ gives a complex polynomial of bounded degree in these parameters and the real site coordinates, with denominator bounded above and below. Its squared modulus has strictly positive integral under uniform box measure, uniformly by continuity and compactness of $z,X,Y$ and finiteness of the charts. The [Carbery–Wright polynomial sublevel inequality, Theorem 8](https://doi.org/10.4310/MRL.2001.v8.n3.a1) applied to that real polynomial gives a uniform positive power small-ball bound, hence (1) by integration with a smaller exponent.

## Expansion of frames

At each fixed $z$ the action on $V$ is strongly irreducible. Indeed the group generated by the support contains upper and lower shears with parameters the differences above. Its complex Zariski closure contains all such shears on $\mathcal S$ by polynomial continuation, hence all of $\mathrm{SL}_{2d}$. A finite invariant union of proper nonzero linear spaces would have its maximal-dimensional members permuted by each invertible generator, hence by the group and its Zariski closure (preserving this finite family is Zariski closed). Connectedness and irreducibility rule this out.

The action is proximal: take identical site potentials $v_0$ in one layer with $\Im v_0\ne\Im z$. Then $B$ is a scalar minus a Hermitian matrix and every eigenvalue $\beta$ is nonreal. The two roots of $r+r^{-1}=\beta$ lie one inside and one outside the unit circle. Thus exactly $d$ expanding eigenvalues, counted with multiplicity, give a simple dominant eigenvalue on $V$.

By simplicity of the top Lyapunov exponent for strongly irreducible proximal products over $\mathbb C$ (see [Benoist–Quint, Remarks 4.3](https://arxiv.org/abs/1603.09086)), the ordered Lyapunov exponents of $P_l$ satisfy $\lambda_d>\lambda_{d+1}$: the top two exterior exponents differ by this gap. The integrability assumptions hold by boundedness. The block swap $J$ satisfies $T^{-1}=JTJ$; reversing iid order gives $P_l^{-1}$ equal in law to $JP_lJ$. Hence $\lambda_d=-\lambda_{d+1}>0$, and by the multiplicative ergodic theorem and bounded convergence
$$
l^{-1}\mathbb E\log\sigma_d(P_l)\longrightarrow\lambda_d.
$$

For $P_{l+k}=A P_k$ with independent $A$ of length $l$, take $Y$ an orthonormal frame of the top $d$ right singular directions of $A$, chosen measurably. Then
$$
m(A P_k X)\ge\sigma_d(A)m(Y^*P_k X)
\ge\sigma_d(A)|\det(Y^*P_k X)|K^{-k(d-1)}.
$$
By (1) the expected logarithm of the last determinant is uniformly bounded below. At each $z$ some finite length $b=l+k$ therefore gives $\inf_X\mathbb E\log m(P_bX)>0$. This persists on a neighborhood by compactness and continuity, since the log lies in $[-b\log K,b\log K]$. A finite subcover and Taylor expansion give one $0<q<\min(a,1)$ and $\theta<1$ such that on each neighborhood, with its assigned $b$,
$$
\sup_X\mathbb E\,m(P_b X)^{-q}\le\theta .
$$
Factor each successive block image into an isometry times an invertible square matrix. Least singular values multiply as a lower bound, and the next independent block satisfies the same conditional estimate. Bounding the leftover steps by $K$ gives $\sup_X\mathbb E m(P_l X)^{-q}\le C e^{-cl}$ uniformly on the disk. Applying (1) to a final independent block of length $k$ and the normalized incoming frame now yields
$$
\sup_{X,Y}\mathbb E\|(Y^*P_l X)^{-1}\|^q\le C e^{-cl},\quad l\ge k. \tag{2}
$$
Indeed the last compressed inverse has norm at most $K^{k(d-1)}$ divided by the absolute determinant. No regularity of Lyapunov exponents in $z$ was needed.

## Exterior conditions and the Green function

For an interval $[a,b]$ condition on the two exteriors. If $(H-z)\psi=f$ with forcing supported inside, the left data $(\psi_a,\psi_{a-1})$ belong to a $d$-plane (the graph of the exterior response), with isometric frame $X$. The right data $(\psi_{b+1},\psi_b)$ belong to a $d$-plane with orthogonal complement framed by $Y$. Missing exterior coordinates are zero at open ends. The frames depend only on the exteriors and are independent of the interval transfers. The recursion is
$$
(\psi_{r+1},\psi_r)^t=T_r(\psi_r,\psi_{r-1})^t+(f_r,0)^t
$$
with stacked vectors. For forcing only at $b$, the initial data $Xw$ satisfy
$$
Y^*T_b\cdots T_a Xw=-Y^*(f_b,0)^t .
$$
Thus (2) controls $G_{ab}$ for intervals of length at least $k$. Reflection gives the reversed bound in law. If $n\ge k$ and the two indices are closer, enclose both in an interval of length $k$. Propagating the single forcing term to its right end costs at most $K^k$, and propagating the recovered left data to the observation site costs at most $K^k$ times their norm plus $K^k\|f\|$. This proves the short-distance estimate as well. For $n<k$ there are finitely many sizes; the principal determinant is multi-affine with full diagonal coefficient one, so iterated integration of $|V_i-w|^{-q}$ bounds its inverse moment uniformly, and cofactors are bounded on the disk.

Finally concavity applied to the diagonal of $G^*G$ gives $\operatorname{Tr}|G|^q\le\sum_{r,s}|G_{rs}|^q$ in scalar coordinates (use subadditivity on each column). Summing the block bounds and dividing by $nd$ proves the assertion.
