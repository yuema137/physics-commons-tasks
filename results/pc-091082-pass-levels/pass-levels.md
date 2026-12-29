# Equality of the rotating pass and the planar minimum for five, seven and nine bodies

**Partial result for PC-91082.** In the notation and exactly the loop spaces of
[the question](https://openrsi.foundation/openrsi-physics/commons/p/PC-091082/),
\[
 C_N=P_N\quad (N=5,7,9).
\]
The planar infimum is attained. No assertion is made for other odd \(N\ge 11\).

I use the supporting form, winding obstruction and convex path of Zhang and
Cui, [proposal 9382, Sections 3–4 and 9](https://github.com/DelicateNorman/eight-pass/blob/bdbaa5a0e3a7fcb50e255e732036f6e2c08ee054/proof.md).
Their larger-population diagnostics are finite approximations. The new step
here is to turn three of these cases into infinite-dimensional proofs by a
local minimization with certified residual, scalar and vector form estimates,
and tail control for all the differences simultaneously. Kuang's
[10393](https://github.com/OpenRSI-Foundation/physics-commons/issues/10393)
gives an asymptotic order estimate for both levels, not their equality.

## Setup

Write \(w_j=1/(Sd_j)\), \(a_{jk}=\sin(k\pi j/N)/\sin(\pi j/N)\).
The scalar modes have positive indices \(k\) not divisible by \(N\), with
odd indices for horizontal components and even for vertical. Indeed the sum
constraint is the vanishing of the modes divisible by \(N\), including zero.
The derivative norm \(\|h\|^2=\langle |h'|^2\rangle\) is equivalent to the
given topology. On sine and cosine modes \(D_j\) gives respectively cosine
and negative sine times \(a_{jk}\). We have \(|a_{jk}|\le\min(k,3)\)
by the geometric sum and \(N\le9\). Thus \(D_j\) has norm at most 1 to
mean-square norm and at most 6 to uniform norm (Cauchy–Schwarz with
\(2\sum 9/k^2<36\)). These estimates hold for vectors too.

Work first with planar **sines only**, writing the two components as \((X,Z)\).
For a base point \(q\), set \(u_j=D_jq,\ W_j=|u_j|^{-3}\), and
\[
 B_q(h)=\sum_j w_j\langle W_j |D_jh|^2\rangle,\qquad
 Q_q(h)=\|h\|^2-B_q(h).
\]
The action Hessian on the sine plane is
\[
 H_q(h)=Q_q(h)+3\sum_j w_j\langle |u_j|^{-5}(u_j\cdot D_jh)^2\rangle .
\]
Its potential part as a bilinear form is bounded in absolute value by
\(2\sqrt{B_q(h)B_q(g)}\), since the pointwise matrix has eigenvalues
\(-W_j,2W_j\). All differentiation below is on uniformly collision-free
neighborhoods.

## Finite certificate and its interpretation

Run `python3 -IB pass-check.py` beside `pass-5.json`, `pass-7.json`,
`pass-9.json`. It prints `PASS` for each. Only Python integers and fractions
enter the tests. The files are witnesses, not assumptions about a solver:
the first list gives sine amplitudes in increasing allowed order up to
96, odd in \(X\), even in \(Z\), divided by \(T=10^{15}\), defining \(q_0\).
The next two arrays give even Laurent polynomials \(V_j,U_j\) approximating
inverse cubes and inverse fifth powers: entry \(r\ge0\) divided by \(T\)
is the coefficient at both \(r,-r\) (zero counted once). Approximate
minimization in derivative coordinates, Newton steps and sampled Fourier
coefficients were used only to find the integers.

Tildes denote using rounded multipliers and weights, to the nearest
\(1/T\) using `sine`. Their errors are below \(10^{-15}\) each:
Machin's formula with 24 terms for each arctangent has error at most
\(20/(49\cdot5^{49})\); sine through degree 39 adds at most
\(1.6^{41}/41!\). All sine denominators before rounding exceed 0.34,
so even a factor 1000 on these errors is harmless. Reduction modulo
\(2N\) includes zero multipliers. Put \(v_j=\widetilde D_j q_0\),
\(R_j=|v_j|^2\). In the program `S` means \(T\), not the normalization
of the problem; `A` is \(2T^2\), the denominator of the Laurent coefficients
of \(v_j\).

Here are the inequalities tested, with \(|\cdot|_A\) the sum of absolute
Laurent coefficients, dominating the sup norm:

* The sum of absolute sine amplitudes is below 3, the first is above 1.24,
  and the second has modulus above 0.3. We have
  \(1.18<\|q_0\|^2<2,\ \|X_0\|^2<0.81\).
  Removing its fundamental, each horizontal \(v_j\) has Laurent norm below 0.19.
* \(|V_j|_A<150,\ |U_j|_A<5000\), both positive at time zero, and
  \[
  |R_j^3 V_j^2-1|_A<10^{-10},\qquad |R_j^5 U_j^2-1|_A<10^{-8}.
  \]
  Consequently \(|v_j|>0.185\), both polynomials are positive everywhere,
  and they have relative errors below \(10^{-10},10^{-8}\) respectively
  for the inverse powers of \(|v_j|\).
* The approximate first variation on all planar sines has dual norm below
  \(10^{-8}\). For amplitude \(b_k\) (zero past 96), the coefficient is
  \(g_k=k^2 b_k/2-\sum_j\tilde w_j\tilde a_{jk}
  [V_j v_{j,c(k)}]_k\), where brackets here denote Laurent coefficient
  and \(c(k)\) selects the component by parity. `grad` stores it scaled by
  \(T^3 A\); the test is \(2\sum g_k^2/k^2<10^{-16}\).
  The full finite product is used, **not** its projection through 96.
* On indices through 96 the approximate scalar \(Q\) exceeds
  \(0.15\|h\|^2\) for nonzero vectors in each of: even sines without 2,
  odd sines without 1, all even cosines, odd cosines without 1.
  The approximate vector Hessian exceeds \(0.8\|h\|^2\) on the whole
  planar sine block. On each full sine parity the approximate \(B\)
  is below \(2\|h\|^2\) for nonzero vectors.
* \(\sum_j\tilde w_j |V_j|_A \max_k|\tilde a_{jk}|^2<50\).
  The maximum through 96 suffices by periodicity.

For clarity, the matrices use derivative-orthonormal modes
\(\sqrt2\sin(kt)/k\) or \(\sqrt2\cos(kt)/k\). To the identity add the
sum over \(j\) of
\[
 \frac{\tilde w_j\tilde a_{jk}\tilde a_{jm}}{km}
 ([F]_{k-m}\ \pm [F]_{k+m}),
\]
plus for sine inputs and minus for cosine. Here \(F=-V_j\) for scalar
forms and \(F=-V_j I+3U_j v_j v_j^t\) for the Hessian, taking the
corresponding component entry. After subtracting the claimed lower bound
for \(Q\) or \(H\) (use \(-1\) for the last two blocks), entries scaled
by \(10^{10}\) are floored and the dimension subtracted from the diagonal.
This is a lower matrix in quadratic form order since entry errors below
one have operator norm at most the dimension. `positive` takes successive
Schur complements, flooring the quotient being subtracted and again
subtracting the original dimension on the diagonal to maintain a lower
bound. Positive pivots suffice by backward induction.

## Passing to the exact forms

The error in \(v_j\) is at most \(3\cdot10^{-15}\); the difference of
the two difference operators to mean-square norm is at most \(10^{-15}\).
For \(|u|\ge0.18\) the force \(u/|u|^3\) has norm below 31 and derivative
norm below 350. The inverse cube and the potential Hessian have derivative
norms at most \(3/0.18^4\) and \(24/0.18^4\) respectively, by differentiation.
Thus replacing \(V_j v_j\) by the exact force costs at most
\(31\cdot10^{-10}+350\cdot3\cdot10^{-15}\) in sup norm. Replacing the
matrix polynomial by the exact Hessian costs at most
\[
 151(10^{-10}+3\cdot10^{-8})+24\cdot3\cdot10^{-15}/0.18^4 .
\]
The scalar error is smaller. The at most four weight errors and the
operator replacements add less than \(10^{-11}\) to each form or gradient
bound (matrix norms below 350 and operator norms at most \(1+10^{-15}\)).
It follows that the exact sine gradient has dual norm below \(2\cdot10^{-8}\),
the low scalar lower bounds are at least 0.149, the low Hessian bound
at least 0.799 and the full low sine \(B\) bound at most 2.001, in derivative
units. The last certificate inequality likewise gives
\(\sum_j w_j\|W_j\|_\infty\max_k |a_{jk}|^2<51\) at \(q_0\).

Split into low and high parts with norms \(l,r\). On the high part,
\(B_{q_0}\le51r^2/97^2<0.006r^2\) for \(r>0\). On the four restricted
scalar blocks the low \(B\) is at most \(l^2\), hence
\[
 Q_{q_0}\ge0.149l^2+0.994r^2-2\sqrt{0.006}\,lr
 \ge0.07(l^2+r^2).
\]
For the joint sine Hessian the corresponding estimate is
\[
 H_{q_0}\ge0.799l^2+0.994r^2-4\sqrt{2.001\cdot0.006}\,lr
 \ge0.57(l^2+r^2).
\]

Throughout the closed planar sine ball of radius \(10^{-6}\) about \(q_0\)
the differences change by at most \(6\cdot10^{-6}\), so stay above 0.18.
By the derivative estimates the Hessian lower bound stays above 0.4
and the four restricted scalar forms remain positive definite.
The action attains a minimum on this ball by weak compactness, compact
embedding into continuous functions and weak lower semicontinuity of
kinetic energy. On its boundary the increase from the center is at least
\(0.2\cdot10^{-12}-2\cdot10^{-8}\cdot10^{-6}>0\).
Thus there is an interior critical point \(q_*=(X,Z)\) in the sine space.

## Unrestricted lower bounds and connecting path

At \(q_*\) the weights are even in time, so scalar sine and cosine blocks
are orthogonal for \(Q=Q_{q_*}\). Stationarity gives
\(Q(X,h)=0\) for odd sines and \(Q(Z,h)=0\) for even sines by polarization
of the scalar form. Their first and second amplitudes respectively are
nonzero by the ball radius. Hence one can subtract multiples of \(X,Z\)
to delete the respective leading sine modes without changing the form.
The four restricted bounds imply \(Q\ge0\) on all even frequencies and
on odd frequencies subject only to \(\ell(h)=\langle h\cos t\rangle=0\).

Convexity of \(s^{-1/2}\) applied to squared distances, with the two
null directions just proved, yields
\[
 \mathcal E(x,y,z)-\mathcal E(X,0,Z)\ge (Q(x)+Q(y)+Q(z))/2 .
\]
Every planar competitor can be time translated to make \(\ell(x)=0\)
by half-antiperiodicity. On a connecting path the pair of functionals on
translated horizontal components gives a continuous cylinder map whose
end circles have opposite winding around zero. It therefore hits zero.
Time translation preserves all constraints and the action. This proves
the planar minimum claim without time reflection restrictions and the
lower bound for the pass.

Finally, scaling stationarity gives
\(\mathcal E(X,0,Z)=3\|q_*\|^2/2>1.76\).
Start at either circle shifted in phase to \((\sin t,\mp\cos t,0)\),
using constant-action arcs. Interpolate the first component linearly to
\(X\) with parameter \(s\in[0,1]\). Its difference is \(a\cos t+e(t)\)
with \(a\ge1+0.23s,\ |e|\le0.191s\) by the certificate and ball bound
(the fundamental amplitude changes by at most \(\sqrt2\,10^{-6}\)).
The second difference is \(\pm\sin t\). Completing the square in \(\cos t\)
for \(s>0\) bounds the squared length below by
\(1-e^2/(a^2-1)\ge1-0.191^2/0.46>0.92\).
At zero the length is one. Kinetic energy is below 0.66 by convexity
and the bound on \(X_0\). Thus the action stays below
\(0.66+1/\sqrt{0.92}<1.76\).
Finish each side with \((X,\mp\sqrt b\cos t,\sqrt{1-b}Z)\) from \(b=1\)
to zero. Squared differences are positive affine interpolants, kinetic
energy is affine and the potential convex in \(b\). Joining at the common
planar loop gives the required continuous collision-free path, proving
the opposite inequality.
