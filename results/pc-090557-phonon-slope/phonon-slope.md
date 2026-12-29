# The four-phonon initial slope on growing microscopic windows

Use exactly the Hamiltonian, Fourier convention, Gaussian preparation
and midpoint observable of [PC-90557](https://github.com/OpenRSI-Foundation/physics-commons/issues/4116).
Write \(\varepsilon=\lambda^2,\ W=a^2,\ v=\nabla\omega/(2\pi)\).
For every fixed \(0<\alpha<1\) and any \(m_\lambda\to\infty\)
with \(m_\lambda\le\lambda^{-\alpha}\), I obtain
\[
 \sup_{m_\lambda\le t\le\lambda^{-\alpha}}
 \left|
 \frac{\langle J,W_\varepsilon(\varepsilon t)-W_\varepsilon(0)\rangle}
      {\varepsilon t}
 -\int \big[W v\cdot\nabla_r J+J\mathcal C_4(W)\big]\,dr\,dk
 \right|\longrightarrow0 .                                          \tag{1}
\]
Here \(\mathcal C_4\) is the full operator in the question, including
the coefficient \(9\pi/4\). In (1) the numerator uses the **actual
nonlinear flow**, not the second derivative in coupling of a truncated
flow. No parity of \(W\) in momentum is imposed.

[Spohn, Section 8](https://arxiv.org/abs/math-ph/0505025) gives the
formal four-wave calculation. [Qian and Yu, PCR-4848](https://github.com/OpenRSI-Foundation/physics-commons/issues/4848)
give a full kinetic-window reduction with an unevaluated Wick-subtracted
correlation and an \(O(\lambda)\) error. That error exceeds the
signal in (1). Here the gain is identification of the first collisional
change, with a smaller error than the change itself. The cost is that
\(\varepsilon t\) still tends to zero. This does not prove convergence
on a fixed positive interval.

## 1. Fixed-order expansions and their errors

Take real \(J\) first. Write \(\Omega=\omega(D)\) and use
\[
 \psi(t)=e^{-it\Omega}\psi(0)
  -\frac{i\lambda}{\sqrt2}\int_0^t
        e^{-i(t-s)\Omega}\Omega^{-1/2}q(s)^3\,ds,\qquad
 q=\Omega^{-1/2}(\psi+\bar\psi)/\sqrt2 .
\]
Let \(\psi_j,q_j\) be the coefficients of \(\lambda^j\) obtained
by formal substitution without varying the initial covariance.
All estimates for coefficients are uniform in \(\varepsilon\);
constants can depend on their fixed orders. We detail why a high
but **fixed** truncation suffices.

Represent \(\psi(0)=A_\varepsilon Z\) with proper unit complex white
noise. With \(\widehat a\) the spatial Fourier transform in the
\(2\pi\) convention, one input plane wave of frequency \(k\) gives
at \(x\)
\[
 \int_{\mathbb R^3}\widehat a(\eta,k+\varepsilon\eta/2)
          e^{2\pi i(k+\varepsilon\eta)\cdot x}\,d\eta .               \tag{2}
\]
This follows by summing the midpoint kernel over the displacement.
Thus each leaf of an iterated integral carries (2) integrated
against Fourier white noise \(dZ(k)\), or its conjugate. At each
vertex frequencies add with their signs, and propagators are bounded
multipliers at these frequencies. The \(j\)-th coefficient has
\(2j+1\) leaves and \(j\) time integrations. In its second moment
each Gaussian pairing simply identifies two base frequencies
of opposite signs; all \(\eta\)'s still have integrable rapidly
decreasing weights. Consequently
\[
 \sup_x\|(\psi_j,q_j)_x(t)\|_{L^p(\mathbb P)}\le C_{j,p}(1+t)^j
                                                                    \tag{3}
\]
for every fixed finite \(p\), by pairing even moments. The same
holds for a time derivative by the equation, or for any fixed smooth
Fourier multiplier on the output. These computations can equally be
made by first using the absolutely summable spatial kernels at fixed
times and inserting the covariance integrals in the finite Wick
sums; no diagonal evaluation of a random distribution is required.

Also, for \(p\ge2\),
\[
 \|(\psi_j,q_j)(t)\|_{L^p(\mathbb P;\ell^2)}
                       \le C_{j,p}\varepsilon^{-3/2}(1+t)^j .       \tag{4}
\]
For order zero use the Hilbert–Schmidt bound on \(A_\varepsilon\)
from summable displacement coefficients and the number of midpoints,
and Gaussian moments. Inductively in a product of three coefficients,
use (3) on two and sum the pointwise squared \(L^2\) norms of the
third, applying Hölder and the fixed-degree Gaussian polynomial
inequality \(\|P\|_p\le C_{p,\deg P}\|P\|_2\) at each site
(Gaussian hypercontractivity). Minkowski for the squared norm
and the bounded \(\ell^2\) propagators then give (4). This also
works for time derivatives.

Let \(P_n=\sum_{j=0}^n\lambda^j\psi_j\), with real displacement
\(Q_n\), and \(T=\lambda^{-\alpha}\). The time integral of the
\(\ell^2\) norm of the residual in the differential equation for
\(P_n\) on \([0,t]\), \(1\le t\le T\), has \(L^p\) norm at most
\[
                 C_{n,p}\varepsilon^{-3/2}(\lambda(1+t))^{n+1}.
                                                                    \tag{5}
\]
Indeed only cubic terms of total coupling order \(n+1\) through
\(3n+1\) remain, and the preceding product estimate applies.
Choose \(0<2\delta<1-\alpha\) and \(n\) so large that
\((1-\alpha)(n+1)>6\). Outside an event of probability
\(O_M(\lambda^M)\) for every fixed \(M\), the integrated residual
up to \(T\) is below \(1/10\) and
\(\sup_{[0,T]}\|Q_n\|_\infty\le\lambda^{-\delta}\).
For the latter statement, the pointwise \(L^p\) norms of \(Q_n\)
and its time derivative are uniformly bounded; the sum over sites
of their \(p\)-th moments is \(O_{n,p}(\varepsilon^{-3})\) by
hypercontractivity, (3) and (4). Use the one-dimensional Sobolev
bound on unit time intervals (extend to \(T+1\)), sum, and take
\(p\) arbitrarily large. For the residual use (5).

Until \(\|\psi-P_n\|_2=1\), the displacement error is bounded
in supremum norm by a constant, so the difference of cubic forces
including coupling costs at most \(C\lambda^{1-2\delta}\|\psi-P_n\|_2\)
in \(\ell^2\). Unitary propagation and Gronwall give at most twice
the integrated residual, closing the bootstrap since
\(\lambda^{1-2\delta}T=o(1)\). On the exceptional event use Hölder:
the exact solution has \(\sup_t\|\psi(t)\|_2\) bounded in every
fixed \(L^p\) by \(C_p\varepsilon^{-3/2}\) by coercivity and energy
conservation (initial quartic sum bounded in moments by the same
product argument). The flow is global by local Lipschitz continuity
on \(\ell^2\) and this energy bound.

The test operator is uniformly bounded by the summable displacement
estimate. Hence by (4)–(5), in the normalized expected quadratic
observable we may keep precisely the coefficients through \(n\),
with error \(O((\lambda(1+t))^{n+1})+O_M(\lambda^M)\);
the omitted cross products of \(P_n\) obey the same bound.
This is \(o(\varepsilon t)\) uniformly for \(1\le t\le T\).

## 2. Freezing only the positive orders

For each \(j\ge1\) fixed, its observable coefficient equals the
integral in \(r\) of the homogeneous coefficient at spectrum
\(W(r,\cdot)\) and diagonal test \(J(r,\cdot)\), with error
\[
                            O_j(\varepsilon(1+t)^{j+1}).             \tag{6}
\]
To see this, put \(d=x-y\) in the pairing. The displacement
coefficients \(J_d(r)=\int e^{2\pi i k\cdot d}J(r,k)\,dk\)
decay rapidly with all spatial derivatives. Replace the midpoint
by \(\varepsilon x\), costing \(O(\varepsilon(1+t)^j)\) by (3)
and summing the first displacement moment (the normalized lattice
sums of translates of compact envelopes are bounded). In a paired
tree retain the factors \(e^{\pm2\pi i\eta\cdot\varepsilon x}\)
from (2); the base phases at \(x\) cancel. Drop the shifts
\(\varepsilon\eta\) everywhere else, including in the phase at
displacement \(-d\). By smoothness each replacement costs at most
\(C_j\varepsilon(1+t+|d|)\sum|\eta|\) times rapidly decaying
envelopes, before time integration. Integrating the retained
factors now gives one \(a(\varepsilon x,k)\) per leaf, i.e. \(W\)
per pair. The remaining lattice sum differs from its integral by
\(O_j(\varepsilon(1+t)^j)\) by first spatial derivatives. This
proves (6). After multiplication by \(\lambda^j/(\varepsilon t)\)
these errors are \(O_j((\lambda t)^j)\) for \(t\ge1\).

At order zero keep the time phases: at the common base frequency
the two shifts give, to first order in the dispersion, exactly
the translation \(r\mapsto r-\varepsilon t v(k)\) in both symbols
in (2). The Taylor remainder in the phases is bounded by
\(C t\varepsilon^2\sum|\eta|^2\). The other replacements as
above cost \(O(\varepsilon)\), including the Riemann sum. Thus
the free pairing is
\(\int J(r,k)W(r-\varepsilon t v(k),k)\,dr\,dk+
O(\varepsilon+t\varepsilon^2)\). Subtracting its initial value
and dividing by \(\varepsilon t\) gives the transport term of
(1) with error \(O(1/t+\varepsilon+\varepsilon t)\).

## 3. A frequency density estimate

We need bounded density of the energy mismatch of four modes with
their signed momentum sum zero, for any signs. Here and below the
delta in momentum is periodic Haar delta. For smooth one-mode
weights \(b\), uniformly in lattice position \(x\),
\[
 \left|\int b(k)e^{2\pi i x\cdot k-is\omega(k)}\,dk\right|
                       \le C_b(1+|s|)^{-5/6}.                      \tag{7}
\]
This weaker-than-sharp estimate is included to fix the mass
convention (compare [Cuenin–Ikromov](https://arxiv.org/abs/2011.12076)).
In angle variables \(\theta=2\pi k\), the Hessian is
\(\operatorname{diag}(\cos\theta_j)/\omega-
(\sin\theta_i\sin\theta_j)_{ij}/\omega^3\).
It has rank at least two unless all three cosines vanish: if
one or two vanish use a minor with one vanishing and one nonvanishing
cosine; if none vanish use the rank-one perturbation bound.
Thus away from those finitely many points two-variable stationary
phase gives \(O(|s|^{-1})\) locally uniformly in the linear tilt.
At an exceptional point the sine vector gives a nondegenerate
direction, and in its orthogonal plane the direction with components
\((1,1,-2)_j\sin\theta_j\) has nonzero third derivative, since
the signed sum of cubes is nonzero. Eliminate the nondegenerate
direction by one-variable stationary phase. The reduced third
derivative in the indicated direction at the central stationary
tilt is unchanged because the mixed second derivative is zero.
It stays separated from zero locally, so third-order van der Corput
adds \(1/3\) to the decay exponent \(1/2\). In both applications
one takes small smooth patches: for projected tilts near the
central gradient the implicit stationary point exists on a larger
patch with uniform smooth amplitude bounds and stationary phase
remainder \(O(|s|^{-1})\) or better; outside that tilt neighborhood
integrate by parts in the eliminated variables. Unevaluated linear
tilts do not affect higher derivatives. This proves (7).

For four product weights the time Fourier transform of the
constrained energy measure is a sum over \(x\) of four such
coefficients by the momentum delta. Use (7) twice and Parseval
twice to bound it by \(C(1+|s|)^{-5/3}\). Thus the density is
bounded and continuous by Fourier inversion, including at zero.
This also defines all the weighted resonant integrals in the
tested expression. For two independent modes the difference
\(2\omega(k)-2\omega(l)\) likewise has bounded density by (7)
at \(x=0\).

## 4. A time saving at every fixed order

Fix \(r\) and suppress it. Use interaction variables \(a_+(k)\)
for the initial complex amplitude and \(a_-(k)=\overline{a_+(k)}\)
(not the preparation symbol). With brackets
\(\{a_+(k),a_-(l)\}=-i\delta(k-l)\), the free-rotated interaction
without coupling is
\[
 V_s=\frac1{16}\sum_{\sigma\in\{\pm1\}^4}
 \int\delta_{\mathbb T^3}\Big(\sum_i\sigma_i k_i\Big)
 e^{-is\Delta\omega}\prod_{i=1}^4
             \frac{a_{\sigma_i}(k_i)}{\sqrt{\omega_i}}\,d\mathbf k,
 \qquad \Delta F=\sum_i\sigma_i F(k_i).
\]
The factorial-free \(1/16\) comes from \(q^4/4\).
For \(O=\int J(k)|a_+(k)|^2 dk\), the order \(j\) coefficient is
the expectation per site of the nested brackets starting with
\(\{O,V_{s_1}\}\), then bracketing on the right by \(V_{s_2}\)
and so on, integrated on \(t>s_1>\cdots>s_j>0\). This follows
by iterating the observable evolution in interaction coordinates.
The first bracket multiplies the displayed integrand by \(i\Delta J\).
These homogeneous rules may be read first on periodic boxes with
unitary Fourier transform: for volume \(M\) each vertex carries
\(1/M\) and a Kronecker constraint, \(O\) is the mode sum divided
by \(M\), and Gaussian pairs carry \(W(k)\). The connected graph
below has \(2j\) edges and \(j-1\) independent constraints, leaving
\(j+1\) free sums. Thus the limit is normalized Haar integration,
with no redundant delta. It agrees with the frozen coefficients
by the same finite tree expansion and Riemann sums at fixed time.

Each further bracket connects the new vertex to an earlier one
by a derivative edge of opposite signs and equal frequency label;
Wick pair the remaining legs with the same sign convention.
The resulting graph is connected and four-valent, loops allowed.
At order one every pairing cancels \(\Delta J\).
For fixed \(j\ge3\), integrate \(s_1\) first, bounding the factor
by \(\min(t,2/|\Delta\omega|)\) at vertex one. All other weights
are bounded. To identify its marginal Haar measure remove that
vertex. Each remaining connected component has an even number
of incident external legs by parity, and imposes just zero total
signed momentum on them: solve its internal constraints along
a spanning tree, leaving the other edges free. A loop at the
removed vertex counts as its own balanced pair. Thus either:

* all four legs have only the total momentum constraint, giving
  bounded energy density by Section 3; or
* there are two separately balanced pairs with independent Haar
  parameters. An opposite-sign pair cancels in both \(\Delta J\)
  and \(\Delta\omega\). A same-sign pair has opposite momenta
  and gives \(\pm2\omega\) by evenness. Hence either \(\Delta J=0\),
  the energy is separated from zero, or we use the two-mode
  difference estimate of Section 3.

Consequently each coefficient is \(O_j(t^{j-1}\log(2+t))\) for
\(t\ge1\), uniformly on the test support. After normalization
the higher orders are \(O_j((\lambda t)^{j-2}\log(2+t))=o(1)\).
This step uses pairing only at time zero.

## 5. The surviving order

At order two the vertices have either two or four crossing edges.
With two, each has a loop. The first mismatch is either cancelled
with \(\Delta J=0\) or is \(\pm2\omega\); the second mismatch
is its negative. The two bracket factors have real product, and
reversing all signs preserves it and the pair weights. Thus the
time integral uses the cosine and is bounded by \(2/|\Delta\omega|^2\)
in the nonzero case. These terms are \(O(1)\), not secular.

With four crossing edges the derivative edge has \(4\cdot4\)
choices and the other three have \(3!\) matchings. Label the
derivative leg at vertex one by 1. The factors \(i\Delta J\)
and \(-i\sigma_1\) give \(\Delta J\,\sigma_1\). Symmetrizing
the choice of that leg, the answer divided by \(t\) is
\[
 \frac{3}{32}\sum_\sigma\int
 \frac{\delta_{\mathbb T^3}(\sum_i\sigma_i k_i)}{\prod_i\omega_i}
 \Delta J\left(\sum_i\sigma_i\prod_{l\ne i}W_l\right)
 \frac{1-\cos(t\Delta\omega)}{t(\Delta\omega)^2}\,d\mathbf k .
\]
Indeed \(16\cdot6/16^2=3/8\), followed by the average over
four legs. As before sign reversal removes the sine. The last
factor is an approximate identity of mass \(\pi\), and Section 3
applies termwise to these product weights. Only the six two-plus,
two-minus assignments survive since \(2\le\omega\le4\).
By permutation and simultaneous sign reversal the four contributions
from \(\Delta J\) are equal after integration. Taking the first
two signs positive gives coefficient \(6\cdot4\cdot3\pi/32=9\pi/4\)
on \(J_1[W_3W_4(W_1+W_2)-W_1W_2(W_3+W_4)]\) with the prescribed
deltas and denominator. All density bounds are uniform for \(r\)
in the compact test support. This proves (1), extending to complex
tests by linearity.

The fixed-order stability and freezing estimates do not extend
to \(t\asymp\lambda^{-2}\). In particular (1) does not justify
restarting the calculation with an evolved Gaussian law.
