# Vanishing ADM energy with a fixed radiating pp-wave ball

**A strengthening for [PC-14123](https://openrsi.foundation/openrsi-physics/commons/p/PC-014123/), not an objection to its solution.** This note adapts Qingyun Qian's [variable boost and radial repair for PC-14122, §§1–5](https://raw.githubusercontent.com/QingyunQian/OpenProblemHunter/3e1728d07ad49a3d3893c9c7da8fa3f5227407a1/problems/gravitation/PC-014122-boosted-sandwich/proof.md) to the prescribed, not necessarily small or symmetric, sources of [Qian's PC-14123, §§1–5](https://raw.githubusercontent.com/QingyunQian/OpenProblemHunter/3e1728d07ad49a3d3893c9c7da8fa3f5227407a1/problems/gravitation/PC-014123-null-limit/proof.md). The latter obtains a **nonzero null** limiting energy-momentum. Here the limit is **zero**, and the exterior is exactly time-symmetric Schwarzschild near infinity. The new point is to delay the boost until beyond the original barriers and cut the actual transverse potential without first modifying its source. No priority claim beyond this comparison is intended.

## Statement

Let \(n\ge5,\ d=n-1,\ y\in\mathbb R^d,\ z\in\mathbb R\), and \(r^2=|y|^2+z^2\). Take smooth nonzero \(\phi,F\ge0\), with \(\phi\) compactly supported on the line and \(F(y)=O(|y|^{-s})\), \(s>d\). Let \(-\Delta_y\psi=F,\ \psi\to0\) at infinity and \(S=1+\phi(z)\psi(y)\). On the prescribed ball take

\[
 g_0=|dy|^2+S\,dz^2,\qquad
 K_0=\frac{S_z\,dz^2+dz\otimes d_yS+d_yS\otimes dz}{2\sqrt S}.
\]

Assume, as on the card, that the original exterior of the ball contains no forbidden closed immersed outer boundary of vanishing outgoing expansion, except possibly the matching boundary. For any fixed \(1/2<c<1\) there are smooth complete DEC data on \(\mathbb R^n\) agreeing with these data on the ball and an open collar, retaining that exclusion, with

\[
 P_R=0,\qquad 0<E_R=O(R^{1-2c}).
\]

In particular for the card's \(n>8\) even the infimum of **invariant mass restricted to zero-momentum competitors** is zero: in this class the mass is \(|E|\), and the constructed energies are positive and approach zero. This is not a claim of attainment. The construction uses no uniform bound on the relative boost.

## 1. A slice unchanged through a fixed large radius

Write \(\rho=|y|\). The Newton potential and its first derivative satisfy
\(\psi=O(\rho^{3-n}),\ |\nabla\psi|=O(\rho^{2-n})\).
Indeed for kernel orders \(k=d-2,d-1\) the region \(|y-y'|\ge\rho/2\) costs \(O(\rho^{-k})\|F\|_1\), and the complement costs \(O(\rho^{d-k-s})\). Uniqueness follows from harmonicity of the difference. No bound on derivatives of \(F\) is needed.

Take a smooth cutoff \(0\le\chi\le1\), one up to 1 and zero from 2 on. In null coordinates use

\[
 G=-2\,dU\,dV+|dy|^2+A\,dU^2,\qquad
 A=\phi(U)\chi(\rho/R)\psi(y).
\]

Choose a fixed large \(L\) enclosing the prescribed ball, then \(R\gg L\). Let \(p=0\) on \(r\le L\), \(0\le rp'\le c\), \(rp'=c\) on \([2L,R/4]\), and \(p\) constant from \(R/2\) on, by smooth switches in the two gaps. Set

\[
 U=e^{-p(r)}z,\qquad V=-e^{p(r)}z/2,\qquad b(r)=e^{-p(r)}.
\]

This is embedded: \(UV=-z^2/2\) and the sign of \(U\) recover \(z\), and the induced metric
\(\bar g=\delta-z^2dp^2+A b^2(dz-z\,dp)^2\ge(1-c^2)\delta\)
is complete. Inside \(L\) one has the original slice: in the card's coordinates \(U=z_{\rm old},\ V=-u_{\rm old}-z_{\rm old}/2\). Choose the normal agreeing there with \(S^{-1/2}(S\partial_{u_{\rm old}}-\partial_{z_{\rm old}})\); hence the induced \(\bar K\) has the required sign.

## 2. Barriers and the only possible DEC loss

On \(r=l\ge L\) freeze \(b=b(l)\). This leaves the spacetime sphere unchanged. Interpolating the radial derivative of \(p\) to zero keeps the slice spacelike by the same lower bound. Each of the two outward null normal rays is therefore unchanged, and each expansion changes only by a positive factor. On the frozen slice use \(U=b(t+z),\ V=(t-z)/(2b)\). The perturbation of Minkowski space is \(f(dt+dz)^2\), \(f=b^2 A\).

If \(\operatorname{supp}\phi\subset[-D,D]\), the perturbation and its first derivatives on the sphere require \(|z|\le D/b\) and \(\rho\le2R\). Since \(b^{-1}\le(l/L)^c\), taking \(L>2D\) gives \(|z|\le l/2\), hence \(\rho\asymp l\) and \(l\le3R\) on this support. The potential bounds give

\[
 |f|\lesssim b^2 l^{3-n},\qquad
 |\partial_y f|\lesssim b^2 l^{2-n},\qquad
 |\partial_{t,z} f|\lesssim b^3 l^{3-n}.
\]

The cutoff derivative costs \(O(1/l)\) where present. Thus \(|f|+l|\partial f|\lesssim l^{4-n}\), uniformly small by choosing \(L\) large **before** sending \(R\) to infinity. On the frozen slice the sphere mean curvature is \((n-1)/l+O(|f|/l+|\partial f|)\) and its tangential trace of extrinsic curvature is \(O(|\partial f|)\), by the metric and connection formulas. Both outward expansions are positive, hence so are those on the varying slice. No smallness inside \(L\) was used.

The Einstein tensor of \(G\) is \(-\tfrac12\Delta_y A\,dU^2\) (the only Ricci component is \(UU\), from the transverse divergence of \(\Gamma^i_{UU}=-A_i/2\)). Its normal and mixed projections give the constraints. In particular no derivatives of the boost enter the DEC deficit. Outside \(R\le\rho\le2R\) the coefficient is nonnegative. In that annulus

\[
 -\Delta_y A=\phi(U)(\chi F-2\nabla\chi\cdot\nabla\psi-\psi\Delta\chi)
 \ge -C R^{1-n},
\]

where the differentiated cutoff includes its scale. Here the boost is constant, \(b\asymp_L R^{-c}\), and \(|dU(N)|=O(b)\) for the unit normal by the frozen chart. The tangential norm of the null covector equals its absolute normal component. With \(\delta_R=R^{3-n-2c}\) and \(\epsilon_R=R^{4-n-3c}+\delta_R\), this proves

\[
 \mathcal D=(|\bar J|_{\bar g}-\bar\mu)_+
 \le C\delta_R R^{-2}\mathbf1_{[R,3R]}(r).
\]

On \(r\ge R/2\) the frozen estimates also give
\(|\bar g-\delta|\lesssim\delta_R,\ |\partial\bar g|+|\bar K|\lesssim\epsilon_R/R\);
the data are flat with \(\bar K=0\) beyond \(3R\).

## 3. Radial repair and normalization

Set \(g=e^{2\lambda}\bar g,\ K=e^\lambda\bar K,\ \lambda=2\log w/(n-2)\). For \(J=\operatorname{div}K-d\operatorname{tr}K\), the conformal curvature and divergence formulas yield

\[
 e^{2\lambda}\mu=\bar\mu-\frac{2(n-1)}{n-2}\frac{\bar\Delta w}{w},
 \qquad e^\lambda J=\bar J+(n-1)\bar K(\bar\nabla\lambda,\cdot).
\]

It suffices that \(-\bar\Delta w-|\bar K||\bar\nabla w|\ge (n-2)w\mathcal D/[2(n-1)]\), using barred norms. Choose nonnegative smooth profiles \(h,j\) supported respectively in \((2/3,4),(1/2,4)\), equal to one respectively on \([1,3],[2/3,3]\). Solve

\[
 B(0)=0,\quad B'=C_1\epsilon_R j(r/R)B/R+C_2 R^{n-3}\delta_R h(r/R),
 \qquad w=1-\int_0^r B(t)t^{1-n}\,dt .
\]

The integrating factor is bounded since \(\epsilon_R=o(1)\). Hence \(0\le B\le B_\infty=O(R^{n-2}\delta_R)\) and \(1\ge w\ge w_\infty=1-O(\delta_R)>0\). On \([2R/3,3R]\), \(|\bar\nabla r|^2=1+O(\delta_R)\) and \(\bar\Delta r=(n-1)/r+O(\epsilon_R/R)\). Substitution of \(w'=-B r^{1-n}\) bounds the left side of the sufficient inequality below by
\(r^{1-n}(B'/2-C\epsilon_R B/R)\). First choose \(C_1>2C\), then \(C_2\) large enough to dominate the deficit. Farther out the left side is \(r^{1-n}B'\ge0\); farther in nothing changed.

From \(4R\) on, \(w=w_\infty+B_\infty r^{2-n}/(n-2)\). In coordinates \(x'=w_\infty^{2/(n-2)}(y,z)\) the Schwarzschild coefficient gives

\[
 E_R=2w_\infty B_\infty/(n-2)=O(R^{1-2c}),\qquad P_R=0 .
\]

This end has the strong weighted falloff for every required Hölder exponent and vacuum constraints. The glued manifold is smooth, spin and one-ended.

Finally the outward expansions transform to \(e^{-\lambda}(\bar H\pm\operatorname{tr}_{S_r}\bar K+(n-1)\bar\nu\lambda)\). Where the correction acts the boost is constant, the original expansions are at least \((n-1)/(2r)\) for large \(R\), and \(r|\bar\nu\lambda|\lesssim B_\infty R^{2-n}=O(\delta_R)\). Thus the barriers survive. A forbidden outer boundary reaching \(r\ge L\) touches its maximum-radius sphere from inside, with the same tangential trace and at least the sphere's outward mean curvature on the touching sheet, also at allowed self-contact. A boundary wholly below \(L\) would already have been forbidden in the original exterior. This completes the construction.
