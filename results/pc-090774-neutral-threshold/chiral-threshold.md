# Neutral thresholds and exterior-charge comparisons for the lattice principal chiral model

Partial result for [PC-90774](https://github.com/OpenRSI-Foundation/physics-commons/issues/5759), concerning the two Beyond questions. Use exactly the even periodic limit states of the problem, at any fixed finite $\beta>0$, with bond coefficient $2N\beta$. All spectral variables below are for **one** lattice step. These comparisons do not determine the absolute scale or the sine-law constants.

Write $T_\sigma$ for the restriction of the OS contraction to a nontrivial irreducible type of $G=SU(N)\times SU(N)$ and $m_\sigma=-\log\|T_\sigma\|$. For the trivial type use only the invariant space **orthogonal to the vacuum**, denoted by subscript $0$. Write $\|\cdot\|_{\rm ess}$ for distance to the compact operators. For the exterior charges abbreviate $m^{(k)}$ by $m_k$, so $m_1=m_F$ by conjugation.

1. **Without simplicity or mixing**, for every nontrivial $\sigma$ and every constituent $\tau$ of $\sigma\otimes\bar\sigma$,
   $$
   \|T_\tau\|_{\rm ess}\ \ge\ \|T_\sigma\|^2. \tag{1}
   $$
   In particular the invariant nonvacuum essential threshold is at most $2m_F$. The same holds for each of $(\mathrm{Ad},1),(1,\mathrm{Ad}),(\mathrm{Ad},\mathrm{Ad})$.
2. **If the eigenvalue 1 is simple**, no isolation assumption is needed: for nontrivial $\sigma,\rho$ and $\tau\subset\sigma\otimes\rho$,
   $$
   \operatorname{spec}(T_\sigma)\operatorname{spec}(T_\rho)
      \subseteq \operatorname{spec}_{\rm ess}(T_\tau). \tag{2}
   $$
   Consequently $m_{k+l\bmod N}\le m_k+m_l$ for $1\le k,l<N$ (residue zero means the invariant nonvacuum sector). In particular
   $$
   m_k\le\min(k,N-k)m_F,\qquad
   m_F\le j_k m_k\quad\text{if }\gcd(k,N)=1,
   \quad j_k=\min\{j\ge1:jk=\pm1\bmod N\}. \tag{3}
   $$
   A violation of these inequalities in a state forces an additional **invariant** vacuum vector and hence $m_{\rm lat}=0$.

The comparison is motivated by [Goel, version 3, Appendix D, Proposition D.1](https://doi.org/10.5281/zenodo.25553611), which uses mixing and single-spin saturation for SU(2), and §5.4 on separated probes. Here arbitrary sector spectral vectors are approximated by local multiplets. For (1) spatial averaging pairs a multiplet with its conjugate, not two independently averaged correlations. No unrefereed mass-gap or uniqueness theorem is used.

## Spatially invariant averages and internal rotations

Let $S$ be spatial translation on ordinary $L^2(\mu)$ and $\mathcal I$ its invariant sigma field. Every bounded local $H$ has
$$
\mathbb E[H\circ g\mid\mathcal I]=\mathbb E[H\mid\mathcal I]\qquad(g\in G). \tag{4}
$$
Here is a spin-wave proof to make explicit why spatial ergodicity is unnecessary. For a fixed rotation $g$ take a one-parameter subgroup reaching it at parameter one (diagonalize each unitary factor with traceless logarithm). Rotate the spins with parameter one in a fixed box containing the support, tapering to zero at radius $R$ by a clipped affine function of $\log(1+\|x\|_\infty)$. The sum of squared neighboring parameter differences is $O(1/\log R)$ by counting $O(r)$ edges at radius $r$.

The limit law satisfies the finite-volume DLR kernels, by passing the continuous finite-range conditioning identity from the tori. For either sign of the rotation profile, relative entropy of the transformed law with respect to the original equals the expected increment in the negative log weight of the affected bonds: Haar measure is preserved and the exterior is fixed. Adding the two entropies cancels the linear terms. By simultaneous invariance, each bond depends on the parameters only through their difference; compactness and the smooth bond action bound the summed increment by a constant times the squared difference. Nonnegativity and Pinsker therefore make either total variation distance tend to zero.

For a bounded local $J$, pair $H$ with $S^a J$ for $a$ beyond the taper. The rotation changes only $H$ in this product, with expectation error tending to zero uniformly in such $a$. Take the Cesàro average in $a$ first and then $R\to\infty$. The mean ergodic theorem and density of local tests give (4). The argument also works with time in place of space. In particular every nontrivial local multiplet has zero invariant average in either direction.

For clarity, any OS fixed vector belongs to the trivial internal type: for a positive-time local function $H$ of nontrivial type, the Cesàro averages of $\mathbb E[\overline{\Theta H}\,H(\cdot+a e_t)]$ tend to zero by the time version of (4). In OS space their limit is the squared norm of the fixed projection of $[H]$. Such local vectors are dense in the type by compact-group projection. Thus nonsimplicity entails an additional invariant vector.

## Conjugate pairs without mixing

Choose a bounded positive-time local multiplet $F_1,\ldots,F_D$ transforming in the unitary type $\sigma$, normalized to have orthonormal OS classes. Such multiplets suffice to approximate the sector norm: in the decomposition into the representation space times a multiplicity space, $T$ acts on the latter alone. Approximate a basis vector tensored with a near-maximizing unit vector by local functions and apply the group matrix units (Haar integrals of representation coefficients) to produce all components with the same multiplicity vector. These integrals preserve locality and boundedness; rescale by the common OS norm. The same procedure works for approximate eigenvectors. Local functions may be taken continuous by ordinary $L^2$ approximation, since the OS norm is bounded by that norm.

For $j\ge0$ the ordinary conditional matrix
$$
\mathbb E[\overline{\Theta F_a}\,(F_c\circ\mathrm{shift}_t^j)\mid\mathcal I]
=\delta_{ac} C_j
$$
is scalar by (4) and Schur's lemma (equivalently average the matrix over $G$). No reality or positivity of $C_j$ is required. Its mean is $c_j=\langle[F_1],T^j[F_1]\rangle$.

Take a unit coefficient tensor $u$ in a copy of $\tau$ in $\sigma\otimes\bar\sigma$ and set
$$
H_r=\sum_{a,b}u_{ab}F_a\, S^r\overline{F_b}.
$$
Its class has the prescribed type by equivariance. The classes are uniformly bounded and converge weakly to zero as $r\to\infty$: against a fixed local OS test, every term pairs a fixed bounded local observable with a distant nontrivial multiplet. The taper argument above applied at the distant support, followed by Haar averaging, makes this tend to zero even without Cesàro averaging. In the trivial type subtract the vacuum projection, which tends to zero; call the resulting vectors $h_r$ in all cases.

Expanding the products and applying the ordinary spatial mean ergodic theorem gives
$$
\lim_{R\to\infty}R^{-1}\sum_{r=1}^R\langle h_r,T^j h_r\rangle
=\mathbb E|C_j|^2\ \ge\ c_j^2 .
$$
Indeed the second cluster is the conjugate conditional matrix with indices $b,d$, and $\sum|u_{ab}|^2=1$. At $j=0$ the limit is finite and at least one. Every compact operator contributes zero in this average by weak nullity. Thus
$$
\|T_\tau\|_{\rm ess}^{\,j}=\|T_\tau^j\|_{\rm ess}
\ge c_j^2/\mathbb E|C_0|^2 .
$$
Here we used self-adjointness in the Calkin algebra. By spectral Jensen $c_j\ge c_1^j$ for $j\ge1$. Taking roots first and then optimizing the local multiplet gives (1). The listed types follow from the defining representation times its dual being the scalar plus the adjoint.

## Product spectrum with simple vacuum

The periodic squares and their limits are invariant under interchange of the axes. Hence the spatial OS transfer also has simple eigenvalue one. Its powers converge strongly to the vacuum projection by positivity and the spectral theorem. This gives spatial mixing for ordinary local observables: translate the first support into the negative spatial half and the second into the positive half, then represent the correlation at large separation by an OS matrix element with the first observable reflected and conjugated. Fixed offsets merely shift the power by a constant.

Choose local multiplets $F,G'$ for $\sigma,\rho$ as above. Form $H_r$ as before with $S^rG'_b$ replacing $S^r\overline{F_b}$, and use a unit tensor in $\tau$. Mixing and Schur's lemma now give actual limits for $j=0,1,2$:
$$
\lim_{r\to\infty}\langle h_r,T^j h_r\rangle
=\langle[F_1],T^j[F_1]\rangle
 \langle[G'_1],T^j[G'_1]\rangle .
$$
The zeroth limit is one. For $\lambda,\nu$ in the two spectra choose successive multiplets approximating spectral vectors with residuals going to zero at $\lambda,\nu$. The limiting squared norm of $(T-\lambda\nu)h_r$ then tends to zero by the three displayed moments. For each successive pair choose a sufficiently large separation to realize these limits to vanishing error and to make the overlaps with the first growing finite list of a countable dense set tend to zero. The space is separable by the ordinary $L^2$ bound. Normalizing gives a weakly null Weyl sequence, proving (2).

Finally the wedge product maps exterior degrees $k,l$ onto degree $k+l$ for $k+l\le N$, using the invariant determinant at equality. For $k+l>N$ apply the same fact to the dual degrees $N-k,N-l$ and dualize, using complete reducibility. Applying this on both group factors gives the stated residue inequality. Iterating from degree one and using conjugation gives the first bound in (3); iterating from degree $k$ to its first residue $\pm1$ gives the second. These are upper thresholds, not lower bounds excluding bound states. Simplicity for all the specified limit states and the uniform normalized asymptotic for $m_F$ remain open here.
