# The null strip in Einstein–Gauss–Bonnet gravity: a slope test for concavity

**Partial result for [Xiao Huang's question](https://github.com/OpenRSI-Foundation/physics-commons/issues/7742).** On the regular connected classical Einstein–Gauss–Bonnet (GB) strip branch specified below, the known bound \(|G'|\le1\) already implies strict concavity in the open interval. In fact both tests select exactly
\[
             \lambda_{\rm GB}\le 5/36
\]
within that branch. Thus this whole non-Einstein family cannot give a nonconcave leading kernel compatible with the stated modular bound. In bulk dimension six, for example, the interval \((5/36,39/256]\) passes the usual tensor energy-flux upper test but fails the null-strip test.

This is a conditional statement about the leading classical kernel, not a claim that the finite-coupling bulk actions have unitary twist-gap UV completions. It uses neither a small-coupling truncation of the entropy surface nor a free-field comparison.

**Baseline and scope.** [Bousso, Casini, Fisher and Maldacena (BCFM), Sections 3–4](https://arxiv.org/abs/1406.4545) give the general slope bound and the Einstein strip. [Fliss and Rolph, Section 3.2](https://arxiv.org/abs/2510.26247v2) discuss the conjecture. [Haoyu Sun's submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/8475) examines abstract kernel tests and the Einstein family; I do not use its claims about determining a kernel from stress correlators. The distinction here is that the GB field and surface equations constrain the whole shape, making the slope test sufficient even though it is insufficient for abstract functions.

## Bulk assumptions

Take boundary dimension \(d\ge4\), bulk dimension \(D=d+1\), and action density in units of \(1/(16\pi G_N)\)
\[
 R+d(d-1)/L^2+
 \frac{\lambda L^2}{(d-2)(d-3)}
 (R_{abcd}R^{abcd}-4R_{ab}R^{ab}+R^2).
\]
Use the Einstein-connected AdS radius \(\ell=L/\sqrt{f_\infty}\), \(1-f_\infty+\lambda f_\infty^2=0\), and write
\[
 a=2\lambda f_\infty=1-\sqrt{1-4\lambda},\qquad -1/2<a<1 .
\]
Assume the smooth connected translation-invariant vacuum strip saddle with one turning point computes the entropy and that the stress response is given by the classical Jacobson–Myers prescription. Assume the leading null first-law coefficient is computed by taking the null limit of this response. If applying the exclusion to a sequence of exact CFTs, require convergence of their normalized null kernels to this leading answer (distributional convergence on the interior suffices). This last assumption matters if the null and classical limits do not commute.

The normalizations used here are [Buchel et al., (2.1), (2.5), (3.11)](https://arxiv.org/abs/0911.4257) and the intrinsic Lovelock entropy with its boundary term [Hung, Myers and Smolkin, (2.11), (4.5)](https://arxiv.org/abs/1101.5813). In particular the entropy density in units of \(1/(4G_N)\) is \(\sqrt\gamma[1+2\lambda L^2\mathcal R_\gamma/((d-2)(d-3))]\), with the Dirichlet boundary completion. In flat-boundary Fefferman–Graham gauge the normalizable graviton coefficient \(z^d h_{\mu\nu}\) inside the AdS conformal factor gives
\[
 \delta\langle T_{\mu\nu}\rangle=
 \frac{d\ell^{d-1}}{16\pi G_N}(1-a)h_{\mu\nu}.
\]
This is the Einstein linear response multiplied by the quadratic graviton action factor \(1-2\lambda f_\infty\) in (3.11); equivalently one can fix the overall normalization below solely by \(G'(0)=1\).

## Strip first integral and response

Let \(X\in[0,w]\) be proper spatial distance along the boundary strip, boosted so \(x^+=X/w,\ x^-=-wX\). At the vacuum surface let \(z=z(X)\) and use a longitudinal metric insertion \(H\) so the induced line element is
\[
 \frac{\ell^2}{z^2}\left[A\,dX^2+d\vec y^{\,2}\right],\qquad
 A=1+z'^2+H .
\]
For the transverse integral of the linear response it suffices to compute at zero transverse momentum: all terms with transverse derivatives integrate to zero on decaying perturbations, by translation invariance. In proper surface distance \(d\xi=\ell\sqrt A\,dX/z\), the transverse warp exponent \(B=\log(\ell/z)\) has \(\dot B=-z'/(\ell\sqrt A)\). With \(p=d-2\), \(\mathcal R=-2p\ddot B-p(p+1)\dot B^2\). Integrating with weight \(e^{pB}\), the boundary completion cancels the total derivative and leaves \(p(p-1)\dot B^2\). The reduced entropy integrand, stripping off \(\ell^{d-1}/(4G_N)\), is therefore
\[
                  \mathcal L=z^{1-d}(\sqrt A+a z'^2/\sqrt A).
\]
Use \(H=0\) for the saddle and denote \(z_*=\max z,\ u=z/z_*,\ v=z'/\sqrt{1+z'^2}\) on the rising half. The same expression controls both the conserved quantity and the insertion:
\[
 \mathcal L-z'\mathcal L_{z'}=2\mathcal L_H
   =z^{1-d}\sqrt{1-v^2}(1-a v^2)=z_*^{1-d}.
\]
These equalities are at \(H=0\). In particular
\[
 u^{d-1}=\sqrt{1-v^2}(1-a v^2),\qquad
 s=X/w=\frac{z_*}{w}\int_0^u\frac{\sqrt{1-v(t)^2}}{v(t)}\,dt .
\]
Here \(v(t)\) means the solution at depth fraction \(t\). The derivative of the right side of the first equation with respect to \(v\) is \(-v(1+2a-3av^2)/\sqrt{1-v^2}\), strictly negative for \(0<v<1\) in the specified coupling range. Thus \(v\) falls from 1 to 0. The second equation with \(s(1)=1/2\) fixes \(z_*/w\); the integrand is of order \(u^{d-1}\) at zero and \((1-u)^{-1/2}\) at one. This also explains the regular-turn restriction on negative coupling.

The first variation at fixed anchors needs only the explicit insertion, by extremality (one can anchor at a fixed radial cutoff and then remove it). For smooth normalizable graviton packets the leading insertion is \(H=z^d h_{++}(s,0,\vec y)/w^2\). Indeed the boosted longitudinal tangent has components \((1/w,-w)\); terms without the two plus enhancements are down by at least \(w^2\) after integration, as are the shift \(x^-=-w^2s\) and the next \(z^{d+2}\) term. For the transverse components this power counting can also be seen by varying the intrinsic action before reduction: its metric variation after boundary completion is proportional to \(\gamma^{ij}/2\) minus the intrinsic Einstein tensor times the curvature coupling. The mixed-index curvature is bounded independently of \(w\) since \(\dot B=-v/\ell\) and \(\ddot B\) is bounded by the first integral. Hence a relative transverse insertion \(O(z^d)\) costs at most a constant times \(\int_0^w z\sqrt{1+z'^2}\,dX=O(w^2)\). Mixed terms vanish by symmetry. Normalizable variations in the cutoff boundary metric vanish in the limit (relative order \(z^d\) against area order \(z^{2-d}\) at fixed \(w\)).

Using \(2\mathcal L_H=z_*^{1-d}\), the surviving first variation is
\[
 \frac{\ell^{d-1}}{8G_N}\frac{z_*}{w}
 \int d^{d-2}y\int_0^1 ds\,u(s)^d h_{++}(s,0,\vec y).
\]
By the entanglement first law and the stress normalization this gives
\[
                 G(s)=\frac{z_*}{d w(1-a)}u(s)^d ,
\]
reflected about the midpoint. This extracts the full smearing function, not just its integral for a homogeneous excitation. For example the zero-transverse-momentum stress response can be tested at arbitrary nonzero null Fourier frequency using timelike normalizable linearized gravitons: choose the other null covector component with the same sign, and a transverse-traceless polarization with nonzero \(++\) component (in the momentum rest frame take opposite spatial diagonal entries along the strip and one transverse direction, then boost). Smooth packets localize these tests. The Fourier transform of a compactly supported kernel is determined by these frequencies.

## Sign and physical implication

On the first half one obtains
\[
 G'=\frac{v(1-a v^2)}{1-a},\qquad
 G''=-\frac{(d-1)w}{z_*}
 \frac{u^{d-2}(1-3av^2)}{(1-a)(1+2a-3av^2)} .
\]
The curvature has a finite negative limit at the midpoint; the reflected formula gives the other half. The endpoint slope is one, and \(a=0\) gives the BCFM Einstein formula. For \(a\le1/3\) the curvature is strictly negative in the interior, including at the threshold. For \(a>1/3\) it is positive near the left edge, so \(G'>1\) on an open interval. This violates the already proved BCFM slope constraint, even as a distributional test against a nonnegative smooth bump supported there. Equivalently two fixed interior points have secant slope larger than one; no uniformly small kernel correction can restore the bound at fixed such coupling. Thus this formal sign reversal is **not** a CFT counterexample. Since \(\lambda=a(2-a)/4\), the threshold is \(5/36\).

For comparison the tensor energy-flux bound in Buchel et al. (3.45) is
\[
 \lambda\le\frac{(D-3)(D-4)(D^2-3D+8)}{4(D^2-5D+10)^2}.
\]
It is \(9/100\) at \(D=5\) and \(39/256>5/36\) at \(D=6\). Thus just checking that collider bound would leave spurious candidate counterexamples. This comparison is not a statement of sufficiency of collider bounds, nor a claim of a stronger bound than all high-energy consistency tests. Other higher-curvature terms, finite-order EFT data without a controlled null limit, subleading quantum corrections to concavity, and the general interacting CFT problem remain open here.
