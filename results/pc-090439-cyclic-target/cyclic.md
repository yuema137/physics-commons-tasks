# Planar backscatter: one cyclic medium against an arbitrary competitor

Consider [the planar problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3568)
with its original complex, compactly supported bounded contrasts, real part
greater than -1 and imaginary part nonnegative a.e. We give a partial
uniqueness theorem in the presence of infinitely many symmetry-forced
doublets. Only the first contrast is restricted.

Choose coordinates about any center of rotation of the first contrast,
write \(z=x_1+ix_2=re^{i\phi}\), and use a disk containing both supports.
A common translation changes the data by the same plane-wave phase.
For \(j\in\mathbb Z\) set
\[
 p_j=i^{|j|}r^{|j|}e^{ij\phi}/(2^{|j|}|j|!),\qquad
 C_{ij}(q)=\int q\,\overline{p_i}p_j\,dx .
\]
Use the leading sections \(|i|,|j|\le m\). Let \(S_m\) be the Schur
complement on \(\{-m,m\}\) after eliminating the preceding section for
\(m>0\), and \(S_0=C_{00}\).

**Theorem.** Suppose \(q_1\) is invariant under rotation by \(2\pi/d\),
for some integer \(d\ge3\). Assume all its leading sections are invertible
and, for all but finitely many **positive multiples of \(d\)**, \(S_m(q_1)\)
has distinct eigenvalues. Equal complex backscatter for every positive
frequency and direction implies \(q_2=q_1\) a.e., without any symmetry,
moment or spectral hypothesis on \(q_2\).

On any fixed centered support disk the hypotheses hold on a relative
dense \(G_\delta\) of the cyclic admissible class in the following sense:
even the subclass requiring distinct eigenvalues at **every** positive
multiple is a dense \(G_\delta\). This works also in the real and dihedral
classes (use a reflection axis as the real axis). In particular the theorem
applies to
\[
 h=(1+\epsilon\,\mathrm{Re}((z/R)^d))\mathbf1_{|z|<R},\quad
 0<\epsilon<1,
\]
where \(R\) is the disk radius.

## Comparison

