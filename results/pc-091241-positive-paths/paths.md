# A positive-path obstruction for broadband conversion

**Partial result.** In [the plate-count problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091241/), let \(\alpha=\Gamma_\infty\) as in Zhang and Cui (ZC). If the axis settings modulo \(\pi\) lie in any one closed interval of length \(\pi/2\), then
\[
 -T^{-1}\log E < \alpha-10^{-12}+\frac{\log 4}{T}.
\]
The interval may depend on the stack. There is **no count constraint** in this bound. Thicknesses are arbitrary, adjacent expanding lines can be exactly orthogonal, and there is no bound on the length of a thin cluster. The small numerical constant is only for definiteness.

More generally, without any axis restriction, approaching the unrestricted rate requires exponentially strong signed-path cancellation in **every** real frame, at one of two fixed imaginary frequencies specified below. This does not settle the count-only liminf: a path expansion with both signs need not be positive.

## Inputs and relation to prior work

I use [ZC, frozen proof](https://github.com/DelicateNorman/achromatic-plate-count/blob/bbe423a04e613ec564bc125fb73500963980c164/proof.md), §§2–4, 10–11, 16, in particular the identification of the exponent, slit barrier, and \(c^2<3.46\). The high-frequency selection below is their argument with explicit loose constants. Their separated-plate result has lower thickness and overlap bounds. [Submission 12034](https://github.com/OpenRSI-Foundation/physics-commons/issues/12034) allows short thin clusters under bridge conditions. [Titov, submission 12262](https://github.com/OpenRSI-Foundation/physics-commons/issues/12262) gives an unconditional contraction law and a conditional block test. The argument here instead compares positive path sums at different frequencies. For example, alternating sufficiently long equal stretches on exactly perpendicular axes are allowed here even when every fixed-size block partition encounters either a low-gain reversal or orthogonal neighboring dominant lines. Conversely the cone condition does not follow from local separation.

Let \(f(z)=U_{11}(z)\), \(d=\alpha+T^{-1}\log E\ge0\), and write \(u=\Im\Phi\) in the upper half-plane. From ZC, \(W=u+d-T^{-1}\log|f|\) is nonnegative superharmonic there and across the central gap, \(W(0)=d\). For \(0<y\le1/4\),
\[
 u(iy)=\int_0^y\frac{v\sqrt{v^2+c^2}}{\sqrt{v^2+1/4}\sqrt{v^2+9/4}}\,dv
 \le \tfrac43 y^2 .
\]
At \(iy\) the original matrix has conjugate diagonal entries and conjugate off-diagonal entries, with determinant one; thus its Euclidean operator norm is at most \(2|f(iy)|\).

Take \(Y=256\). There is a \(z\) with \(|z-iY|\le Y/4\), \(\eta=\Im z\), such that
\[
 \eta-T^{-1}\log|f(z)|\le D:=5/192+40Yd. \tag{1}
\]
Indeed on the circle of radius \(1/4\) about zero there is a point \(z_0\) of height at least \(1/8\) with \(W(z_0)\le3d\) by the supermean inequality. If \(m\) is the minimum of \(W\) on the boundary of the high disk, compare \(W\) outside this disk in the upper half-plane to
\(m\log|(z+iY)/(z-iY)|/\log 9\).
This harmonic minorant is at most \(m\) on the disk boundary, zero on the real line and tends to zero at infinity. At \(z_0\) the logarithm is at least \(2Y\Im z_0/(Y^2+1/16)>1/(5Y)\) by \(\operatorname{arctanh} v\ge v\). So \(m\le40Yd\).
For \(|z|=r\ge192\),
\[
 \Phi'(z)=\frac{\sqrt{1-c^2/z^2}}{\sqrt{1-1/(4z^2)}\sqrt{1-9/(4z^2)}},
 \qquad |\Phi'-1|\le5/r^2 .
\]
Indeed each square root near 1 differs from 1 by at most \(.51\) times the modulus of the subtracted quantity by rationalization, and the denominator has modulus greater than .99. Integrate radially from infinity, using the real constant term of \(\Phi-z\) from ZC §4. This proves (1) at the minimizer.

## Positive majorant

The expanding lines are represented by \((e^{i\theta},-e^{-i\theta})/\sqrt2\), a real combination with coefficients \((\cos\theta,\sin\theta)\) of the orthonormal vectors at \(0,\pi/2\). Rotate this frame by any \(\beta\). In thickness \(s\) the generator is \(-izG(s)\), with
\[
 G=\begin{pmatrix}a&b\\b&-a\end{pmatrix},\qquad
 a=\cos(2\theta-2\beta),\quad b=\sin(2\theta-2\beta).
\]
Only in this section and below, \(a,b\) denote generator entries, not the band edges. Set \(S=\sum t_j\), \(B=T^{-1}\int_0^S |b|\,ds\). For \(y>0\) let \(V_y\) be the propagator with generator \(yG\) after replacing \(b\) by \(|b|\). With \(v=(1,1)^t/\sqrt2\) put \(F_y=v^tV_yv\). This is the average column sum of a nonnegative matrix. It sums the absolute path weights of the imaginary-frequency evolution, before signed paths are combined.

Two lower bounds hold:
\[
 T^{-1}\log F_y\ge yB,\qquad
 T^{-1}\log F_y\ge y-3D-2(320^3/y)^{1/2} B-3T^{-1}\log 2
 \quad(0<y\le1/4). \tag{2}
\]
For the first, propagate \(v\) to a positive vector \(w(s)\). The derivative of \(\log\sqrt{w_1w_2}\) is \(y|b|(w_1/w_2+w_2/w_1)/2\ge y|b|\). Apply the arithmetic-geometric mean inequality at the exit.

For the second, expand by variation of constants in the off-diagonal entry. A path starts in either coordinate with weight \(1/2\), switching at \(0<s_1<\dots<s_k<S\); use the measure with density \(\prod_j |b(s_j)|\) on this simplex, summed over both starts with their weights and over \(k\ge0\). Call it \(\nu\), including the no-switch atoms. The diagonal integral along the path is \(A=\int_0^S \pm a(s)\,ds\) with the sign determined by the occupied coordinate. Thus \(L=T-A\ge0\), and
\[
 e^{-yT} F_y=\int y^k e^{-yL}\,d\nu,\qquad
 \int q^k\,d\nu=\exp(qBT).
\]
All expansions converge absolutely by the latter simplex identity. At the point in (1), the modulus of the original entry is bounded by the sum of absolute values of the four entries in the rotated frame, hence
\[
 \tfrac12 e^{-DT}\le \tfrac12 e^{-\eta T}|f(z)|
 \le\int |z|^k e^{-\eta L}\,d\nu
 \le (e^{-yT}F_y)^{1/3}\exp\!\left(\tfrac23 (320^3/y)^{1/2}BT\right).
\]
The last step uses \(|z|\le320,\ \eta\ge y/3\) and Hölder with exponents 3 and \(3/2\). This proves (2).

## A two-frequency necessary condition

Suppose \(d+T^{-1}\log4\le10^{-12}\). For **every** frame angle \(\beta\) at least one \(y\in\{10^{-6},1/4\}\) satisfies
\[
 F_y > e^{10^{-12}T}\,\|U(iy)\| . \tag{3}
\]
Indeed if both fail, the norm and barrier estimates give
\[
 T^{-1}\log F_y \le \tfrac43 y^2+d+T^{-1}\log2+10^{-12}.
\]
At \(10^{-6}\), (2) then implies \(B\le(10/3)10^{-6}\). At \(1/4\), the second inequality of (2) gives a lower bound greater than .095, since \(3D<.078126\), \(2\sqrt{4\cdot320^3}<22900\), and \(3\log2/T\le 1.5\cdot10^{-12}\). Yet the upper bound is below .084. This contradiction proves (3).

If the axes are in the stated closed interval, choose its left endpoint as \(\beta\). Now \(b\ge0\) everywhere, so \(V_y\) is the actual transfer in that frame and \(F_y\le\|U(iy)\|\) at both frequencies. This contradicts (3), proving the claimed finite-budget estimate. The argument does not rule out stacks exploiting sign changes, and does not interchange the thickness and count limits.
