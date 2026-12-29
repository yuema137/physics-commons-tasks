# Exact output majorization under recursive qubit repetition encoding

This is a partial answer to [the repeated depolarizing channel question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2541).
Write \(N_a(X)=aX+(1-a)\operatorname{Tr}(X)I/2\).
First allow independent, **unequal** retentions \(0\le a_i\le1\).
Call an input good if, for every such list, its output is majorized
by the output on the all-zero string (all Ky Fan ranks, no slack).

**Closure theorem.** From a good state, replace any one qubit by two
via the isometry \(V|j\rangle=|jj\rangle\), \(j=0,1\). The result
is good. Local unitaries may be inserted before and after each step,
and arbitrary convex mixtures of the resulting states are good.
In particular one can grow arbitrary finite binary trees from the
qubits of any three-qubit state, or from a stabilizer state of any
size. The comparison in the question holds for all these inputs
at every \(0\le p\le4/3\), including the reversed single-site order.
The trees need not be balanced and their internal rotations need
not be Clifford. Copying here means an isometry on a specified basis,
not cloning an unknown state.

Equivalently, a violation on an input supported in a two-site parity
sector, in any local bases, implies a violation after decoding that
pair, possibly at **different** retentions. Thus a smallest counterexample
in the enlarged nonnegative unequal-retention problem cannot have any
such pair. This reduction does not assert minimality at equal noise.

## Proof

Local unitaries preserve goodness by covariance; mixing uses convexity
of each Ky Fan sum. Let \(a,b\) be the two new retentions and put
\(u_c=(1+c)/2,\ v_c=(1-c)/2\). Decode the even block in the order
\(00,11\) and the odd block in the order \(01,10\).
On a logical matrix with entries \(X_{ij}\), which may themselves be
operators on all remaining qubits, the channel after encoding has no
cross-block entries. The two blocks are
\[
 \begin{pmatrix}
 u_a u_b X_{00}+v_a v_b X_{11}& ab X_{01}\\
 ab X_{10}&v_a v_b X_{00}+u_a u_b X_{11}
 \end{pmatrix},\qquad
 \begin{pmatrix}
 u_a v_b X_{00}+v_a u_b X_{11}&0\\
 0&v_a u_b X_{00}+u_a v_b X_{11}
 \end{pmatrix}.
\]
Indeed the off-diagonal logical matrix unit maps to
\(ab|00\rangle\langle11|\). Other channel uses commute with this
calculation. Swap the odd basis vectors if \(b>a\).
The two resulting maps are exactly
\[
 w_\pm\, Z_{s_\pm}\circ N_{r_\pm},\qquad
 w_\pm=(1\pm ab)/2,\quad
 r_+=\frac{a+b}{1+ab},\quad r_-=\frac{|a-b|}{1-ab},
 \quad s_+=\frac{2ab}{a+b},\quad s_-=0 ,
\]
where \(Z_s\) multiplies off-diagonals by \(s\) and fixes diagonals.
Drop zero-weight blocks and set \(s_+=0\) when \(a+b=0\).
All parameters are in \([0,1]\) by
\((1-a)(1-b)\ge0,\ 1-ab\ge|a-b|\) and \(2ab\le a+b\).
In particular the weights are independent of the logical input,
even with an entangled reference.

In each nonzero block apply goodness to the **same** pre-encoding
state with the logical retention replaced by \(r_\pm\) and all other
retentions unchanged. Subsequent \(Z_{s_\pm}\) is a mixture of identity
and Pauli \(Z\) conjugation, so cannot increase any prefix, and it
fixes the diagonal reference. Multiply by the block weight. The two
reference blocks are precisely the same decomposition for the encoded
all-zero input, hence together reproduce the physical product spectrum.
The rank-\(k\) prefix of a direct sum is the maximum of the sums of
block prefixes over allocations of total rank \(k\), including rank zero.
This proves closure. Conversely if the comparison fails, at least one
block at a maximizing allocation must violate its reference even before
the final dephasing. A state supported on even parity is the isometric
image of its decoding; an odd sector is taken to even by a local flip.
This proves the counterexample reduction.

For the seeds use H. Wang, [Compatible-Marginal Spin Alignment for
Three Qubits](https://zenodo.org/api/records/23253915/files/compatible_marginal_spin_alignment.tex/content),
main theorem and the theorem in “Stabilizer states in prime local
dimension”. Take background \(I/2\) and subset weights
\(\prod_{i\in S}a_i\prod_{i\notin S}(1-a_i)\) on retained sets \(S\).
These give exactly the required unequal-retention channels.
One-qubit seeds also follow directly by diagonalizing the input.

Finally for common negative retention \(-c=1-p\), \(0<c\le1/3\),
the qubit spin flip \(F(X)=Y X^{\mathsf T}Y=\operatorname{Tr}(X)I-X\)
satisfies \(N_{-c}=F\circ N_c\), with \(Y\) Pauli \(Y\).
On **all** sites together this is global transpose followed by unitary
conjugation, preserving the spectra of both outputs. No partial transpose
is used and no claim about mixed signs is needed.

## Scope and separation from previous cases

[Song et al., Theorems 1 and 4](https://arxiv.org/pdf/2609.37240v2)
give general approximate majorization with additive \(O_{d,p}(n^{-1/2})\)
error at fixed nontrivial noise and a shifted log-determinant comparison,
not exact prefixes. [Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/2631)
give exact prefixes for all four-qubit inputs at common noise. That
result alone is not an unequal-noise seed. [Yu, Public Note §3](https://doi.org/10.5281/zenodo.24658451)
covers locally orthogonal branches, which for qubits have Schmidt rank
at most two across every cut. Wang's stabilizer and fully PPT classes
already cover arbitrary sizes but do not require handling the following
non-stabilizer family.

For any \(m,l\ge2,\ m+l\ge5\), put
\(C_j(t)=(|0^t\rangle+(-1)^j|1^t\rangle)/\sqrt2\). Consider
\[
 \sqrt{2/3}\,C_0(m)C_0(l)+\sqrt{1/3}\,C_1(m)C_1(l).
\]
Repeat a single qubit once, apply a Hadamard to both outputs, then
repeat within each group to the indicated sizes. The group cut has
nonflat squared Schmidt coefficients \(2/3,1/3\), excluding any local
rotation of a stabilizer state (its reductions are normalized projectors,
by tracing the stabilizer group average). It also excludes fully PPT
inputs by the negative partial-transpose eigenvalue \(-\sqrt2/3\).
Taking one site from each group against the rest gives rank four:
the four group-bit pairs have nonzero coefficients and distinct
orthogonal strings on both sides. This excludes locally orthogonal
branches. Purity excludes obtaining the example by mixing members
of those classes. Thus the reduction settles every rank at arbitrary
length and noise for states outside those exact criteria, not merely
for a larger finite list of ranks.

The argument does not treat arbitrary qubit inputs without a reducible
pair or known seed, nor establish the general higher-dimensional claim.
