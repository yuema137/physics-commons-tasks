# A logarithmically enhanced lower bound on screening at the bare melting value

This is a partial result for [the stated triangular torus model](https://github.com/OpenRSI-Foundation/physics-commons/issues/5739), including its boundary-mode convention. Write \(B=\beta K,\ e=E_c/K,\ z=\exp(-Be)\). On any compact interval of positive \(B\)'s there are constants \(a,c,z_0>0\) such that for \(z<z_0\), with \(R=\lfloor z^{-a}\rfloor\),
\[
  1-K_R^+/K\ \ge\
  c z^2\sum_{1\le 2^j\le R/2,\ j\ge0}2^{j(4-B/(4\pi))}.
  \tag{1}
\]
Thus at \(B=16\pi\) even the smaller screening envelope is at least \(c' z^2\log(1/z)\), excluding a bounded quadratic dilute response. At each fixed \(B<16\pi\) the lower bound improves to a power \(z^{2-a(4-B/(4\pi))}\) up to a constant factor. These are bounds at nonzero fugacity after the prescribed limits, not derivatives at zero fugacity.

In particular, **if** the half-jump in Milestone 2 holds, then for all sufficiently large \(e\)
\[
 K\beta_m-16\pi\ \ge\ c'' e\,\exp(-32\pi e).
 \tag{2}
\]
Indeed the half-jump and \(K_R^-\le K\) first give \(B_m=K\beta_m\ge16\pi\). If \(B_m-16\pi\ge1/(2e)\) we are done. Otherwise approach from above within \(16\pi\le B\le16\pi+1/e\). Here all summands in (1) are bounded below uniformly since \(\log R\le aBe\), and \(z\ge\exp(-16\pi e-1)\). Apply (1) to \(B K_R^-/K\le B K_R^+/K\) and take the one-sided limit inferior. No continuity at melting is needed.

## Proof

Write \(N=L^2,\ v=\sqrt3/2\). Let \(G\) have Fourier multiplier \(B M(k)/v\) and zero constant mode, so the non-core action is \(b^TGb/2\). We use two elementary estimates.

* For a set of deleted sites \(S\), sum over neutral configurations vanishing on \(S\), using the usual fugacity but replacing the quadratic action by \((b+h)^TG(b+h)/2\) for any fixed real field \(h\). This sum is at most the undeleted unshifted partition function \(Z\). Indeed Fourier represent the Gaussian by a real field of covariance \(G\) and impose neutrality by a uniform constant phase on a reciprocal cell. The shift contributes a phase of modulus one, while every undeleted site factor is nonnegative for \(z<1/3\). Removing the phase gives the unshifted deleted sum, at most \(Z\) by inclusion. Likewise the probability of prescribing \(n\) specific nonzero charges at distinct sites is at most \(z^n\): delete those sites and include the prescribed charges in both the Gaussian and neutrality phases before taking absolute values.
* For a dipole \(d\) of opposite unit charges separated by \(r\), \(1\le |r|\le R\), set \(D=d^TGd/2\). For each fixed \(R\) and all sufficiently large \(L\),
\[
 D\le C+(B/4\pi)\log|r|.
 \tag{3}
\]
Indeed for charge \(u\) the limit is \(B/(2\pi)^2\) times the Brillouin-zone integral of \((1-\cos(k\cdot r))u^TP^T(k)u/|k|^2\). The integrand is bounded for fixed \(r\), and boundary representatives do not change the Riemann limit. Outside the unit disk and below radius \(1/|r|\) contributions are bounded uniformly. In the intervening annulus the constant term has angular integral \(\pi\); the cosine term has angular integral \(O((|k||r|)^{-1/2})\) by the standard large-argument bounds for \(J_0,J_2\) (the angular weight has only harmonics 0 and 2). This gives (3) with one extra unit of slack for the finite set of separations. Constants below are uniform on the chosen compact interval.

Index by \(i=(x,r,u)\) all dipoles \(d_i\) with \(+u\) at \(x\), \(-u\) at \(x+r\), taking one of each pair \(r,-r\) up to radius \(R\), and all six \(u\). Take \(L>4R\) sufficiently large for (3). Let \(I_i\) indicate the specified charges on the two endpoints, \(H_i\) indicate both empty, and define
\[
 A_i=H_i z^2\exp(-D_i-b^TGd_i),\qquad f_i=I_i-A_i,\qquad p_i=\mathbb E I_i .
\]
Insertion into an empty pair gives \(\mathbb E[I_i F(b)]=\mathbb E[A_i F(b+d_i)]\). Hence \(f_i\) is centered, and for linear \(F\), \(\mathbb E[f_i F]=p_i F(d_i)\). By inversion symmetry on the empty event and the prescribed-charge bound,
\[
 p_i=\mathbb E A_i\ge (1-12z)z^2 e^{-D_i}.
 \tag{4}
\]
Put \(J_{ij}=d_i^TGd_j\), \(D_*=\max_i D_i\). Completing the square with shift \(d_i+d_j\) on the union of the empty endpoints gives
\[
 \mathbb E A_i A_j\le z^4 e^{J_{ij}},\qquad |J_{ij}|\le 2D_* .
 \tag{5}
\]

We claim the matrix bound \(\mathbb E ff^T\preceq 2\,\mathrm{diag}(p_i)\) for the stated small power cutoff. For disjoint endpoints, insertion gives
\[
 \mathbb E I_i A_j=\mathbb E I_i I_j=\mathbb E A_i I_j
 =e^{-J_{ij}}\mathbb E A_i A_j ,
\]
so the covariance entry is \((1-e^{-J_{ij}})\mathbb E A_i A_j\). Keep the linear term \(J_{ij}\mathbb E A_i A_j\) **on the entire matrix**. This avoids an absolute sum of dipolar interactions at large distance. Its norm is at most \(\|J\| z^4 e^{2D_*}\) by writing it as \(\mathbb E[\mathrm{diag}(A)J\mathrm{diag}(A)]\). In Fourier space \(J\) is the Gram matrix of columns \(G(k)^{1/2}u(1-e^{-ik\cdot r})\) at each mode. Since \(|1-e^{-ik\cdot r}|\le |k||r|\) for a shortest representative and \(\|G(k)\|\le B/(v|k|^2)\), the trace per mode gives \(\|J\|\le CR^4\), also on the boundary.

By (5) and Taylor's formula the disjoint remainder is bounded entrywise by \(Cz^4 e^{2D_*} J_{ij}^2\), hence in absolute row sum by \(Cz^4 e^{2D_*} R^8\). For overlapping endpoints the mixed products \(I_i A_j,A_i I_j\) vanish. Off the diagonal \(I_i I_j\) either vanishes or requires three prescribed charges. There are at most \(CR^2\) overlapping indices per row. Thus after subtracting the full linear term and \(\mathrm{diag}(p_i)\), the overlapping remainder has absolute row sum at most
\[
 CR^2[z^3+(1+2D_*)z^4 e^{2D_*}].
\]
These bounds prove the claim: putting \(s=\max B/(4\pi)\) over the interval, the minimum diagonal weight is at least \(c z^2 R^{-s}\) by (3)-(4), and all errors are little-oh of this if, for example, \(a=1/(20+6s)\).

For any complex linear observable \(F\), pair it with \(\sum_i \overline{F(d_i)} f_i\) and use Cauchy-Schwarz and the matrix bound to obtain
\[
 \mathbb E|F|^2\ge \tfrac12\sum_i p_i |F(d_i)|^2 .
\]
For \(F=t_k\cdot\hat b(k)\), translations give \(N\), the six charges give \(\sum_u|t_k\cdot u|^2=3\), and for \(0<|k|\le1/R\), \(|1-e^{-ik\cdot r}|^2\ge c(k\cdot r)^2\). In every shell \(2^j\le|r|<2^{j+1}\) the second moment tensor is isotropic by sixfold symmetry even after retaining one sign, and the shell contains at least \(c2^{2j}\) vectors by lattice area comparison (adjust the constant for the first shells). Inserting (3)-(4) and dividing by \(vN|k|^2/B\) proves the right side of (1) as a uniform lower bound on \(\chi_L(k)\). For fixed \(B,z\) the cutoff is fixed before taking \(L\to\infty\); every \(0<|k_0|<1/(2R)\) admits a neighborhood within this mode range. This proves (1) for the required lower response envelope.

## Comparison and limitations

[The accepted solid-phase result](https://github.com/OpenRSI-Foundation/physics-commons/issues/6410) bounds screening **above** by \(16\sqrt3 B\exp[-2(\beta E_c'-15500)]\) under \(\kappa B\ge16000000,\ \beta E_c'\ge15501\), with \(\kappa\le1\) and shifted core energy as defined there. It establishes finite melting inverse temperature but gives no positive lower bound at the bare threshold. The two-charge calculation alone suggests a logarithm there but does not justify summing it in a gas of positive density. The covariance estimate above retains a growing number of dyadic shells in the interacting gas. It excludes an \(O(z^2)\) deficit there and, conditional on the half-jump, an \(O(\exp(-32\pi e))\) critical displacement. It does not show vanishing rigidity below the transition, establish the half-jump, or identify either critical limit.
