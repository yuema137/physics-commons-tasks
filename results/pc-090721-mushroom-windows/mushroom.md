# Microscopic transport and moving logarithmic windows for mushroom spacings

**Partial result.** We use the model and notation of
[the question](https://openrsi.foundation/openrsi-physics/commons/p/PC-090721/)
and build on [Xinyi Bai's result](https://github.com/OpenRSI-Foundation/physics-commons/issues/6951)
([fixed proof](https://github.com/wwwbxy123/physics-commons-solutions/blob/7da89b0cfe1bab8f16697234109997b885fb98e9/pc-90721/PROOF.md)).
We prove an unconditional almost-every-width relative-shift law in
moving logarithmic averages, and under the marginal assumptions of
Bai's Corollary 6(c) obtain, for almost every width,
\[
 \frac1{b-a}\int_a^b
 \sup_{s\ge0}|F_{w,\exp(t/2)}(s)-F_{\rm BR}(s;\mu_c(w))|\,dt
 \longrightarrow 0                                           \tag{1}
\]
along **all** intervals \(0\le a<b\) with \(b\to\infty\) and
\((b-a)/\log(2+b)\to\infty\). This is not just a deterministic
subsequence or convergence in width measure. No rate in the velocity
law is assumed. It does not settle individual cutoffs or prove the
marginal hypotheses.

## Raw energy notation and inputs

Write \(T=K^2,\ A=\pi/4+w,\ A_r=(\arccos w-w\sqrt{1-w^2})/2,\)
\(A_c=A-A_r,\ v=1/A_c\). Let \(X_w\) be the full eigenvalue multiset,
\(R_w\) the squared Bessel zeros \(j_{2m,n}^2\) with \(2m/j_{2m,n}>w\),
and \(C_w\) the chaotic subsequence defined by the velocity threshold
in Bai's Theorem 2. Identify multisets with counting measures, and
put \(B_w=X_w-C_w\). Work locally on compact width intervals interior
to \((0,1)\), enlarging slightly when necessary. We use:

* \(X_w[0,T]=AT/(4\pi)+o(T)\) uniformly, by Weyl and monotonicity
  with a finite width mesh; \(R_w[0,T]=A_rT/(4\pi)+O(\sqrt T\log T)\)
  by Bai (11). The ordered eigenvalues are locally log-Lipschitz
  with uniform constant by the domain deformation of Bai §3.
* For almost every \(w\), \(C_w[0,T]\sim A_cT/(4\pi)\) and
  \[
  T^{-1}\sum_{\lambda_j\le 3T}
     |-\lambda'_j/\lambda_j-v(w)1_{j\in C_w}|=o(1)             \tag{2}
  \]
  by Bai (17). Also \(B_w\) and \(R_w\) agree up to \(o(T)\)
  unmatched points and \(o(T)\) total displacement on \([0,3T]\).
  Indeed for each fixed rational \(\rho>w\), the injection in the
  proof of Bai Lemma 6.1 matches the \(R_\rho\) points between
  \(\sqrt{3T}+O(1)\) and \(3T-O(1)\) to nonchaotic points with
  displacement at most \(2/\sqrt{3T}\) by Bai Lemma 2.6 with
  \(K=\sqrt{3T}\). The remaining fractions are bounded
  by a constant times \(A_r(w)-A_r(\rho)\); let \(\rho\downarrow w\).

For a finite union \(U\) of bounded open intervals let
\(g_{Y,U}(x)=1_{\{Y(x+U)=0\}}\) for a multiset \(Y\).
Use the same definition for the signed measure \(Z_w=X_w-R_w\).
For positive measures we also write \(g_{Y,\tau}\) for \(U=(0,\tau)\).
Let \([f]_T=T^{-1}\int_0^T f(x)\,dx\).
The unconditional assertion is that, for almost every \(w\), all
such \(U,V\) and every real \(y\), the moving averages as in (1)
of the **signed** quantity
\[
 [g_{R_w,U}(x)(g_{C_w,V}(x)-g_{C_w,V}(x+y))]_T,\quad T=e^t,  \tag{3}
\]
tend to zero. The absolute value in (1) requires a further argument.

## Local transport from the original spectrum

For a signed measure use the dual seminorm given by real tests
supported in \([-T,2T]\) of sup norm and Lipschitz constant at most
one. For almost every fixed \(w\), uniformly for \(|h|\le H\) with
any fixed \(H\), we claim
\[
 \|Z_{w+h/T}-(x\mapsto e^{-v(w)h/T}x)_* C_w\|_{\rm test}=o(T).
                                                               \tag{4}
\]
First freeze \(R_w\) at the base width. In the variable \(u\)
between \(w\) and \(w+h/T\), use transported smooth tests
\(\phi_u(x)=\phi(e^{-v(w)(w+h/T-u)}x)\), so
\(\partial_u\phi_u=v(w)x\phi_u'\). Initially restrict to tests
also satisfying \(\|\phi''\|_\infty\le M\), \(M\) fixed.
Differentiating the pairing with \(X_u-R_w\) gives
\[
 \sum_j \lambda'_j(u)\phi_u'(\lambda_j(u))
       +v(w)\langle X_u-R_w,x\phi_u'\rangle .
\]
Only levels below \(3T\) enter for large \(T\), and the formula is
valid almost everywhere by absolute continuity. By (2) the first term
is \(-v(u)\langle C_u,x\phi_u'\rangle\) up to \(O(T^2 e_T(u))\),
where \(e_T\) is the left side of (2). The replacement of \(v(u)\)
by \(v(w)\) costs \(O_H(T)\). Pairing \(B_u-R_u\) costs at most
\(C_M T^2 f_T(u)\), where \(f_T\) is the minimum unmatched count
plus total displacement on \([0,3T]\), divided by \(T\). Both errors
are bounded and tend to zero almost everywhere. Finally \(R_u-R_w\)
costs \(o(T^2)\) uniformly by nesting and (11).

The averages of \(e_T+f_T\) on
\([w-H/T,w+H/T]\) tend to zero for almost every \(w\):
dominate by the supremum over \(T\ge m\), apply Lebesgue differentiation
for each integer \(m\), then let \(m\to\infty\). The suprema are
measurable by taking rational cutoffs from above (locally finite lists).
Integrating proves (4) for smooth tests, since \(Z_w-C_w=B_w-R_w\)
is negligible and unfreezing the regular spectrum costs \(o(T)\).
Mollification at any fixed small radius costs at most that radius
times \(O(T)\), with slightly enlarged support still below \(3T\);
letting the radius decrease proves (4).

In particular in normalized \(L^1(0,T)\), uniformly for bounded \(h\),
\[
 g_{Z_{w+h/T},V}(x)=g_{C_w,V}(x+v(w)hx/T)+o(1),\qquad
 g_{R_{w+h/T},U}(x)=g_{R_w,U}(x)+o(1).                       \tag{5}
\]
Indeed convolve the count windows with a smooth mollifier of radius
\(\delta\). The normalized integrated count error is \(O_V(\delta)\)
by the \(O(T)\) total variation bound. The integrated absolute
difference of smoothed counts is \(o(T)\) by dualizing against any
bounded sign function on \([0,T]\): the convolved test has bounded
sup and Lipschitz norms depending only on \(\delta,V\). For integer
counts a zero-indicator difference is bounded by the absolute count
difference. Finally dilation changes the window endpoints relative to
the displayed shift by \(O_H(1/T)\), costing \(o(1)\) after integration
since the affine center has slope near one. The same reasoning works
for \(X_{w+h/T}\) compared to the sum of frozen regular and transported
chaotic points. Thus for a common window its void equals the product
of the two right-hand void indicators up to normalized \(L^1\) error.

## A moving-window width lemma

Suppose bounded measurable \(H_j(w)\), \(T_j=2^{j/l}\) for a fixed
positive integer \(l\), have oscillation at most
\(C T_j|w-w'|+o(1)\) between \(w,w'\), uniformly locally.
For each fixed \(h\), almost surely in width, block averages of
\[
                  H_j(w+h/T_j)-H_j(w)                       \tag{6}
\]
tend to zero on every integer block ending at \(J\to\infty\)
of length \(m\) with \(m/\log(2+J)\to\infty\).
To prove this, use Lebesgue measure on a dyadic width interval inside
the domain, with dyadic conditional expectations at absolute resolutions
\(2^{-k}\). Omit finitely many initial indices. Put \(k_j=\lfloor j/l\rfloor\).
The coarse conditional expectation of (6) at level \(k_j-D\) is
\(O(|h|2^{-D})\) by cancellation except at cell ends. The error in
replacing (6) by its fine expectation at \(k_j+D\) is
\(O(2^{-D})+o(1)\). The difference of expectations is a bounded
martingale difference on each residue class modulo \(l(2D+2)\),
since the preceding fine level precedes the next coarse one.
Azuma's inequality and a union bound give for each fixed tolerance
\(\varepsilon>0\) a block deviation probability at most
\(C_D\exp(-c_{D,\varepsilon}m)\) for the average of these differences.
Summing over all lengths \(m\ge C_{D,\varepsilon}'\log(2+J)\) and
endpoints is finite for large enough \(C_{D,\varepsilon}'\).
Borel–Cantelli, then countable tolerances and \(D\to\infty\), prove
the lemma. Countably many interior dyadic intervals suffice.

It applies to normalized products of the \(R,Z,X\) void indicators
on any fixed subinterval of \(x/T_j\in[0,1]\), products of their
means and absolute differences thereof. Indeed a displaced point
costs at most twice the number of intervals times its displacement
in integrated count error; use the log-Lipschitz eigenvalues and
the nested regular count bound (11), which gives normalized cost
\(O(|w-w'|)+o(1)\). For \(T_j|w-w'|>1\) boundedness suffices.
One may take all rational window endpoints, rational subintervals,
rational \(h\), and all \(l\) on the same full-measure set.

Apply (6) to a product of \(R,Z\) voids on each subinterval and
use (5). This gives invariance in block average under replacing the
chaotic argument \(x\) by \(x+v(w)hx/T_j\). Any fixed translation
\(y\) can be approximated on \(\delta\le x/T_j\le1\) by these shifts
with a different rational \(h\) on each member of a fine fixed
partition. A uniform shift error \(\varepsilon\) costs \(O(\varepsilon)\)
in normalized integral, since changes require a point within
\(\varepsilon\) of a translated endpoint. Discard the initial fraction
\(\delta\) and send both errors to zero. The same endpoint estimate
extends to real window endpoints. This proves (3) on the grids.

## Absolute factorization under a marginal hypothesis

Fix a raw length \(\tau>0\). At the width in question suppose one
of \(f=g_{R_w,\tau}, g=g_{C_w,\tau}\) has a mean \(p\) and centered
autocorrelations \(c(z)\) at every lag with
\(M^{-1}\int_0^M c(z)dz\to0\), as in Bai Corollary 6(a).
Apply the lemma to
\[
 \left|[g_{X_w,\tau}]_{T_j}
       -[g_{R_w,\tau}]_{T_j}[g_{Z_w,\tau}]_{T_j}\right|.
\]
By (5) its block averages agree up to \(o(1)\) with those of
\(\left|[f(x)g((1+v(w)h/T_j)x)]_{T_j}-[f]_{T_j}[g]_{T_j}\right|\)
for every fixed rational \(h\); dilation changes a full mean by
\(O_h(1/T_j)\). Center the mean-ergodic factor at \(p\), the
other at its empirical mean. If the former is \(f\), change variables
to put the dilation on it instead, losing \(o(1)\) at the endpoints.
Thus we have absolute inner products on normalized \([0,T_j]\)
of a common vector of norm at most one with vectors
\[
       u_h(x)=a((1\pm v(w)h/T_j)x)-p ,
\]
where \(a\) is the mean-ergodic indicator. Replacing an inverse
dilation by its linear expansion costs \(o(1)\) by the endpoint estimate.

For any fixed integers \(h,h'\), their Gram entries converge to
\(\int_0^1 c(v(w)|h-h'|u)\,du\). Indeed change variables by the
first dilation, partition \(x/T_j\) into fixed small subintervals
and freeze the relative shift in each. Constant-lag limits on
subintervals follow by differencing prefix limits; the integrated
freezing error tends to zero by the endpoint estimate (each point
can contribute only near the endpoints of the actual affine window).
Autocorrelations are continuous by the same translation estimate.
These limiting entries tend to zero as \(|h-h'|\to\infty\).
For \(h=1,\ldots,H\) the mean absolute inner product is bounded by
\[
 \left(H^{-2}\sum_{h,h'=1}^H|\langle u_h,u_{h'}\rangle|\right)^{1/2}
\]
by choosing signs and Cauchy–Schwarz. First pass to long blocks at
fixed \(H\), then let \(H\to\infty\). This proves vanishing moving
block averages of the absolute factorization error. The \(Z\) mean
can be replaced by the \(C\) mean by (5) at zero shift.

## Passage to spacings

Assume in addition the two marginal void limits of Bai Corollary 6(c)
at all lengths, with the preceding mean-ergodicity hypothesis at
each length. Raw length \(\tau=4\pi s/A\) corresponds to unfolded
length \(s\). The normalized raw void means and unfolded void means
then differ by \(o(1)\): discard energies below \(\sqrt T\), where
the relative length is negligible, and above that cutoff the Weyl
map derivative is \(A/(4\pi)+O(T^{-1/4})\); use the integrated
endpoint estimate. The almost-sure grid conclusions extend from
rational raw lengths by uniform Lipschitz bounds on the means.
Thus the full void means converge in block mean absolute error to
\(e^{-\mu_r s}E_1(\mu_c s)\).

For either (3) or the raw void estimates one can replace grid averages
by continuous averages in \(t=\log T\): the normalized integrals of
fixed bounded functions change by \(O(1/l)\) between neighboring grid
points, with at most two partial cells at the ends. Let \(l\to\infty\).
For the full unfolded void at fixed \(s\), the mean equals
\((N_w(T)-1)^{-1}\sum_{i<N_w(T)}(s_i-s)_++o(1)\):
the terminal uncovered length is \(o(T)\) by Weyl, and finitely many
early irregularities cost \(o(1)\). This convex sum has right derivative
\(F_{w,\sqrt T}(s)-1\). For \(s>0\) sandwich that derivative by
two secants of fixed step less than \(s\), take moving averages of
absolute errors, then let the step shrink using differentiability of
the target. Finally monotonicity and a finite mesh of target CDF
values control the supremum, including both tails since the target
starts at zero and tends to one. This proves (1). Sparse exceptional
scales remain possible, so the full almost-every-width limit and the
short-spacing intercept of the question remain open.
