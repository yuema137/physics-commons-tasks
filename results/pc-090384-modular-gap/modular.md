# Which homodyne lists permit modular separation with a gap?

This is a method boundary for [the finite-energy homodyne problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3367),
not a counterexample to its assertion. Put \(X_p=p_1 Q+p_2 P\) and
\(W_p=\exp(i\sqrt{2\pi}X_p)\). Measure phases in turns on
\(\mathbb T=\mathbb R/\mathbb Z\). For a nonzero vector \(u\) let
\(K_p(u)\) be the closed support of its spectral measure for \(W_p\).
Rescaling the nonzero representative \(p\) selects a modular period on
its line.

**Two-line obstruction.** For any nonzero \(u,v\in L^2(\mathbb R)\),
if \(\det(p,q)\) is irrational, then at least one of
\[
 K_p(u)-K_p(v),\qquad K_q(u)-K_q(v)
\]
is the entire circle. Thus two independently chosen periodic masks,
even with arbitrarily fragmented closed supports and arbitrary packets,
cannot strictly separate the packets in both readings. In fact even
allowing independent relative phase shifts of the masks does not help.

**Classification.** For a finite nonempty list of distinct quadrature
lines, the following are equivalent:

1. Some two nonzero packets, not necessarily related by shifts, have
   disjoint closed modular supports on each line for some choice of
   nonzero representative per line.
2. A single real determinant-one change of coordinates gives integer
   representatives on all these lines.
3. There are two orthonormal Schwartz packets as in 1.

Consequently a construction using strict modular separation of at least
two packets on all but at most one line, and allowing unrestricted matching
on the remaining line, can give exact orthogonal finite-energy partners
**precisely** on the projectively integral lists with at most one exception.
Here the packets are the components being separated, not the partners.
The sufficiency statement uses the explicit construction below. In the
necessity statement neither the superposition coefficients nor the
mechanism on the last line matter.

## What is and is not assumed

