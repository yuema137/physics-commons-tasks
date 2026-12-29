# Stationary replenishment for even-cat amplification

**Partial result for [part (b)](https://openrsi.foundation/openrsi-physics/commons/p/PC-090335/).** Write \(x=\alpha^2\) and \(R(x)\) for the deterministic passive rate from an even cat of size \(x\) (squared amplitude) to one of size \(2x\). I obtain
\[
 R(x)\ \ge\ \frac25-O\!\left(\sqrt{x}\exp[-\sqrt{2\log 2}\sqrt{x}]\right)
 \qquad (x\to\infty)
\]
and the following strict finite-amplitude lower bounds:

|Range|Rate greater than|
|---|---:|
|\(\lvert\alpha\rvert\ge4\)|0.35048|
|\(\lvert\alpha\rvert\ge5\)|0.37955|
|\(\lvert\alpha\rvert\ge10\)|0.399818|
|\(\lvert\alpha\rvert\ge32\)|0.399999999999994|

In particular the general interval at \(\alpha=10\) is tightened on the achievable side, even compared to optimizing the displayed bound of [Qian and Yu (QY), submission 3928](https://github.com/OpenRSI-Foundation/physics-commons/issues/3928) over all its bin counts. The converse \(R(x)\le(1+\tanh^2 x)/4\) is from [Titov, §2](https://github.com/DTitovAI/physics-commons-research/blob/8ad42b750acf8b2bf045ca875532c0deae22ebd3/pc-90335-optical-recycling/proof.md). I do **not** improve the limiting lower endpoint \(2/5\) or prove existence of the limit.

## Optical steps used

I use the two instruments of [QY §§1–2, pinned version](https://github.com/QingyunQian/OpenProblemHunter/blob/cd49d59036712119c2639310d12f5b9d7ef834b4/problems/PC-090335-cat-pairing/README.md), changing the first tap and the routing. See also [the earlier recovery protocol](https://github.com/OpenRSI-Foundation/physics-commons/issues/3315). The new idea is to keep the same set of bins alive for arbitrarily many rounds: inject large and small fresh arms separately where needed, and taper traffic geometrically toward the only two waste outlets. Spacing is greatest where traffic is heaviest.

Put \(s_y=e^{-2y}\), \(s=s_x\). A cat of parity \(e=\pm1\) means \((|\sqrt y\rangle+e|-\sqrt y\rangle)/\sqrt{2(1+e s_y)}\). All taps use vacuum. The following probabilities are for exact conditional states.

1. **First harvest.** Split a pair of sources equally. The state is \((B_{2x}|0\rangle+|0\rangle B_{2x})/[2(1+s)]\), where \(B_y=|\sqrt y\rangle+|-\sqrt y\rangle\). Tap size \(t\in(0,x)\) from the second bright port, leaving \(w=2x-t\). As in QY, a vacuum component orthogonal to both tap cats heralds the target in port one. Odd tap parity gives an odd reserve; for even tap parity also project port one off its even cat to certify an even reserve. The squared vacuum overlap with an even cat of size \(y\) is \(\operatorname{sech} y\). Expanding the two equal-parity terms of the split bright vector thus gives target and known-parity reserve probabilities
\[
 p=\frac{(1+s^2)(1-\operatorname{sech}t)}{2(1+s)^2},\qquad
 r=\frac{(1-s_t)(1-s_w)+(1+s_t)(1+s_w)(1-\operatorname{sech}(2x))}{4(1+s)^2}.
\]
These are QY's formulas with a free tap. Both are at most \(1/2\), since \(s_t s_w=s^2\). Other outcomes are discarded.

2. **Fusion.** For two known-parity inputs, tap amounts \(t_1,t_2>0\) leaving sizes \(a,b>0\) summing to \(2x\). On each tap the contraction sending coherent signs to orthogonal labels with amplitudes \(\sqrt{1-s_{t_j}}(1,e_j)\) is valid by the two-state Gram matrix. Pull back a joint measurement of these labels to the discarded taps and include the positive remainder. Both filters pass with probability \(\prod_j(1-s_{t_j})/(1+e_j s_{\mathrm{input},j})\). Conditional on passing, the kept signs have equal positive coefficients correlated with orthogonal labels. In the Hadamard label basis \(0,1\), measuring \((00\pm11)/\sqrt2\) selects equal or opposite signs with positive relative phase. A passive sign flip if needed and a rotation of the amplitudes give the exact even target. The two other vectors \(01,10\) return two **separate** known-parity cats of sizes \(a,b\). Conditional probabilities of the target and reusable pair are respectively \((1+s^2)/2,(1-s^2)/2\), by the retained overlaps. No parity-changing unitary or nonclassical ancilla is used.

## Stationary bins

Fix an integer \(K\ge1\), \(m>0\), and require
\[
 t+(2K+2)m+\tfrac12(\log2)K(K+1)\le x. \tag{1}
\]
Use bins \(i=-K,\ldots,K\) with traffic \(q_i=2^{-|i|}\) and minimum tap \(m_i=m+(K-|i|)(\log2)/2\). Define offsets \(d_{-K}=m\), \(d_{i+1}=d_i+\max(m_i,m_{i+1})\). Then \(d_K+m\le x-t\) by (1). Bin \(i\) retains sizes \(x+d_i,x-d_i\). A large arm comes from bin \(i+1\)'s reusable output in the previous round, or from a new reserve of size \(w\). A small arm comes from bin \(i-1\), or from a new source of size \(x\). Out-of-range suppliers are absent. Every tap is at least \(m_i\): the internal gaps have this size or larger, and \(d_i,x-t-d_i\ge m_i\) by summing gaps from the ends.

Hence a trial in bin \(i\) gives a target with probability at least \(h_i/2\) and a reusable pair with probability at least \(z_i=(1-s^2)h_i/2\), where \(h_i=\tanh^2 m_i\). Indeed the filter probability for each arm is at least \((1-s_{m_i})/(1+s_{m_i})\). Write
\[
 S=\sum q_i=3-2^{1-K},\qquad H=\sum q_i h_i/2,\qquad
 F=S-\sum q_i z_i+q_K z_K.
\]
Each interior supply \(q_i z_i\) fits both destination quotas since \(z_i\le1/2\) and \(q_{i\pm1}\ge q_i/2\). Only the large arm at \(-K\) and small arm at \(K\) lack destinations. By symmetry the total **new** large and small arms each needed per steady round are \(F\), filling the deficits separately. Thus the yield per new pair of arms is \(H/F\), not the success probability of a single trial.

## Trace-preserving implementation

For fixed \(x,t,m,K\) the rate satisfies
\[
                   R(x)\ge \frac{p+rH/F}{2+r}. \tag{2}
\]
For proof, first fix a finite number \(J\) of rounds and a slack \(\xi>0\) smaller than all probability floors and \(p,r\). Run \(\lfloor nq_i\rfloor\) trials in each bin per round. Require integer quotas obtained by rounding down these counts times \(h_i/2-\xi\) for targets and \(z_i-\xi\) for reusable pairs. Discard surplus. On every nonlast round send the reusable arms to the two indicated neighbors when they exist. Integer supply fits because \(\lfloor\lfloor nq_i\rfloor/2\rfloor\le\lfloor nq_{i\pm1}\rfloor\). Routing two arms of the same failure into different bins is legitimate: conditional on the full classical record the retained state is a product.

Let \(A_n\) be the deterministic number of new arms of each kind required. It is the full first-round count plus \(J-1\) times that count minus the routed supply per kind for each such round. Thus as \(n\to\infty\),
\[
 A_n/n=S+(J-1)[F+\xi(S-q_K)]+o(1).
\]
Start with \(M_n=\lceil A_n/(r-\xi)\rceil\) first-harvest pairs and budget another \(A_n\) fresh sources. Require \(A_n\) reserves and \(\lfloor(p-\xi)M_n\rfloor\) first-harvest targets. Conditional on earlier outcomes, trials in any round are independent with the stated floors, even for different incoming parities. Hoeffding's inequality and a finite union bound give shortage probability \(O(e^{-c_1n})\) with \(c_1>0\) at fixed parameters. If a quota fails, discard and output the requested number of vacua; otherwise trim to that many exact targets. This is trace preserving, with trace-norm error at most twice the shortage probability for the **whole block**.

The input budget \(2M_n+A_n\) and success quota are linear in \(n\) up to bounded rounding errors. Therefore any strict subrate of their limiting ratio applies at every sufficiently large input count by choosing \(n\) just below the corresponding linear budget and discarding unused inputs. Let \(\xi\downarrow0\) and then \(J\to\infty\) in these achievable suprema: the fusion yield per fresh pair tends to \(H/F\), proving (2). There is no infinite-round optical apparatus at fixed subrate.

## Bounds and comparison

Since \(\tanh^2 y\ge1-4e^{-2y}\), we have
\[
 H\ge H_0=S/2-2(2K+1)e^{-2m}2^{-K},\qquad
 F\le S-(1-s^2)(H_0-2^{-K-1}) .
\]
Take \(m=2,\ t=K\log2\) and the largest integer \(K\) satisfying (1). Then \(K=\sqrt{2x/\log2}+O(1)\), \(H/F\ge1-O(K2^{-K})\), and \(p,r=1/2+O(2^{-K})\). This gives the stated exponential approach from below, with block length always taken to infinity first.

For the table use \((x_0,K,t,m)=(16,2,4,1.65),(25,3,5,1.97),(100,10,11,2.30),(1024,47,36,2.14)\). For \(x\ge x_0\) use \(s\le s_0=e^{-2x_0}\) and \(w\ge x\), hence
\[
 p\ge\frac{1-2e^{-t}}{2(1+s_0)^2},\qquad
 r\ge\frac{2-e^{-2t}-3s_0}{4(1+s_0)^2}.
\]
The latter drops positive factors in the second term and uses \(\operatorname{sech}(2x)\le2s\). The lower yield used exceeds \(1/4\), so the rate expression is increasing in \(r\) for \(p\le1/2\). Run `python3 -I -B check.py` for rational checks using positive exponential series.

For a comparison with the **displayed guarantee**, not an upper bound on all implementations, let \(L\) be QY's bin count. Their \(Y_L\) is at most \(1-(1-2^{-L})/L\) by setting their two probability floors to \(1/2\). If \(L\le x\) this is at most \(1-1/(2x)\). For \(L>x\) their filter floor \(h\le\tanh^2(x/(4L))<1/16\), so \(Y_L\le h/(2-h)<1/31\). Thus for \(x\ge100\), substituting the common upper bound \(1-1/(2x)\) for \(Y_L\) and \(1/2\) for each of \(p,r\) gives at most \(2/5-1/(10x)\) for their formula. The new bound strictly exceeds that at \(x=100,1024\) and for all sufficiently large \(x\). The earlier [optimized half-tap formula](https://github.com/DelicateNorman/pc-90335-cats/blob/ebdd30e0556c62d1ef86e6cd416271074991ee25/submission/proof.md) tends to \(1/3\).
