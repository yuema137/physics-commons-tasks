# PC-91151: global fourfold rigidity through flux 88992/3683

**Theorem.** In the setting of [PC-91151](https://openrsi.foundation/openrsi-physics/data/commons/p/4557.json), suppose the profile is invariant under rotation by \(\pi/2\) about zero and is convex. For \(0<C\le88992/3683\) it is the unit disk centered at zero. In fact, in place of convexity it suffices that \(\max|F'|/A\le283/200\), in the exterior normalization below.

This is a partial answer, not a claim for arbitrary star-shaped profiles. [Zhang–Cui, §§4–5](https://github.com/DelicateNorman/radial-fingers/blob/db9b5cdaf016809c5858f700bf4230028d3f106b/proof.md) give the conformal formulation. [Submission 12479, (1)–(5)](https://github.com/yuema137/physics-commons-tasks/tree/5a1f720d21b2594c088d3b76c45a15770a49d6f7/results/pc-091151-bubble-capacity) gives convex rigidity at 24 for orders at least seven; [the fivefold argument](bubble.md) keeps one area harmonic. Here we keep two, together with a nonlinear length correction. Even the worst relative phase between \(b_2\) and \(b_1^2\) is allowed.

## 1. Normalization and the quantity to bound

Let \(F(z)=Az+O(1)\), \(A>0\), map the exterior unit disk conformally onto the liquid. On \(z=e^{i\theta}\) write
\[
 v=|F'|,\quad L=\langle v\rangle,\quad w=v/L,\quad
 h=\Re(\overline F zF'),\quad D=|\partial_\theta|,\quad
 E(f)=\langle fD^{-1}f\rangle .
\]
Brackets are normalized angular means and the inverse kills constants. By uniqueness \(F(iz)=iF(z)\). Pullback of the exterior potential and differentiation of the tangent angle give \(D\kappa=C(1-h)\) and \(\kappa v=1-D\log v\). Area, first variation of length under dilation and total turning give \(\langle h\rangle=1,\ \langle\kappa h\rangle=L,\ \langle\kappa w\rangle=1/L\). Thus
\[
 \Delta:=L-1/L=\frac C4\{E(w)-E(2h-w)\}.                       \tag{1}
\]
For convex profiles \(d\nu=\kappa v\,d\theta/(2\pi)\) is a rotation-invariant probability. Fourier inversion of \(D\log v\), using \(\langle\log v\rangle=\log A\) by the exterior holomorphic logarithm of \(F'/A\), gives after averaging over the four rotations
\[
 \log(v(z)/A)=\tfrac12\int\log|z^4-y^4|\,d\nu(y)
 \le\tfrac12\log 2 .
\]
So \(\sqrt2<283/200\) suffices for the asserted speed bound.

Suppose the profile is not a disk. Put \(s=A/L=1-p\); then \(0<p<1\) by strict Jensen (constant speed forces constant derivative by harmonic uniqueness). Denote by \(w_j\) the coefficient of \(z^{-4j}\), and set \(V=\langle(w-1)^2\rangle\). Counting both signs and bounding the weights \(1/j\) for \(j\ge3\) by \(1/3\) gives
\[
 4\{E(w)-E(2h-w)\}\le 4E(w)\le V/3+4|w_1|^2/3+|w_2|^2/3 . \tag{2}
\]
We will show the right side is strictly below \(2\Delta/3-p/58\).

For \(u=v/A\le283/200\),
\[
 \frac{u-1-\log u}{(u-1)^2}=\int_0^1\frac{r\,dr}{1+(u-1)r}
 \ge\sum_{j=0}^7\frac{(-83/200)^j}{j+2}>\frac{50}{127}.
\]
Use the continuous value at one; the lower bound is the odd geometric truncation at the largest allowed \(u\). Taking means and subtracting the squared mean shift yields
\[
 V\le(127/50)ps-p^2.                                         \tag{3}
\]

## 2. Two harmonics and the length correction

Use the branch positive at infinity and write
\[
 b=\sqrt{F'/L}=\sqrt s+\sum_{j\ge1}b_jz^{-4j},\qquad
 F'/L=b^2=s+\sum_{j\ge1}g_jz^{-4j},\qquad x=|b_1|.
\]
Then \(g_1=2\sqrt s\,b_1,\ g_2=2\sqrt s\,b_2+b_1^2\) and \(\sum_{j\ge1}|b_j|^2=p\) since \(w=|b|^2\). Put \(y=|b_2|,\ z_*=\sqrt{p-x^2-y^2}\). Cauchy–Schwarz on the tails of the two correlations gives
\[
 |w_1|\le\sqrt s\,x+\sqrt p\sqrt{p-x^2},\qquad
 |w_2|\le\sqrt s\,y+\sqrt p\,z_* .
\]
Integration gives \(F/(Lz)=s-\sum_{j\ge1}g_jz^{-4j}/(4j-1)\), with no translation by symmetry. The constant term of \(h\) gives
\[
 L^{-2}=s^2-U,\qquad U=\sum_{j\ge1}|g_j|^2/(4j-1).
\]
In particular \(0\le U<s^2\). Rather than just use \(L\ge1/s\), write
\[
 \Delta=\frac{2p+p^2/s+U/s}{\sqrt{1-U/s^2}}
 \ge 2p+p^2/s+\frac43x^2+\frac47y^2-\frac{4x^2y}{7\sqrt s}
 +\frac{2x^2}3\left(2p+\frac43x^2\right).                    \tag{4}
\]
Indeed \(U/s\ge4x^2/3+(4y^2-4x^2y/\sqrt s)/7\) by the first two terms, dropping the positive quartic in the second. For the extra term from \((1-U/s^2)^{-1/2}\ge1+U/(2s^2)\), use just \(U/s\ge4x^2/3\) and \(s\le1\).

Combine the \(y^2\) term with the second correlation before estimating either separately:
\[
 \frac{|w_2|^2}3-\frac8{21}y^2
 \le\frac{\sqrt{1+224p}-1}{42}(p-x^2)
 \le\left(\frac3{112}+\frac23p\right)(p-x^2).                \tag{5}
\]
The quadratic form \((\sqrt s\,y+\sqrt p\,z_*)^2-8y^2/7\) has trace \(-1/7\) and determinant \(-8p/7\); use its larger eigenvalue and then \(\sqrt X\le(X+16)/8\).

## 3. Uniform comparison, including the small-deficit limit

Let \(t=x^2/p\in[0,1]\) and let \(R\) be the last expression in (2) minus \(2\Delta/3\). Substituting (3)–(5), using \(y\le\sqrt{p(1-t)}\) in the mixed area term, gives
\[
 \begin{aligned}
 R/p\le{}&-a-p\left(\frac{77}{150}+\frac{32}9t+\frac{16}{27}t^2
                 -\frac23(1-t)\right)-\frac{2p^2}{3s}\\
 &+\frac83\sqrt{ps\,t(1-t)}+\frac8{21}\sqrt{p/s}\,t\sqrt{1-t},\\
 a={}&\frac{73}{150}-\frac49t-\frac3{112}(1-t).
 \end{aligned}                                                \tag{6}
\]
For clarity, the first correlation contributes at most
\((4/3)[st+p(1-t)+2\sqrt{ps\,t(1-t)}]\) after division by \(p\). The separate term \(-2p^2/(3s)\) comes from \(p/s=p+p^2/s\).

Set \(q=\sqrt{p/s}\), so \(1/s=1+q^2\). Divide (6) by \(s\) and absorb its cubic term by
\[
 \frac8{21}q^3 t\sqrt{1-t}\le\frac23q^4+\frac8{147}q^2t^2(1-t).
\]
This yields \(R/(ps)\le-a+Hq-Bq^2\), where
\[
 H=8\sqrt{1-t}\left(\sqrt t/3+t/21\right),\qquad
 B=a+\frac{77}{150}+\frac{32}9t+\frac{16}{27}t^2
                 -\frac23(1-t)-\frac8{147}t^2(1-t).
\]
To retain a uniform margin, put \(a_*=a-1/58,\ B_*=B-1/58\).
Since \(1/s=1+q^2\), we have
\((R+p/58)/(ps)\le-a_*+Hq-B_*q^2\).
Here \(a_*\ge73/150-4/9-1/58>0\). Using \(2\sqrt t\le1+t\)
gives the following lower bound for \(4a_*B_*-H^2\):
\[
 P=4a_*B_*-64(1-t)\left(\frac t9+\frac{t^2}{441}+\frac{t(1+t)}{63}\right).
\]
With \(u=t-1/2\), direct expansion gives
\[
 P=\frac{447167513}{89723531520}-\frac{5405383}{61387200}u
 +\frac{506328383}{257826240}u^2+\frac{1523044}{8632575}u^3
 -\frac{842}{9261}u^4 .
\]
For \(|u|\le1/2\), the cubic and quartic cost at most
\((0.18/2+0.10/4)u^2\). Hence \(P>0.0049-0.089|u|+1.8u^2>0\).
Thus \(B_*>0\) and the quadratic in \(q\) is strictly negative,
proving \(R<-p/58\).

Finally let \(Q=4\{E(w)-E(2h-w)\}=16\Delta/C>0\).
By fourfold symmetry and (3), \(Q\le4E(w)\le V\le127p/50\).
Combining this with \(Q+p/58<2\Delta/3\) yields
\[
 C>24\left(1+\frac{50}{58\cdot127}\right)=\frac{88992}{3683}.
\]
Area and symmetry fix the remaining disk's radius and center, respectively.
