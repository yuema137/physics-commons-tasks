# One axial tone separates arbitrarily long translated blocks of consecutive curvature degrees

**Partial answer to [PC-90345](https://github.com/OpenRSI-Foundation/physics-commons/issues/3198).** Use precisely the formal axial ground-level response in that question, at one mass, retaining all leading zeros. Suppose a fixed finite core of \(d\) inputs, given by independent subspaces at distinct admissible degrees, is separated by the first \(d\) coefficients. The empty core is allowed. Fix **any** \(b\ge2\). Add all three responses at each of
\[
                        N,N+1,\ldots,N+b-1
\]
with \(N\ge8\), disjoint from the core. Then the first \(d+3b\) coefficients separate this whole space for every such integer start except at most
\[
                         5db+\binom{3b}{2}.
\]
In particular every sufficiently distant translate works. The start threshold is not uniform in \(b\). Taking the 757-dimensional core through 256 gives exact dimension-matched separation for a fixed low sector plus one arbitrarily long, internally gapless high sector, outside the stated exceptions. It also implies exclusion for those supports at the original cutoff prefix, which is at least as long.

**Comparison.** Xinglang Zhang and Zhiqing Cui's [original note, Sections 5–7](https://github.com/DelicateNorman/axial-ringdown-data/blob/26e6e49270e8350992928be5e3fe0654429a3fdb/proof.md) gives the ground-state Riccati scheme and the 256 core. Their [follow-up](https://github.com/OpenRSI-Foundation/physics-commons/issues/3378) ([ZC, Sections 1–3](https://github.com/DelicateNorman/pc-90345-axial/blob/d92670f4afed46746dcf1c389ab0c1df7048529b/submission/proof.md)) gives the arbitrary 32-location test, a core plus two arbitrary locations, and a dimension-matched generic **one-location** extension. Iteration permits choosing each new location but does not show that even one translate of an arbitrarily long consecutive block works: the next integer could always be exceptional. Here all the locations move with one parameter. The proof uses the same insertion and polynomial normalization, but a tilted expectation resolves their simultaneous coalescence in the large-degree limit. I do not exclude isolated bad starts, notably the one immediately following a prescribed core; this does not settle all full cutoffs.

## 1. A formal tilt

Write \(s_0=1/3,\ t=s-s_0,\ x=3s,\ U=c-Q=t^2+2t^3,\ \mathcal D=-Q\partial_s\). Write \(\mathcal L_g\) for normalized unperturbed ground expectation. The original note gives
\[
 \mathcal L_g[(2S-g\mathcal D)F]=0,\qquad
 S=S_0+O(g),\quad S_0=-t\sqrt{1+2t},
\]
where the derivative acts on \(F\) and the series coefficients of \(S\) are regular germs. Set \(L=3N-6,\ g=w/L\) and define
\[
 Z_L(w)=\mathcal L_{w/L}(x^L),\qquad
 B_L(F)=\mathcal L_{w/L}(x^L F)/Z_L(w).
\]
The denominator has constant term one. All limits below are coefficientwise at fixed order, not semiclassical convergence assertions.

For every fixed regular germ \(F\),
\[
 B_L(F)\longrightarrow F(s(w)),\qquad
 2S_0(s(w))+w Q(s(w))/s(w)=0,\quad s(0)=s_0. \tag{1}
\]
Indeed \(B_L(1)=1\) and the tilted identity reads
\[
 B_L\left[(2S_0+wQ/s)H+2(S-S_0)H-(w/L)\mathcal D H\right]=0 .
\]
Write \(F=F(s_0)+2S_0H\), possible by the simple zero. The coefficient at each positive order of \(B_L(F)\) is determined by strictly earlier orders applied to fixed regular germs, with the last two terms suppressed by at least \(1/L\). Induction gives finite limits, uniquely determined by the limiting identity. Evaluation at the formal implicit solution satisfies it, proving (1). In particular \(s'(0)=1/18\ne0\). The argument also applies by linearity to any finite sum of fixed germs with scalar series having coefficientwise limits.

One other estimate concerns the **untilted** core. At every fixed \(i\),
\[
 [w^i]Z_L=L^i\frac{\beta^i}{i!}+O(L^{i-1}),\qquad
 [w^i]Z_L^{-1}=L^i\frac{(-\beta)^i}{i!}+O(L^{i-1}),\qquad \beta=9c/4=1/12 .
\]
At order \(g^i\) only the Taylor jet through \(t^{2i}\) contributes. Only the top monomial gives degree \(2i\) in \(L\), with Gaussian moment \((2i)!(c/4)^i/i!\) times \(3^{2i}\binom{L}{2i}\). Substitute \(g=w/L\), then invert by convolution.

## 2. The three limiting columns

Use the raw triple directions \(M=(0,1,0), P=(1,0,0), T=(0,1,1)\), multiplying each by \(3^{L+3j}\) at offset \(0\le j<b\). Thus the radial monomial is \(x^L x^{3j}\). Use ZC (1) with \(A_{\rm kin}=G/f\) in place of their letter \(L\). The expectation insertion is
\[
 W+g^2[-Z+2 A_{\rm kin}(E-U)]
 +g^4[Y_0-2A_{\rm kin}v+\mathcal D^2 A_{\rm kin}/2] ,
\]
where \(E\) is the unperturbed energy. After substituting \(g=w/L\) and dividing each response series by \(Z_L\), the limiting columns are \(x^{3j}\) times the following entries evaluated at \(s=s(w)\):
\[
 M:\ -fs^4/8,\qquad
 P:\ w^4 f^3s^4,\qquad
 T:\ w^2 f^2s^4/4+w^4 f^3s^4/16 . \tag{2}
\]
To check this directly, strip the radial monomial after differentiation. On it \(\partial_y\) and \(\mathcal D\) have leading factors \(-Ls\) and \(-Lfs\), respectively. For \(P\), metric profiles are \(O(L)\), so even the twice-differentiated kinetic multiplier costs only \(O(L^3)\) at order \(g^4\); only \(f^3\phi''''\) survives. For \(T\), \(W=0\), \(a\) has leading factor \(-Ls/8\), \(k=O(L)\), and \(B=k-2\mathcal D a\) has leading factor \(-L^2fs^2/4\). Thus \(-BQ\) supplies the quadratic term, and \(\mathcal D^3a/2\) the quartic. All omitted powers vanish by (1); the fixed offsets do not affect the top factors.

Squaring (1) gives \(w^2 f=4U/Q\). After removing common units and taking constant invertible combinations of the three columns in each block, the limiting functions are therefore
\[
           x^{3j}\{1,H,H^2\},\qquad H=27Q=3x^2-2x^3 . \tag{3}
\]
Indeed dividing by \(fs^4\) first gives the span of \(1,U/Q,(U/Q)^2\); then multiply by \(Q^2\). Multiplication by a common unit and change of local coordinate from \(w\) to \(x-1\) preserve the rank of every initial jet.

## 3. Exact jet length

Put \(m=3b\). A polynomial \(h=A(x^3)+HB(x^3)+H^2C(x^3)\) with all three coefficient polynomials of degree below \(b\) has degree at most \(m+3\). The representation is injective: the powers congruent to 1 modulo 3 determine \(C\), then those congruent to 2 determine \(B\). Its coefficients \(h_i=[x^i]h\) satisfy
\[
 h_1=0,\quad h_{m+2}+3h_{m+3}=0,\quad
 4h_{m+1}-9h_{m+3}=0,\quad
 9h_m+6h_{m-1}+4h_{m-2}=0 .
\]
These follow by expanding \(H^2=9x^4-12x^5+4x^6\).
If the first \(m\) jets at 1 vanish, \(h=(x-1)^m(A_0+A_1x+A_2x^2+A_3x^3)\). The first three relations give
\[
 A_2=(m-3)A_3,\qquad m A_0=A_1=
 [9/4+m(m-3)-\tbinom m2]A_3 .
\]
Substitution in the last relation gives
\[
 -\frac{m-3}{20m}A_3
 \left[4z^5+87z^4+719z^3+2823z^2+5247z+3645\right]=0,\qquad z=m-6 .
\]
For \(b\ge2\) this forces \(h=0\). Thus (2) has nonsingular first \(m\) rows. The restriction matters: at \(b=1\) the limiting jet is singular.

## 4. Appending the block to the core

Use a fixed basis change on the core so its \(j\)-th series begins with \(g^j\), \(0\le j<d\). In the square matrix of size \(r=d+m\), substitute \(g=w/L\) and multiply every series by \(Z_L^{-1}\); the determinant is multiplied by \(L^{-\binom r2}\), since convolution is unit triangular. In the transformed core entry at row \(i\), column \(j\), the result is zero if \(i<j\), and otherwise
\[
 L^{i-2j}\left(\frac{(-\beta)^{i-j}}{(i-j)!}+O(L^{-1})\right).
\]
The high block remains bounded by (1)–(2). In the Laplace expansion in the core columns, the unique row choice maximizing the exponent is \(i=m,\ldots,m+d-1\), giving \(md-\binom d2\). Its leading core minor is nonzero: after scaling rows and columns the entries become the falling factorials \((i)_j\), with zeros for \(i<j\), a Vandermonde on distinct integers. The complementary high minor has nonzero limit by Section 3. This also works for \(d=0\) with the empty minor convention.

Undoing the row scaling gives growth by a nonzero constant times \(L^{2md+\binom m2}\). To count exceptions use exactly the polynomial columns of ZC (2)–(3): at \(X=N+j\) multiply the raw \(P\) above by \(X(X-1)/(X-2)\) and \(T\) by \(1/(3X-4)\). The product tends to \(1/3\) per triple, so the resulting determinant polynomial in \(N\) has **exact** degree \(2md+\binom m2\). The polynomial property follows from the cancellations in ZC Section 2, independent of the other columns.

If a core degree \(q\) has dimension \(d_q\), the block at offset \(j\) collides with it at \(N=q-j\). The determinant has a factor \((N-q+j)^{d_q}\): take constant combinations matching the core there and subtract those columns. For simultaneous collisions the blocks are distinct and these column operations can be performed together. Thus the total forced degree is \(bd\); none of these factors vanishes at an allowed start. Subtraction gives \(5bd+\binom{3b}{2}\) as claimed. All calculations use the original formal prefix, not extra rows from a different overtone or a frequency fit.