[Qian, Theorems 4–6](https://github.com/H-Freax/physics-commons-submissions/blob/bd3a36b82880fa2f1ac5431f882132c822ff7492/PC-90439/submission/solution.md)
handles simple spectra, radial pairs and certain restricted differences.
[Zhang and Cui, Theorem 8](https://github.com/DelicateNorman/planar-backscatter/blob/40ee5dbb38e611cf468b211840c6e2b049136ecd/split.tex)
allows arbitrary competitors but requires all except finitely many
two-mode pivots nonscalar; their Theorem 1 treats pairs with one-sided
angular support. Neither spectral criterion is available here.

Indeed, rotation makes \(C\) block diagonal modulo \(d\), and reversal with
transpose interchanges the two endpoint diagonals without changing the
matrix (the unscaled harmonics have this symmetry; the phases amount to
diagonal similarity constant on each level). Thus whenever \(d\nmid 2m\)
the pivot is scalar. Changing origin cannot remove this: translating either
endpoint harmonic adds lower harmonics, an invertible triangular basis
change with identity endpoint block, leaving the Schur complement unchanged.
For the exact angular operator below the two residue classes \(m,-m\)
are paired by reciprocity and therefore isospectral, with one eigenvalue
each in the small-frequency cluster at this level. Hence the nonzero
doublets persist, not just at the leading moment order. The real example
\(h\) is not radial about any point (its essential support fixes the only
possible center), so cannot be one-sided either. The question answered
here is whether even an unrestricted nonsymmetric medium could mimic such
a target. We do not recover the doublet projections from their diagonals.

## Spectral input and the selected columns

We spell out the inputs from Zhang and Cui's
[power extraction](https://github.com/DelicateNorman/planar-backscatter/blob/40ee5dbb38e611cf468b211840c6e2b049136ecd/powers.tex)
and the scale, cluster and simple-mode arguments of their linked `split.tex`.
Use normalized angular measure, the incident plane-wave synthesis \(P\)
and its adjoint \(E\) for real \(k\), multiplication \(Q\) by the contrast,
and \(H_k=G_k+(\log k)PE/(2\pi)\) for the outgoing Green operator
\(G_k\) of \(-\Delta-k^2\). In angular Fourier coordinates
\[
 A=EQ(I-k^2 H_kQ)^{-1}P=D_k C(k)D_k,\qquad
 (D_k)_{jj}=k^{|j|},\qquad C(k)\to C(q)
\]
in the sense of norm convergence of the middle factors. This follows by
the Bessel expansion of the plane waves and its factorial majorant.
All assertions below concern small positive \(k\).

* Equal returns give equal diagonals of \(JA(I-tA)^{-1}\) as meromorphic
  functions of \(t\), where \(J\) shifts by \(\pi\). Indeed the normalized
  measurement substitutes \(t=-k^2\log k/(2\pi)\) into an analytic germ;
  the least nonzero weighted degree would yield a nonzero polynomial in
  \(\log k\). Reciprocity makes these shifted kernels symmetric.
* At scale \(k^{2m}\), provided the lower section is invertible,
  \(k^{2m}(k^{2m}w-A)^{-1}\) converges in norm to zero on lower levels
  and to the resolvent of \(S_m\oplus0\) on the remaining levels, uniformly
  on compact contours off zero and the pivot spectrum. This is the
  block inverse formula with lower middle inverse
  \((k^{2m}wD_{k,L}^{-2}-C(k)_{LL})^{-1}\to-C_{LL}^{-1}\)
  for \(L=\{|j|<m\}\) nonempty. The off-block factors are \(O(k)\).
  In particular the projections around nonzero pivot eigenvalues converge
  to the corresponding level projections onto their generalized eigenspaces.
* For a common such contour the traces of \(J\) times the two Riesz
  projections agree by integrating the diagonal identity, using
  \((w-A)^{-1}=I/w+A(I-A/w)^{-1}/w^2\). Their limits are \((-1)^m\)
  times the pivot multiplicities since the projections have bounded rank.
  Induction from level zero thus transfers invertibility and the full
  pivot spectra to the competitor: the target's nonzero eigenvalues exhaust
  the level dimension. This needs no split assumption.
* For a simple pivot eigenvalue both clusters have rank one. The exact
  pole and projection agree: the shifted projection has symmetric analytic
  kernel \(f(\alpha)f(\beta)\), whose nonzero diagonal determines it by
  analytic continuation up to the irrelevant common sign of \(f\).
  Thus if \(P_*\) denotes this common projection,
  \((A_1-A_2)P_*=0\).

For the first medium \(A_1\) commutes with the rotation, directly from
the volume formula. Reciprocity \( (A_1)_{ij}=(-1)^{j-i}(A_1)_{-j,-i}\)
identifies opposite residue blocks up to transpose and diagonal signs,
justifying the doublet assertion above by projection convergence.
In particular any cluster at \(d\mid m\) lies **exactly** in
\(U=\ell^2(d\mathbb Z)\): its projection commutes with the projection
onto \(U\), and its restriction to the complement tends to zero in norm,
so is zero by idempotence.

Here is the additional step. Fix a cutoff \(M\ge1\), and write
\(F=\operatorname{span}\{e_j:d\mid j,\ |j|<M\}\), \(b=\dim F\).
Let \(W_k\subset U\) be the sum of the common ranges from level zero and
all split positive multiples below \(M\), taking both simple projections
at each such level. Its dimension is at least \(b-2s\), where \(s\)
is the total number of exceptional positive multiples, independent of
\(M\). The sum of these projections converges to the coordinate projection
onto the selected levels in \(F\). Thus for small \(k\), uniformly on \(W_k\),
\(\|u\|\le2\|\Pi_F u\|\). All limits here take \(M\) fixed first.

Put \(B(k)=C_1(k)-C_2(k)\). By injectivity of \(D_k\),
\(B(k)D_k u=0\) for \(u\in W_k\). Now
\[
 \|(1-\Pi_F)D_k u\|\le k^M\|u\|
 \le 2k\|\Pi_F D_k u\|.
\]
The first inequality uses exact membership in \(U\); without it low
unselected modes could dominate. Consequently \(B(k)|_F\) has norm
at most \(2k\|B(k)\|\) on the subspace \(\Pi_F D_k W_k\) of dimension
at least \(b-2s\). Taking limits (compactness of fixed-dimensional
subspaces of \(F\), or the singular value min-max principle) yields
\[
 \operatorname{rank}\big((C(q_1)-C(q_2))|_F\big)\le 2s .
\]
This controls **all rows**, not just the rows indexed by multiples of
\(d\). No convergence rate for the spectral projections is needed.

## Separating the sheets

Write \(d\mu=(q_1-q_2)dx\). Removing nonzero row and column constants,
the preceding uniform rank bound implies, for each \(0\le a<d\), that
\[
 \left[\int \bar z^{di+a}z^{dj}\,d\mu\right]_{i,j\ge0}
\]
has finite rank. These are the ordinary mixed moment matrices of the
pushforwards \(\nu_a=(z\mapsto z^d)_*(\bar z^a\mu)\).
They are compactly supported finite complex measures absolutely continuous
with respect to area: away from zero use local inverse charts, and the
origin has null preimage.

For clarity the finite-rank argument in Zhang and Cui applies even to
these possibly unbounded densities. For \(n\) larger than the rank,
determinant expansion shows that integrals of products of a conjugated
alternant and an alternant against \(\nu_a^{\otimes n}\) vanish. Taking
both alternants to be the Vandermonde times arbitrary symmetric holomorphic
polynomials shows that \(|\Delta|^2\nu_a^{\otimes n}\) vanishes: products of
symmetric polynomials and their conjugates span a dense algebra on the
compact unordered tuple space by elementary symmetric functions and
Stone–Weierstrass, and the measure is symmetric. The diagonals have zero
total variation by absolute continuity, hence \(\nu_a=0\).

For a.e. \(w\ne0\) the resulting \(d\) equations are
\[
 \sum_{z^d=w} \bar z^a (q_1-q_2)(z)/|d z^{d-1}|^2=0,
 \qquad 0\le a<d.
\]
The Vandermonde on the distinct conjugate roots is invertible. Changing
variables back proves equality a.e., with no invariance assumed for the
second medium.

## Nonvacuity and scope

For the displayed \(h\), every leading section is positive definite.
Within the zero residue class its matrix on \(-m,-m+d,\ldots,m\)
for \(d\mid m\) is tridiagonal with all neighboring couplings nonzero
by angular integration and positivity of the radial power integrals.
The inverse corner is nonzero by the cofactor formula. Its endpoint
block is \(S_m^{-1}\), so the Hermitian pivot has distinct eigenvalues.
For any cyclic admissible \(q\), add \(t h\) for \(t>0\). Each determinant
and each required pivot discriminant is polynomial or rational in \(t\)
and not identically zero by scaling and taking \(t\to\infty\). Excluding
countably many values suffices, and admissibility persists. Continuity
of each finite test gives the asserted relative \(G_\delta\) statement.

The method does not cover general media without an invariant sector,
singular leading sections, or infinitely many unsplit levels within the
selected sector. It is a uniqueness result, not a stability estimate.
