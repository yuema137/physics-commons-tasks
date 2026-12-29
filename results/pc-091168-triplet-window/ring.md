# Momentum exclusion at the singlet threshold of the ferromagnetic ring

Use the Hamiltonian of [PC-91168](https://github.com/OpenRSI-Foundation/physics-commons/issues/10307), and let $T$ be translation by one site. For any normalized total-spin-one state with $T\psi=e^{ip}\psi$, write $E=\langle H\rangle_\psi$. There are absolute $c,C>0$ such that
$$
 L(E-E_0)\ \ge\ c\,|1+e^{ip}|^4-C L^{-1/3}.
$$
Consequently **every triplet with energy at or below the singlet minimum must lie within $O(L^{-1/12})$ of momentum $\pi$**, modulo $2\pi$. Outside any fixed neighborhood of $\pi$ the separation is strictly positive of order at least $1/L$ for large even rings. The same localization applies to every minimizing triplet by the proposal's upper bound on $E_1-E_0$.

The [proposal proof, §§3–8](https://github.com/DelicateNorman/ferromagnetic-ring-order/blob/9dea370788675a20923bc86a5a16dfb33c418483/proof.md) gives energy and first-mode rigidity. [Kuang's accepted reverse comparison](https://github.com/OpenRSI-Foundation/physics-commons/issues/10802) gives $E_1-E_0\ge-C L^{-13/6}$ without a sign or momentum restriction. We do not improve that global error. Instead the sign is settled simultaneously in all but $O(L^{11/12})$ of the $L$ momentum blocks. The remaining window includes the expected low modes; this is not the full ordering conjecture.

The key is to recover a microscopic translation phase from a macroscopic spin profile. We first thin the cycle permutation by disjoint swaps, then evaluate the sparse cycle by a block spin measurement. The minus sign comes from one circuit of an equatorial spinor.

## Inputs

It suffices to consider $LE\le 10$ and large $L$, since $LE_0\le\pi^2/2+O(L^{-1/2})$ by the proposal. Set
$$
 d=L^{-1/3}+(LE-\pi^2/2)_+ .
$$
With $\sigma_j=2\mathbf S_j$, put $Z=L^{-1}\sum_j e^{2\pi i j/L}\sigma_j$, using Cartesian components and summing their squared norms. Then
$$
 \langle Z^\dagger\cdot Z\rangle\ge 1/2-Cd,\qquad
 LE\ge\pi^2/2-C L^{-1/3}.
$$
Indeed the proposal's §5 inequality $LE\ge 2\pi^2 D+6\pi^2 M-O(L^{-1/3})$, with $D=1/4-2/L^2$, bounds the heat-smoothed mass outside modes $0,\pm1$ by $Cd$. Its smoothed total at time $L^{4/3}$ is $1/4+O(L^{-2/3})$ and the two first coefficients are equal. Removing the smoothing only increases each coefficient and changing spins to Pauli matrices multiplies by four.

## Thinning translation

Partition the sites into $K$ contiguous intervals cut at $\lfloor aL/K\rfloor$, $0\le a\le K$, with $5\le K\le L/2$. Choose any one representative per interval. Let $U$ cycle these sites in ring order, fixing the others. Then
$$
 \|(T-U)\psi\|\le C K^{-1/2}.
$$
Indeed bisect every cyclic gap between representatives, inserting one midpoint in every gap of length at least two, and repeat until all sites are present. Each new cycle equals the old cycle times disjoint swaps of each split gap's start with its inserted point (permutations act right to left). For disjoint swaps $P_b$ the simultaneous sign eigenbasis gives
$$
 (1-\prod_b P_b)^2\le 4\sum_b h_b,\qquad h_b=(1-P_b)/2 .
$$
By the proposal's path comparison, each $h_b$ is bounded by path length times the sum of nearest-neighbor projectors on that path. The paths at one stage are edge-disjoint. Thus the norm cost at maximum gap $m$ is at most $2\sqrt{m E}$. Initially $m\le 2\lceil L/K\rceil$, and it decreases to at most $\lceil m/2\rceil$ each round. Summing the geometric bound proves the claim.

## Sampling blocks

Average over independent uniform representatives. Their joint reduced state, with sites relabeled in interval order, is within trace norm $O(K^2/L)$ of a mixture of products of qubits with Bloch vectors $r_a$, $|r_a|\le1$. Here are details including the accuracy needed for the first mode.

The channel from an interval of length $m$ to one uniformly sampled spin sends Pauli observables in the adjoint picture to $2J^i/m$, with $\mathbf J$ the interval spin. Instead measure the total spin $j$, and within its representation use the coherent-state POVM $(2j+1)|j,n\rangle\langle j,n|\,dn$ with normalized spherical measure, acting trivially on multiplicities. Output the qubit with Bloch vector $r=2jn/m$. The adjoint now gives $(2/m)jJ^i/(j+1)$ on that sector: the first moment of $n$ is $\mathbf J/(j+1)$ by rotational covariance and the unique vector component in $j\otimes j^*$, with constant fixed by tracing against $J^z$ using $\langle j,n|J^z|j,n\rangle=jn_z$ (zero for $j=0$). The zeroth moment is identity by irreducibility.

Each Pauli discrepancy is thus at most $2/m$ in norm. Even with arbitrary spectator systems the trace norm error on states is at most $6/m$: expand a norm-one test operator on the output qubit in identity and three Pauli matrices, whose operator coefficients have norm at most one by normalized partial trace. Telescoping the channels proves the asserted estimate. In particular the mixture is that of the joint measurement outcomes, not an independence assumption about the input.

Put $\theta_a=2\pi(a+1/2)/K$ and $z=K^{-1}\sum_a e^{i\theta_a}r_a$. We claim
$$
 \mathbb E |z|^2\ge 1/2-C(d+K^{-2}+K^2/L).
$$
First replace $r_a$ by the interval Pauli average $B_a=m_a^{-1}\sum_{j\in a}\sigma_j$. In the squared norm of $K^{-1}\sum_a e^{i\theta_a}B_a$ applied to $\psi$, distinct lattice Fourier modes are orthogonal by translation. The coefficient of $Z$ is the average over intervals of the interval average of $e^{i(\theta_a-2\pi j/L)}$, with real part at least $1-C/K^2$. This gives the desired lower bound for the operator expression. For distinct intervals the cross terms transfer to the measured vectors with error $O(K/L)$ per dot product by the channel estimate on just those two intervals. For the diagonal terms $B_a^2=4\mathbf J_a^2/m_a^2$ has eigenvalue $4j(j+1)/m_a^2$ versus $4j^2/m_a^2$ for the squared output length, again differing by $O(K/L)$. This proves the claim without a spurious $1/K$ diagonal loss.

## From first mode to the sign

For each outcome write $b=1-2|z|^2\ge0$ by discrete Parseval. There are orthonormal real vectors $u,v$ for which
$$
 K^{-1}\sum_a (1-r_a\cdot n_a)\le Cb,\qquad
 n_a=u\cos\theta_a+v\sin\theta_a .
$$
Indeed the first-mode projection $w_a=A\cos\theta_a+B\sin\theta_a$ has mean squared length $1-b$, and the mean squared residual and mean length-squared deficit of $r_a$ are each at most $b$. Thus the mean of $|1-|w_a|^2|$ is $O(\sqrt b)$ by Cauchy–Schwarz. Extracting its signed constant and second harmonics (distinct for $K\ge5$) gives $|A|^2,|B|^2=1+O(\sqrt b)$ and $A\cdot B=O(\sqrt b)$. Orthonormalization changes these vectors by $O(\sqrt b)$ for small $b$; for larger $b$ use any frame with an enlarged constant. Combining the squared approximation error with the length deficit proves the display.

Let $\Phi$ be the pure product with Bloch vectors $n_a$, and $\rho$ the product for $r_a$. Then $1-\langle\Phi|\rho|\Phi\rangle\le C Kb$ by multiplying single-site fidelities. For the cycle $U_K$ of the output qubits,
$$
 \langle\Phi|U_K|\Phi\rangle=-\cos^K(\pi/K).
$$
Rotate the frame to the equator and multiply consecutive overlaps of $(1,e^{i\theta_a})/\sqrt2$; their half-angle phases multiply to $-1$. Consequently
$$
 \operatorname{Tr}\rho\,|1+U_K|^2\le C(K^{-1}+Kb).
$$
For clarity, insert the projection onto $\Phi$ and its complement between $1+U_K$ and $\rho^{1/2}$ in Hilbert–Schmidt norm and use the squared triangle inequality. This avoids taking a square root of the infidelity.

Average this estimate, transfer back to sampled sites by the trace norm bound, and use thinning with the squared triangle inequality. The result is
$$
 |1+e^{ip}|^2\le C(K^{-1}+Kd+K^3/L).
$$
For sufficiently small $d$ choose $K=\lfloor d^{-1/2}\rfloor$; then $K\le L^{1/6}$ and the right side is $O(\sqrt d)$. For larger $d$ the same conclusion is trivial. Taking the fourth power of the phase distance and using both energy bounds in the inputs gives the theorem.
