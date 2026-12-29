# Two local long-time obstructions to Gaussian energy diffusion

This is a partial result for [the fixed tilted-field chain](https://github.com/OpenRSI-Foundation/physics-commons/issues/2183).
Use exactly its infinite-volume dynamics, trace, symmetric energy \(h_j\)
and susceptibility \(\chi=15112481/4000000\). Define the **single-bond**
current and two local autocorrelations by
\[
 J_j=\tfrac75(Y_jZ_{j+1}-Z_jY_{j+1}),\quad
 c(t)=C(0,t),\qquad f(t)=\omega_\infty(\tau_t(J_0)J_0).
\]
In particular \(f\) is not a spatially summed Green-Kubo correlation.

**Necessary conditions.** The limit in the question with \(0<D<\infty\)
implies
\[
 A:=\limsup_{t\to\infty}\sqrt t\,c(t)\ \ge\ \frac{\chi}{2\sqrt{\pi D}},
 \qquad
 B:=\limsup_{t\to\infty}t^{3/2}[-f(t)]\
 \ge\ \frac{\chi\sqrt D}{4\sqrt\pi}.                         \tag{1}
\]
In particular \(AB\ge\chi^2/(8\pi)\). Finite upper bounds on these
two limsups give respectively a lower and an upper bound on the **same**
diffusivity. Even an eventual one-sided estimate \(f(t)\ge-o(t^{-3/2})\)
rules out the proposed limit, regardless of positive spikes. A second
obstruction is \(\int_1^\infty\sqrt t\,[-f(t)]_+\,dt<\infty\).
Neither local correlation is assumed to have a power-law asymptotic.

There is also a frequency-resolved requirement. Let \(\mu_h,\mu_J\)
be the positive spectral measures of \(h_0,J_0\) in the tracial Hilbert
space, with autocorrelation \(\int e^{it\omega}d\mu(\omega)\).
For every bounded open interval \(I\), Gaussian diffusion implies
\[
 \liminf_{\lambda\downarrow0}\frac{\mu_h(\lambda I)}{\sqrt\lambda}
 \ge\frac{\chi}{2\pi\sqrt{2D}}\int_I |x|^{-1/2}dx,\qquad
 \liminf_{\lambda\downarrow0}\frac{\mu_J(\lambda I)}{\lambda^{3/2}}
 \ge\frac{\chi\sqrt D}{2\pi\sqrt2}\int_I |x|^{1/2}dx.          \tag{2}
\]
Simultaneously \(\mu_J([-\lambda,\lambda])=o(\lambda)\).
In particular a continuously differentiable local current density
near zero, with no singular component there, is impossible.

The [Euler limit and current tests of Yu and Qian, §§1–2,6–7](https://github.com/hmyuuu/OP/blob/main/problems/PC-090210-tilted-ising-speed-ballistic-bounds/proof.md)
concern ballistic scaling, the zero-momentum current, and moving-fiber
commutator approximations. [Kuang](https://github.com/fykuang02/PC-90210/blob/v1/README.md)
proves small-wave-number positivity for \(|qt|\le\pi\) and a ballistic
coefficient below \(0.2452\). Here we derive obstructions using only
**fixed local probes** as diagnostics. The issue is that the requested
pointwise scaling neither supplies a local central limit theorem nor
allows differentiating a hydrodynamic prediction twice in time.

## Positive fiber measures

Use the Pauli representation in the cited works. Briefly, translating
each Pauli word by its left endpoint and Fourier transforming that
integer yields fibers with orthonormal trimmed words. The generator
\(A(q)\) is skew-adjoint; the within-length, fixed-endpoint part is a
direct sum of finite skew matrices, and the two endpoint moves and their
reverses are bounded. Locality gives the infinite-volume correlations
before any scaling. With \(a=7/5,\ b=1809/2000\),
\[
 h_q=aX+bZ+(1+e^{-iq})ZZ/2,\quad r(q)=4\sin^2(q/2),\quad
 A(q)h_q=(e^{-iq}-1)J,\quad J=a(YZ-ZY).
\]
This last equality is the Fourier transform of \(\dot h_j=J_{j-1}-J_j\).
Let \(m_q\) be the spectral measure of \(h_q\) for \(-iA(q)\).
It has mass \(\chi_q=\chi-r(q)/4\) and characteristic function
\(S(q,t)\), real and even in time. Consequently
\[
 \mu_h=\int_{-\pi}^{\pi}m_q\,\frac{dq}{2\pi},\qquad
 d\mu_J(\omega)=\int_{-\pi}^{\pi}\frac{\omega^2}{r(q)}
                  dm_q(\omega)\,\frac{dq}{2\pi}.                \tag{3}
\]
The exceptional single fiber \(q=0\) is null here.

Under the proposed limit, for each fixed \(y\ne0\), the measures
\(m_{\sqrt\lambda y}(\lambda\,dx)\) converge weakly to
\[
              \chi\,\frac{D y^2}{\pi(x^2+D^2y^4)}\,dx.
\]
This follows from the characteristic-function continuity theorem,
using evenness and convergence of the masses. In (3) make the same
change \(q=\sqrt\lambda y\), extending integrands by zero outside
the rescaled zone. After dividing by the respective powers of
\(\lambda\), the extra factor for the current is
\(\lambda x^2/r(\sqrt\lambda y)\to x^2/y^2\).
Apply the open-set lower bound (or approximate from below by continuous
compactly supported tests) and Fatou in \(y\). The resulting densities
are exactly
\[
 \frac{\chi}{2\pi^2}\int_{\mathbb R}
 \frac{D(y^2,\ x^2)}{x^2+D^2y^4}\,dy
 =\frac{\chi}{2\pi\sqrt2}
 \left(\frac1{\sqrt{D|x|}},\sqrt{D|x|}\right)
 \quad(x\ne0),
\]
since both \(1/(1+u^4)\) and \(u^2/(1+u^4)\) integrate to
\(\pi/\sqrt2\) on the line. This proves (2).

## The single-cut variance and the Euler scale

Set \(V(t)=\|\int_0^t\tau_u(J_0)du\|_2^2\), with the trace norm
convention \(\|O\|_2^2=\omega_\infty(O^\dagger O)\). Then
\[
 V(t)=2\int_0^t(t-u)f(u)du
 =\int_{-\pi}^{\pi}\frac{2(\chi_q-S(q,t))}{r(q)}\frac{dq}{2\pi}.
                                                               \tag{4}
\]
The second identity follows by integrating the fiber continuity law.
Unconditionally the Euler velocity law \(\nu\) of Yu and Qian gives
\[
                     \lim_{t\to\infty} V(t)/t
                           =\chi\int|v|\,d\nu(v).                \tag{5}
\]
Indeed substitute \(q=y/t\). The integrand after scaling is bounded
by \(\min(\|J\|^2,C/y^2)\) by the integrated continuity law and
\(|S|\le\chi_q\). Use dominated convergence and
\(\int_{\mathbb R}(1-\cos(vy))dy/y^2=\pi|v|\).
Under Gaussian scaling the Euler law must be concentrated at zero:
the spectral variable divided by \(q^2\) is tight as \(q\to0\), so
dividing instead by \(|q|\) gives convergence to zero in probability.
Thus \(V(t)=o(t)\). The spectral formula for \(V(t)\) weights
\(\mu_J\) by \(4\sin^2(t\omega/2)/\omega^2\), at least a positive
constant times \(t^2\) for \(|\omega|\le1/t\). This proves the claimed
little-oh upper bound. A \(C^1\) density would therefore vanish at
zero and have mass \(O(\lambda^2)\), contradicting (2).

On the other hand substitute \(q=y/\sqrt t\) into (4) and use Fatou:
\[
 \liminf V(t)/\sqrt t\ge
 \frac{\chi}{\pi}\int_{\mathbb R}\frac{1-e^{-Dy^2}}{y^2}dy
 =2\chi\sqrt{D/\pi}.                                          \tag{6}
\]
The inequality need not be replaced by equality: the hypotheses do
not give an integrable majorant at small rescaled momentum here.

## Extracting signed tails without differentiating a limit

For the energy put \(U(t)=2\int_0^t(t-u)c(u)du\). In each fiber this
is the squared norm of the time integral of the evolved density,
hence nonnegative before integration over \(q\). Substitute
\(q=y/\sqrt t,\ u=tw\). Dominated convergence in \(w\) and Fatou
in \(y\) yield
\[
 \liminf U(t)/t^{3/2}\ge
 \frac{\chi}{\pi}\int_{\mathbb R}\int_0^1(1-w)e^{-Dy^2w}dw\,dy
 =\frac{4\chi}{3\sqrt{\pi D}} .
\]
An eventual upper bound \(c(u)\le a_0/\sqrt u\) gives limsup at
most \(8a_0/3\), proving the first part of (1).

For the current suppose \(f(t)\ge-b_0t^{-3/2}\) eventually, \(b_0>0\).
By (4), \(V''=2f\), hence \(V'(s)\ge V'(t)-4b_0/\sqrt t\) for
all \(s\ge t\) sufficiently late. Sublinearity from (5) forces
\(V'(t)\le4b_0/\sqrt t\). Integrating gives \(\limsup V(t)/\sqrt t
\le8b_0\); compare with (6). This proves the second part of (1).
More generally, if the weighted negative part in the statement were
integrable, the same argument gives \(V'(t)\le2\int_t^\infty[-f(u)]_+du
=o(t^{-1/2})\), again contradicting (6).

These are necessary conditions for the unaveraged limit, not a proposal
to replace it by a time average. Whether the fixed chain meets them,
and whether it has the requested Gaussian limit, remain open.
