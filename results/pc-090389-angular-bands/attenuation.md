# Angular bands for the weakest Earth-term sky response

For the real, distinct-pair RMS operator of [PC-90389](https://openrsi.foundation/openrsi-physics/commons/p/PC-090389/), with \(N=\lceil L^{3/2}\rceil\), I obtain
\[
 \limsup_{L\to\infty}\frac{-\log S(L,N)}{\sqrt L}<12.02.
\]
This is partial: neither existence nor the sharp exponent is established.
The lower bound on the liminf remains 0.04645 from Xinglang Zhang and Zhiqing Cui
([3474](https://github.com/OpenRSI-Foundation/physics-commons/issues/3474), reviewed in [4517](https://github.com/OpenRSI-Foundation/physics-commons/issues/4517)).
I use their [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/3388) and
[paired-node proof, Sections 5-9](https://github.com/DelicateNorman/pc-90389-radial/blob/378b860e0f18d8ffa82ce0635561ad30d8feaa9e/submission/proof.md)
and Denis Titov's [paired meridians and parity](https://github.com/OpenRSI-Foundation/physics-commons/issues/3466).
The improvement over 17.652 comes from two complementary savings: low angular modes need less radial power, while high ones have smaller complex growth after shifting the longitude contour. The grid aliases are kept together.

## One array, several possible tests

Put \(\mu=1.84\), take the smallest even \(M\ge\mu L+10\), and \(J=\lfloor N/(2M)\rfloor\).
Use \(J\) equally spaced meridian planes modulo \(\pi\), each paired with another at offset \(1/(10L)\). Place a regular \(M\)-gon on each great circle, rotating to avoid coincidences, and fill spare slots with distinct directions.
Use coordinates local to a polygon, with its vertices at the roots of unity:
\[
 z=r e^{i\theta},\quad r=e^{-t},\quad
 n=(\operatorname{sech}t\cos\theta,\operatorname{sech}t\sin\theta,\tanh t).
\]
Write \(g\) for the even part of a real unit sky \(f\) in \(t\). Use two facts from Sections 5-6 of the paired-node proof:

1. With \(W=(1-r^4)^2(1-r^2)^2/(4|1-\bar z^M|^2)\), every polynomial of separate degrees at most \(M-6\) satisfies
\[
 |\int gWP\,d\sigma|\le4\|P\|_{\mathrm{coeff},1}\max_{c\ne d}|A_{cd}f|.
\]
This is the real double Fourier transform with diagonal-killing second difference, not a complex measurement. We have \(W\le1\) for \(r\le1\) and \(W(1/\bar z)=r^{2M-12}W(z)\).
2. For some polygon and point, \(0\le t_0\le(\pi\mu+o(1))/\sqrt L\) and \(|g(t_0,\theta_0)|\ge1/(6L)\). Indeed a maximizer is within longitude \(\pi/(2J)\) of a first plane; successive double reflections translate towards it by \(1/(5L)\), changing the sky by at most four times the largest even part encountered. The final distance at most \(1/(10L)\) costs at most one tenth of the supremum by Bernstein. This argument needs only \(M/L\to\mu\), not the earlier numerical value.

Partition \(|m|/L\) by the edges
\[
 (0,12,20,26,30,34,38,42,46,50,54,58,62,66,70,76,84,100)/100
\]
using left-closed bands (include 1), then split each by parity. Distinct modes congruent modulo \(M\) must have opposite signs and both magnitudes at least \(M-L>0.84L\); their parities agree. Thus each group is closed under all aliases in the sky and under negation. Since \(W\) has period \(2\pi/M\), for any test supported angularly in a group, \(g\) in the integral can be replaced by its real projection \(G\) onto that group. Choose a group with \(|G(t_0,\theta_0)|\ge1/(204L)\). No orthogonality inside the group is assumed.

## A uniform strip estimate

Let \(b,l\) be the lower and upper band edges. For a fixed band parameter \(X>0\) choose even \(s\sim X\sqrt L/(\pi\mu)\), \(h=L/s\), \(y=\tanh(st/2)\). On the unit disk let
\[
 D_m(y)=g_m(s^{-1}\log((1+y)/(1-y))),\qquad
 \gamma=\tfrac\pi2\sqrt{1-b^2}.
\]
Here \(g_m\) is the longitude coefficient with reconstruction factor \(e^{im\theta}\).
I claim \(\sup|D_m|\le B_L=\exp((\gamma+o(1))h)\) for every selected mode.

Indeed \(t=u+iv\) has \(|v|<d=\pi/(2s)\). Shift longitude by \(-i\,\mathrm{sgn}(m)\tau\), where \(\tau=db/\sqrt{1-b^2}\), gaining \(e^{-|m|\tau}\) by periodic analyticity. At the resulting complex point \(n=A+iB\), Taylor expansion about real coordinates gives
\[
 |B|\le\operatorname{sech}u\sqrt{v^2+\tau^2}+O(d^2).
\]
The two real coordinate derivatives are orthogonal of length \(\operatorname{sech}u\); second derivatives are uniformly bounded even as \(|u|\to\infty\) in these shrinking strips. Since \(n\cdot n=1\), the real vectors \(A,B\) are perpendicular with \(|A|^2=1+|B|^2\). Hence this is a real great circle evaluated at imaginary angle \(i\operatorname{arsinh}|B|\) in their normalized frame (the real case is immediate). The restriction of the reflected average to any such circle is trigonometric of degree at most \(L\), bounded on the real circle by \(L+1\) by the projection diagonal. Its polynomial continuation therefore costs at most
\((2L+1)(L+1)\exp(L|B|)\).
Combining with the contour gain gives the claim since
\(\sqrt{d^2+\tau^2}-b\tau=d\sqrt{1-b^2}\), \(Ld^2=o(h)\). In particular this is a whole-disk bound, not a local latitude approximation.

## Band-dependent radial test

Put \(a=2(\mu-l)\), \(p=36\), \(w=a/(2p)\),
\(q=\lfloor w(h-1/(2l))\rfloor,\ n'=2pq,\ h'=q/w\).
Let \(k\) be the smallest integer at least \(lL\) of the chosen parity. Use positive nodes \(u_j<1\) specified by the certificate below. For each \(D_m\) use the finite Malmquist-Takenaka projection of Section 7 of the paired-node proof at the list \(\pm u_j\) repeated \(q\) times. Its approximant \(R_m\) has coefficient 2-norm at most \(B_L\) in that system and error at real \(y\) at most
\[
 B_L(1-y^2)^{-1/2}\prod_j\left|\frac{y^2-u_j^2}{1-u_j^2 y^2}\right|^q .
\]
This follows by successively projecting onto the normalized evaluation kernel at each node and dividing the remainder by that node's Blaschke factor, an isometry on the vanishing subspace of Hardy space.
Set
\[
 V=r^k((1+r^s)/2)^{n'}\prod_j(1-u_j^2 y^2)^q,\qquad
 P=V\sum_{m\text{ selected}}R_m(y)e^{im\theta}.
\]
The initial monomial has powers \((k\pm m)/2\). Clearing each factor \(1-vy\) or numerator \(y-v\) with \((1+r^s)/2\) gives coefficients \((1-v)/2,\ \pm(1+v)/2\) in \(1,r^s\); the current normalized kernel costs at most one as well. Thus \(\|P\|_{\mathrm{coeff},1}\le(2L+1)\sqrt{n'}B_L\), and the separate degrees are at most \((k+lL+sn')/2\le M-6\).

For \(Y=|y|,\ x=s|t|\) define
\[
 J_l=(l+a)\log(1+Y)-l\log(1-Y),\quad
 \Phi=J_l-w\sum_j\log|Y^2-u_j^2|,\quad
 \Psi=J_l-w\sum_j\log(1-u_j^2Y^2),\quad D=\Psi(\tanh(X/2)).
\]
The radial powers on inversion and on the inner disk satisfy \(2M-12-k-sn'\ge lL\) and \(k\ge lL\). Thus on either side \(WV\le e^{-lhx}(1+Y)^{-n'}\prod_j(1-u_j^2Y^2)^q\). The projection error replaces these paired factors by \(|Y^2-u_j^2|^q\); the remaining \(\cosh(x/2)\) is absorbed since \(l(h-h')\ge1/2\). Consequently
\[
 |\int GWP\,d\sigma-\int G^2WV\,d\sigma|
 \le \exp((\gamma-\inf\Phi+o(1))h).
\]
Here the real group and its first derivatives are polynomially bounded: each Fourier coefficient and its real \(t\)-derivative are bounded by \(L+1,L(L+1)\) by Bernstein before projection. On the rectangle \(t_0+L^{-5}\le t\le t_0+2L^{-5},\ |\theta-\theta_0|\le L^{-5}\), the group therefore stays above \(1/(408L)\) in modulus. Area and \(W\) are bounded below by inverse polynomials there. Since \(st\le X+o(1)\) and \(\Psi\) increases, \(V\ge\exp(-(D+o(1))h)\) there. The main integral is nonnegative everywhere and at least this large up to subexponential factors.

## Reproduction

Run `python3 bands.py` with `findnodes.py` alongside (NumPy, SciPy, python-flint 0.9.0). The floating point search proposes integer millionths for \(X\) and integer ten-billionths for the nodes; only the subsequent 160-bit Arb checks matter. For each of 17 bands they establish
\[
 \inf_{0\le Y<1}\Phi>D+\gamma+10^{-4},\qquad
 \pi\mu(D+\gamma)/X<12.02 .
\]
Indeed off the nodes the second derivative is bounded below by \(l[(1-Y)^{-2}-(1+Y)^{-2}]\), because the \(2p\) positive reciprocal-square terms each have denominator at most \((1+Y)^2\). The first cell minimizes at zero; in each remaining cell the derivative increases from negative to positive infinity. The script brackets each root with strict signs and evaluates on the whole bracket, covering 629 minima including the endpoints at zero. The largest observed certified rate is approximately 12.019172 in the last band.

Hence the error is negligible, and dividing by the coefficient cost and then by at most \(N\) for RMS gives \(S\ge\exp(-(D+\gamma+o(1))h)\) with the worst band understood. Since \(h/\sqrt L\to\pi\mu/X\) and there are finitely many choices, the strict bound follows.
