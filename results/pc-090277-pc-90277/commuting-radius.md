# A square-root spectral obstruction to collective Clifford gain

For [the battery problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/2695)
write \(M=M_1(\rho)>0,\ b(v)=|\operatorname{Tr}\rho P_v|\) for nonzero
unsigned Pauli labels, \(h=\min(1,M)\), \(g=M/h\), and
\(G=M_k/(kM)\). Use the **commutation** graph: distinct labels are
adjacent when they commute. Radius below means adjacency spectral radius.

**Result.** Consider any sequence of states. For each fixed \(\epsilon>0\)
retain labels with \(b(v)>\epsilon g/\sqrt n\). Suppose one may delete
\(o(\sqrt n)\) of these labels so that every induced subgraph on at most
\(2n\) remaining labels has radius \(o(\sqrt n)\). Then
\[
 \limsup_n\ \sup_k G/\sqrt n\le 1/\sqrt2 .
\]
This is sharp by the flat anticommuting example of the proposal (radius
zero). In fact if \(M\sqrt n\to\infty\), the limit is **zero**.
Thus a fixed excess above the proposed constant requires, along a
subsequence, order-\(\sqrt n\) spectral radius on small lists even
after deleting a sufficiently small constant times \(\sqrt n\) labels.
There is no restriction on copy count or on the number of retained
labels before taking small lists.

