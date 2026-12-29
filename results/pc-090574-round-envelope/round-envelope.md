# A uniform polynomial round cutoff for fixed-block LOCC optimization

This is a partial result for [two-way distillation](https://github.com/OpenRSI-Foundation/physics-commons/issues/4151).
At any specified block length, the optimal Bell overlap over **all**
finite rounds has computable two-sided enclosures. In fact an explicit
round bound polynomial in the block input dimensions and inverse error
works for every input, independently of the output dimensions. The same
argument gives a uniform approximation of the channel closure.

This addresses a different limit from [Qian and Yu's cutoff criterion,
§§1–2](https://github.com/QingyunQian/OpenProblemHunter/blob/b7f80b5bfbd9465bef684e65fac1ebec2489e1d1/problems/PC-090574-locc-rate/README.md).
Their slowly growing schedule suffices for the *asymptotic rate*, by
moving to larger blocks; their bounded-tree optimization does not
certify what additional rounds can gain on the **same** block.
[Their coarse-query reduction](https://github.com/OpenRSI-Foundation/physics-commons/issues/5373)
requires an asymptotic rate oracle. We use no such oracle. We do not
bound the remaining block-length limit.

## The bound

Let the two local input dimensions be \(a,b\) (in the question,
\(d_A^n,d_B^n\)). Allow a fixed reference system, any input state
\(\sigma\) including that reference, and any terminal test \(0\le E\le I\)
on the outputs and reference. The reference is untouched. Let \(F_j\)
be the supremal acceptance probability with at most \(j\) one-party
message stages, followed by local channels; the speaker may depend on
the history. Let \(F_*=\sup_j F_j\). For rational \(0<e<1\), set
\[
 q=a^2+b^2,\quad L=\max(a,b),\quad
 \delta=e/4,\quad r=\delta/(2Lq),\quad C=200q/r^2,\qquad
 T=\lceil 2ab(2+C)/e\rceil .
\]
Then
\[
                         F_T\le F_*\le F_T+e.                 \tag{1}
\]
All spaces in the argument are finite dimensional. Countable classical
branches do not change a supremum: at finite depth keep finitely many
leaves carrying probability arbitrarily close to one and complete the
pruned tree by abort channels. Equivalently one can use the finite
width results of [Leung, Winter and Yu](https://arxiv.org/abs/1904.10985)
for finite-round optimization; below we give the width argument for
this objective directly.

## Local effects as the state variables

Let \(K\) be the product of the two trace-one positive matrix sets,
with root \(o=(I_a/a,I_b/b)\). Write \(S=\sqrt X\otimes\sqrt Y\)
for \((X,Y)\in K\), suppressing identities on the reference.
Define \(f_j(X,Y)\) as the best acceptance **without normalization**
starting with \(S\sigma S\) and \(j\) remaining stages. Thus
\(0\le f_j\le1\) and \(ab f_j(o)=F_j\). These functions are continuous:
all continuation tests pulled back through channels lie between zero
and identity, hence the supremum is Lipschitz in the trace norm of
the filtered input, which depends continuously on \(X,Y\).

Write \(A f\) for the supremum of \(\sum_i p_i f(X_i,Y)\) over finite
convex decompositions \(X=\sum_i p_i X_i\); define \(B f\) for \(Y\).
These are separate upper concave envelopes in the indicated variable.
We have
\[
                   f_{j+1}=\max(A f_j,B f_j).                \tag{2}
\]
Indeed Alice's first instrument can retain all private Kraus indices
coherently, giving one map \(K_i\) per public outcome. The cumulative
effect is \(\sqrt X K_i^\dagger K_i\sqrt X=p_i X_i\), with \(p_i\)
its trace; zero terms vanish. Polar decomposition leaves only an
isometry on the range after \(\sqrt{p_i X_i}\), reversible there
by local channels. Conversely the maps
\(\sqrt{p_i X_i}\,X^{-1/2}\) using the support inverse are complete
on the support of \(X\) and can be completed on its kernel. They
implement the split exactly. Operations by the nonspeaking party
before receipt can be deferred, since they commute with the speaker's
local operation. Bob's argument is identical. The \(p_i\) are effect
weights, not actual outcome probabilities; homogeneity of the
unnormalized payoff accounts for this distinction.

For fixed \(j\), the convex hull of the graph over Alice's variable
at fixed \(Y\) is compact. Carathéodory gives at most \(a^2+1\)
terms (trace-one affine dimension \(a^2-1\), plus one payoff coordinate);
likewise \(b^2+1\) for Bob. Terminal local channels have compact Choi
descriptions. Thus the suprema at finite depth are maxima, and rational
input and test data give a real-algebraic optimization by (2), positive
matrix square roots and real quantifier elimination.

## A bounded-depth average gives an upper certificate

Put \(u=T^{-1}\sum_{j=0}^{T-1} f_j\). By (2), averaging any one split
and telescoping gives
\[
       0\le Au-u\le 1/T,\qquad 0\le Bu-u\le1/T.              \tag{3}
\]
The pointwise error here cannot just be charged at every subsequent
round. We turn it into a curvature error and remove it **once**.

Use Hilbert-Schmidt orthonormal real coordinates on the two trace-zero
spaces separately. Let \(Z\) have independent coordinates with density
\(r^{-1}\kappa(t/r)\), where
\(\kappa(t)=(35/32)(1-t^2)_+^3\). Its mean is zero and its total
Euclidean norm is at most \(qr\). For \(x=(X,Y)\) define
\[
                U(x)=\mathbb E\,u((1-\delta)x+\delta o+Z).
\]
The arguments are interior even for boundary \(x\), since each
local perturbation has operator norm at most \(\delta/(2L)\).
The same is true on a neighborhood of \(K\).

Replace \(u\) in this formula by \(Au\). The resulting function is
concave in \(X\) because every translated contracted segment stays
in \(K\). The difference is a smoothed function of sup norm at most
\(1/T\) before smoothing, by (3). Its second derivative in any unit
direction is bounded in absolute value by \(C/T\): the product kernel
has each second partial derivative of \(L^1\) norm at most \(200/r^2\)
by \(\|\kappa'\|_1< 4,\ \|\kappa''\|_1< 200\) (differentiate the
displayed polynomial), and a unit direction has squared \(\ell^1\)
norm at most \(q\). Contraction contributes a factor at most one.
One may extend the bounded difference by zero outside \(K\) before
differentiating the kernel; the convolution samples only the interior.
The envelope is measurable, for instance by the compact finite split
description. Replacing by \(Bu\) gives the same bound for Bob.
Consequently
\[
 W(X,Y)=U(X,Y)+\frac C{2T}
               (2-\operatorname{Tr}X^2-\operatorname{Tr}Y^2)
\]
is separately concave and dominates \(U\).

Each perturbed local effect \(X'\) satisfies \(X'\ge(1-\delta)X\)
and similarly for \(Y'\). From the filtered input for \(X',Y'\),
the parties can locally apply the contractions
\(\sqrt{1-\delta}\sqrt X(X')^{-1/2}\) and its Bob counterpart,
then use the original terminal channels on success and any filler
on local failure. No communication or common success flag is needed:
the joint success term alone contributes \((1-\delta)^2 f_0(X,Y)\)
and all other contributions are nonnegative. Thus
\(W\ge U\ge(1-\delta)^2 f_0\). By separate concavity and (2),
\(W\ge(1-\delta)^2 f_j\) for **every** \(j\).

At the root the contraction fixes \(o\). Average the two independent
noise blocks in succession using (3) and Jensen for the corresponding
concave envelopes. This gives \(U(o)\le u(o)+2/T\). Hence
\[
 (1-\delta)^2 F_*\le ab W(o)\le F_T+ab(2+C)/T .
\]
Since \(F_*\le1\), the gap is at most \(2\delta+ab(2+C)/T\le e\),
as claimed.

## Operational consequences and the missing limit

For Bell overlap take trivial reference and the desired Bell projector.
Use \(e=2^{-m-1}\), bracket \(F_T\) by rationals to width \(e\),
then enlarge the upper endpoint by \(e\). This halts for every fixed
block, with no supplied message or round budget. In particular it
decides the promised fixed-block gap problem \(F_*\le s\) versus
\(F_*\ge t\) for any rational \(s<t\).

One can also approximate a **single channel** uniformly over tests.
Use as input the normalized maximally entangled vector projector
between the joint input and a reference of dimension \(ab\), so that
outputs are normalized Choi states. For any channel in the closure
of finite-round LOCC, its Choi state differs in trace distance by
at most \(e\) from the convex hull of the depth-\(T\) Choi states.
Indeed for each effect the support-function gap is at most \(e\)
by (1); minimax interchanges the minimum over the compact convex hull
and maximum over effects of the tested difference, whose latter
maximum is trace distance. Here one may take the closed convex hull;
finite mixtures approximate it arbitrarily well and need only one
extra message to select the channel. For an exact compactness argument
the bounded-width trees above already attain every support maximum,
so their compact convex hull suffices. The normalized Choi trace
distance bound implies half diamond distance at most \(ab e\):
any pure reference-input vector is obtained from the normalized
maximally entangled vector by a reference filter of norm at most
\(\sqrt{ab}\), and purification covers mixed inputs. The reference
is a test device, not a resource for the implemented protocol.

In particular, for a rational bipartite channel its distance to the
closure in half diamond norm is computable. Minimize that distance
over the compact convex hull of the bounded trees: the answer is an
upper bound, and subtracting \(ab e\) gives a lower bound by the
triangle inequality. This is again a finite real-algebraic problem:
use at most one more mixture component than the ambient real Choi
dimension, and maximize output trace distance over pure test states
with reference dimension \(ab\) (Schmidt decomposition suffices).
This is a gap test, not a decision at distance exactly zero.

The round cost is polynomial in **block dimensions**, not necessarily
in the number of copies. In particular (1) does not bound how far a
fixed block's achievable rate lies below the asymptotic optimum.
Neither a terminating two-sided algorithm for the original rate nor
its impossibility follows here.
