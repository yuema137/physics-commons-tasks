# PC-91151: threefold convex profiles — two rigorous ranges

For a smooth convex profile invariant under rotation by \(2\pi/3\) about zero, I obtain the following necessary conditions for a **nondisk**:

* \(C>96/5\), with no smallness assumption.
* If \(C\le24\), then \(L/A>1+1/2025\), where \(2\pi L\) is perimeter and \(A\) is logarithmic capacity. This uses no smallness of curvature or higher derivatives.

Thus the remaining range here is \(96/5<C\le24,\ 1/2025<L/A-1\le11/81\). I do **not** settle it. Section 4 gives a convex family showing why the negative square cannot simply be dropped at 24.

Sources: [official problem and submission list](https://openrsi.foundation/openrsi-physics/data/commons/p/4557.json), [Zhang–Cui §§4–5](https://github.com/DelicateNorman/radial-fingers/blob/db9b5cdaf016809c5858f700bf4230028d3f106b/proof.md), [12479, (1)–(5)](https://github.com/yuema137/physics-commons-tasks/tree/5a1f720d21b2594c088d3b76c45a15770a49d6f7/results/pc-091151-bubble-capacity). The proposal already gives local uniqueness in a conformal-map neighborhood. The smallness criterion below is instead a single explicit scalar inequality. Unlike [the fourfold proof](fourfold.md), here the square root is normalized by **capacity**, not by mean speed.

## 1. Exact comparison

Let \(F(z)=Az+O(1)\), \(A>0\), be the normalized exterior map. Write \(\xi=z^{-3}\), with subscripts denoting coefficients of \(\xi^j\) on the unit circle. Equivariance and the branch positive at infinity give
\[
 b=\sqrt{F'/A}=1+u,\quad u=\sum_{j\ge1}b_j\xi^j,\quad
 b^2=1+\sum_{j\ge1}g_j\xi^j,\quad
 F/(Az)=1-\sum_{j\ge1}\frac{g_j}{3j-1}\xi^j .
\]
Use normalized circular means and norms. Put
\[
 P=\|u\|_2^2=L/A-1,\quad r=\sqrt P,\quad M=1+P,\quad
 U=\sum_{j\ge1}\frac{|g_j|^2}{3j-1},\quad A^2=(1-U)^{-1}.
\]
The last equality is the area formula. Set \(W=|b|^2,\ w=W/M,\ h=\Re(\bar F zF'),\ S=M(2h-w)\).
With \(D=|\partial_\theta|\) and \(E(f)=\langle fD^{-1}f\rangle\) suppressing constants, \(D\kappa=C(1-h)\), \(\langle\kappa h\rangle=L\) and \(\langle\kappa w\rangle=1/L\) give
\(L-1/L=C(E(w)-E(2h-w))/4\).
Consequently
\[
 B:=\frac{M^2}2(L-1/L)=\frac{M}{\sqrt{1-U}}(P+P^2/2+U/2)
 =\frac C{24}\,J,\qquad
 J=2\sum_{j\ge1}\frac{|W_j|^2-|S_j|^2}{j}.                  \tag{1}
\]
For a nondisk \(P,B>0\). We use \(W_j=b_j+T_j\) for \(j\ge1\), where \(T_j=\sum_{i\ge1}\bar b_i b_{i+j}\).

The turning probability \(d\nu=\kappa |F'|\,d\theta/(2\pi)\), pushed forward to the threefold coordinate (up to conjugation), gives
\(\log W=\frac23\int\log|1-\eta\xi|\,d\nu(\eta)\)
by inverting \(D\log|F'|=1-\kappa|F'|\) and averaging over rotations. Thus \(W\le 2^{2/3}<1.588\) and \(\|b\|_\infty<1.26\). By Jensen, \(M\) is at most the mean of \(|1-\xi|^{2/3}\). For \(c_j=[\xi^j](1-\xi)^{1/3}\), Parseval gives
\[
 P\le\sum_{j\ge1}c_j^2\le c_1^2+2c_2^2=11/81<7/50.
\]
Indeed \(j c_j^2-(j+1)c_{j+1}^2\ge c_j^2\) for \(j\ge2\) by \(c_{j+1}/c_j=(j-1/3)/(j+1)\).

## 2. Global bound \(C>96/5\)

For \(0<v\le1.588\), \((v-1-\log v)/(v-1)^2\) (extended at one) is at least
\(\int_0^1 t/(1+0.588t)\,dt\ge\sum_{k=0}^9(-147/250)^k/(k+2)>25/69\).
Since \(\langle\log W\rangle=0\), the variance \(V\) of \(W\) satisfies \(V\le(69/25)P-P^2\).

Write \(t=|b_1|^2/P,\ y=|b_2|/r,\ z_*=\sqrt{1-t-y^2}\).
By Cauchy–Schwarz,
\[
 |W_1|/r\le\sqrt t+r\sqrt{1-t},\qquad |W_2|/r\le y+r z_* .
\]
Since \(g_1=2b_1,\ g_2=2b_2+b_1^2\),
\[
 B/P\ge 1+t+(3/2+2t+t^2)P+\tfrac25[y-rt/2]_+^2.          \tag{2}
\]
Use \(U/(2P)\ge t+\frac25[y-rt/2]_+^2\) and \((1-U)^{-1/2}\ge1+Pt\), retaining only nonnegative terms.

From \(J\le V/3+4|W_1|^2/3+|W_2|^2/3\), pair the last term with (2) multiplied by \(k=5/4\). For \(d=[y-rt/2]_+\),
\[
 \frac{|W_2|^2}{3P}-\frac12d^2
 \le (d+r)^2/3-\frac12d^2=P-(d-2r)^2/6\le P ,
\]
since \(t/2+z_*\le1\). Using the tangent \(t^2\ge3t/5-9/100\) in (2) gives
\[
 \frac{kB-J}{P}\ge a+ct-\frac83\sqrt{Pt(1-t)},\qquad
 a=\frac{33}{100}-\frac{19}{80}P,\quad c=-\frac1{12}+\frac{55}{12}P .
\]
This is a positive definite quadratic form in \((\sqrt{1-t},\sqrt t)\): \(a>0\), and \(a(a+c)-16P/9\) is concave with endpoint values \(407/5000\) and \(699421/144000000\) at \(0,7/50\). Equation (1) proves the claim.

## 3. Critical flux for \(0<r\le1/45\)

Rotate coordinates so \(b_1=x\ge0\). In this section \(y=b_2\) is **complex and unscaled**. Put \(Z^2=\sum_{j\ge3}|b_j|^2,\ Y^2=|y|^2+Z^2=P-x^2\).
From the first two area coefficients and \((1-U)^{-1/2}\ge1+x^2\),
\[
 B\ge P+x^2+\tfrac92 x^4+\tfrac1{10}|2y+x^2|^2.            \tag{3}
\]
Indeed the extra terms include \(P^2/2+(P+x^2)^2\ge9x^4/2\).

**Speed terms.** We have \(|T_1-xy|\le YZ,\ |T_1|\le rY,\ |T_2|\le rZ\). Hence
\[
 2|W_1|^2+|W_2|^2\le
 2x^2+4x^2\Re y+|y|^2+(5r+3r^2)Y^2.                     \tag{4}
\]
Here \(4xYZ\le4rY^2\) and \(2r|y|Z\le rY^2\).
For the higher terms, \(|T_j|\le rZ\) for \(j\ge3\) and
\(\sum_{j\ge3}|T_j|^2\le(2.26)^2 Z^2\) by projecting \(\bar u\sum_{k\ge3}b_k\xi^k\) and using \(\|u\|_\infty\le2.26\). Completing a square gives
\[
 \frac2j|b_j+T_j|^2\le \frac34|b_j|^2+\frac6{3j-8}|T_j|^2,\qquad j\ge3 .
\]
The last multiplier is 6 at \(j=3\) and at most \(6/j\) thereafter. Split at 10000, using \(\sum_{j=4}^{10000}1/j<10\):
\[
 2\sum_{j\ge3}|W_j|^2/j
 \le (0.75+66r^2+6\cdot2.26^2/10000)Z^2
 \le0.786 Z^2 .                                                   \tag{5}
\]

**Second harmonic of the negative square.** Put \(K=M/(1-U)\ge1\). Direct multiplication, including both halves of the real part, gives
\[
 S_2/K=\tfrac45g_2-\sum_{i\ge1}
 \left(\frac1{3i-1}+\frac1{3i+5}\right)\bar g_i g_{i+2}
 -(y+T_2)/K .
\]
We have \(\|g\|_{\ell^2}\le2.26r\) from \(b^2-1=u(b+1)\), so \(U\le2.26^2P/2\). Also \(\|g_{\ge3}\|_{\ell^2}\le4.29Y\): project \(2u+u^2\) onto these modes and use \(u^2-x^2\xi^2=(u-x\xi)(u+x\xi)\). Thus
\[
 \left|S_2/K-(0.6y+0.8x^2)\right|
 \le\left(\tfrac58\,2.26\cdot4.29+1+(1+2.26^2/2)r\right)rY
 \le7.5rY .
\]
Here \(1-1/K\le P+U\). Young's inequality now yields
\[
 |S_2|^2\ge\tfrac34|0.6y+0.8x^2|^2-3(7.5r)^2Y^2 .        \tag{6}
\]

Combining (3)–(6), the total error coefficient \(5r+3r^2+3(7.5r)^2\) is at most \(0.196\). With all other negative squares discarded this gives
\[
 B-J\ge 5.08x^4-2.88x^2\Re y+0.474|y|^2+0.018Z^2>0 .
\]
Indeed the coefficients before subtracting the error times \(Y^2\) are \(0.67\) on \(|y|^2\) and \(0.214\) on \(Z^2\); \(2.88^2<4(5.08)(0.474)\). The form vanishes only for \(P=0\). By (1) this excludes every nondisk at \(C\le24\) in the stated range.

In fact subtracting \(0.018(x^4+Y^2)\) still leaves a nonnegative
form since \(2.88^2<4(5.08-0.018)(0.474-0.018)\). As
\(P^2\le2(x^4+Y^2)\), this gives \(B-J\ge0.009P^2\).

## 4. Obstruction to a speed-only proof

Take \(b=1+x\xi+\alpha x^2\xi^2\) for fixed real \(\alpha\), and integrate \(F'=Ab^2\) as in §1, with the same area normalization. For sufficiently small positive \(x\) these are genuine strictly convex threefold exterior maps: the boundary is \(C^2\)-close to the unit circle, and the exterior map is injective since its negative Laurent coefficients \(a_j\) satisfy \(\sum j|a_j|<A\) and \(|z^{-j}-w^{-j}|\le j|z-w|\) for \(|z|,|w|\ge1\). Symmetry and convexity place zero inside.

Writing \(J_0=2\sum_{j\ge1}|W_j|^2/j\), one gets
\[
 B-J_0=(4.6-3.6\alpha+0.4\alpha^2)x^4+O(x^6).
\]
Indeed \(P=x^2+\alpha^2x^4,\ U=2x^2+(2\alpha+1)^2x^4/5+O(x^6)\), while \(W_1=x+\alpha x^3,\ W_2=\alpha x^2\). At \(\alpha=9/2\) the coefficient is \(-3.5\). Thus even exact area and all speed harmonics cannot imply \(B\ge J_0\) by convexity alone. This is **not** a counterexample to the PDE. The missing term \(|S_2|^2\) starts at \((0.6\alpha+0.8)^2x^4\), reversing the sign. Extending §3 requires better control of its correlation tail at finite \(P\), or a further constraint from the boundary equation.
