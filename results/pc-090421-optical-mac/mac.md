# A finite-budget optical MAC region from pure helper decompositions

Partial result for [PC-90421](https://openrsi.foundation/openrsi-physics/commons/p/PC-090421/).
Use the unassisted product-encoder model of [3511](https://github.com/OpenRSI-Foundation/physics-commons/issues/3511).
Let $t=\eta$, $q=1-t$, $E=N_A$, $B=N_B$ and
$g(s)=(1+s)\log_2(1+s)-s\log_2 s$. Put
$$
 d=qE+tB,\quad v=\sqrt{(1+E+d)^2-4qE(E+1)},\qquad
 n_\pm=(v-1\pm(E-d))/2,
$$
$$
 S=g(n_+)+g(n_-),\qquad C=g(tE+qB),\qquad L=g(tB).
$$
For $0<t<1/2$ the following pentagon intersected with nonnegative
rates lies in the **unrestricted** capacity region:
$$
 R_A\le\min(C,S)-L,\qquad R_B\le g(qB)-L,\qquad
 R_A+R_B\le C-L.                                           \tag{1}
$$
One can interchange senders and reflect transmissivity. Moreover,
when $S\le C$ the Alice bound is exact for the **regularized
conditional Holevo optimization with fixed iid circular Gaussian
coherent modulation at Alice**, even allowing arbitrary Bob ensembles
entangled across uses with average energy at most $B$ per use.
This is not a converse for general Alice codes.

For example $t=1/4,E=1/10,B=1$ gives $S\simeq1.17813<C\simeq1.75437$.
The corner $(S-L,C-S)$ is approximately $(0.27572,0.57624)$ bits/use.
The first coordinate exceeds even $g(t(B+1)E/(1+tB))\simeq0.24460$,
an upper bound on the *displayed Alice formula* of
[5362](https://github.com/QingyunQian/OpenProblemHunter/blob/70a5e3f8abc525496dc767b42222ada5c600dd0d/problems/PC-090421-advance/proof.md)
at these budgets. Indeed its rate is $\alpha g(T(N)E/\alpha)$,
$T(N)=t(N+1)/(1+tN)$, increasing in both $N$ and $\alpha$ by
monotonicity and concavity. For $N\le1$ set $\alpha=1,N=1$ for
an upper bound. For $N>1$ its constraints $h>g(N)/R$, $R<1-2t$,
$\alpha(1+2h)<1$ give $\alpha<1/9$, so even replacing $T(N)$ by
one gives at most $g(0.9)/9<0.211$.
The comparison is not with the optimal code. Unlike the fixed-seed
Gaussian class of [3993](https://github.com/OpenRSI-Foundation/physics-commons/issues/3993),
the new code uses block ensembles of generally non-Gaussian pure states.

## The conditional converse

Take iid complex Gaussian coherent amplitudes $X$ of variance $E$;
their average input is thermal $\tau_E^{\otimes n}$. Refine Bob's
independent label $Y$ to pure states. This cannot decrease
$I(X;C^n|Y)$ by the chain rule and independence. For a pure Bob
word $\sigma$, purify each averaged Alice mode by a reference $r$.
Write $\mathcal M$ for the channel from Bob to $(r,d_{\rm out})$
after the splitter with this purified Alice input. For each fixed
coherent Alice word the receiver entropy equals that of the lost
port, namely $S_{\rm vN}(\mathcal L_t^{\otimes n}(\sigma))$, since
Alice's displacement affects only means. At the average Alice
input the receiver entropy equals that of $\mathcal M^{\otimes n}(\sigma)$
by purity. Thus the conditional Holevo quantity is the average of
$$
 \Delta_n(\sigma)=S_{\rm vN}(\mathcal M^{\otimes n}(\sigma))
                 -S_{\rm vN}(\mathcal L_t^{\otimes n}(\sigma)).
$$

There is a channel from $\mathcal M$ to $\mathcal L_t$. In independent
vacuum modes $u,w$, write $a=\sqrt{E+1}\,u+\sqrt E\,w^\dagger$,
$r=\sqrt{E+1}\,w+\sqrt E\,u^\dagger$. From
$d_{\rm out}=-\sqrt q\,a+\sqrt t\,b$ extract
$(d_{\rm out}+\lambda r^\dagger)/\sqrt{1-\lambda^2}$ with
$\lambda=\sqrt{qE/(E+1)}$. This cancels the creation noise, leaving
pure loss of transmissivity $t(E+1)/(1+tE)\ge t$; attenuate again.
This operation is only a mathematical comparison on the complementary
system, not access to a reference in the code.

It follows that $\Delta_n$ is concave by Holevo data processing,
and at most the sum of the one-site differences by contraction of
total correlation. At a fixed single-site energy $b_0$ the maximum
is reached by $\tau_{b_0}$. Indeed phase averaging can only increase
the difference by concavity and covariance (rotate the reference
oppositely). The phase-averaged input has the thermal first and second
moments. Both outputs therefore have the same moments as the respective
Gaussian reference outputs. Their entropy deficits from those Gaussian
outputs are relative entropies since the Gaussian log densities are
quadratic. Contraction under the channel just constructed gives the
claim. At zero energy only vacuum is possible; for positive $E,b_0$
both Gaussian references are faithful. All entropies are finite under
the stated energy bounds.

The maximum as a function of $b_0$ is concave by mixing maximizers,
and nonnegative since the difference on every pure input is a Holevo
quantity. It is thus nondecreasing on the positive half-line. Jensen
over sites and words gives $I(X;C^n|Y)/n\le\Delta_1(\tau_B)=S-L$.
Indeed the two-mode output on $r,d_{\rm out}$ has thermal marginal
occupations $E,d$ and anomalous covariance of magnitude
$\sqrt{qE(E+1)}$, giving symplectic occupations $n_\pm$ by two-mode
squeezing. This derivation of the bound does not require $t<1/2$.

## A block ensemble attaining the smaller entropy

We show that for arbitrarily long blocks Bob can choose an ensemble
of pure words, with average input approaching the thermal product
in the per-site sense specified below, such that
$$
 \frac1n S_{\rm vN}(C^n|Y)\ \ge\ \min(C,S)-o(1).             \tag{2}
$$
The device is [Smolin, Verstraete and Winter, Theorem 1](https://arxiv.org/abs/quant-ph/0505038):
for a finite-dimensional pure tripartite source, a rank-one measurement
of the third party across copies gives average pure entanglement
between the first two approaching the smaller marginal entropy per
copy. Here those parties are the receiver and the joint system
of Alice's reference and the lost port. The third party is Bob's
purification of his thermal input. Its measurement commutes with
the splitter, so the outcomes merely specify a pure input ensemble
for Bob. No measurement outcome is supplied free to Charlie, and
no entanglement is shared by the senders.

Here are details allowing use of the finite-dimensional theorem.
First truncate both thermal inputs to levels $0,\ldots,m$ and
renormalize, purifying in the number basis. The splitter conserves
total number so all three parties now have finite support. For fixed
$m$ use the theorem at large $n$ with arbitrarily small slack.
Bob's ensemble average is exactly the product of truncated thermals
and the two marginal entropies per source copy tend to $C,S$ as
$m\to\infty$ by energy-constrained entropy continuity (fixed mode
counts, bounded first energy moments and trace-norm convergence).

Restore the true thermal Alice average, keeping Bob's ensemble fixed.
The entropy loss per site is uniformly small even though $n$ was
chosen after $m$. Replace one Alice marginal at a time. The other
receiver sites have unchanged marginal for each $Y=y$. Write the
full Alice thermal as $(1-\delta)$ times its normalized truncation
plus $\delta$ times its tail, with $\delta=(E/(1+E))^{m+1}$.
By concavity of conditional entropy and
$|S_{\rm vN}(C_i|C_{\ne i})|\le S_{\rm vN}(C_i)$, the decrease at
each replacement averaged over $y$ is at most
$$
 \delta\,[g(tE+qB)+g(t(m+1+E)+qB)] .
$$
Here the tail mean is $m+1+E$, and the Alice states are centered;
use thermal maximal entropy and Jensen over Bob's local energies.
This proves (2) in the successive limits. Only the averaged input
was being replaced; Alice's actual ensemble is the coherent modulation.

## Independent coding

With the above independent letters, $S_{\rm vN}(C^n|X,Y)/n\le L$
by purity for each input pair, displacement covariance on the lost
port and the thermal entropy bound there after removing displacements.
Also $S_{\rm vN}(C^n|X)/n\to g(qB)$ because Bob's average is the
truncated thermal product and Alice's coherent displacements are
known in this conditional entropy. Similarly $S_{\rm vN}(C^n)/n\to C$.
Together with (2) these are the three Holevo bounds in the
[classical-quantum MAC coding theorem](https://arxiv.org/abs/quant-ph/9807019)
applied to independent block letters. For $t<1/2$ both individual
bounds are nonnegative ($S-L\ge0$ by concavity), and the sum bound
allows the stated Alice endpoint. The corner at $S\le C$ is feasible
because $C-S\le g(qB)-L$ by data processing on the purified thermal
inputs: Alice's displacement Holevo information with Bob's reference
included at the receiver is $S-L$ by purity and without it is
$C-g(qB)$. This last comparison is an entropy inequality only.

For operational coding first use budgets slightly below the prescribed
ones. At each fixed block length approximate Alice's Gaussian law
by bounded finite constellations by tail truncation and fine rounding.
Mean energies converge and the averaged output entropies converge by
energy-constrained continuity; the conditioned coherent entropies
are displacement invariant. A finite output cutoff with a failure
flag likewise approximates all Holevo quantities for the fixed finite
ensemble. Thus ordinary finite-alphabet MAC codes suffice. Independent
random codebooks obey the separate average costs with probability
tending to one by concentration across block letters; select a good
deterministic pair. Zero-rate users can use a single typical sequence.
Pad unused positions by vacuum, take coding slack to zero and use
closure. The entropy continuity used above is the oscillator case of
[Winter's energy-constrained continuity bounds](https://arxiv.org/abs/1507.07775).
