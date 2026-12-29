# Locking of the field and stabilizer jumps in the self-dual toric code

**Partial result for [PC-90818](https://github.com/OpenRSI-Foundation/physics-commons/issues/6405).** Use the energy per edge with couplings \((J_e,J_m,h_x,h_z)\) multiplying the star, plaquette, X and Z terms respectively, with the minus sign in the Hamiltonian. In addition to the question's \(m(h)\), put
\[
 d(h)=-\partial_{u+}e(1+u,1-u,h,h)|_{u=0}.
\]
For every compact \(K\subset(0,\infty)\) and every \(0<\alpha<1\) there is a finite \(C_{K,\alpha}\) such that throughout \(K\)
\[
 d(h)\le C_{K,\alpha}m(h)^\alpha,\qquad
 m(h)\le C_{K,\alpha}d(h)^\alpha .
 \tag{1}
\]
Thus the two broken sets coincide pointwise, without a spectral assumption. Along any approach to a positive field where the two positive jumps tend to zero, their logarithms have ratio tending to one. In particular any power-law onset exponents coincide.

[The earlier Theorem 1](https://github.com/wwwbxy123/physics-commons-solutions/blob/27cf3282cb6f73de11084c5fe29ef5c37be12685/pc-90818/PROOF.md) bounds the diagonal derivative jump by \(2\min(m,d/h)\), and gives two-variable differentiability iff \(m=0\), four-variable differentiability iff both vanish. It does not compare the two orders when the diagonal jump vanishes. By (1) **either** test now suffices for full four-variable differentiability, including at \(h_*\). We do not establish a nonempty broken interval, the value at \(h_*\), or the two-level spectral condition.

## A local comparison in two copies

Use the periodic finite lattice. Take the two ground vectors for couplings \(g=(J_e,J_m,h_x,h_z)\) and \(g'=(J_m,J_e,h_z,h_x)\), with \(J_e\ge J_m>0,\ h_x\ge h_z>0\), all parameters in a compact positive box. Each ground vector is unique up to phase by Perron–Frobenius in the Z basis (single X flips connect all configurations). Write \(\psi\) for their tensor product, \(G=-H(g)\otimes I-I\otimes H(g')\), and \(E=\max\operatorname{spec}G\).

Use the doubled-spin basis of the [quantum correlation inequality method of Benassi, Lees and Ueltschi](https://doi.org/10.1007/s10955-016-1580-2). Explicitly on each edge use, in order,
\[
 (00+11),\quad(00-11),\quad(01+10),\quad(10-01)
\]
with ket notation implicit and normalization \(1/\sqrt2\). Write \(O^\pm=O\otimes I\pm I\otimes O\). In this basis \(X^+, Z^+, X^-, -Z^-\) are twice the respective undirected transition matrices on pairs \(13,12,24,34\). For a string of four X's the plus combination is \(1/8\) times the sum of products with an even number of minus signs; its minus combination uses odd parity. For Z the same formula holds, so the plaquette plus and **negative** plaquette minus are nonnegative entrywise. The ordering of couplings therefore makes every paired term in \(G\) entrywise nonnegative. We can choose \(\psi\) nonnegative, by uniqueness and the Rayleigh principle.

Fix the four edges of one star, denoted by \(S\), with one distinguished edge \(i\). The following comparison is uniform in volume. Let \(O\) be either \(X_i^-\) or \(A_v^-\), and \(D\) the other one. For every \(0<\alpha<1\),
\[
 0\le\langle D\rangle_\psi\le C_\alpha\langle O\rangle_\psi^\alpha .
 \tag{2}
\]

To see this, keep in a local matrix \(P\) only a common strictly positive lower coefficient times the sum of \(X_j^+,Z_j^+\) on these four edges and \(A_v^+\). The graph of \(P\) connects each parity class of the number of singlets (label 4). Indeed the three triplet labels communicate freely. A star move can toggle two singlets into triplets while the other two sites are triplets: use two \(X^-\) factors and two \(X^+\) factors. It can likewise move a lone singlet to any other edge. Four or three singlets reduce to zero or one by using four \(X^-\) factors, first arranging any remaining triplet to be 2. No move changes parity. Both \(O,D\) change parity, and each has at least one positive transition between the two classes. Consequently for some fixed integer \(k\) and \(c>0\),
\[
 e^{sP} O e^{sP}\ \ge_{\rm entry}\ c s^k D,\qquad 0<s\le1 .
\]
Indeed for each required entry choose a path on either side of one O transition and retain those powers in the exponential series; take the largest total length and smallest coefficient ratio over the finite list.

Let \(G_0\) contain exactly the paired terms disjoint from \(S\). Then \(G\ge_{\rm entry}G_0+P\), the latter summands commute, and the exponential series preserves this comparison. Sandwiching with the nonnegative vector \(\psi\) gives
\[
 \langle O\rangle_\psi=e^{-2sE}\langle e^{sG}Oe^{sG}\rangle_\psi
 \ge c s^k F(s),\qquad
 F(s)=\langle D e^{2s(G_0-E)}\rangle_\psi\ge0 .
 \tag{3}
\]
One cannot simply drop the exterior exponential in this inequality.

Instead \(F\) has volume-uniform derivatives of every fixed order on \([0,1]\). Put \(B=G-G_0\), which has bounded norm and fixed support. Then \(\max\operatorname{spec}(G_0-E)\le\|B\|\), and
\[
 (G_0-E)^j\psi=C_j\psi,\quad C_0=I,\quad
 C_{j+1}=[G,C_j]-BC_j .
\]
For fixed \(j\) these are bounded local operators by finite range and bounded coordination: only terms touching the preceding support enter the commutator. Differentiating the exponential on the vector proves the assertion. For integer \(r\ge1\), extrapolation at \(s,2s,\ldots,rs\) now gives
\[
 F(0)=\sum_{j=1}^r(-1)^{j-1}{r\choose j} F(js)+O_r(s^r)
 \le C_r(s^{-k}\langle O\rangle_\psi+s^r),\qquad 0<s\le1/r .
\]
Here the remainder is the order-\(r\) forward difference, and (3) bounds every sample in absolute value. For zero expectation send \(s\) to zero; otherwise choose \(s\) proportional to \(\langle O\rangle_\psi^{1/(k+r)}\), small enough for the range since \(\|O\|\le2\). Taking \(r\) large proves (2) in both directions.

## Passage to the two separate kinks

Write \(x,z,a,b\) for the one-copy expectations of a single X, Z, star and plaquette at \(g\). Translation and quarter-turn symmetry remove orientation dependence. By duality the two expectations in (2) are \(x-z\) and \(a-b\). The energy is normalized by twice the number of vertices, so the conjugate slopes of the negative energy density are \(x-z\) and \((a-b)/2\).

Fix \(h>0\). First take \(g=(1,1,h+t,h-t)\) at positive \(t\) decreasing to zero through differentiability points of the infinite-volume restriction in \(t\). At each such point the finite-volume field slope converges by convexity and convergence of pressures; its subsequent limit is \(m(h)\). Along the same iterated limits the stabilizer slope has limsup at most \(d(h)\): for any fixed \(u>0\) bound it by the forward stabilizer secant of the finite-volume negative energy, pass to volume infinity and then \(t\downarrow0\) by continuity, and finally take \(u\downarrow0\). Applying (2) with \(D=X_i^-\) gives \(m\le C(2d)^\alpha\).

Now use \(g=(1+t,1-t,h,h)\) through differentiability points of the stabilizer restriction. This time the stabilizer slope tends to \(d\), and the same forward-secant bound in the field direction gives limsup at most \(m\). Applying (2) with \(D=A_v^-\) proves \(2d\le C m^\alpha\). The compact coupling box may be chosen uniformly for \(h\in K\) and all sufficiently small tilts. This proves (1) without interchanging the thermodynamic limit and zero tilt.
