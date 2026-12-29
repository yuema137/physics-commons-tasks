# Concentration of the canonical density spectrum in the thermodynamic-first limit

**Partial result, not a lower bound on the unrestricted spectral bottom.**
In [the problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090696/)
take any even nonnegative Schwartz potential with strictly positive Fourier
transform, including anisotropic Gaussians. Put \(V=L^3,\ d=n/V=\rho/\lambda\),
\(W=\rho\widehat v,\ t_q=|q|^2/2,\ \Omega_q=\sqrt{t_q^2+2t_qW(q)}\).
Use \(dq_*=(2\pi)^{-3}dq\), \(N_q=\sum_j e^{iqx_j}\) (dot products
implicit), ground vector \(\psi\), energy \(E\), and \(D=H-E\).
For nonzero reciprocal lattice momenta define
\[
 \sigma_q(I)=n^{-1}\|1_I(D)N_q\psi\|^2,\qquad S_q=\sigma_q(\mathbb R).
\]
For every compact \(K\subset\mathbb R^3\setminus\{0\}\),
\[
 \lim_{d\to\infty}\limsup_{n\to\infty,\ L=(n/d)^{1/3}}
 \frac1V\sum_{q\in K}\int (e-\Omega_q)^2\,d\sigma_q(e)=0.       \tag{1}
\]
In particular for any \(\eta>0\) the same averaged mass below
\(\epsilon_{\rm bg}^\rho(q)-\eta\) tends to zero, since the hull is
at most \(\Omega_q\). This is a lower-side exclusion for the density
response, not for every eigenstate. The average cannot see exceptional
momenta of vanishing relative count either.

