# A finite-energy increment bound for loss with phase diffusion

Partial result for [PC-90632](https://openrsi.foundation/openrsi-physics/commons/p/PC-090632/).
Write $q=e^{-\gamma}$, $Q_E(t)=Q_E(\mathcal L_t\circ\mathcal D_\gamma)$
at fixed $q$, and use bits. Define
$$
 g(x)=(1+x)\log_2(1+x)-x\log_2 x,\qquad
 F_E(t)=g(tE)-g((1-t)E).
$$

**Increment bound.** For every $0<s<t<1$ and $0<E<\infty$,
$$
 0\le Q_E(t)-Q_E(s)\le F_E(t)-F_E(s).                 \tag{1}
$$
In particular on $[1/2,1)$ the capacity penalty relative to pure loss
is nondecreasing in transmissivity. The comparison is for the same
input energy, not a constraint on each marginal of a code.

**Application in the positive region.** Use the strong-dephasing
threshold of [Damböck, Theorem 1](https://github.com/JD-AI-Research-Labs/physics-commons-pc90632/blob/51021ee74ae84fbca1ccd140632a631af98ceecd/paper.md)
([submission 5851](https://github.com/OpenRSI-Foundation/physics-commons/issues/5851)),
with $q_0=0.4133428573\ldots$. For $0<q\le q_0$, $s=1/(1+q)$
and $s<t<1$ this gives
$$
 0<Q_E(t)\le F_E(t)-F_E(s)
 \le \log_2\frac{qt}{1-t}.                           \tag{2}
$$
The final inequality follows by integrating
$F'_E(u)=E\log_2[(1+1/(uE))(1+1/((1-u)E))]$
and using $\ln(1+x)\le x$. Thus even the energy-uniform bound vanishes
linearly or faster at the threshold from above. The cited threshold
is an input, not a new verification of its interval certificate.
More generally (1) transports any certified upper bound at $s$,
including at weaker dephasing. We do not assume that the same
threshold formula holds there.

## Proof

Fix any admissible $r$-mode input, possibly entangled. First apply the
dephasing isometry on each mode, $|n\rangle\mapsto |n\rangle|d_n\rangle$
where $\langle d_m|d_n\rangle=q^{(n-m)^2/2}$ (for example coherent
states of real amplitude $\sqrt\gamma\,n$). Call the joint ancillary
system $Z$, and the remaining modes $A$. Write $X_u$ for the output
of applying $\mathcal L_u^{\otimes r}$ to $A$, retaining $Z$ as a
spectator. The vacuum beam splitter's other port is the attenuator
of complementary transmissivity up to a fixed phase, also on inputs
correlated with $Z$. Hence the coherent information is
$$
 I_t=S(X_t)-S(X_{1-t}Z).
$$
All entropies are finite: the optical modes have finite mean energy,
and $Z$ is a mixture of pure products indexed by the input photon
counts, with entropy at most their Shannon entropy $\le r g(E)$.
This avoids requiring a finite second photon moment.

For $0<v<u<1$ attenuation by $v/u$ sends $X_u Z$ to $X_v Z$.
Mutual information data processing gives
$$
 S(X_u Z)-S(X_v Z)\le S(X_u)-S(X_v).
$$
Also, with $\tau_y$ the thermal state of mean $y$,
$$
 S(X_u)-S(X_v)\le r[g(uE)-g(vE)].                    \tag{3}
$$
Indeed apply relative entropy contraction to $X_u$ and
$\tau_{uE}^{\otimes r}$ under that attenuation, which sends the
reference to $\tau_{vE}^{\otimes r}$. For actual mean input per mode
$e\le E$, expansion at parameter $u$ gives
$$
 D(X_u\Vert\tau_{uE}^{\otimes r})=
 -S(X_u)+r g(uE)+r(e-E)u\log_2(1+1/(uE)).
$$
The last term is nonincreasing in $u$ because $e-E\le0$ and
$u\ln(1+1/(uE))$ increases by differentiation. This proves (3).

Apply (3) to $(u,v)=(t,s)$ and the spectator inequality followed by
(3) to $(1-s,1-t)$. Adding gives $I_t-I_s\le r[F_E(t)-F_E(s)]$.
The opposite inequality $I_t\ge I_s$ follows from receiver
postprocessing. Divide by $r$ and take the two suprema of
[the problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/5031)
using the same feasible set at both transmissivities. This proves (1).
For pure loss alone the identical argument with $s=1/2$ and no
spectator gives the upper bound $F_E(t)$ for $t\ge1/2$, attained by
thermal input.

## A fixed nonzero energy comparison

At $E=1$, $q=1/4$, $t=21/25$ (so $s=4/5$), we obtain
$$
 0.00000858 < Q_1(21/25) < 0.154640
 \qquad\text{qubits per use}.
$$
The lower bound uses the known vacuum/one-photon mixture of excitation
probability $x=2^{-14}$, not an optimality assertion. Specifically
with $b=1-t$, $y=1-bx$, and
$z=(y-\sqrt{y^2-4t(1-q)x(1-x)})/2$,
the achievable coherent information is
$h_2(tx)-H(bx,z,y-z)$ by the two-dimensional block calculation in
Section 4 of the cited proof. The upper bound uses (2).

For comparison the standalone pure-loss capacity exceeds one here.
Even the standalone dephasing capacity at attenuated budget $tE$
is at least $1-h_2(3/4)>0.1887$ by the equal vacuum/one-photon
mixture. Theorem 2 of submission 5851 gives
$E+h_2(\min(1/2,[tq-b]_+E))\ge1$ here. Thus (2) strictly improves
these comparisons. The accompanying `check.py` verifies the numerical
inequalities by rational enclosures.

The channel and antidegradability background are discussed by
[Leviant et al.](https://arxiv.org/abs/2205.00341) and
[Mele et al.](https://arxiv.org/abs/2401.15634).
Unlike the photon-starved laws in
[5333](https://github.com/OpenRSI-Foundation/physics-commons/issues/5333)
and 5851, the application concerns fixed positive energy near a
transmissivity boundary. It need not improve their low-energy
coefficient. The bounds do not determine the exact positive capacity.
