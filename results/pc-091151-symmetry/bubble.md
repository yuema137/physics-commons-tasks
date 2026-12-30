# PC-91151: fivefold and sixfold rigidity at the full flux threshold

**Partial result.** In the setting of [PC-91151](https://openrsi.foundation/openrsi-physics/data/commons/p/4557.json), assume invariance under rotation through \(2\pi/n\) about zero for an integer \(n\ge5\). If the exterior conformal speed satisfies \(\max |F'|\le 3A/2\), every nondisk has
\[
 C>480/19>25 .
\]
Here \(F(z)=Az+O(1)\), \(A>0\), maps the exterior unit disk onto the liquid. In particular, for **convex** profiles of these orders the speed hypothesis is automatic, and the answer is yes throughout \(0<C\le480/19\). No closeness to a circle is needed. This does not settle arbitrary strictly star-shaped profiles.

**Relation to prior work.** Use [Zhang–Cui, §§4–5](https://github.com/DelicateNorman/radial-fingers/blob/db9b5cdaf016809c5858f700bf4230028d3f106b/proof.md) and [submission 12479, (1)–(5) and “No symmetry”](https://github.com/yuema137/physics-commons-tasks/tree/5a1f720d21b2594c088d3b76c45a15770a49d6f7/results/pc-091151-bubble-capacity). The latter proves the convex result at 24 for \(n\ge7\). The change is to retain the first *allowed* harmonic in both the area deficit and the negative Sobolev norm, and estimate its correlation with the remaining coefficients jointly.

Let brackets denote normalized circular mean, \(D=|\partial_\theta|\), \(v=|F'|,\ L=\langle v\rangle,\ w=v/L,\ h=\Re(\bar F zF')\), and \(E(f)=\langle fD^{-1}f\rangle\) with constants suppressed. The exterior Dirichlet-to-Neumann identity is \(D\kappa=C(1-h)\). Area, dilation and turning give \(\langle h\rangle=1,\ \langle\kappa h\rangle=L,\ \langle\kappa w\rangle=1/L\). Subtracting and completing the square gives
\[
 L-1/L=C\{E(w-1)/4-E(h-1-(w-1)/2)\}.
\]
For convex curves \(d\nu=\kappa v\,d\theta/(2\pi)\) is a probability. Inverting \(D\log v=1-\kappa v\) and averaging over the rotations yields
\(\log(v(z)/A)=(2/n)\int\log|z^n-y^n|\,d\nu(y)\le(2/n)\log 2\).
Thus \(v/A\le4^{1/n}<3/2\). Below only the speed bound and symmetry are used.

Write \(p=1-A/L\). The zero-free derivative has a holomorphic logarithm normalized at infinity, so \(\langle\log(v/A)\rangle=0\); for a nondisk \(0<p<1\) by strict Jensen and harmonic uniqueness. For \(0<u\le3/2\),
\[
 \frac{u-1-\log u}{(u-1)^2}=\int_0^1\frac{t\,dt}{1+(u-1)t}\ge3/8
\]
by Jensen with density \(2t\) (continuous value at one). Apply this to \(u=v/A\), subtract the squared mean shift and rescale:
\[
 V=\langle(w-1)^2\rangle\le(8/3)p(1-p)-p^2.
\]
Uniqueness of the normalized map implies rotational equivariance. Write
\[
 b=\sqrt{F'/L}=\sum_{j\ge0}b_j z^{-jn},\quad b_0=\sqrt{1-p},\quad
 \sum_{j\ge1}|b_j|^2=p,\quad x=|b_1| .
\]
Here \(|b|^2=w\). The exterior area formula, keeping the \(z^{1-n}\) term of \(F\), gives
\[
 L^{-2}\le(1-p)^2-4(1-p)x^2/(n-1),\qquad
 L-1/L\ge 2p+p^2/(1-p)+4x^2/(n-1),
\]
using \(L\ge1/(1-p)\).

Only harmonics divisible by \(n\) occur. Thus \(nE(w-1)\le V/2+|\widehat w_n|^2\). The first correlation satisfies
\[
 |\widehat w_n|\le\sqrt{1-p}\,x+\sqrt p\sqrt{p-x^2}.
\]
Indeed the two tail sums of squares are \(p\) and \(p-x^2\). Put \(a=1+3p,\ d=a/4\). Since
\[
 (1-p)/a+p/d=1,
\]
weighted Cauchy–Schwarz bounds the square by \(ax^2+d(p-x^2)\). Combining,
\[
 nE(w-1)\le 19p/12-13p^2/12+(3/4+9p/4)x^2
 <\frac{19}{24}\left(2p+\frac{p^2}{1-p}+x^2\right).
\]
For the strict inequality, the difference is affine in \(x^2\in[0,p]\).
At zero it is positive; at \(x^2=p\) it equals
\[
 \frac{p(1-10p+28p^2)}{24(1-p)}>0
\]
since the discriminant is \(-12\). Finally \(n/5\ge1\) and
\(4n/[5(n-1)]\ge 4/5\). For \(n>5\) the latter coefficient is
less than one, but the surplus in the linear term covers this:
\[
 (n/5-1)2p-(1-4n/[5(n-1)])x^2
 =\frac{n-5}{5}\left(2p-\frac{x^2}{n-1}\right)\ge0.
\]
Thus \(E(w-1)<(19/120)(L-1/L)\), and the completed square forces
\(C>480/19\). A circle has radius one by area and \(h=1\) by constant curvature, hence center zero.