We use the directional moment estimate in
[Jacob Damböck's submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/5939),
[fixed calculation (M1)](https://github.com/JD-AI-Research-Labs/physics-commons-pc90696/blob/845302bd00e1fa4d6bf8e2cea0fb24c3e8164960/moments.md),
which respects [Chenhao Zhou's anisotropy observation](https://github.com/OpenRSI-Foundation/physics-commons/issues/5545).
The multi-mode upper bounds there and in
[the earlier submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/5685)
do not by themselves give (1). The additional input proved here is
an energy matching argument with bounded density-gradient test fields.

## Shifted energy

Remove the scalar \(\lambda(n^2\widehat v(0)-n\sum_q\widehat v(q))/(2V)\)
from \(H\). The result and its ground energy are denoted by
\[
 \mathcal H_W=T+\tfrac12\sum_{q\ne0}W(q)|N_q/\sqrt n|^2,\qquad
 \mathcal E_W=\inf\operatorname{spec}\mathcal H_W .
\]
We prove, with either inner limsup or liminf,
\[
 \lim_{d\to\infty}\limsup_{n\to\infty}\mathcal E_W/V
       =\int (\Omega_q-t_q)/2\,dq_* .                         \tag{2}
\]
Here and throughout \(L=(n/d)^{1/3}\). For (2) we only require that
\(W\) itself be real, even, Schwartz and strictly positive, so compactly
supported small even smooth variations are allowed. The constant trial
vector gives \(\sum W(q) S_q\le\sum W(q)=O(V)\) with nonzero modes
understood. In particular every fixed compact frequency band has
\(\sum S_q=O(V)\) there, uniformly for large boxes.

## Lower bound by saturated fields

Use the centered empirical distribution
\(X=(\sum_j\delta_{x_j}-d\,dx)/\sqrt d\); its coefficients in the
orthonormal plane waves are \(N_{-q}/\sqrt n\) off zero and zero at zero.
Use ordinary unnormalized spatial \(L^2\) norms and denote ground-state
expectation by \(\mathbb E\). For any fixed bounded compactly supported
Fourier multiplier \(P\), \(\mathbb E\|PX\|_2^2=O(V)\).

Choose finitely many real even smooth multipliers \(C_i\), of disjoint
compact supports away from zero, \(0\le C_i\le1\), and constants \(c_i>0\)
such that
\[
       |q|^2(c_i+c_i^2)\le W(q)\quad\text{on }\operatorname{supp}C_i .
\]
Write \(C_i\) also for convolution by its periodic kernel
\(K_i(x)=V^{-1}\sum_q C_i(q)e^{iqx}\).
Put \(G_i=\nabla C_i X,\ S_M(z)=z(1+|z|^2/M^2)^{-1/2}\) for \(M\ge1\),
and
\[
 B=\sum_i c_i C_i S_M(G_i),\qquad B_j=d^{-1/2} B(x_j).
\]
All constants below may depend on the fixed windows. Completion of
squares in \(\sum_j\|\nabla_j\psi+B_j\psi\|^2\) gives
\[
 2\langle T\rangle\ge
 \mathbb E\sum_j(\operatorname{div}_j B_j-|B_j|^2).
\]
The derivatives of the evaluation points alone give exactly
\[
 d^{-1/2}\sum_j\operatorname{div} B(x_j)
   =-\sum_i c_i\int G_i\cdot S_M(G_i)\ge-\sum_i c_i\|G_i\|_2^2.
\]
Also
\[
 \mathbb E\sum_j|B_j|^2
 \le\sum_i c_i^2\mathbb E\|G_i\|_2^2+O(M^2 V/\sqrt d).
\]
Indeed the Lebesgue integral of \(|B|^2\) satisfies this bound without
error by disjointness and contraction. The discrepancy is
\(d^{-1/2}\langle X,|B|^2\rangle\). Project \(X\) onto the fixed sum
band containing the support of the Fourier series of \(|B|^2\);
use Cauchy–Schwarz and \(\|B\|_\infty\le CM\) by uniform kernel
\(L^1\) bounds (periodization of Schwartz functions).

It remains to differentiate the dependence through the empirical
field. Since \(\partial_{x_j}G_i(y)=-d^{-1/2}\nabla^2 K_i(y-x_j)\),
the contribution for window \(i\) is
\[
 -\frac{c_i}{d}\sum_j\int K_i(x_j-y)
 \operatorname{tr}\!\left[DS_M(G_i(y))\nabla^2 K_i(y-x_j)\right]dy .
\]
Replacing \(DS_M\) by the identity gives
\(c_i\sum_q |q|^2 C_i(q)^2\) exactly. The expected absolute error is
\(O(V/M)\). To see this, use \(\|DS_M(z)-I\|\le C|z|/M\) and majorize
the kernel product by \(J_i=|K_i|^2+|\nabla^2 K_i|^2\).
This has bounded integral by Parseval, bounded Fourier multipliers and
fixed compact frequency support. Hence
\[
 \mathbb E\left\|d^{-1}\sum_j J_i(\cdot-x_j)\right\|_2^2
 =\mathbb E\left\|\int J_i+d^{-1/2}J_i*X\right\|_2^2=O(V)
\]
for \(d\ge1\). Cauchy–Schwarz with \(\mathbb E\|G_i\|_2^2=O(V)\)
proves the error estimate without any third-moment estimate on \(X\).

The negative quadratic terms are paid for by the interaction by
Parseval and the window condition. Thus
\[
 2\mathcal E_W/V\ge V^{-1}\sum_{i,q}c_i|q|^2 C_i(q)^2
                           -O(M^{-1}+M^2/\sqrt d).
\]
Take the thermodynamic lower limit, then \(d\to\infty\) with
\(M=d^{1/8}\). On each compact annulus approximate
\(c(q)=(\sqrt{1+4W(q)/|q|^2}-1)/2\) from below by taking its
infima over small paired opposite grid cubes and using smooth cutoffs
equal to one except near their boundaries. Discard cubes touching the
annulus boundary, and take the omitted relative strip widths to zero.
This gives the integral of \(|q|^2 c(q)=\Omega_q-t_q\) there by
continuity. Exhaust frequency space; \(0\le\Omega-t\le W\).

## Fixed-number upper bound

For completeness we detail the canonical trial. Take a bounded smooth
even real function \(\theta\) supported in a compact annulus. In the
Fock space of nonzero momenta take the product \(\Phi\) over unordered
pairs \(\{p,-p\}\) of
\[
 (\cosh\theta_p)^{-1}\sum_{j\ge0}(-\tanh\theta_p)^j|j,j\rangle .
\]
Only finitely many pairs are active per box. Denote excitation number
by \(\mathcal N\). Project to \(\mathcal N\le n\), normalize, and fill
the zero mode by \(n-\mathcal N\) in each occupation vector. This
defines the trial in the exact \(n\)-body space. Before filling, write
\(\Phi_n\) for the normalized truncation. For a small fixed \(s>0\)
the geometric series gives \(\langle e^{s\mathcal N}\rangle_\Phi
\le e^{C_\theta V}\); thus at all sufficiently large fixed \(d\),
the tail beyond \(n-2\), even weighted by any fixed polynomial in
\(\mathcal N\), is exponentially small in \(n\).
Moreover \(\langle\mathcal N^j\rangle_\Phi=O_j(V^j)\) for fixed
positive integers \(j\) by bounded individual geometric moments.
The kinetic cost per volume is therefore
\(V^{-1}\sum_{p\ne0}t_p\sinh^2\theta_p+o(1)\).

Under the filling identification \(N_q/\sqrt n\), \(q\ne0\), acts as
\[
 a_q^\dagger\sqrt{1-\mathcal N/n}
 +\sqrt{1-\mathcal N/n}\,a_{-q}
 +n^{-1/2}R_q,\qquad
 R_q=\sum_{p\ne0,-q}a_{p+q}^\dagger a_p .
\]
The last term preserves excitation parity and the first two reverse it.
Uniformly in \(q\), the first two terms applied to \(\Phi_n\) differ
from \((a_q^\dagger+a_{-q})\Phi\) by \(O_\theta(d^{-1})+o(1)\) in
norm: use \(1-\sqrt{1-u}\le u\), Cauchy–Schwarz on
\(\langle(\mathcal N+1)^2(1+a_{\pm q}^\dagger a_{\pm q})\rangle
=O(V^2)\), and the tail estimate. The latter vector has norm squared
\(e^{-2\theta_q}\) by summing the geometric series.

Also \(\|R_q\Phi_n\|^2=O_\theta(V)\) uniformly. Indeed \(R_q\)
commutes with the truncation, and in the full product the summands
with source outside the active set vanish. Each remaining vector has
bounded norm by the individual second moments. Two such summands with
sources \(p,p'\) are orthogonal unless \(p'=p\) or \(p'=-p-q\):
the change of occupation imbalance on each opposite pair is recorded
by the signed formal vector \([p+q]-[p]\), with \([-p]=-[p]\)
on independent pair generators. Equality of these vectors gives just
the stated possibilities, including when both endpoints are opposite.
This proves the bound since there are \(O(V)\) active sources.

Consequently, after the two limits the upper bound is
\[
      \int\left[t_q\sinh^2\theta_q+\tfrac12 W(q)e^{-2\theta_q}\right]dq_* .
\]
Choose smooth annular cutoffs between zero and one multiplying
\(\theta_q^*=\tfrac14\log(1+2W(q)/t_q)\), tending to one at each
nonzero \(q\). The integrand decreases along the segment from zero
to the optimizer, so is dominated by \(W/2\); its optimum is
\((\Omega_q-t_q)/2\). This proves (2).

## From energy to the lower side of the response

For every smooth even test \(f\) compactly supported away from zero,
use the ground state at \(W\) as trial at \(W\pm h f\), with \(h>0\)
small enough to preserve positivity. The two difference quotients of
the shifted energies per volume bracket \((2V)^{-1}\sum f(q)S_q\).
Apply (2) at the three fixed weights, then let \(h\downarrow0\).
Differentiation on the compact support gives
\[
 V^{-1}\sum f(q) S_q\longrightarrow\int f(q)t_q/\Omega_q\,dq_*
\]
in the same iterated upper and lower limit sense. The zero-momentum
scalar was removed before taking these differences.

The cited directional moment estimate gives
\(\int e\,d\sigma_q=t_q\) and
\(\int e^2\,d\sigma_q\le t_q\Omega_q+O_K(d^{-1})\) on compact
sets off zero. Thus
\[
 0\le\int(e-\Omega_q)^2d\sigma_q
 \le\Omega_q^2 S_q-t_q\Omega_q+O_K(d^{-1}).
\]
Sum against a nonnegative even smooth cutoff supported off zero
and equal to one on \(K\cup(-K)\), and use the preceding limit with
the cutoff times \(\Omega^2\). The leading terms cancel, proving (1).
No isotropy, thermodynamic factorization or condensation hypothesis
was used. A bound on the density response cannot exclude states
orthogonal to the density vector, so none of the proposed unrestricted
positivity milestones is claimed.
