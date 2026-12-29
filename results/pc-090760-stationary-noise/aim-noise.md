# A binomial component of stationary active Ising magnetization

Partial result for [PC-90760](https://github.com/OpenRSI-Foundation/physics-commons/issues/5797),
in particular the possible exponents in Beyond 3(a).

Use the stated continuous-time rates, with fixed positive parameters,
$N=\lfloor\rho_0 L^2\rfloor$, total spin $M$ and stationary polarization
$\Phi_L=\mathbb E_{\mu_L}|M|/N$. At **every** such tuple, including
$(8,2,0.1,1)$,
$$
 \liminf_{L\to\infty}L\Phi_L>0.
$$
Thus no power upper bound in 3(a) can have exponent greater than one,
even with an arbitrarily large fixed prefactor. Even $o(L^{-1})$ is
impossible. This is a lower bound, not the requested upper bound;
it does not decide whether $\Phi_L$ vanishes or whether order exists.

[Submission 8954](https://github.com/OpenRSI-Foundation/physics-commons/issues/8954)
([fixed text](https://github.com/fykuang02/open-problem/blob/cfe82d7e72035e653ec7e8dd84896043d942925e/problems/PC-90760/README.md))
gives $\mathbb E M(t)^2/N^2\le C(1+t)^2/L^2$ from iid uniform
positions and fair spins, hence a relaxation obstruction conditional
on order. That upper estimate does not control stationary small-ball
probabilities. Here the initial state is unrestricted, including
arbitrary occupation piles, and the bound persists for all large times.

## Decomposition

There are constants $\tau,\delta,c>0$ depending only on the rates
such that for every initial law and $t\ge\tau$, with $k=\lfloor\delta N\rfloor$,
$$
 {\cal L}(M(t))=(1-p)\,{\cal L}(R+S_k)+p\,\nu,
 \qquad p\le e^{-cN}.
$$
Here $S_k$ is the sum of $k$ independent fair signs, independent of
the integer $R$, and $\nu$ is an exceptional law. In fact the $k$
signs on the good event can be taken to be actual terminal spins,
independent of the revealed history specifying their labels, all
terminal positions and the other terminal spins.

Label the particles arbitrarily and use fresh clocks on the last
interval of length $\tau$. The labelled construction projects to
the given count process. Independently for each label use:

1. Hop attempts at total rate $4D+v$, with the specified direction
   probabilities given its spin.
2. Resets to an independent fair sign at rate $2e^{-\beta}$.
3. Proposals at rate $e^\beta$, marked by independent
   $J\sim{\rm Poisson}(2\beta)$. Ignore $J=0$. Otherwise sample $J$
   labels uniformly with replacement at the proposing particle's
   current site (including itself in the pool), and flip it if all
   sampled spins oppose its own.

If $q$ is the local fraction of its own sign, the actual flip rate is
$$
 e^{-\beta}+e^\beta\left(e^{-2\beta q}-e^{-2\beta}\right)
 =e^{-\beta(2q-1)}.
$$
In particular the proposal cost is independent of occupancy. The
construction also works with the original hopping convention in
3(b), replacing the total hop rate by $4D$.

Expose hop and proposal schedules and proposal sizes, not resets.
Let $B$ charge one per hop and $1+J$ per proposal, even ignored ones.
Set
$$
 A=(4D+v)(e-1)+e^\beta(\exp(1+2\beta(e-1))-1),
 \qquad \tau=1/(4A).
$$
Then $\mathbb E e^B=\exp(N\tau A)$, so
$\Pr(B>N/2)\le e^{-N/4}$.

Simulate in time order, revealing a label's reset stream only when
first needed. Mark as touched every hop or proposal owner and every
sampled label. Sampling identities uses positions only: before a
label's first touch it has made no hops, and its position is known
without any reset information. At a touch one may reveal its entire
reset stream and use only the part up to the current time for the
current update. Thus the adaptive choice of each new label is
measurable without its stream. By induction, conditional on the
transcript, streams of untouched labels remain independent with their
original law. This argument would not follow merely from conditioning
on realized spin-dependent hop directions without specifying the
revelation procedure.

At most $B$ labels were touched. If $B\le N/2$, expose only whether
each untouched stream contains a reset. The indicators are independent
with probability $r=1-\exp(-2e^{-\beta}\tau)$. The chance of fewer
than $rN/4$ successes is at most $\exp(-rN/16)$ by Chernoff.
Take $\delta=r/4$. On success choose the first $k$ successful labels
in label order. Their last reset signs are still independent fair
signs even after exposing all remaining labels' terminal spins, and
are their terminal spins. This proves the decomposition for large
$N$ by absorbing the sum of the two exponential errors. For the
finitely many smaller $N$, the good event has positive probability
(no hops or proposals and all labels reset), so decrease $c$ if needed.

## Stationary consequences

Take stationary initial counts and any labelling. Convexity and
symmetry give $\mathbb E|x+S_k|\ge\mathbb E|S_k|$ for every $x$.
Since $\mathbb E|S_k|/\sqrt{k}\to\sqrt{2/\pi}$ by the elementary
central limit theorem and bounded second moments after scaling,
$$
 \liminf L\Phi_L\ \ge\ \sqrt{2\delta/(\pi\rho_0)}.
$$
Moreover for every interval $I$ of length $b$,
$$
 \Pr_{\mu_L}(M\in I)\le e^{-cN}+C(b+1)/\sqrt N
$$
by the central binomial atom bound. Hence the scale obstruction is
not due to rare large excursions.

There is also a local limit implication without any mixing hypothesis.
On **any** subsequence where $M/\sqrt N$ converges weakly to a law
$H$, that law is a convolution with a centered Gaussian of variance
$\delta$, and its density $f_H$ satisfies
$$
 \sup_{j\equiv N\ ({\rm mod}\ 2)}
 \left|\tfrac{\sqrt N}{2}\Pr_{\mu_L}(M=j)-f_H(j/\sqrt N)\right|\to0 .
$$
Indeed $R/\sqrt N$ is then tight by the decomposition and tightness of
$S_k/\sqrt N$; take a further weak limit and use independence.
For the local assertion the scaled characteristic function on
$|u|\le\pi\sqrt N/2$ is bounded in modulus by
$|\cos(u/\sqrt N)|^k+e^{-cN}\le e^{-\delta u^2/4}+e^{-cN}$
for large $N$. Extending by zero outside this interval gives convergence
in $L^1$ to the characteristic function of $H$ by compact convergence
and the integrable tail bound. Fourier inversion on the span-two
lattice gives the displayed uniform estimate. Neither tightness at
this scale nor a Gaussian law for the whole magnetization is assumed
in the polarization lower bound or proved by this implication.
