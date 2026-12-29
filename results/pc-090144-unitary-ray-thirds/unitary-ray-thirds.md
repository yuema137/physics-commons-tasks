# Equal thirds at the unitary boundary of the qutrit channel body

**Partial result for [strong Ruskai–Audenaert](https://github.com/OpenRSI-Foundation/physics-commons/issues/1784).** For every unitary qutrit channel $\mathcal U$ and **every** positive definite Choi direction endpoint $J(\Psi)$ of a qutrit channel, there is $t_0>0$ such that
$$
(1-t)\mathcal U+t\Psi,\qquad 0\le t<t_0,
$$
is an equal average of three channels of Choi rank at most three. The interval can be chosen uniformly if $J(\Psi)\succeq\eta I$ for fixed $\eta>0$. In fact, writing $\lambda_1\ge\cdots\ge\lambda_9$ for the unnormalized Choi eigenvalues, **every counterexample sufficiently close to the unitary locus must satisfy**
$$
\lambda_9\le C(3-\lambda_1)^2
$$
for a universal finite constant. We prove a stronger directional criterion below. This does not assert an entire relative neighborhood of a unitary channel, or settle the conjecture away from the boundary.

**Baseline.** [Kumar and Wolf](https://arxiv.org/abs/2607.23066), Theorems 2–3 and Corollary 2, obtain full-rank local openness under a regular decomposition hypothesis, nonempty interior and the weak qutrit conclusion. [Equal thirds](https://github.com/OpenRSI-Foundation/physics-commons/issues/2022) and [the general rank bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/2084) reach qutrit rank five. [Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/5426) covers a neighborhood of complete depolarization, handling a scalar obstruction there by symmetry. Here the center is instead an extreme point, at which every decomposition repeats the same rank-one channel and the traceless first variations of flag measurements vanish. The conclusion controls how a full-rank counterexample could approach **any** such point, not just openness about a selected regular full-rank example.

## Kraus coordinates

Take Hilbert–Schmidt orthogonal Kraus matrices $A,B_1,\ldots,B_8$ from a Choi eigendecomposition, with $A$ leading and zeros allowed. Set
$$
h=3-\lambda_1=\sum_j\|B_j\|_F^2,\quad
A^\dagger A=I-\sum_j B_j^\dagger B_j,\quad
B(z)=\sum_j z_j B_j .
$$
For the real-linear map into traceless Hermitian matrices
$$
Lz=A^\dagger B(z)+B(z)^\dagger A
$$
let $\sigma=\min_{\|H\|_F=1,\ H=H^\dagger,\ \mathrm{tr}H=0}\|L^*H\|$, using real Euclidean inner products. We show that for $h>0$, $\sigma>0$ and $h+h/\sigma$ sufficiently small, the strong decomposition exists. All smallness thresholds below are absolute in these fixed dimensions.

To see the eigenvalue consequence, for $h<1/2$, $A^\dagger A\succeq(1-h)I$. At full rank the normalized $B_j$ span the complex orthogonal complement of $A$. Hence
$$
\|L^*H\|^2=4\sum_j|\mathrm{tr}(H A^\dagger B_j)|^2
\ge4\lambda_9\min_{c\in\mathbb C}\|A(H-cI)\|_F^2
\ge4\lambda_9(1-h)
$$
for such unit $H$. The last inequality uses tracelessness. Thus failure for small $h$ forces $\lambda_9=O(h^2)$, also trivially true in the singular case. On the specified ray, $\lambda_9\ge t\eta$ and $h\le3t$ by testing the unitary Choi vector; $t=0$ is immediate.

## Leaving one real equation open

Let $a_0=(1,1,1)^t/\sqrt3$. Choose a real $3\times2$ orthonormal frame $R_0$ in $a_0^\perp$ whose columns are respectively even and odd under swapping the first two coordinates. Write $S$ for this swap and $D=\mathrm{diag}(1,-1)$, so $SR_0=R_0D$. For a unit vector $a$ near $a_0$ use
$$
R(a)=(I-aa^t)R_0[R_0^t(I-aa^t)R_0]^{-1/2}.
$$
Then $[a,R(a)]$ is orthogonal and $R(Sa)=SR(a)D$.

The real kernel of $L$ has dimension eight. Choose three complex-orthonormal vectors $u,v,w$ in this kernel: after choosing each unit vector, orthogonality to it costs at most two real dimensions. For $0\le s\le\pi$ take the two-column frame
$$
Z_0(s)=[u,\ v\cos s+w\sin s].
$$
Its endpoint is $Z_0(0)D$. Complete it continuously to a complex orthonormal basis with six more columns $C_0(s)$, grouped in three pairs, so that at the endpoint the first two pairs are exchanged and the last unchanged from the start. Indeed one can rotate the remaining vector in the $v,w$ plane along with the second column, then postmultiply the six complementary columns along a path in the connected group $U(6)$ to obtain the desired endpoint.

Use variables $x\in\mathbb R^3$ with $\sum x_i=0$ and $Y=(Y_1,Y_2)$ a pair of traceless Hermitians. Put $a_i=\sqrt{1/3+h x_i}$ and let $M=h L^*(LL^*)^{-1}$, so $LM=hI$ and $\|M\|=h/\sigma$. With columnwise notation define
$$
Z=(Z_0+MY)G,\qquad
G=[I+\mathrm{Re}((MY)^\dagger MY)]^{-1/2}.
$$
As $MY$ is real-orthogonal to $\ker L$, $\mathrm{Re}(Z^\dagger Z)=I$. Thus the only equation needed for complex orthonormality is $\mathrm{Im}(Z^\dagger Z)_{12}=0$. For now project $C_0$ onto the complex orthogonal complement of the columns of $Z$ and orthonormalize:
$$
P_Z=Z(Z^\dagger Z)^{-1}Z^\dagger,\quad
C=(I-P_Z)C_0[C_0^\dagger(I-P_Z)C_0]^{-1/2}.
$$
All these operations are smooth for bounded variables and sufficiently small $h+\|M\|$.

For each $i=1,2,3$ write $z_i=Z R(a)_{i,:}^t$ and take the provisional group of three Kraus matrices
$$
a_i A+B(z_i),\qquad B(C_{2i-1}),\qquad B(C_{2i}),
$$
where subscripts on $C$ denote columns. Denote their sum of Kraus squares $K^\dagger K$ by $Q_i$. We first solve $Q_1=Q_2=Q_3$ **without** assuming that their sum is identity.

## Uniform solution of the balanced equations

Let $\mathcal P$ subtract the mean of a triple, and let $F_i$ be the sum of the three Kraus squares formed using $B/\sqrt h$ on $z_i,C_{2i-1},C_{2i}$ alone. Exactly,
$$
h^{-1}\mathcal P Q
=\mathcal P\left[x_i A^\dagger A
+a_i\sum_{\alpha=1}^2 R(a)_{i\alpha}(YG)_\alpha+F_i\right]_{i=1}^3 .
$$
This uses $LZ_0=0$, $LM=hI$ and reality of $G$. In the limit of small $h+\|M\|$ the right side is, on every fixed ball of variables, uniformly $C^1$-close in $(x,Y)$ to
$$
\mathcal D(x,Y)+\mathcal P F^0,\qquad
\mathcal D(x,Y)_i=x_i I+\frac1{\sqrt3}\sum_\alpha (R_0)_{i\alpha}Y_\alpha,
$$
where $F^0$ uses $Z_0,C_0,R_0$ and the same normalized noise. Indeed $\|A^\dagger A-I\|\le h$, the normalized noise tuple has squared norm one, and the frame data are compact; all inverse square roots above remain in a fixed neighborhood of identity. This argument does not require convergence of the noise or kernel along a sequence of channels.

The map $\mathcal D$ is an isomorphism onto zero-sum Hermitian triples by splitting trace and traceless parts. In Euclidean tuple norms choose a ball about zero of radius $2+2\sup\|\mathcal D^{-1}\mathcal P F^0\|$, finite by compactness. For sufficiently small $h+\|M\|$ the map
$$
(x,Y)\longmapsto (x,Y)-\mathcal D^{-1}h^{-1}\mathcal P Q
$$
maps this ball into itself with derivative norm below $1/2$, by the preceding uniform estimate. Its unique fixed point in the ball solves balance and varies continuously with $s$ by uniform contraction.

## Closing the flag

At $s=\pi$ the solution is $(Sx,YD)$ from $s=0$: these variables transform $Z$ to $ZD$, $C$ by the prescribed pair swap, and $a$ to $Sa$, so the three provisional groups simply permute. The ball is invariant and uniqueness applies. Consequently the continuous real number $\mathrm{Im}(Z^\dagger Z)_{12}$ changes sign between endpoints. It vanishes somewhere.

There $Z,C$ form a complex orthonormal basis of the noise coordinates. The three principal coefficient vectors $(a_i,z_i)$ are orthonormal by orthogonality of $[a,R(a)]$, and the six remaining vectors $(0,C_j)$ complete them. The resulting unitary mixing preserves the original sum of Kraus outer products, hence the Choi matrix and the total Kraus square $I$. Balance now gives $Q_i=I/3$. Multiplying each group's Kraus matrices by $\sqrt3$ gives a positive Choi matrix of rank at most three with output partial trace $I$ (the transpose of its Kraus square), and their equal average is exactly the given Choi matrix. No approximate channel or unequal weights are used.
