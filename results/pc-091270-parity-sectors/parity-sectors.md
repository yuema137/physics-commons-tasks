# Seven settings are necessary and sufficient for Pauli-parity sector measurements

**Partial answer.** In the [three-qubit marginal problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/11397), fix one orthonormal triad of Bloch axes per qubit, the same triads across settings. Require only that each basis refine the two eigenspaces of some full-support Pauli string in these frames. The string may vary with the setting. Inside each four-dimensional sector allow an arbitrary complex orthonormal basis, independently in the two sectors. **The exact minimum in this class is seven.** Six are impossible even for genuinely entangled sector vectors.

This is not the stabilizer-basis restriction: a generic pair of sector bases need have no common Pauli other than the parity and identity. The seven-setting construction below even uses stabilizer *vectors*, but with different commuting groups in the two sectors. Compare the seven product settings of the proposal, and the product, common-cut and LU-stabilizer obstructions in [submission 12292](https://github.com/OpenRSI-Foundation/physics-commons/issues/12292) and [submission 12351](https://github.com/OpenRSI-Foundation/physics-commons/issues/12351). The unrestricted minimum remains undecided.

## Why the three-body space is fixed

Write $S$ for the 36-dimensional real space of weight-one and weight-two observables, and $W$ for the weight-three projection of the sum $V$ of the six traceless diagonal spaces. If sufficient, $V$ contains $S$ and $\dim V=36+\dim W$. Write $P_i$ for the six parity observables. Each traceless diagonal space has dimension seven and contains its parity. Thus
$$36+\dim W\le36+\dim\operatorname{span}\{P_i\},\qquad \operatorname{span}\{P_i\}\subseteq W.$$
In particular **every triple component of every outcome lies in the parity span**. This step holds even for independently varying local frames.

For a parity $P$ and outcome projector $\rho$ in sector $\lambda=\pm1$, any Pauli anticommuting with $P$ has zero expectation. For $Q$ commuting with $P$,
$$\operatorname{Tr}(\rho Q)=\lambda\operatorname{Tr}(\rho PQ).$$
Local rotations put the fixed triads in the standard Pauli frames (signs do not affect the settings). Thus a single-site expectation must use the local axis of $P$. A two-site expectation either uses both local axes of $P$, or uses two perpendicular axes. In the latter case $PQ$ is, up to sign, a triple, necessarily among the six parities if the expectation is nonzero. Consequently the only potentially visible pairs are the three restrictions of each parity to two sites and the products of two distinct commuting parities. The product rule here includes the rotation of each perpendicular axis by multiplication by its local Pauli; simply contracting a triple with the spectator axis would not implement this rule.

## A sector purity test

Ignore phases when labeling Paulis. Inside a parity sector the commuting labels modulo multiplication by $P$ represent the sixteen orthogonal operator directions on that sector. Indeed the trace there of a commuting Pauli $Q$ is $\operatorname{Tr}[(I+\lambda P)Q]/2$, zero except for the identity class. Distinct classes therefore give orthogonal restrictions of squared norm four.

For each $P$ the only possible nonidentity classes in the projector are represented by

* the three single-site restrictions of $P$;
* the other distinct parities commuting with $P$.

These are distinct modulo $P$ since multiplying any of them by $P$ gives a pair. The preceding visibility argument proves completeness of this list as an upper bound on support. Write the rank-one sector projector as $(I_4+\sum_Q r_Q Q)/4$ in these restricted representatives. From $\rho^2=\rho$ the coefficient of a nonidentity $Q$ in $(\sum r_A A)^2$ must equal $2r_Q$. Squares give only the identity and anticommuting products cancel. Thus **any nonzero class must be a product of two distinct commuting nonzero classes** modulo $P$. This is necessary for every individual vector, with no assumption on the rest of its sector basis. Delete all classes failing the test, iterating to stability. A deleted class and its parity multiple have zero expectation throughout that setting.

## Finite verification

Run `python3 -I -B parity_check.py` alongside this manuscript. The proof uses only finite sets and integer bit masks. Labels $0,1,2,3$ represent $I,X,Y,Z$, so label multiplication modulo phase is coordinatewise XOR. Commutation is an even number of different nonidentity axes at common sites. The script:

1. Enumerates $\binom{27}{6}=296010$ six-element parity sets. Repeats are covered: enlarge a smaller set to six distinct labels, permitting extra triples and even extra sectors in the support tests. This can only enlarge the possible union of surviving coordinates, by monotonicity of the deletion rule.
2. Keeps the 153828 sets supplying every single-site axis and then the 63 sets passing the pair visibility test before sector purity.
3. For each remaining set, computes the stable class list separately at each parity and takes both representatives of every surviving class. **Zero** sets still cover all 27 pairs.

An absent pair is orthogonal to every measured projector, contradicting sufficiency. The lower bound requires neither a grid of sector bases nor any numerical rank threshold.

## Seven explicit settings

Use these triples in order, numbered from zero:
$$
(P_0,\ldots,P_6)=(XYY,XZZ,YXY,YZX,ZXZ,ZYX,ZZY).
$$
In setting 6 take the local product eigenbasis of the three factors of $P_6$. For $0\le i<6$ take the partner index $j$ from the list $(1,4,3,5,2,0)$ in that order. The two triples agree at exactly one site. Let $G_i$ be the single Pauli at that site, and $D_i=P_iP_j$ with its actual sign. Define setting $i$ by:

* in the negative sector of $P_i$, take its four ordinary local product eigenvectors;
* in the positive sector, take the four joint eigenvectors of $G_i,D_i$ there.

These are exact specifications: the latter projectors are $(I+P_i)(I\pm G_i)(I\pm D_i)/8$ for independent signs. The three commuting generators are independent since $D_i$ uses perpendicular axes on the two nonspectator sites. The projectors have trace one and are mutually orthogonal.

All seven $P_i$ are measured. Each $G_i$ is measured in both sectors, and together with the three singles of setting 6 they supply all nine singles. For each single factor $L$ of $P_i$, the observable $(I-P_i)L$ is available from the negative sector. Subtracting it from $L$ gives $P_iL$, supplying the three diagonal pairs for that setting. Including setting 6 these are 21 distinct pairs. Finally $(I+P_i)D_i=D_i+P_j$ is available from the positive sector. Subtract $P_j$ to obtain the remaining six pairs, up to signs:
$$ IXX,\ YYI,\ IYZ,\ XXI,\ XIX,\ YIZ . $$
This proves sufficiency. The same script independently checks the label coverage.
