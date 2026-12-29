# An equal-area bound for the planar suppression radius

**Partial result.** For every compact convex planar window with interior,
\[
                 R(K)\ \ge\ \sqrt{|K|/\pi}.
\]
More precisely the disk maximizes the deterministic action at fixed area
at **each** finite horizon. We also prove the analogous action comparison
under Steiner symmetrization. In combination with the strict perimeter
estimate of Kuang this gives a sufficient condition for strict
Brunn–Minkowski, including open families with nondisk interpolants.
It does not decide the conjecture for general pairs.

### Input and normalization

We use Xinglang Zhang and Zhiqing Cui's
[transport reduction, §§2–11](https://github.com/DelicateNorman/heat-footprint/blob/2a7ab1b8519037ad4ea35f59c424d92738d253ee/proof.md)
from [the proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/9497).
For a law on absolutely continuous paths starting in \(K\), let \(\mu_t\)
be its time marginals. Minimize
\[
 \tfrac12\mathbb E\int_0^T|\dot X_t|^2dt+
 \tfrac12\int_0^T\|\mu_t\|_2^2dt
\]
over these laws, writing \(A_T(K)\) for the infimum. The squared norm
is infinite for measures without an \(L^2\) density. The initial law
is free on \(K\). The input for passing to the Brownian question is
\[
 \lim_{T\to\infty}(A_T(K)-A_T(L))=2c\log(R(L)/R(K)),
 \qquad c=1/(3\sqrt\pi),\qquad R(rB)=r.
\]
We do not reprove this reduction; the finite-time result below is independent of it.

### Discrete action and duality

Fix \(T\), put \(h=T/n\), and take laws on \(x_0,\ldots,x_n\)
with \(x_0\in K\). Write \(D=\sum_{i=1}^n|x_i-x_{i-1}|^2/(2h)\).
Let \(A_n^h(K)\) be the infimum of
\(\mathbb ED+(h/2)\sum_{i=1}^n\|\mu_i\|_2^2\), where \(\mu_i\)
is the law at node \(i\).

Then \(A_n^h(K)\to A_T(K)\). Indeed sample a finite-action path law at
zero and at times \((i-1)h+u\), with fixed \(0<u<h\). The expected
discrete kinetic term is at most the continuous one by Cauchy–Schwarz,
including on the first interval. Averaging the objective over \(u\)
recovers the continuous density term, giving the upper bound.
Conversely take near minimizers along a liminf subsequence and join the
nodes linearly. Expected kinetic energy is bounded (use stationary
uniform paths for comparison), so the path laws are tight in the
uniform topology: bounded energy and compact initial set give compact
sublevels by the square-root modulus and lower semicontinuity of energy
(equivalently take the supremum of partition energies).
Take a weak limit; expected kinetic energy is lower semicontinuous.
The piecewise constant spacetime densities using the right nodes are
bounded in \(L^2\); their weak limit along a further subsequence is the
time-marginal measure of the limiting paths times \(dt\). Indeed for
bounded Lipschitz spacetime tests the integrated error from using right
nodes instead of linear paths is at most
\(T\,\mathrm{Lip}(f)\sqrt{2h\mathbb ED}\), and integration along
continuous paths is weakly continuous for such tests. Testing with
compactly supported smooth functions identifies the limit. Weak lower
semicontinuity of the squared norm proves the assertion.

For nonnegative \(V_i\in C_c(\mathbb R^2)\) set
\[
 Qf(x)=\inf_y\{f(y)+|x-y|^2/(2h)\},\quad
 U_n=hV_n,\quad U_i=hV_i+QU_{i+1}\ (1\le i<n),\quad U_0=QU_1.
\]
All these values are continuous, nonnegative and compactly supported:
\(0\le Qf\le f\), and on compact sets the minimization may be
restricted to a common compact set. We have
\[
 A_n^h(K)=\sup_V\left\{\min_K U_0-\tfrac h2\sum_i\|V_i\|_2^2\right\}.
\]
Indeed for a fixed law the supremum of
\(F_V=\mathbb ED+h\sum_i(\int V_i\,d\mu_i-\|V_i\|_2^2/2)\)
is its objective. This follows by square completion and density;
if the supremum is finite, scaling nonnegative tests bounds integration
against each marginal by a constant times the \(L^2\) norm, hence also
for signed tests by taking absolute values. Thus each marginal has an
\(L^2\) density. For fixed potentials the infimum over laws is the
displayed dual expression by backward minimization.

For clarity, let \(b\) exceed the supremum of the dual expressions.
For any finite list of tests including zero there is one finite-energy
law with all \(F_V<b\). Otherwise separate the convex set of attainable
vectors from the open lower orthant with vertex \((b,\ldots,b)\).
The separating weights are nonnegative and can be normalized to sum
to one. Their average of the \(F_V\)'s would be at least \(b\) for
every law, contradicted by concavity in \(V\) and the definition of
\(b\). Now \(\mathbb ED\le b\) defines a weakly compact set of laws
by coercivity with \(x_0\in K\); the constraints \(F_V\le b\) are
closed there. Finite intersection gives a common law, proving duality.

### Rearrange the value functions, not the potentials

Use either centered disk rearrangement or Steiner rearrangement along
vertical lines. Write \(S\) for the corresponding open-set operation:
replace a bounded open set by an open disk of equal area, or replace
each vertical slice by a centered open interval of equal length (empty
for zero length). The latter set is open by lower semicontinuity of
slice length. Both operations preserve volume, respect inclusion and
commute with increasing unions of bounded sets in a common bounded region.
Define \(f^*\) by \(\{f^*>t\}=S\{f>t\}\) for \(t\ge0\);
these nested sets have the needed right continuity by increasing unions.
This applies to bounded nonnegative lower semicontinuous functions of
bounded support.

For the open ball \(B_r^\circ\), \(r>0\), one has
\[
              S(E)+B_r^\circ\ \subseteq\ S(E+B_r^\circ).
\]
For disks this is planar Brunn–Minkowski for nonempty \(E\).
For Steiner, a horizontal offset \(z\) with \(|z|<r\) adds an interval
of length \(2\sqrt{r^2-z^2}\) to the source slice, so the assertion
follows by one-dimensional Brunn–Minkowski on each nonempty slice.
Consequently
\[
                         (Qf)^*\le Q(f^*).
\]
Indeed \(\{Qf>t\}+B_r^\circ\subseteq\{f>t-r^2/(2h)\}\)
for \(0<r<\sqrt{2ht}\). If \(x\in S\{Qf>t\}\), then
for every \(y\) with \(|x-y|<\sqrt{2ht}\) let \(r\) decrease to
\(|x-y|\) from above to obtain \(f^*(y)\ge t-|x-y|^2/(2h)\).
Other \(y\) already satisfy this. Taking the supremum in \(t\) proves
the claim, using zero as a trivial lower bound.

Also \(\|(f^*-g^*)_+\|_2\le\|(f-g)_+\|_2\):
integrate the identity
\[
 (a-b)_+^2=2\int_0^\infty\int_0^t
                  {\bf1}_{a>t}{\bf1}_{b\le u}\,du\,dt
 \quad(a,b\ge0).
\]
The superlevel intersections can only increase, since the rearranged
sets are nested globally for disks and slice by slice for Steiner.

Set \(W_n=U_n^*/h\) and
\(W_i=(U_i^*-Q(U_{i+1}^*))_+/h\) for \(1\le i<n\).
These bounded Borel functions (the infimum defining \(Q\) is upper
semicontinuous as a function of \(x\)) have
\(\|W_i\|_2\le\|V_i\|_2\) by the two inequalities above.
For every node sequence,
\[
             D+h\sum_{i=1}^n W_i(x_i)\ \ge\ U_0^*(x_0)
\]
by telescoping, including \(U_0^*\le Q(U_1^*)\).
Write \(K^*\) for the closed equal-area disk or the body with centered
closed vertical chords of the same lengths, retaining singleton chords.
For every \(0\le t<\min_K U_0\), the open superlevel contains a
neighborhood of \(K\), so its rearrangement contains all of \(K^*\)
(each nonempty chord gains positive length, or the area strictly increases).
Thus \(U_0^*\ge\min_K U_0\) on \(K^*\), also when that minimum is zero.
Integrating the telescoping inequality and completing squares against
the node densities gives
\[
 A_n^h(K^*)\ge\min_K U_0-\tfrac h2\sum_i\|V_i\|_2^2 .
\]
Only weak duality was needed for Borel tests. Taking the supremum and
then the time-grid limit proves \(A_T(K^*)\ge A_T(K)\), hence
\(R(K^*)\le R(K)\), as claimed.

### A strict interpolation criterion

Write \(p_J=P(J)/(2\pi)\), \(r_J\) for the inradius, and
\(C=10000c\,e^{3000}\). By Feng-Yuan Kuang's
[fixed-perimeter result](https://github.com/OpenRSI-Foundation/physics-commons/issues/10381),
\(R(J)\le q_J=p_J\exp(-(1-r_J/p_J)^2/C)\).
Thus for \(M=(1-s)K+sL\) a sufficient condition for strict concavity
at this interpolation is
\[
              |M|>\pi\big((1-s)q_K+s q_L\big)^2.
\]
In particular this works for nondisk interpolants even when replacing
the left radius by the inradius would fail the test.

For example take \(s=1/2\), \(d=1/8\), \(\delta=d^2/C\),
\(\epsilon=2\delta\), and support functions
\[
 h_K=1+d\cos 2\theta,\qquad
 h_L=1-d\cos 2\theta+2\epsilon\cos 3\theta .
\]
They have \(h+h''>0\) since \(3d+16\epsilon<1\), and mean one.
The half minimum widths give \(r_K,r_L\le1-d\), while the origin
gives \(r_K=1-d,\ r_L\ge1-d-2\epsilon\).
Thus both \(q_J\le e^{-\delta}\) and both
\(q_J\ge e^{-(d+2\epsilon)^2/C}>1-2\delta\)
since \(\delta<1/1000\).
The midpoint support is \(1+\epsilon\cos3\theta\); threefold symmetry
allows averaging incenters to the origin, so \(r_M=1-\epsilon\).
But the support area formula \(|M|=\tfrac12\int_0^{2\pi}(h^2-h'^2)\)
gives \(|M|/\pi=1-4\epsilon^2=1-16\delta^2>e^{-2\delta}\)
by \(e^{-2\delta}\le1-2\delta+2\delta^2\).
Hence the area criterion holds strictly and the inradius test fails
strictly. These inequalities persist under small Hausdorff and weight
perturbations. The numerical range here is very narrow because of the
constant in the perimeter estimate; no general interpolation claim follows.
