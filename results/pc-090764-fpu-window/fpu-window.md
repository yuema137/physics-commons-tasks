# Current loss beyond the inverse coupling time for the equilibrium FPU chain

**Partial result for [PC-90764](https://openrsi.foundation/openrsi-physics/commons/p/PC-090764/).**
In the unconstrained product Gibbs model of the question, fix any \(T>0\).
Take \(C_\beta(s)=\lim_{N\to\infty}C_{\beta,N}(s)\) first. Then
\[
 \frac{C_\beta(0)-C_\beta(s)}{\beta^2s}
 \longrightarrow
 A_T=\frac{72T^4}{\pi^2}\langle\omega',\widetilde L\omega'\rangle
 \quad\text{if}\quad s\to\infty,\quad\beta\downarrow0,\quad
 \beta^{3/2}\sqrt{\log(2/\beta)}\,s\to0.                       \tag{1}
\]
In particular every power \(s=\beta^{-\alpha}\), \(0<\alpha<3/2\),
is allowed. This does not give (K) at any fixed nonzero kinetic time
or claim one of the enumerated milestones.

The coefficient is the one predicted by [Lukkarinen and Spohn, (1.18)](https://arxiv.org/abs/0704.1607).
[Kuang, 8830, fixed proof](https://github.com/fykuang02/open-problem/blob/a7d32fe0aff4f6ea870a573303f600122dcf2b5c/problems/PC-90764/README.md)
proved (1) under \(\beta s\to0\). I use that proof's volume limit
(Section 1) and harmonic integral asymptotic (Section 3, (4)–(5)).
The extension comes from a change of orthogonal polynomial coordinates,
a two-input averaging bound and a one-input oscillatory correction.
The setting is not the random-phase joint limit of
[Vassilev and Wu](https://arxiv.org/abs/2605.19308).

## 1. A common Hilbert space

All computations start on a finite ring. Write \(u=r/2\), so the one-site
stretch density is proportional to \(\exp[-(u^2/2+4\beta u^4)/T]\).
Use the normalized harmonic current and its force from 8830:
\[
 J=-\frac1{4\sqrt N}\sum_i u_i(p_i+p_{i+1}),\qquad
 F=\frac2{\sqrt N}\sum_i u_i^3(u_{i+1}-u_{i-1}).
\]
The generator sends \(J\) to \(\beta F\) by telescoping. The normalized
physical current differs from \(J\) in equilibrium norm by \(O_T(\beta)\)
uniformly in volume (the omitted term is
\(-4\beta N^{-1/2}\sum u_i^3(p_i+p_{i+1})\)).

Identify the product orthonormal polynomial bases at \(\beta\) and 0 by
matching degrees at each variable, with positive leading coefficients.
This is unitary: exponential moments imply polynomial density by uniqueness
of the Fourier transform applied to a function orthogonal to all polynomials.
In these coordinates the vector for \(F\) is \(d F_0\), where \(F_0\)
is its Gaussian vector and \(d=1+O_T(\beta)\). Indeed the linear part
of the cubic cancels in the sum, leaving the product of degrees 3 and 1.
All fixed-degree moments, hence orthogonal polynomial coefficients and
norms, vary by \(O_T(\beta)\) by differentiation under the integral.

Let \(L\) be the transported generator and \(A\) the harmonic generator.
On bounded total degrees we have
\[
                         L=c A+\beta R,\qquad c=1+O_T(\beta).
                                                               \tag{2}
\]
The following structural details are important. Use ordinary normalized
bosonic occupations: annihilation \(a\) sends degree \(n\) to \(n-1\)
with factor \(\sqrt n\), creation \(a^*\) is its adjoint. For a stretch
let \(D\) be its polynomial derivative in the transported basis. It lowers
by 1 or 3 only: integration by parts against degree \(m<n\) gives the
matrix element of multiplication by \((u+16\beta u^3)/T\), as the
derivative on degree \(m\) is orthogonal to degree \(n\). Parity gives
the assertion. For momentum the derivative is \(a_p/\sqrt T\).
Writing \(\partial_i=\partial_{p_{i+1}}-\partial_{p_i}\), the exact
generator is
\[
 L=\tfrac T2\sum_i (\partial_i^* D_i-D_i^*\partial_i),
\]
since \(p=T(\partial_p^*+\partial_p)\) and
\(u+16\beta u^3=T(D^*+D)\) in the original variables.
Take \(c=\sqrt T\,D_{0,1}\). Subtract \(ca/\sqrt T\) from \(D\).
The remainder, divided by \(\beta\), has bounded entries on every fixed
degree range and is a finite linear combination there of
\[
 (a^*)^l a^{l+1}\ (l\ge1),\qquad (a^*)^l a^{l+3}\ (l\ge0).
\]
Indeed match the lowering entries in order of increasing input degree:
each new monomial first acts at its annihilation count with nonzero
coefficient. Match through degree 12, enough also for the adjoints on
inputs of degree at most 6.

Consequently \(R\) changes degree by at most two. Its terms are sums
over translates of normally ordered monomials with at least one input
(annihilation) and one output (creation). The only one-input terms are
of type \(1\to3\), proportional to
\(\sum_i(a_{u_i}^*)^3(a_{p_{i+1}}-a_{p_i})\).
Write \(R_1\) for these and \(R_2\) for the rest. In Fourier variables
the former carry a factor of modulus \(2|\sin(k/2)|\) at input \(k\).

Here are details of the norm convention. Degree \(n\) is the symmetric
tensor power of the one-particle space, with the normalized symmetrization
of each occupation as orthonormal basis. Annihilation contracts one index
with factor \(\sqrt n\), creation symmetrizes an added index with factor
\(\sqrt{n+1}\), as is checked on occupations. Fourier transform each
index unitarily and diagonalize the harmonic two-species matrix at each
momentum. Its off-diagonal entries are the forward and backward differences
divided by two, skew-adjoint, with eigenvalues
\(i\sigma\omega(k)\), \(\sigma=\pm1\). Thus \(A\) acts by the sum of
these eigenvalues. Diagonalizers may be chosen smooth off the cut.
For translation-invariant tensors remove the total-momentum-zero indicator
and multiply entries by \(N^{(n-1)/2}\). Squared norm is then the sum
over species of the **normalized** grid integral over \(n-1\) free momenta.

An \(a\to b\) local term keeps the spectators and replaces the \(a\)
inputs by \(b\) outputs of the same total momentum. For each fixed
spectator tuple and total it averages over \(a-1\) free inputs against
a bounded kernel, then symmetrizes. Indeed the translation sum contributes
\(N^{1-(a+b)/2}\) after Fourier transform and rescaling contributes
\(N^{(b-a)/2}\), giving \(N^{1-a}\). Neighbor shifts give unit phases;
species changes and permutation sums cost fixed constants. Cauchy–Schwarz
on the input fiber followed by averaging on the output fiber proves
uniform boundedness of \(R\) on the degrees used here. This also explains
why no volume-dependent free trace occurs.

## 2. Two or more inputs

Put \(G=cA,\ Q_a=\int_0^a e^{vG}F_0\,dv\). The Gaussian force is a
degree-four tensor with amplitude bounded by \(C|M|\), where
\[
 M=\sum_{i=1}^4\sin k_i,\quad
 \Phi=\sum_{i=1}^4\sigma_i\sin(k_i/2),\qquad \sum k_i=0\bmod 2\pi .
\]
This follows by symmetrizing the distinguished neighboring leg in \(F\)
as in 8830, Section 2. The time multiplier is \(I_a(c\Phi)\), where
\(I_a(x)=\int_0^a e^{ivx}dv\).
Below tensor norm estimates with integrals mean the limsup in volume at
fixed parameters. Grid sums for the bounds converge to these integrals:
the phases are piecewise analytic, and all cutoffs below are away from
zero on nonconstant phase level boundaries. Equivalently the bounds can
use continuous majorants with twice the shell width. Uniform fixed-time
domination before taking limits follows from \(|I_a|\le a\) and (2).

We claim
\[
                  \|R_2 Q_a\|\le C\log^{3/2}(2+a).               \tag{3}
\]
By the fiber description, integrate any two input legs first, say 1 and 2,
with their sum fixed, taking absolute values. Further input averages
are contractions in squared mean by Jensen. It therefore suffices to bound
the \(L^2(dk_3\,dk_4)\) norm of
\(\int |M|\min(a,C/|\Phi|)\,dk_1\), eliminating \(k_2\).
Constants absorb normalization.

Lift the half-angles to \(x_i=k_i/2\) or \(k_i/2+\pi\) according to sign,
so \(\Phi=\sum\sin x_i,\ M=\sum\sin(2x_i)\). Write
\(x_1+x_2=P+l\pi,\ x_3+x_4=-P+m\pi,\ 0\le P<\pi\).
There are finitely many pieces. Set \(x=(x_1-x_2)/2,\ y=(x_3-x_4)/2\);
the variables \(P,x,y\) have constant nonzero Jacobian on each piece.
Then
\[
 \Phi=2\sin((P+l\pi)/2)\cos x+2\sin((-P+m\pi)/2)\cos y,
\quad
 M=2\sin P\, [(-1)^l\cos(2x)-(-1)^m\cos(2y)] .
\]
For equal parity the phase amplitudes have the same modulus \(A\)
and \(|M|\le C|\Phi|\) by factoring the difference of squares and
\(\sin P\le A\). For opposite parity, reflecting \(P\) if necessary,
the amplitudes are \(A=2\sin(P/2), B=2\cos(P/2)\) and
\(|M|\le C AB\). For \(0<\delta\le1\),
\[
 |\{x:|\Phi|\le\delta\}|
 \le \frac{C\delta}{\sqrt A\sqrt{\big|A-B\,|\cos y|\big|+\delta}} .
\]
Indeed the density of \(A\cos x\) on a bounded interval is bounded by
\(C/\sqrt{A(A-|z|)}\) on its range. Integrate on the interval of
radius \(\delta\), separating distances to the closest endpoint below
and above \(2\delta\). Thus the squared norm of the inner integral of
\(|M|\mathbf1_{|\Phi|\le\delta}\) is at most
\[
 C\delta^2\int \frac{A B^2\,dP\,dy}{\big|A-B\,|\cos y|\big|+\delta}
 \le C\delta^2\log(2/\delta).
\]
For fixed \(y\) the derivative of \(A-B|\cos y|\) is at least \(B/2\).
Summing dyadic shells down to \(1/a\), with multiplier \(a\) on the
innermost shell, proves (3).

## 3. One input

For an input momentum \(k\), the three outputs \(k_1,k_2,k_3\) sum to
\(k\) modulo \(2\pi\). Uniformly in the target \(b\), signs and \(k\),
\[
 \sin^2(k/2)\int\mathbf1_{\{|\sum_{i=1}^3\sigma_i\omega(k_i)-b|\le\delta\}}
 \,dk_1\,dk_2\le C\delta\log(2/\delta),\qquad 0<\delta\le1.       \tag{4}
\]
To prove this, use the same lifts, writing the sum as
\(g=\sin x+\sin y+\sin z,\ z=K-x-y\), with \(K=k/2\bmod\pi\)
(finitely many lifts). Partition by dyadic
\(r/2<\max(|\sin x|,|\sin y|,|\sin z|)\le r\), \(r\le1\).
The prefactor is at most \(9r^2\). Each piece lies in a bounded number
of squares of side \(Cr\) about multiples of \(\pi\) in \(x,y\).
Rescale lengths by \(r\) and the function by \(r^{-3}\). On a unit
neighborhood of the rescaled piece the second and third derivatives are
uniformly bounded. Where the rescaled gradient is small, the rescaled
Hessian is uniformly nonsingular: the cosines differ by at most
\(\epsilon r^2\), hence the three absolute sines divided by \(r\)
have squares differing by at most \(2\epsilon\). The scaled determinant is
\[
 (\sin x\sin y+\sin y\sin z+\sin z\sin x)/r^2 ,
\]
bounded away from zero for small absolute \(\epsilon\), since for three
equal nonzero magnitudes the signed sum is either three or minus one
times their square.

For detail, cover the rescaled piece by boundedly many sufficiently small
fixed squares centered on it. At centers with gradient at least \(\epsilon\)
one partial stays bounded away from zero. Otherwise the gradient map is
bi-Lipschitz on the square by closeness of its derivative to the center
Hessian. There the set with gradient at most \(h\) has area \(O(h^2)\).
For a target width \(\eta=\delta/r^3<1\), discard gradients below
\(\sqrt\eta\) at cost \(O(\eta)\). Each remaining dyadic gradient band
\([h,2h]\) in a bi-Lipschitz square has diameter \(O(h)\), so is covered
by boundedly many boxes of side \(c_0 h\) on each of which one partial
has modulus at least \(h/4\), by the Hessian bound. Slicing costs
\(O(\eta)\) per band. Thus the rescaled area is \(O(\eta\log(2/\eta))\);
for \(\eta\ge1\) use the trivial bound. Restoring area and prefactor
costs \(O(r^4)\), giving at most \(C r\delta\log(2/\delta)\) per scale.
Summation proves (4).

Set \(D_\beta=\sqrt{\beta\log(2/\beta)}\). Consider a degree-four input
vector \(f\) evolving as \(e^{aH}f\) where \(H=G\) or \(H=0\) on that
sector. In the \(1\to3\) kernel of \(R_1\), let \(i\Delta\) be the output
\(G\) eigenvalue minus the input \(H\) eigenvalue. Split at
\(|\Delta|\le\beta\), writing
\[
 R_1=Y+GX-XH .
\]
Here \(Y\) is the near part and \(X\) is the far kernel divided by
\(i\Delta\). The spectator frequencies change only the target in (4),
even for \(H=0\). As \(c\) stays near 1, the one-input fiber norm bound
and (4) give
\[
 \|Y f\|\le C D_\beta\|f\|,\qquad
 \|X f\|\le C D_\beta\beta^{-1}\|f\| .                          \tag{5}
\]
For the second estimate sum the squared kernel bounds over dyadic
shells from \(\beta\) to a constant, with the inverse square denominator.
These inequalities in volume limsup apply to the input vectors below:
their bounded piecewise continuous amplitudes at fixed parameters permit
direct Riemann passage on input and output fibers together. No assertion
of a uniform discrete sublevel bound is needed.

Let \(S_a=e^{aL}\), unitary in the transported norm. For differentiable
degree-four vectors \(f_a\), differentiating \(S_{s-a}X f_a\) gives
\[
 \left\|\beta\int_0^s S_{s-a}R_1 f_a\,da\right\|
 \le C D_\beta\left[(1+\beta s)\sup_{0\le a\le s}\|f_a\|
       +\int_0^s\|f'_a-H f_a\|\,da\right].                       \tag{6}
\]
Indeed the endpoint terms cost \(\beta X\), and the full generator
remainder costs \(\beta^2 RX\) with \(R\) bounded on degree six.
Here and below take the volume limsup on the left; on the right use
the limiting norms (bound the endpoints and time integrals separately
before passing to the limit). The identities are finite-ring polynomial
identities in the generator domain, justified by invariance and finite
moments.

It is essential not to charge an order-one derivative error throughout
the interval. Split \(Q_a\) at \(|c\Phi|=1/s\), \(s\ge2\). On the low
part take \(H=G\); the forcing there has norm \(O(s^{-1/2})\), since
\(|I_s(c\Phi)|\gtrsim s\) there and \(\|Q_s\|=O(\sqrt s)\) by 8830.
On the high part write the multiplier as
\[
                e^{iac\Phi}/(ic\Phi)-1/(ic\Phi).
\]
Use \(H=G\) for the first term and \(H=0\) for the second, with no
derivative errors. Each has norm \(O(\sqrt s)\) after multiplication
by the force: on this region \(1/|c\Phi|^2\) is bounded by a constant
times the average of \(|I_v(c\Phi)|^2\) over \(0\le v\le s\)
by the formula \(2(1-\sin x/x)\) for the numerator, \(x=sc\Phi\).
The harmonic norm estimate is uniform for \(c\) near one since
\(Q_v=c^{-1}\int_0^{cv}e^{aA}F_0\,da\). Thus (6) for all three pieces
costs at most \(C D_\beta(1+\beta s)\sqrt s\).

## 4. Conclusion

In transported coordinates the increment of \(J\) divided by \(\beta d\)
is exactly
\[
 \int_0^s S_a F_0\,da
 = Q_s+\beta\int_0^s S_{s-a}R Q_a\,da ,
\]
by differentiating \(S_{s-a}Q_a\). By stationarity the norm of the
physical increment is the square root of twice the correlation loss.
Writing \(H_v^{(0)}=\lim_N\|\int_0^v e^{aA}F_0\,da\|^2\), we have proved
\[
 \left|\frac{\sqrt{2(C_\beta(0)-C_\beta(s))}}{\beta\sqrt s}
 -\frac d c\sqrt{H_{cs}^{(0)}/s}\right|
 \le C_T\left[s^{-1/2}+\beta\sqrt s\log^{3/2}(2+s)
             + D_\beta(1+\beta s)\right].
\]
The middle term uses (3) and unitarity. All errors tend to zero in (1);
the harmonic limit \(H_v^{(0)}/(2v)\to A_T\) from 8830 proves the claim.
At fixed kinetic time the degree-six remainder estimate in (6) is not
small. No exchange of thermodynamic and weak-coupling limits is used.
