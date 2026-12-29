# Finite-band far-field uniqueness from intermittent slabs

We consider the [three-dimensional real Schwartz problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3775)
with all complex far fields on a band \(0<k_-<K\). Write \(R=2K\)
and use the Fourier kernel \(e^{-ix\cdot\xi}\).

Call a family of disjoint bounded open intervals \(I_n\) long if
\[
 \sum_n \frac{|I_n|^2}{1+\operatorname{dist}(0,I_n)^2}=\infty .
\]
We take the intervals outside \([-1,1]\), with distances tending to
infinity. They may all be on one side. The definition here is equivalent
to using the left endpoints for such families: if the length is at least
the distance infinitely often those terms alone suffice, and otherwise
the denominators are comparable.

**Slab theorem.** Suppose two real Schwartz potentials have identical band data.
Fix a unit vector \(a\). Suppose for one of the potentials, say \(V_1\),
there exists a real Schwartz function \(B\), with Fourier support in
\(\{|\xi|\le r\}\) for some \(r<R\), such that
\[
 V_1(x)=B(x)\qquad\text{whenever }a\cdot x\in\bigcup_n I_n            \tag{1}
\]
for a long family. Then \(V_2=B\) on those same slabs, and **every open
zero set** of \(\widehat V_1-\widehat V_2\) remains a zero set after
translation by any multiple of \(a\). In particular the data determine
the Fourier transform on the open infinite cylinder of radius \(R\)
about this axis.

If (1) holds in three linearly independent directions then \(V_1=V_2\).
The choice of potential, background and intervals can be made separately
in each direction. In particular one target satisfying all three tests
is determined among **all** real Schwartz competitors. No interval
locations or background need be supplied as extra observations.

**Weighted theorem (no exact gaps needed).** The same Fourier translation
and uniqueness conclusions hold if (1) is replaced by
\[
 \int_{\mathbb R^3}e^{w(a\cdot x)}|V_1(x)-B(x)|^2\,dx<\infty,\qquad
 \int_{\mathbb R}\frac{w(s)}{1+s^2}\,ds=\infty,                   \tag{1a}
\]
where \(w\ge0\) is uniformly continuous. No monotonicity, symmetry or
growth away from the origin is required. For example on any long family
one can use a fixed positive multiple of the distance to its complement,
zero elsewhere. The logarithmic integral diverges by integrating on the
middle halves (the lower bound per interval is a constant times
\(|I_n|^2/(1+\operatorname{dist}(0,I_n)+|I_n|)^2\)).
Thus even nonzero tails on the slabs are allowed. One-sided exponential
decay in each of three independent coordinates, with only Schwartz decay
in the reverse directions, is another special case.

## Inputs and comparison

