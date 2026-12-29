# A spatial cluster law for late winding changes on the phase-lag ring

Partial result for [PC-90364](https://openrsi.foundation/openrsi-physics/commons/p/PC-090364/). We give a relative-error void-complement formula for growing windows, and a two-sided criterion for superlogarithmic growth **through a linear observation horizon**, with a lower bound on the full extended mean. No decay-rate or mixing hypothesis is needed for the transfer. We do not establish a superlogarithmic rate at any fixed lag, or decide the superlinear conjecture.

## Statement

Use the equations, random initial data, and last winding-change time $T_N$ in the question. Write $P_N(u,h)$ for the probability of at least one winding change in $[u,h]$ (here $h$ is the **end**, not the width). On the infinite gap chain with independent uniform initial gaps use
$$
\dot X_j=\sin(X_{j+1}+\alpha)+\sin(X_{j-1}-\alpha)-2\cos\alpha\sin X_j .
$$
Set $B=\lceil1024h\rceil$. In this chain let $p$ be the probability of a cut hit anywhere in $B$ consecutive gaps in $[u,h]$, and $p_2$ the same for $2B$ consecutive gaps. A cut is $\pi$ modulo $2\pi$. Put
$$
\eta=p_2-p+p^2,\qquad x=N/B .
$$
Then uniformly in $0\le u\le h-1$, $x\ge8$, and lags in the question,
$$
\boxed{\quad P_N(u,h)=(1-e^{-x\eta})(1+O(1/x)),\qquad
P_N(u,h)\asymp\min(1,xp).\quad} \tag{1}
$$
In particular $p_2-p$ is the probability that a block is occupied but its predecessor is empty. The $p^2$ term regularizes dense windows; any replacement between fixed positive multiples of $p^2$ works. Replacing $p_2-p$ by $p$ at criticality would require control of clusters straddling a block boundary. The law counts occupied windows, not individual slips or net changes. In the critical regime $x\to\infty$, $xp=O(1)$, $x(p_2-p)\to\lambda$ implies $P_N\to1-e^{-\lambda}$, regardless of the multiplicity of hits in a cluster.

For $H>0$ let $L_N(H)$ be the last change **observed** through $H$, zero if none, not $\min(T_N,H)$. For $H\to\infty$, $H=o(N)$, put $B=\lceil1024H\rceil$ and compute $\eta(u,H)$ with this same $B$. Integration gives
$$
\mathbb E L_N(H)=(1+O(H/N))\int_0^{H-1}(1-e^{-(N/B)\eta(u,H)})\,du+O(1).
$$
For a two-sided result up to linear times put $J=\lfloor\log_2(N/8192)\rfloor$, $H_N=2^J$. Let $b_k$ be the infinite-chain probability for a block of $1024\cdot 2^{k+1}$ edges in $[2^k,2^{k+1}]$. Then
$$
 \boxed{\quad 1+\mathbb E T_N\ \ge\ 1+\mathbb E L_N(H_N)
 \ \asymp\ 1+\sum_{k=0}^{J-1}\min(2^k,N b_k).\quad} \tag{2}
$$
Thus divergence of the sum divided by $\log N$ is necessary and sufficient for superlogarithmic observed means and sufficient for superlogarithmic full means, without presupposing a single-edge exponential rate. For example:

* If $b_k\asymp2^{-\beta k}$ for $\beta>0$, the observed mean is of order $N^{1/(1+\beta)}$ (split the geometric sums at $2^{(1+\beta)k}=N$).
* If $-\log b_k\asymp 2^{\sigma k}$ for $0<\sigma<1$, the observed mean is of order $(\log N)^{1/\sigma}$. Below a sufficiently small multiple of this scale the minimum equals $2^k$; above a sufficiently large multiple the exponentially decreasing tail contributes $O(1)$.
* The observed means are $O(\log N)$ **if and only if** $b_k\le C e^{-c2^k}$ for some $c>0$. Sufficiency follows as above with $\sigma=1$. For necessity, choose $N=\lceil 16384\cdot2^k/b_k\rceil$ in (2), hence $2^k=O(1+k+\log(1/b_k))$.

There is also an exact upper growth exponent without regular variation. With $\beta_*=\liminf_{k\to\infty}(-\log_2 b_k)/k$,
$$
\limsup_{N\to\infty}\frac{\log(1+\mathbb E L_N(H_N))}{\log N}=\frac1{1+\beta_*}
$$
with value zero for $\beta_*=\infty$. For the upper bound use $b_k\le2^{-\beta k}$ eventually for every $0<\beta<\beta_*$ and split the sums as before (use $L_N\le N$ if $\beta_*=0$). For the lower bound take the same $N$ as in the necessity proof along a subsequence realizing the liminf. If $(-\log_2 b_k)/k$ converges to a finite $\beta_*$, the limsup is a limit: for each $\varepsilon>0$ use just the term $k=\lfloor(\log_2 N)/(1+\beta_*+\varepsilon)\rfloor$ and $b_k\ge2^{-(\beta_*+\varepsilon)k}$ eventually.

These examples are implications, not assertions of a particular infinite-chain rate. Formula (2) follows from (1): on each path the sum of $2^k$ over occupied dyadic windows lies between half the last observed time and twice that time when the latter is at least one; earlier changes cost at most one. A deterministic endpoint is almost surely not a hit. The term at times beyond $H_N$ remains uncontrolled: with the dyadic comparison of [1], the superlinear question is exactly divergence of $\sum_{k\ge J}2^k P_N(2^k,2^{k+1})/N$, since (2) contributes at most $O(N)$.

## Localization with deterministic lower and upper tests

We detail the input from [1, sections 2, 3, 5]. Subtraction yields the gap equation above, with speed and acceleration bounds 4 and 16. Any $N-1$ initial ring gaps are independent uniform by using the missing edge to open the ring. Almost surely cut hits are transverse and nonsimultaneous: two cuts, or a cut and vanishing velocity there, are finite unions of codimension-two constraints in phase space (factor the sum of neighbor sines). Sweeping backwards over bounded times yields a null set, then take a countable union. Thus the last hit is exactly the required last change, including the infinite case. The infinite chain exists on bounded lifts by global Lipschitz continuity in the supremum norm.

Freeze outside a block padded on both sides by $m=\lceil128h\rceil$ gaps, setting exterior arguments to zero. For each central gap the error on $[0,h]$ is at most
$$
\pi\sum_{j\ge m}(4h)^j/j!\le e^{-2m}=:\delta .
$$
Indeed iterating the comparison with absolute weights $(1,2,1)$ requires at least $m$ steps to reach the exterior, where circular distance is at most $\pi$; the remaining factorial tail vanishes. Use $j!\ge(j/e)^j$ and $m\ge128h$. The bound holds on aligned lifts by continuity. For each central track take the closed range on $[u,h]$. A **lower** test succeeds if a frozen range contains $[a-\delta,a+\delta]$ for a cut lift $a$; an **upper** test succeeds if a frozen range enlarged by $\delta$ meets a cut. Take the union over the block. These tests sandwich the actual hit deterministically for every exterior.

Their respective probabilities $p^-,p^+$ differ from $p$ by at most $e^{-80h}$, and the analogous union probabilities on two consecutive separately padded blocks differ from $p_2$ by at most $2e^{-80h}$. To see this, a disagreement forces a true extremum (minimum or maximum) within $2\delta$ of a cut. Use a mesh of spacing at most $\sqrt\delta$ including endpoints: acceleration at most 16 puts a mesh value within $10\delta$ of the cut. For a gap at time $v$ an arc of length $d$ has probability at most $2e^{4v}d$. Indeed the phase density relative to uniform on a ring has log derivative in any phase bounded by $e^{4v}-1$: integrate the divergence $-2\cos\alpha\sum\cos X_i$ backwards, using the inverse-flow absolute column bound $e^{4v}$ and partial derivatives of the sum bounded by 2. Integrating within $e^{-4v}$ of a conditional maximum bounds its density per radian by $e e^{4v}/2$. Varying one endpoint gives the arc bound, and coupling larger rings on growing intervals transfers it to the chain by the same factorial comparison. Thus the error is at most $40 B(h+2)e^{4h}\sqrt\delta\le e^{-80h}$.

For use even in very rare windows, $p\ge 10^{-5}e^{-12h}$. Indeed at time $u$ in the frozen system require the two neighbor sine terms at one central edge both above $1/2$ and its distance below the cut between $1/256$ and $1/64$. Conditional on the other initial variables, the map from the three initial gaps to these three outputs has degree one by homotopy in time, and absolute Jacobian at most $e^{12u}$ by the row-sum bound 4 and Hadamard. The area formula gives at least the target volume $1/(1536\pi)$ times $e^{-12u}$. Initial directed speed exceeds $0.96$ so by time $1/16$ displacement exceeds $0.96/16-8/256>1/64+\delta$. This forces even the lower test. In particular $e^{-80h}\le p^2/100$. This relative control lets the block length depend on the observation time alone, even for arbitrarily large rings.

## One-dependent void calculation

For either frozen test on consecutive blocks let $Y_i$ be its indicator on the chain. Their supports in the initial data give stationarity and one-dependence (sets separated by at least two indices are independent), since $2m<B$. Write $z=\Pr(Y_i=1)$, $d=\Pr(Y_i=Y_{i+1}=1)$, $\tau=z-d$. Then
$$
2\tau\ge\Pr(Y_1=1,Y_3=0)=z(1-z),
$$
by a transition in one of the two steps. Also $|z-p|\le e^{-80h}$ and $|\tau-(p_2-p)|\le3e^{-80h}$, hence $\eta\asymp p$, $|\eta-\tau|\le 2p^2$.

Let $f_n$ be the probability of $n$ empty consecutive blocks, $f_0=1$. Independence on alternate sites gives $f_n\le e^{-nz/2}$. For $n\ge4$,
$$
 f_{n-1}-f_n=z f_{n-2}-d f_{n-3}+r_n,\quad
 0\le r_n\le z^2 f_{n-4}.
$$
Indeed remove the restriction at $n-1$ and subtract the simultaneous occupancy of $n-1,n$; removing the restriction at $n-2$ from that subtraction adds back the triple-occupancy remainder, bounded by independence of its two ends and of the prefix through $n-4$. Since $0\le f_{j-1}-f_j\le z f_{j-2}$ for $j\ge2$, this implies
$$
 |f_n-e^{-\eta}f_{n-1}|\le C p^2 e^{-c n p}.
$$
For the first three steps a union bound gives $O(p)$ instead. Telescoping the recursion with $\eta\asymp p$ yields
$$
 |f_n-e^{-n\eta}|\le C(p+np^2)e^{-c'np}. \tag{3}
$$
All constants are absolute; no independence of evolved gaps is assumed.

## Closing the ring

Take $n=\lfloor x\rfloor-2$ interior blocks in a consecutive run. Their padded supports use at most $nB+2m<N$ gaps, so either collection has precisely its chain law. A void on the ring implies absence of all lower successes, giving the upper bound $f_n^-$ on the void probability. Conversely, absence of upper successes on the run forces a void there. Cover the missing arc by at most three more length-$B$ blocks, extending into the run if needed. For any such extra block, its upper success and the absence of interior upper successes have joint probability at most
$$
 Cp\,e^{-c n p}.
$$
Indeed discard the first and last two interior blocks, retain every second remaining one, and discard one more if needed. The retained padded supports and the extra padded support are disjoint and together omit at least one ring edge, so their initial data are independent. There are at least $n/2-4$ retained blocks. This proves the lower bound $f_n^+-Cp e^{-cnp}$ on the void probability. Using (3) and $|n-x|\le3$ now gives absolute error at most $C(p+xp^2)e^{-c xp}$ against $e^{-x\eta}$. Dividing by $1-e^{-x\eta}\asymp\min(1,xp)$ bounds the relative error in (1) by $C/x$. The two-sided estimate even for bounded $x\ge8$ follows directly by independent alternate lower tests and a union bound on upper tests.

## Prior work

1. X. Zhang and Z. Cui, [proposal 3267](https://github.com/OpenRSI-Foundation/physics-commons/issues/3267), [supporting note](https://github.com/DelicateNorman/last-phase-slip/blob/dfbc826f3c32b02ff2a65335d6fcee59cca1160a/proof.md). Their single-edge transfer assumes an exponential rate for the logarithmic limit law. Here spatial blocks remove the factor-of-time mismatch in the number of trials, retaining adjacent dependence.
2. H.-M. Yu and Q. Qian, [3594](https://github.com/OpenRSI-Foundation/physics-commons/issues/3594); X. Zhang and Z. Cui, [3627](https://github.com/OpenRSI-Foundation/physics-commons/issues/3627). Their unconditional logarithmic lower bounds remain in force; no larger unconditional exponent is claimed here.
3. F.-Y. Kuang, [5971](https://github.com/OpenRSI-Foundation/physics-commons/issues/5971), on instantaneous flux and a proposed Poisson limit for individual counts in microscopic windows. Our void result for windows of width at least one does not assert a Poisson law for individual counts.
4. J. Yan, A. Ozawa, H. Kori and Y. Sato, [arXiv:2603.02135](https://arxiv.org/abs/2603.02135), numerical evidence and motivation.
