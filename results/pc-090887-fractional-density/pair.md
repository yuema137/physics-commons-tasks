# Fractional inverse-density tests and atomic S and P states

**Partial result** for [the molecular compactness question](https://github.com/OpenRSI-Foundation/physics-commons/issues/7726).
Use its normalization, put \(X=(x,y,Z)\), and let
\(A=\sup\{a:e^{a|X|}\Psi\in L^2\}\) with the Euclidean configuration
norm. By binding and Agmon decay \(A>0\). Write \(T,\rho,\rho_2\)
as in the question. We build on
[Haoyu Sun's decay and two-electron result](https://github.com/OpenRSI-Foundation/physics-commons/issues/8582)
and [Feng-Yuan Kuang's one-sided localization](https://github.com/OpenRSI-Foundation/physics-commons/issues/9550).
In particular we use the latter's [fixed proof, (1)](https://github.com/fykuang02/open-problem/blob/8e99c26b2c30d34941012cef0e6ace89b12af4d2/problems/PC-90887/README.md):
on any compact set avoiding nuclei of zero density, the one-sided
restriction of \(T\) is Hilbert–Schmidt.

Here are two sufficient results:

1. Let \(B\) be the exterior of a large ball together with neighborhoods
   of all zero-density nuclei. For any \(0<a<A\) and \(3/7<q<1/2\),
   it suffices for \(T\) to be Hilbert–Schmidt that
   \[
      \int_B \left(e^{-2\sqrt2 a|x|}/\rho(x)\right)^q\,dx<\infty .
   \]
   This allows, for example, quadratic transverse zeros on surfaces,
   beyond the first-power test. A simple zero of an electronic slice
   at a nucleus passes the local test even in rank one.
2. For a single nucleus at zero, suppose \(\rho(r\omega)\) is a
   quadratic form in \(\omega\in S^2\) at each radius (including
   constants). This includes states of definite parity and total
   orbital angular momentum \(L=0\) or \(1\). Then the nucleus, even
   if of arbitrarily high finite vanishing order, causes no obstruction
   to the Hilbert–Schmidt conclusion below. Put
   \[
      A_0=\sup\{a:e^{a\max_i|x_i|}\Psi\in L^2\}.
   \]
   If \(A_0<\sqrt2 A\), then \(T\) is Hilbert–Schmidt. In particular,
   by the preprint input specified below, it suffices that
   \(E_N+A^2/2<E_{N-2}\), where ion energies use the same nucleus
   and \(E_0=0\) for the empty ion in this notation.

We do not establish the exponent hypothesis for arbitrary neutral
atoms or the general molecular conjecture.

## Slice interpolation

Write \(D=3N\). All estimates are componentwise with finite spin sums.
For \(a<A\), \(|\Psi(X)|\le C_a e^{-a|X|}\) for positive \(a\):
the unit-time heat kernel argument in Kuang §1 uses only weighted
\(L^2\) at that exponent (not its particular Agmon lower bound for \(A\)).
For local regularity use the elementary cusp removal underlying
[Fournais et al.](https://arxiv.org/abs/math-ph/0312060).
With \(V\) the full Coulomb potential set
\[
 F=-\sum_{i,j} Z_j|x_i-R_j|+\tfrac12\sum_{i<j}|x_i-x_j|.
\]
Then \(\Delta F=2V\), and \(F\) is globally Lipschitz. On a ball
of radius \(2l\), \(0<l\le1\), subtract its center value from \(F\)
and call the result \(F_c\). The function \(v=e^{-F_c}\Psi\) solves
\[
 \Delta v=-2\nabla F\cdot\nabla v-(|\nabla F|^2+2E_N)v
\]
in distributions by the product rule (the inverse distances are
locally square integrable). In rescaled unit coordinates its interior
\(C^{1,\gamma}\) norm for every \(0<\gamma<1\) is bounded by a
constant times the original supremum on the doubled ball. Indeed the
rescaled lower-order coefficients are uniformly bounded; testing with
a cutoff times the conjugate gives the interior gradient \(L^2\)
bound, then interior Laplacian \(W^{2,p}\) estimates and Sobolev
embedding on successively smaller balls increase gradient integrability
to any finite \(p\), giving the assertion by Morrey.

Suppose the doubled-ball bound at \((x,y,Z)\) is
\(C b(x)e^{-a|(x,y,Z)|}\) uniformly in \(y,Z\).
Average \(v\) over a three-dimensional \(y\)-ball of radius \(l\tau\),
\(0<\tau\le1\), keeping the same center subtraction in each average.
The linear term cancels. Take the \(L^2_Z\) norm including spins;
Cauchy–Schwarz for the average, and the Taylor error above, give
for \(0<a'<a\)
\[
 \rho_2(x,y)^{1/2}\le C\left((l\tau)^{-3/2}\rho(x)^{1/2}
 +\tau^{1+\gamma} b(x)e^{-a'\sqrt{|x|^2+|y|^2}}\right).
\]
The loss in exponent integrates out \(Z\). The second coefficient
without \(\tau^{1+\gamma}\) also bounds the left side directly.
Put \(U=l^{-3/2}\rho(x)^{1/2}\) and
\(V_*=b(x)e^{-a'\sqrt{|x|^2+|y|^2}}\). Balancing at
\(\tau=(U/V_*)^{2/(5+2\gamma)}\) gives the bound
\(C U^{1-q}V_*^q\) on the square root. If \(U>V_*\), the direct
bound \(CV_*\) suffices instead. Squaring and dividing gives
\[
 \frac{\rho_2(x,y)}{\rho(x)}
 \le C l^{-3(1-q)}\left(\frac{b(x)^2 e^{-2a'\sqrt{|x|^2+|y|^2}}}
 {\rho(x)}\right)^q,\qquad q=\frac{3}{5+2\gamma}.
 \tag{1}
\]
Take \(\gamma\in(1/2,1)\). For \(l=b=1\) this applies everywhere.
Multiplying (1) by its transpose bounds \(k^2\) by a product of
one-variable factors since \(2\sqrt{|x|^2+|y|^2}\ge\sqrt2(|x|+|y|)\).
This proves the first claim on \(B\times B\) (choose the initial
exponent slightly larger than the desired one); the complement
follows from Kuang and symmetry.

For the simple-zero assertion suppose at the zero-density nucleus
some real or imaginary spin component of the cusp-removed function has
a nonzero directional \(x\)-derivative at some remaining coordinates.
Integrate that component against a smooth test function supported near
those coordinates so the derivative stays nonzero at the nucleus.
The resulting scalar \(C^1\) function \(f(x)\) satisfies
\(|f(x)|^2\le C\rho(x)\) locally (use a fixed subtraction).
Using \(f\) as one coordinate proves integrability since \(2q<1\).

## A uniform estimate at a nucleus

We supply the extra argument needed for higher-order atomic zeros.
For a nucleus at zero, at generic remaining configurations \(Y=(y,Z)\)
(no other collisions), the [analytic coalescence theorem of Fournais
et al.](https://arxiv.org/abs/0806.1004) gives locally
\(\Psi(x,Y)=u(x,Y)+|x|v(x,Y)\) with analytic coefficients.
Let \(m\) be the least order in \(r\) of a nonzero Taylor coefficient
of \(\Psi(r\omega,Y)\) over these configurations, directions and spins.
It is finite: otherwise the function vanishes on open sets in the
collision-free connected region and hence identically by analyticity.
Integration over a small open patch where the first coefficient is
bounded away from zero gives
\[
                  \int_{S^2}\rho(r\omega)\,d\omega\ge c r^{2m}
                  \quad(0<r\ll1).
 \tag{2}
\]
For every \(0<\delta<1\) and \(0<a<A\) we claim uniformly even
at other collisions
\[
               |\Psi(x,Y)|\le C |x|^{m-\delta}e^{-a|(x,Y)|}
               \quad(0<|x|\ll1).                           \tag{3}
\]
Here the point is uniformity, not a formal expansion at a multiple
collision. Start with exponent zero. If the bound holds with exponent
\(b\ge0\), then along the \(x\)-slice through each \((0,Y)\) there is
a polynomial of degree \(\lfloor b'\rfloor\) with error
\(O(e^{-a|Y|}|x|^{b'})\) for any noninteger \(0<b'<b+1\).

Indeed, on a fixed small ball centered at \((0,Y)\), write the solution
as the Newton potential of \(2(V-E_N)\Psi\) cut off to that ball plus
a harmonic remainder in its interior. Uniformly in the center, the
integral of \(1+|V|\) over any ball of radius \(s\le1\) is at most
\(Cs^{D-1}\), by integration in the three normal directions to each
collision plane. Thus the Newton potential on the ball and the
interior harmonic estimates cost \(O(e^{-a|Y|})\).
For \(r=|x|\), the source within \(2r\) of the center contributes
\(O(e^{-a|Y|}r^{b+1})\) at \((x,Y)\), by summing shells about that
evaluation point with kernel \(O(s^{2-D})\).
Its integrated kernel Taylor terms at the center of orders
\(j\le k=\lfloor b'\rfloor\) cost the same after multiplication by
\(r^j\): the shell bounds are \(Ce^{-a|Y|}r^j s^{b+1-j}\).
On dyadic shells \(s\ge2r\) the Taylor remainder costs
\(Ce^{-a|Y|} r^{k+1}s^{b-k}\) per shell. Their sum is
\(O(e^{-a|Y|}r^{b'})\), including the possible logarithm.
The integrated Taylor coefficients over the full ball are independent
of \(r\), as required.

For \(m\ge1\) set \(b_j=j(1-\delta/m)\), \(0\le j\le m\).
At step \(j=1,\ldots,m\) use \(b=b_{j-1}\) and \(b'=b_j\).
Then \(0<b_j-b_{j-1}<1\) and \(j-1<b_j<j\), so the strict
remainder estimate applies. The polynomial has degree at most
\(j-1<m\) and vanishes for generic \(Y\) by the definition of \(m\)
along every ray. Continuity extends the uniform remainder bound to
all \(Y\) before the next step. Since \(b_m=m-\delta\), this proves
(3). For \(m=0\) simply use the original bound.

## Atomic conclusion

For definite parity and orbital angular momentum \(L\le1\), the
rotation orbit spans a sum of copies of the scalar or vector
representation (spins are spectators). The density is quadratic in
the rotated state, so as a function of rotations at a fixed point
it is a polynomial of degree at most two in rotation entries.
Averaging over the stabilizer of that point leaves a polynomial of
degree at most two in its rotated direction: the two transverse frame
vectors average to zero, their second moments are half the transverse
projector or a signed half cross-product matrix. Parity removes the
linear part, and constants are multiples of \(|\omega|^2\).
Thus the stated quadratic-form hypothesis holds.

For a nonnegative quadratic form the largest eigenvalue is at least
its spherical mean. Bounding below by that eigenvalue times the
squared corresponding coordinate gives
\[
 \int_{S^2}\rho(r\omega)^{-q}d\omega
 \le C_q\left(\int_{S^2}\rho(r\omega)d\omega\right)^{-q},
 \qquad q<1/2
\]
whenever the mean is positive. Near zero take \(l=r/8\) and
\(b(x)=r^{m-\delta}\) in (1) by (3). In the product bound for \(k^2\)
the radial integral of the one-variable factor near zero is therefore
bounded by \(C\int_0^{r_0}r^{2-3(1-q)-2\delta q}dr\) by (2).
The exponent is \(-1+(3-2\delta)q>-1\) for \(0<\delta<1\).

At infinity take \(l=b=1\). By [Yukimi Goto, Theorem 1.1 and
Proposition 3.1, preprint](https://arxiv.org/html/2611.17969v1),
the logarithm of the spherical integral divided by \(r\) tends to
\(-2A_0\), and \(A_0=A\) if \(E_N+A^2/2<E_{N-2}\).
The paper uses kinetic coefficient one: putting \(z=2x\) divides
our energies by two and our exponents by two in its convention.
For complex states one can sum the real and imaginary densities;
both critical exponents for the sum are the respective minima, and
the equality criterion applies to a component attaining the minimum
full-space exponent (always \(A_0\ge A\)).
Thus if \(A_0<\sqrt2 A\), choose \(a'<A\) with \(\sqrt2 a'>A_0\).
The angular estimate makes the radial integral at infinity converge
exponentially. The product bound handles both ends including cross
terms, and Kuang covers the remaining compact annulus on either side.
This proves the second assertion.