The nonlinear input is [Yu and Qian, result 2 and §4](https://github.com/hmyuuu/OP/blob/8bdff4f10e22a063d820ef467ec957f3a7aea78a/problems/PC-90509/proof.md).
For any unit vector \(e\), on \(P=e^\perp\) set
\(X_e V(y)=\int_{\mathbb R} V(y+te)\,dt\). Equal **exact** band data imply
\[
 \widehat V_1=\widehat V_2\quad (|\xi|<R),\qquad
 \mathcal F_P[(X_eV_1)^2-(X_eV_2)^2]=0\quad (|\xi|<R,\ \xi\in P).
                                                               \tag{2}
\]
Their continuation keeps the momentum transfer fixed and takes the
large-energy limit twice, first subtracting the common linear term.
We use (2) as a proved input, not a Born truncation or a near-field
measurement. Their one-target criterion uses divergence of the inverse
root series of exterior plane Laplacian norms on planes with dense union;
their directional variant uses spatial moment divergence. Our criterion
instead allows arbitrarily slow Schwartz tails between the slabs.
We show below that even the exterior plane test can fail on every plane
but one. The Fourier-sign comparison there requires an additional
modulus hypothesis and does not supply this arbitrary-competitor result.

We also use [Mitkovski and Poltoratski, *Determinacy for measures*,
Corollary 1.3](https://arxiv.org/pdf/1406.0025#page=3):
a positive finite measure supported off a long family is determined
among all positive finite measures by its Fourier transform on any
neighborhood of zero. In particular a finite complex measure supported
off such a family whose transform vanishes on any open interval is zero:
modulate to center a subinterval at zero, take real and imaginary parts
(using the symmetric gap), and apply the corollary to the positive and
negative parts of each. The first, one-sided assertion is important:
at the start there is no support restriction on the competitor.
For (1a) we use their Corollary 3.3: the same positive-measure
determinacy holds if \(\int e^{w}\,d\mu<\infty\) with \(w\) as in
(1a). The same modulation and splitting argument applies to complex
measures with \(\int e^w\,d|\mu|<\infty\). Any positive constant
multiple of the weight exponent still has divergent logarithmic integral.

## Transfer of the slabs and continuation

Set \(W_i=V_i-B\). The first equality in (2) is unchanged. The second
holds for \(W_i\) on the smaller disk of radius \(R-r>0\): the extra
term is \(-2(X_eB)X_e(V_1-V_2)\), whose plane transform vanishes there
by convolution and the Fourier slice identity. No assertion about the
scattering amplitudes of the subtracted potentials is needed.

Take **any** unit \(e\perp a\) and a unit \(b\) completing \(a,e\) to an
orthonormal frame. The positive finite measures
\[
 d\mu_i(s)=\left(\int_{\mathbb R}|X_eW_i(sa+ub)|^2\,du\right)ds
\]
have equal transforms on \((-(R-r),R-r)\) by restriction to \(\xi=\tau a\);
here reality turns the square into absolute square. The first measure
vanishes on all the intervals by (1), since the integration lines stay
in their slabs. The one-sided corollary yields equality of measures.
Continuity and positivity force \(X_eW_2(sa+ub)=0\) for all \(u\) and
all \(s\) in the intervals. For each fixed such \(s\), varying \(e\)
gives every line integral of the Schwartz function \(W_2(sa+\cdot)\)
on \(a^\perp\). Its two-dimensional Fourier transform vanishes by the
slice identity. Hence \(W_2=0\) throughout the slabs.

Now \(q=V_1-V_2\) itself vanishes there. For each \(\eta\perp a\) the
finite complex measure
\[
 \left(\int_{a^\perp} e^{-i\eta\cdot y}q(sa+y)\,dy\right)ds
\]
is supported off the intervals and has transform
\(\widehat q(\eta+\tau a)\). If this line meets an open zero set, the
complex-measure consequence gives vanishing along the entire line.
This proves the translation assertion. Starting with the Fourier ball
and successively adding the three real spans gives open zero sets and
finally all of \(\mathbb R^3\). Fourier inversion finishes the proof.

## Transfer with nonzero tails

Under (1a) keep the same \(\mu_i\) for each \(e\perp a\).
By Cauchy–Schwarz in the line variable with weight \(\langle t\rangle^{-1}\),
then in space, writing \(\langle x\rangle=(1+|x|^2)^{1/2}\),
\[
 \int e^{w(s)/2}\,d\mu_1(s)
 \le \pi\int e^{w(a\cdot x)/2}\langle x\rangle^2|W_1(x)|^2\,dx
 \le \pi\|e^{w(a\cdot x)/2}W_1\|_2\|\langle x\rangle^2W_1\|_2 .
\]
Thus Corollary 3.3 transfers the entire marginal to \(\mu_2\).
Put \(G=X_e q\) on \(P\). We have
\(\int_P e^{w(a\cdot y)/2}|G(y)|^2dy<\infty\).
Since \(G\) is Schwartz, Hölder with exponents \(4,4,2\) applied to
\[
 e^{w/8}|G|=(e^{w/2}|G|^2)^{1/4}
 (\langle y\rangle^8|G|^2)^{1/4}\langle y\rangle^{-2}
\]
gives integrability on \(P\). For each \(\eta\perp a\) choose \(e\)
perpendicular to both \(a,\eta\). The complex density
\(\int_{\mathbb R}G(sa+ub)e^{-iu\eta\cdot b}\,du\)
now has finite exponential integral in absolute value with exponent
\(w/8\). Its transform is exactly \(\widehat q(\eta+\tau a)\).
The weighted complex-measure consequence gives the same propagation
as before, without requiring a spatial weight bound for the competitor.

## Strict separation from the plane moment test

Here is an explicit two-sided example. Fix a unit vector \(v\), and a
nonnegative smooth radial bump \(\phi\) of integral one supported in the
unit ball. Let
\[
 W(x)=\sum_{n\ge1} e^{-n^2}
 \big[\phi(x-3^n v)+\phi(x+3^n v)\big],\qquad V=W+B .
\]
This is Schwartz by summability after any polynomial weight and
differentiation. For any \(a\) with \(c=|a\cdot v|>0\), the intervals
\((c3^n+2,c3^{n+1}-2)\) for large \(n\) are long and satisfy (1).
Three independent such axes exist. To give \(V\) full support one can
take \(B\) to be the square of the inverse transform of a nonzero real
even smooth bump supported in \(|\xi|<R/4\): it is nonnegative and
real analytic, not identically zero on any open set. The argument applies
at any prescribed band. With \(B=0\) the same target works at every band.

We verify failure of the earlier test, since lower bounds on *whole*
plane moments alone would not suffice. On any plane \(P\) with
\(w=\Pi_Pv\ne0\) put \(g=X_e\phi\), a fixed nonnegative unit-mass bump
on the plane. For positive integer \(j\) the inverse plane transform
of \((-\Delta_P)^j\widehat V|_P\), ignoring the background whose
transform and derivatives vanish outside the ball, is
\[
 \sum_{\lambda=\pm 3^n w} e^{-n^2}|y|^{2j}g(y-\lambda).
\]
Choose a fixed open disk \(D\) with compact closure in \(|\xi|>R\)
where \(|\widehat g|\) is bounded below by a positive constant; this
exists by analyticity. Retain first only centers with \(|\lambda|\ge j^3\)
and set \(b_\lambda=e^{-n^2}|\lambda|^{2j}\).
On their supports the relative error of replacing \(|y|^{2j}\) by
\(|\lambda|^{2j}\) is \(O(j^{-2})\) uniformly. The supports are disjoint
for large \(j\), so by Plancherel the total Fourier error in \(L^2(D)\)
is \(O(j^{-2})\|b\|_{\ell^2}\).

The replacement sum has transform
\(\widehat g(\xi)\sum b_\lambda e^{-i\lambda\cdot\xi}\), with norm
on \(D\) at least \(c_D\|b\|_{\ell^2}\) for large \(j\). Indeed integrate
the exponential sum squared against a nonnegative smooth compactly
supported weight in \(D\) of integral one. Its Gram matrix has unit
diagonal and absolute off-diagonal row sums \(o(1)\): the collinear
centers are separated by at least \(j^3\), and the weight transform
decays faster than the inverse square. Schur's bound proves the claim.
The discarded centers have total norm \(O((j^3+1)^{2j})\) by the triangle
inequality, whereas the single term \(n=j\) gives
\[
 \|b\|_{\ell^2}\ge |w|^{2j}\exp((2\log 3-1)j^2).
\]
Thus the inverse \(2j\)-th root series of exterior norms converges.
Only \(P=v^\perp\) can pass, not a dense union. Likewise for any
\(a\cdot v\ne0\), restricting the spatial moment to the \(n=j\) positive
bump gives \(\||a\cdot x|^{2j}V\|_2\ge
e^{-j^2}(|a\cdot v|3^j-1)^{2j}\|\phi\|_2\) for large \(j\), by positivity.
Hence three independent spatial divergence directions are unavailable.

For a strictly positive example without subtracting any background,
replace \(B\) in this example by a spatial Gaussian and apply (1a) with
background zero and the indicated slab distance weights. They grow at
most linearly. The exterior-norm proof is unchanged: the added whole
plane moment norms are at most \(\exp(O(j\log(j+1)))\) by radial
Gaussian integration, negligible against the displayed lower bound.

This result does not decide injectivity for arbitrary real Schwartz
pairs. Rapid polynomial decay alone does not give (1a): for example
with background zero the smooth radial tail
\(\exp(-\langle x\rangle^{1/2})\) fails in every direction, since
integrating over a unit transverse disk would require integrability of
\(\exp(w(s)-C\langle s\rangle^{1/2})\). The positive part of that
exponent would then be integrable, contradicting the logarithmic condition.