[Fang and Hou, §5.4](https://arxiv.org/abs/2612.01046) leave energy uncontrolled.
[Titov](https://github.com/DTitovAI/physics-commons-research/blob/80b331e3133b4fc8374cef1c82a1e3400f033eaf/pc-90384-four-quadratures/proof.md)
proves sufficiency with one exception. The accompanying
[two-irrational-line obstruction](https://github.com/DTitovAI/physics-commons-research/blob/80b331e3133b4fc8374cef1c82a1e3400f033eaf/pc-90384-four-quadratures/barrier.md)
requires fixed finite Weyl sums working for every seed on an open Zak
patch. [Yu and Qian](https://github.com/OpenRSI-Foundation/physics-commons/issues/3535)
give a residual-seed obstruction. [Zhang and Cui, §2](https://github.com/DelicateNorman/pc-90384-height/blob/52714bb6b50319d991ed539dc96e335452ca2441/submission/proof.md)
allow fragmented mutually singular laws but assume representatives in a
common area-one lattice and translates of one seed. The
[improved energy construction](https://github.com/OpenRSI-Foundation/physics-commons/issues/4688)
does not remove the angle restriction.

Our question is whether one can dispense with the common lattice by
choosing independent periods and specially tailored individual packets
while retaining gaps. The answer is no. The gap condition is stronger
than mutual singularity: we do not address interlaced supports with no
clearance, nonperiodic separation, or general cancellation of interference.
In particular the result classifies the angle lists for this mechanism,
not every exact partner pair.

## A Fourier lemma

Use \(\widehat f(\xi)=\int f(x)e^{-2\pi i x\xi}\,dx\).
Fix irrational \(\alpha\), a nonempty open arc \(I\subset\mathbb T\),
and distinct \(c_1,\ldots,c_r\in\mathbb T\), \(r\ge1\).
For some \(\epsilon>0\) there is no nonzero \(f\in L^2\) satisfying
\[
 x\bmod1\in\bigcup_j B(c_j,\epsilon)\quad\text{on the support of }f,
 \qquad \widehat f(\xi)=0\quad\text{a.e. where }\alpha\xi\bmod1\in I.
\]

For each \(y\in\mathbb T\) choose integers \(n_l=n_0+lh\),
\(0\le l<r\), such that \(y+n_l\alpha\in I\) and the numbers
\(e^{-2\pi i h c_j}\) are distinct. Indeed choose \(n_0\) to hit the
middle of the arc and take \(h>0\) with \(h\alpha\) sufficiently close
to zero modulo one. Require \(h\equiv1\bmod D\), where \(D\) is a
common multiple of the denominators of all rational pairwise differences
of the \(c_j\) (use 1 for an empty list). This still gives a dense orbit
and guarantees distinctness. The same shifts work on a neighborhood of
\(y\); choose a finite cover and partition the circle measurably subordinate
to it. None of these choices depends on \(\epsilon\).

Split \(f=\sum f_j\) by the disjoint neighborhoods, taking \(\epsilon\)
small. For each of the finitely many shifts \(n\), Plancherel gives
\[
 \left\|\widehat f(\cdot+n)-\sum_j e^{-2\pi i n c_j}\widehat f_j\right\|_2
 \le 2\pi |n|\epsilon\|f\|_2
\]
by the pointwise multiplier estimate on each piece. On the preimage of
a partition cell under \(\xi\mapsto\alpha\xi\bmod1\), all corresponding
\(\widehat f(\xi+n_l)\) vanish. The coefficient matrix is Vandermonde
times an invertible diagonal matrix. Inverting on each cell and summing
squared norms yields
\(\|f\|_2^2=\sum_j\|\widehat f_j\|_2^2\le C\epsilon^2\|f\|_2^2\)
with fixed finite \(C\), proving the lemma.

## First contact forces a contradiction

By a determinant-one coordinate change, implemented by a metaplectic
unitary as in Titov's proof, send \(p,q\) to
\((\sqrt{2\pi},0),(0,\alpha/\sqrt{2\pi})\), where \(\alpha=\det(p,q)\).
The two readings are now \(x\bmod1\) and \(\alpha\xi\bmod1\).
Write \(A,B\) for the respective position supports of \(u,v\) on the
circle, and \(C,D\) for their corresponding frequency supports.

Suppose both difference sets are proper. Choose an open arc \(I\)
disjoint from \(C-D\). For every real \(t\) the function
\[
 f_t(x)=u(x+t)\overline{v(x)}
\]
is in \(L^1\); it is also in \(L^2\) for almost every \(t\), since
\(\int\|f_t\|_2^2dt=\|u\|_2^2\|v\|_2^2\).
Its Fourier transform vanishes whenever \(\alpha\xi\bmod1\in I\):
by Plancherel the defining integral pairs a translate of \(u\) with
a modulation of \(v\), whose Fourier supports are disjoint there.
The position support modulo one is contained in \(B\cap(A-t)\).

Let \(t_0\) be the left endpoint of a complementary arc of the compact
nonempty set \(A-B\), so \(t_0+(0,\eta)\) misses the difference set
for some \(0<\eta<1\). The contact set \(B\cap(A-t_0)\) is nonempty
and **finite**: two of its points separated by a positive oriented
distance below \(\eta\) would give a forbidden difference by pairing
the later point plus \(t_0\) with the earlier one. Compactness now puts
\(B\cap(A-t)\) inside the lemma's neighborhoods of the contact points
for all \(t\bmod1\) in some open neighborhood \(U\) of \(t_0\)
(otherwise take a convergent subsequence).
The lemma forces \(f_t=0\) for a.e. such \(t\).

Yet integrating \(\|f_t\|_2^2\) over this periodic set of \(t\) gives
\[
 \iint \mathbf1_U((y-x)\bmod1)|u(y)|^2|v(x)|^2\,dy\,dx>0.
\]
Indeed \(t_0\in A-B\), and small neighborhoods of the two realizing
points have positive spectral mass. This contradiction proves the
two-line assertion.

## From two lines to the exact angle class

For 1, disjoint compact sets have a difference missing zero. Therefore
all pairwise determinants of the chosen representatives are rational.
With two distinct representatives \(p_1,p_2\) ordered for positive
determinant \(\delta\), all others are rational combinations of them
by Cramer's rule. Send this basis to
\(\sqrt\delta\,e_1,\sqrt\delta\,e_2\) by a determinant-one map.
Rescaling each resulting line gives integer columns. A single line
is immediate. This proves 2; it concerns the lines, not integrality of
the originally chosen periods.

For 2 to 3 and the extra-line claim, use Titov's construction in the
integer frame. Take \(s\) on the exceptional line, or any unused line.
For a unit Schwartz seed with smooth Zak transform supported in a tiny
open square about zero (period \(\sqrt{2\pi}\)), the \(W_r\) law for
each integer column \(r\) lies in an arbitrarily small arc about
\(r_1r_2/2\) turns. This follows from the Zak multiplier
\((-1)^{r_1r_2}e^{2\pi i(r_1 t+r_2 u)}\); smooth interior support gives
Schwartz decay by Fourier integration by parts. The three packets
\(\psi_j=W_{j\lambda s}\psi\), \(j=-1,0,1\), have arcs shifted by
\(-j\lambda\det(r,s)\). Choose \(\lambda>0\) small to avoid coincidences
on every old line and then shrink the square to make all three closed
arcs disjoint on each. This gives 3 and orthonormality; 3 implies 1.
For at least one old line, form
\[
 \psi_0/\sqrt2\ \pm\ i(\psi_{-1}+\psi_1)/2 .
\]
These are orthogonal unit vectors. On old lines disjoint modular support
implies disjoint full supports for the packets, while on \(s\) the two
multipliers \(1/\sqrt2\pm i\cos(\sqrt{2\pi}\lambda x)\) have equal modulus.
Pullback preserves Schwartz regularity. A singleton list may simply
be treated as an old line.

For example, no such strategy works on slopes \(0,1,\infty,\pi,\pi^2\),
even with one free reading. Every four-subset has an irrational cross
ratio: up to reordering the five values are
\(\pi,\pi^2,\pi,1+\pi,(1+\pi)/\pi\)
(obtained by normalizing three points to \(0,1,\infty\)).
Integer representatives would give a rational cross ratio. This excludes
all choices of the exceptional reading, periods and packets, but leaves
the original finite-energy existence question for these five lines open.