The unrestricted [log-squared bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/2832)
is on a larger scale. [Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/2986)
obtain the exact optimum through \(M\sqrt{2n}=3\) and a shrinking extension;
[their earlier result](https://github.com/OpenRSI-Foundation/physics-commons/issues/2775)
also gives the optimum under local square inclusion. We impose neither
a depth window nor square inclusion. In exchange this is an asymptotic
structural criterion, not a bound for dense lists. The main issue for
large depths is that complementary words can repeat arbitrarily often:
their Gram norm is not bounded by the local graph radius alone.

## Frame facts and trimming

Use the [frame and incidence formulation, §2](https://github.com/DelicateNorman/pc-90277-stars/blob/d09ed62f2b8400d278bc7507ec35d039c0cfbf4c/submission/proof.md).
The \(nk\) rows are independent commuting Pauli labels with scores the
products of local biases. Every independent commuting one-copy list
has total bias at most \(M\), by extension to a Clifford frame. Any
sublist can be assigned one supporting copy per row with independent
assigned labels at each copy: expand a full-row-rank minor by copy
column blocks and take a nonzero summand.

Fix \(\epsilon\), let \(d\) be the deletion count and \(D\) the stated
maximum radius after deletion. Singletons contribute at most 1 to \(G\).
Discard nonsingletons having any factor at or below threshold: their
contribution to \(G\) is at most \(\epsilon\sqrt n\), since a second
factor is at most \(h\). For a list of distinct remaining undeleted
labels of size at most \(2n\), its sum of squared biases is at most
\[
 B=1+hD .
\]
Indeed the unit vectors \(P_v\sqrt\rho\) in real Hilbert-Schmidt space
have Gram entries zero on anticommuting pairs and bounded in magnitude
by \(h\) on distinct commuting pairs (the product is nonidentity).
Test the Gram quadratic form on absolute coefficients for the upper
bound and use the unit handle \(\sqrt\rho\) to get the assertion.

## Large scaled depth

Assign the surviving nonsingletons. At each copy discard rows assigned
to deleted labels, at cost at most \(d\) in \(G\) after averaging.
Write each row in this group as \(P_i\otimes Q_i\), and denote the
absolute complementary expectations by \(t_i\). The \(P_i\) are
independent and the \(Q_i\) have exactly the same pairwise commutation
signs. Group by equal unsigned \(Q_i\). In each class the assigned
biases sum to at most \(M\), by commutation and independence.

For any integer \(R\ge1\) consider first classes of size at most \(R\).
The complementary real Gram matrix on their rows has norm at most
\(R+hD\): within classes the all-ones blocks after sign adjustment
have norm at most \(R\), and between classes absolute entries are
bounded by \(h\) times the local adjacency matrix. Indeed a nonidentity
product on the complement has absolute expectation at most \(h\) by
factorization. Thus \(\sum t_i^2\le R+hD\) on these rows. Cauchy-Schwarz
bounds their normalized score by \(\sqrt{B(R+hD)}/M\).

There are at most \(2n/R\) larger classes. Keep exactly \(R\) representatives
from each *for the Gram estimate only*. Their squared complementary biases
sum to at most \(R+hD\) by the same argument, so the sum of squares of
the distinct class values is at most \(1+hD/R\). Each such value alone
bounds the normalized contribution of its entire class, by the assigned
bias budget. Averaging the two estimates gives
\[
 G\le1+\epsilon\sqrt n+d+
 \frac{\sqrt{(1+hD)(R+hD)}}M+
 \sqrt{\frac{2n}{R}(1+hD/R)}.                         \tag{1}
\]
Take \(R=\lceil h\sqrt n\rceil\). If \(M\sqrt n\to\infty\), then
\(R\to\infty,\ hD=o(R)\), and both last terms are \(o(\sqrt n)\).
Let \(\epsilon\downarrow0\).

## Bounded scaled depth

If \(M\sqrt n=O(1)\), rows on three or more copies contribute at most
\(nM^2=O(1)\) to \(G\). In the surviving pair list reserve pairs whose
label at one end commutes with every pair label there. The other end
then does too, since an anticommutation must cancel on both copies.
Assigning the reserve separately costs at most 1 in \(G\).

For every other pair make an edge between its two incidences (copy,
label). All edges at an incidence have the same opposite copy: a pair
anticommuting locally with that incidence must cancel against each edge.
The opposite labels commute and are independent: an even dependence
would cancel the rows, an odd one would give a singleton in their span
anticommuting with the witnessing pair. Thus the sum of opposite biases
is at most \(M\). This is the repeated-incidence argument of the cited
§2. Remove edges meeting deleted labels, at cost at most \(d\) in \(G\)
by that same sum bound and \(b\le1\).

Write \(b_i\) for the bias of a remaining vertex (incidence). At each
copy the vertices are distinct labels, but their count \(N\) might
exceed \(2n\). For \(N>2n\), sample \(2n\) uniformly without replacement.
For the full adjacency matrix \(A\) and any nonnegative vector \(x\),
average \(x_S^T A_S x_S\le D\|x_S\|^2\). The pair and singleton
inclusion probabilities give
\(x^T A x\le D(N-1)/(2n-1)\|x\|^2\).
Thus the same Gram argument bounds the squared bias sum at this copy
by \(1+hD(1+N/(2n-1))\). Since the total vertex count is at most
\(2nk\), we have \(\sum_i b_i^2\le k(1+3hD)\).

Crucially, one need not bound squared bias *with multiplicity*. Instead
square the edge scores first:
\[
 \sum_{ij\ {\rm edges}} b_i^2 b_j^2
 =\tfrac12\sum_i b_i^2\sum_{j\sim i}b_j^2
 \le \tfrac12 M^2 k(1+3hD).
\]
Cauchy-Schwarz over at most \(nk\) edges now gives
\[
 G\le 2+\epsilon\sqrt n+d+nM^2+\sqrt{n(1+3hD)/2}.       \tag{2}
\]
Here \(hD=o(1)\). Letting \(\epsilon\downarrow0\) proves the bound.
Every sequence has a subsequence with bounded or diverging scaled
depth, so applying the split to any putative violating subsequence
finishes the proof. The robust obstruction follows also by negating
the criterion: for fixed threshold take the minimum of \(d+D\) over
deletions; a nonvanishing normalized minimum forces both the stated
deletion tolerance and the radius lower bound for lists left over.

## Separation from local square inclusion

Use the antiheptagon idea of [Xu, Schwonnek and Winter](https://arxiv.org/abs/2308.00753).
Here is an explicit check independent of their numerical values.
On seven qubits take \(P_i=X_i\prod_{j<i,\ i-j\notin\{1,6\}} Z_j\)
for \(0\le i<7\). The commutation graph is a seven-cycle, hence a
commuting subset has size at most two. Put \(H=\sum_i P_i\) and
\(v=(4I+H)^{30}|0^7\rangle\). Then
\(\langle H\rangle_v>3.78\) after normalization, verifiable by this
integer recurrence:

```python
def apply(v):
    w = [0]*128
    for i in range(7):
        mask = sum(1 << j for j in range(i) if i-j not in (1,6))
        for x in range(128):
            w[x ^ (1 << i)] += (-1)**bin(x & mask).count("1") * v[x]
    return w
v = [1]+[0]*127
for _ in range(30):
    v = [4*x+y for x,y in zip(v,apply(v))]
assert 50*sum(x*y for x,y in zip(v,apply(v))) > 189*sum(x*x for x in v)
```

For \(n>7\) mix, with weights \(0.995,0.005\), the normalized vector
state on the first seven sites and the flat anticommuting state of the
proposal on the other \(n-7\) sites, each tensored with maximally mixed
on the unused sites. On the seven listed labels the squared biases sum
to at least \((0.995\cdot3.78)^2/7>2\), impossible under square inclusion
by expected cardinality. The depth is bounded below by a positive
constant. Deleting at most \(4^7-1\) labels leaves only a pairwise
anticommuting list of linear size, so (1) applies. The result does not
control arbitrary states whose retained commutation graphs have large
spectral radius, and leaves the unrestricted limit open.
