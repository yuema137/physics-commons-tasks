# A definite-order violation of the click-free VBC score even with the linear CL checks

Partial result for [PC-14018](https://openrsi.foundation/openrsi-physics/commons/p/PC-014018/).
Equation numbers refer to [Seabrook et al., v1](https://arxiv.org/abs/2611.31365v1).
[Qian's prior construction](https://raw.githubusercontent.com/QingyunQian/OpenProblemHunter/1393930044953692f5e58ad5e40321db686263f2/problems/PC-014018-result/proof.md)
already disproves a product-only threshold. Its two independent early
emissions need not obey (8). Here **the raw data are in both the DCO
and linear CL polytopes**, yet conditioning as in (4a) approaches the
ideal switch score. No Alice-Bob communication occurs. This is not a
counterexample to the CL projector test or the unconditional inequality.

## Circuit

Use independent uniform settings and a shared uniform classical bit $g$
at Alice and Bob. Define $k(u,g)=1$ if $u=g$, and $M>1$ otherwise.
Before the settings arrive, distribute the state with $N=k(0,g)$

$$
(|N,0\rangle_{AB}|0\rangle_D+|0,N\rangle_{AB}|1\rangle_D)/\sqrt2.
$$

Alice and Bob output $a=b=g$. At local setting zero, release the stored
mode unchanged into the early output. At setting one, with a local
reservoir of $M$ equal-frequency photons, use the number-preserving map

$$
|0,M\rangle\mapsto|0,M\rangle,\qquad
|N,M\rangle\mapsto|k(1,g),M+N-k(1,g)\rangle .
$$

The first mode is emitted and the second stays local. This extends to
a unitary by swapping the distinct input and output basis vectors in
the second line within their total-number sector. The reservoir may
record the arm at setting one. Only $x=y=0$ needs interference.
This assumes general local operations, not passive linear optics.

The early outputs pass identical taps of intensity transmission
$0<t<1$ with unit detection efficiency. Route both transmitted modes
to the common future, supplying vacuum to both late inputs. This is a
fixed routing in Fig. S1, keeping the outputs accessible until the
decoder in Charlie's past, not tracing them out.
Decode $|n,0\rangle\mapsto|0\rangle_C|n\rangle_E$ and
$|0,n\rangle\mapsto|1\rangle_C|n\rangle_E$ for every $n>0$; map vacuum
to a fixed qubit and a distinct flag. Extend on unused inputs with
orthogonal flags. This uses just one output qubit at Charlie and no
click information. Dave measures $Z,X$ for $w=0,1$; Charlie measures
$(Z+(-1)^zX)/\sqrt2$, with bit zero for eigenvalue $+1$.

## Raw checks

Late clicks vanish. At $w=0,d=0$ only Alice can emit, and at
$w=0,d=1$ only Bob can emit. Thus (8a,b) and the products (4b,c)
hold exactly. Equation (9) holds since $g$ is independent of Dave's
raw outcome and the settings. The shared constraints (5) follow by
locality and tracing out future operations. In fact both (6a) and
(6b) hold: each party's clicks and output jointly with Dave's outcome
are independent of the other party's setting, even for $w=1$, by
tracing out the other local trace-preserving channel. No random
choice of causal order is needed.

## Retained score

The no-click Kraus operator multiplies an $n$-photon amplitude by
$t^{n/2}$ (choose matched transmission phases). For each $x,y,g$ the
unnormalized retained state before decoding, with $R_j$ the two
local reservoirs when arm $j$ emits, is

$$
\frac{t^{k(x,g)/2}|k(x,g),0\rangle|0\rangle_D|R_0\rangle+
      t^{k(y,g)/2}|0,k(y,g)\rangle|1\rangle_D|R_1\rangle}{\sqrt2}.
$$

Averaging over $g$ gives retention $r=(t+t^M)/2$ at **every** setting
tuple. At $w=0$ each of the two guessing events in (4a) has joint
probability $t/4$ with retention, at each $x,y$. At $x=y=0$ the two
photon numbers agree and $R_0=R_1$ for each fixed $g$, so the environment flag is
identical in both branches. After decoding, Charlie and Dave share
$|\Phi^+\rangle$ even after averaging over the posterior of $g$.
Consequently

$$
I_{n=0}=\frac{1}{1+t^{M-1}}+\frac{2+\sqrt2}{4}.
$$

For $t=1/2,M=6$ this gives $r=33/128$ and $I_{n=0}=1.82325\ldots>7/4$.
At fixed $t$, taking $M$ large approaches the ideal score with
retention tending to $t/2$. Even the retained versions of (9) hold:
at $w=0,d=0$ the posterior of $g$ depends only on $x$, and symmetrically
for $d=1$. The retained distribution need not satisfy (6): selection
correlates the shared output bit with the distant setting.

## Nonzero dark counts

Independent OR dark counts of probability $\delta$ per window multiply
retention by $(1-\delta)^4$ without changing the conditional score.
Each formerly forbidden event in (8) now has probability $\delta/2$
jointly with its specified Dave outcome at $w=0$. Every joint product
is at most $\delta/4$ since the late factor is $\delta/2$ and the
early factor at most $1/2$. Thus any strictly positive product
tolerances admit a positive dark rate. Exact (8) is asserted only at
zero dark rate. For fixed finite $M$ a strict violation also persists
for efficiencies sufficiently close to one, by continuity of the
finite photon-number probabilities and positive retention.

This rules out repairing the score by adding (8)-(9) to the raw
product checks alone. It does not rule out testing full raw DCO
membership, imposing a photon budget, or requiring higher retention.
