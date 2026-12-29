# Ten Pauli symmetries are impossible at dimension seven on eleven qubits

**Partial result for [the unrestricted distance-four problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3585).** In every local choice of Pauli axes the projective Pauli group preserving a hypothetical $((11,7,4))_2$ code has binary rank at most **nine**. Equivalently even a direct sum of completely arbitrary subspaces of the two-dimensional joint eigenspaces of ten commuting independent checks cannot work. The checks need not be low-weight and need not act as scalars. A second consequence below gives a concentration bound in **every** stabilizer basis, with no symmetry hypothesis.

**Baseline and dependency.** [Rigby, Olivier and Jarvis, Section III.C and Table III](https://arxiv.org/abs/1907.04537) report an exhaustive distance-four search on eleven qubits, with no CWS code of dimension five or more. We use this published finite result, not a new rerun. In particular at most four vectors of a single maximal Pauli eigenbasis can span a distance-four code: a local Clifford sends a stabilizer state to a graph state and the remaining eigenvectors are Pauli translates, hence graph words (see also [Cross et al.](https://arxiv.org/abs/0708.1021)). The reduction below to that result is analytic.

The CWS bound directly excludes eleven independent commuting symmetries, since the sectors are then lines. It does not require arbitrary lines in different two-dimensional sectors to use the same logical axis. [The stabilizer containment bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/4700) excludes seven independent **pointwise** checks at rank seven; [the product symmetry result](https://github.com/OpenRSI-Foundation/physics-commons/issues/4706) obtains a common commuting frame for support-four symmetries and a count of at most 42 there. Neither a pointwise hypothesis nor a restriction on the supports is imposed here. The unrestricted range 4 through 7 remains open.

## A common logical axis on a connected component

Conjugation by local unitaries preserves detection, since the linear span of errors on each support is unchanged. Fix axes. Any two preserving Paulis commute: anticommutation on an invariant odd-dimensional space contradicts determinants. If there are at least ten independent labels, select ten. By symplectic basis completion, in simultaneous coordinates these checks are $Z_1,\ldots,Z_{10}$ with one remaining qubit. Equivalently one can apply a Clifford taking the independent commuting generators to these $Z$'s. **Keep the original error list** under this coordinate change; weight need not be preserved.

The code projector is block diagonal, with ranges $V_x\subseteq\mathbb C^2$ at binary syndromes $x$ of length ten, since it commutes with the check projectors. Discard empty vertices. The dimensions $d_x=1,2$ sum to seven. Every original nonidentity Pauli error of weight at most three acts in these coordinates by
$$
|x\rangle\otimes v\longmapsto \gamma_E(x)|x+s_E\rangle\otimes D_E v
$$
with $D_E\in\{I,X,Y,Z\}$ and unit phase $\gamma_E(x)$ (a sign for zero shift).

Join two occupied vertices when some such error shifts one to the other. For any nonzero shift the compression scalar is zero by evaluating on a single occupied sector. Thus along every edge
$$
V_{x+s_E}\perp D_E V_x .
$$
Both endpoints must be lines. In particular a two-dimensional sector is isolated. For lines let $r_x$ be their unit Bloch vectors. Conjugation by $D_E$ acts by a diagonal matrix $R_E$ with entries $\pm1$, so $r_{x+s_E}=-R_E r_x$. This holds for every error realizing the edge.

If a zero-shift error with $D_E\ne I$ has nonzero compression scalar, all sectors are lines (a full qubit would violate scalar compression), and all $r_x$ have a nonzero coordinate on its axis $a$. Replace every line by the eigenline on $a$ with the sign of that coordinate. This preserves every edge condition by the diagonal sign equation. For zero-shift errors on axis $a$, the signed expectation including $\gamma_E(x)$ remains constant because the old nonzero expectation was constant including that sign. Other nonidentity axes now have zero expectation, and $D_E=I$ errors are unchanged. This gives seven valid words of the common check basis completed by $a$, impossible.

We may therefore assume that all nonidentity zero-shift logical Paulis in the error list have zero compression. Their axes are forbidden: every line has zero coordinates there, and if a full sector occurs there are no forbidden axes. Zero-shift $D_E=I$ still has a constant sign across occupied sectors.

Take a component of largest total dimension $m$ among $c$ components. If it consists of lines, choose a nonzero Bloch coordinate at one vertex. It remains nonzero with the same magnitude throughout this component by propagation, and is not forbidden. Rounding to its signed eigenlines as above keeps **all** $m$ words of the component. If the component is a full sector take both eigenlines of any axis. From each other component take just one vertex and one eigenline of the **same** axis, regardless of its former direction. These need not be vectors of the old code. There are no edges between components; all zero-shift tests still hold, including on any retained full sector. The resulting common-basis code has dimension at least
$$
m+c-1\ \ge\ \lceil 7/c\rceil+c-1\ \ge\ 5
$$
for $1\le c\le7$. Undoing the coordinate change gives a CWS contradiction in the original error model. This proves the theorem.

## Basis concentration without symmetry

For any maximal Pauli eigenbasis in local axes, set $p_i=\langle i|P|i\rangle$ and sort in decreasing order. For any $r\ge5$,
$$
\sum_{i=1}^r p_i\le (r+3)/2 .
$$
For instance at least half a unit of projector trace lies outside **any ten** such basis vectors, even ones not lying in a common 16-dimensional stabilizer subspace. In particular at least eleven basis vectors are required for the support.

To prove this, for a Hermitian error $E$ with $PEP=\mu P$ let $\Pi_\pm=(I\pm E)/2$. Then $\Pi_\pm P\Pi_\pm\le(1\pm\mu)\Pi_\pm/2$ because $P\Pi_\pm P=(1\pm\mu)P/2$ and the two compressions have identical nonzero spectra. Two basis words conflict if an error exchanges them up to phases or gives them opposite diagonal signs. In either case their span has one eigenvector of each sign for that error, so $p_i+p_j\le1$. A set with no conflicts is already a CWS code because every Pauli permutes basis lines and acts diagonally with a constant sign if its shift is zero.

Hence at most four entries exceed $1/2$. With at most three the bound follows at once. With four, each remaining vertex must conflict with one of those four by the CWS bound, so $p_i\le1-p_4$ for $i>4$. The sum is at most $3+p_4+(r-4)(1-p_4)\le(r+3)/2$. Neither argument requires purity. They do not exclude a fully asymmetric rank-seven projector with delocalized stabilizer-basis coefficients.
