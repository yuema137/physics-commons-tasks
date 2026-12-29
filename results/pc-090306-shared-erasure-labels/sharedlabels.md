# A sharp stabilizer barrier for quantum transmission with erasure feedback

Partial result for [Qingyun Qian's half-erasure problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/2942).

**Theorem.** With no shared entanglement or forward side channel, the backward-feedback quantum transmission capacity of the following circuit class is exactly **1/4**, with exponential strong converse. The same holds with a sublinear total budget of arbitrary extra local gates as specified below.

* Alice has coherent Clifford encoders: stabilizer ancillas, Clifford circuits and selection of any qubit to send. Her choices can be arbitrary classical functions of the entire feedback history, erasure record and independent randomness.
* Bob may use stabilizer ancillas, Clifford circuits and adaptive Pauli measurements and give arbitrary classical feedback. He may use an **unrestricted final decoder** depending on his record. Both parties may keep unlimited quantum work space across all uses or retire unused registers. There is no restriction to teleportation, packet labels, exact recycling, separated batches or flag-only scheduling.
* Beyond these rules, allow arbitrary local channels on quantum registers of input and output dimensions $d_i,e_i$ with total cost $\sum_i\log_2(d_i e_i)\le b$ on every path. This includes arbitrary resource-state preparation and gates; Bob's extra operations can also have classical instrument outcomes, not counted in $e_i$. The final decoder costs nothing. Alice's private outcome-dependent operations must be implemented coherently within the circuit budget; arbitrary private measurement and classical branching at Alice are **not** assumed free.

For $k$ test qubits in $n$ uses, $a=4k-n>0$, the entanglement overlap satisfies

$$
 F\ \le\ 2^b\left[\exp(-a^2/(72n))+2^{-a/6}\right].
$$

Consequently any fixed rate advantage over $1/4$ with nonvanishing overlap needs linear extra cost, in particular linearly many bounded-size exceptions to the circuit rules. This is a circuit restriction, not a lower bound on non-Clifford resources in models with other free operations.

**Comparison.** [Leung, Lim and Shor](https://arxiv.org/abs/0710.5943) give $[1/4,1/3]$ for general feedback. [Zhang and Cui, submission 3115](https://github.com/OpenRSI-Foundation/physics-commons/issues/3115), [Sections 6–9](https://github.com/DelicateNorman/pc-90306/blob/7f0531a3d32e44ead5a2020bf536a8435bf2a34d/submission/proof.md), prove a sharp $1/4$ theorem for flag-scheduled coherent teleportation packets with exact bank credits. Their model permits nonlinear packets not necessarily Clifford, so these are not nested converses. The theorem here rules out beating the lower endpoint by general coherent stabilizer block encodings with intermediate receiver syndrome feedback, even with sublinear extra gates. There need not be any packet representation. The unrestricted capacity remains open.

## 1. An additional three-party resource

First take $b=0$. Condition on all erasure flags so far, random coins and Bob's measurement outcomes, revealing flags and outcomes to Alice if necessary. Keep retired systems locally. Before final decoding the state on reference $R$, Alice $A$, Bob $B$ and erased qubits $E$ is a pure stabilizer state on every nonzero branch. Write $S$ for entropy in bits. We use the binary Pauli space (phases suppressed) and its commutation symplectic form. Write $D_X$ for the stabilizer subspace supported in $X$, with dimension $d_X$. The marginal on $X$ is flat on a space of dimension $2^{S(X)}$, with $S(X)=|X|-d_X$: tracing the stabilizer projector retains just the subgroup on $X$, whose independent generators each halve the support dimension.

For $X$ disjoint from $E$ put $L_X=\operatorname{proj}_E D_{XE}$. It contains $D_E$, and

$$
\dim L_X-d_E=d_{XE}-d_X-d_E=I(X:E).
$$

Count those labels on the erased systems for which **both** sides separately have representatives:

$$
h=\dim(L_A\cap L_B)-d_E,\qquad
W=2S(A)-I(A:E)-h=S(A)+S(BR)-S(E)-h .
$$

Then $W\ge0$. Indeed $L_A/D_E$ embeds into the symplectic space $D_A^\perp/D_A$ on Alice of dimension $2S(A)$: send each label to its Alice representative modulo $D_A$. The kernel before quotienting is exactly $D_E$. For a shared label, use its Bob representative to see that its $E$ part commutes with every label in $L_A$, since stabilizers commute and the other supports are disjoint. Its Alice representative therefore commutes with all Alice representatives too. Hence the shared subspace embeds in the symplectic orthogonal of the image, of dimension $2S(A)-I(A:E)$.

Use the potential

$$
P=W+3J,\qquad J=S(B)-S(BR).
$$

Initially $P=-k$. Local Clifford isometries and adjoining pure stabilizer ancillas preserve it. The shared-label subtraction is essential: a delivered qubit duplicating an erased label can otherwise appear to give fresh progress repeatedly.

## 2. Receiver operations

For a single Pauli measurement on Bob, let $m_X$ denote the drop in $S(X)$, for $X=B,BR,A,E$. Deterministic measurements do nothing. In the random case the two pure post-measurement states differ by a product Pauli (an old stabilizer anticommuting with the measured Pauli), so the entropy drops are branchwise equal to their averages. For untouched $X$ the drop is the Holevo information of the outcome on $X$, since its average marginal is unchanged. By purity use $RAE$ for $B$ and $AE$ for $BR$. Thus

$$
1\ge m_B\ge m_{BR}\ge m_E\ge0,\qquad m_{BR}\ge m_A\ge0.
$$

The drops are integers. To bound the loss of shared labels, distinguish two cases.

* If the measured Pauli anticommutes with some element of $D_B$, every old Bob representative can be made commuting by multiplying by that element when needed. The measurement is a local isometry on the old support after normalization (the compressed measured Pauli is zero). Thus $m_B=0$, all four drops vanish, and no shared label is lost.
* Otherwise the random measurement adds one independent stabilizer on $B$, so $m_B=1$. At most one dimension of old shared labels is lost by requiring the Bob representative to commute with the measured Pauli. Old Alice representatives survive unchanged. The birth of new local $E$ stabilizers can remove at most $m_A$ further shared dimensions: a formerly shared label now local on $E$ makes its old Alice representative local on $A$, and these representatives were independent modulo $D_A$. If $m_E=1$, the commutation loss is actually zero. Indeed a new local $E$ stabilizer is a product of the measured Pauli and an old stabilizer (the new group is generated by the commuting old subgroup and the measured Pauli). Thus the measured Pauli had an old representative on $E$. That $E$ representative commutes with all shared labels by their Alice representatives, so the measured Pauli commutes with their Bob representatives.

In both cases, using integrality of drops,

$$
\Delta h\ge -(m_B-m_E)-m_A,\qquad
\Delta W\le m_B-m_{BR},\qquad
\Delta P\le-2(m_B-m_{BR})\le0 .
$$

## 3. One transmission

Write Alice's pre-use system as $A'C$, sending $C$. All of the following are computed **before** the fair coin:

$$
s=S(C),\quad x=I(C:B),\quad t=I(C:E),\quad g=I(C:BR),
\quad \alpha=s-g,\quad u=I(C:E\mid A').
$$

By purity $z=S(A')-S(A'C)=S(C|BRE)=\alpha-u$. For delivery and erasure respectively,

$$
\Delta_D h\ge t-x-u,\qquad \Delta_E h\ge -u .
$$

To prove this, replacing $L_{A'C}$ by $L_{A'}$ on the old $E$ costs precisely $I(A'C:E)-I(A':E)=u$ dimensions before intersection. On delivery, $L_{BC}$ contains $L_B+L_C$, and $L_C$ was contained in $L_{A'C}$. Modulo $D_E$ this adds at least $t-x$ shared dimensions before the replacement: the overlap of $L_C$ and $L_B$ modulo $D_E$ has dimension at most $I(C:B)$, by multiplying the two representatives to cancel the $E$ part and projecting to $C$ modulo $D_C$. This map is injective on that quotient, by the same kernel argument as in Section 1. On erasure, surviving old labels embed by appending identity on $C$; a label so embedded is local on $EC$ only if already local on $E$.

Consequently on delivery $\Delta J=g-x$ and $\Delta W\le z+\alpha-t+x+u=2\alpha-t+x$. On erasure $\Delta J=0$ and $\Delta W\le z-(s-t)+u=t-g$. Thus the two upper bounds on $\Delta P$ are

$$
2s+g-t-2x,\qquad t-g.
$$

Their mean is $s-x\le1$ and their half-difference $s+g-t-x$ has absolute value at most 3 since $0\le x\le g\le2$, $0\le t\le2$. Hence, even interleaving receiver operations, $P_f\le-k+n+M_n$ where $M_n$ sums predictable coefficients of magnitude at most 3 times independent fair signs. The conditional exponential moment bound $\cosh y\le e^{y^2/2}$ gives $\Pr(M_n\ge a/2)\le\exp(-a^2/(72n))$.

## 4. Overlap and additional gates

On the complementary event, $3J_f\le P_f\le3k-a/2$. Even an arbitrary trace-preserving decoder on that branch gives overlap at most $2^{J_f-k}$. Indeed flat marginals and support containment give
$\rho_{RB}\le 2^{J_f} I_R\otimes\rho_B$.
Apply the decoder and take the target Bell expectation. This proves the stated bound for $b=0$ without requiring the conditional reference to be maximally mixed.

For an exceptional channel with input dimension $d$ and output dimension $e$, its unnormalized Choi matrix is positive of trace $d$, hence bounded by $d I$. The replacement that ignores the input and prepares $I/e$ has Choi matrix $I/e$, giving domination in completely positive order with factor $de$. Use qubit registers, counting their full dimensions. The replacement can just retire the input and supply halves of local Bell pairs. For a Bob instrument use each Choi trace divided by $d$ as the probability of its classical outcome in the replacement; the same factor works separately for each outcome. This also works by densities relative to that probability measure. Independent sampling can be prearranged, with unused information ignored.

Compose the inequalities on each classical path, retaining all spectator systems, and sum the nonnegative target overlaps. The factor on each path is at most $2^b$. Specify circuit and budget rules also on histories of zero original probability (or truncate there to a legal continuation). This proves the claim, including the sublinear-budget limit.

## 5. Achievability

Use Leung–Lim–Shor coherent plain repetition with the empty-bank schedule of Zhang and Cui, Section 9. For fixed $0<r<1/4$, $k=\lfloor rn\rfloor$, first spend $\lfloor(1-4r)n/2\rfloor$ uses sending halves of local Bell pairs, keeping successes. For each input qubit use one pair for coherent teleportation (CNOT and Hadamard Bell transform). Copy each of the two control bits by CNOT to fresh qubits until one copy arrives. Bob coherently corrects using controlled Paulis in inverse order. This factors out the transmitted qubit even with an external reference; each control with $j$ lost copies leaves $(|00\rangle|0\rangle^{\otimes j}+|11\rangle|1\rangle^{\otimes j})/\sqrt2$ on Alice, Bob and the losses. Reuse the pair exactly when $j=0$.

The initial stock is linear except with exponentially small probability. In an unbounded schedule the stock increments per qubit are independent $\mathrm{Bin}(2,1/2)-1$, so a union bound on Hoeffding tails over all prefixes makes depletion exponentially unlikely. The remaining slots have expected successes exceeding $2k$ by a linear margin, so timeout is exponentially unlikely too, without any independence assumption between these two failures. Abort with a fixed output and pad unused slots. This uses only the allowed Clifford operations and flags, proving the matching lower bound.
