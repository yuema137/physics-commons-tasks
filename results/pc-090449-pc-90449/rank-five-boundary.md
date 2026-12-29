# An open rank-five boundary patch with distillation but no uniform copy bound

Partial result for [PC-90449](https://github.com/OpenRSI-Foundation/physics-commons/issues/3566). All ranks below refer to the state before partial transpose unless indicated. Work in the full manifold of rank-five two-qutrit states.

**Theorem.** There is a nonempty relatively open patch of the smooth PPT boundary of birank $(5,8)$ with an open neighborhood in the rank-five manifold in which **every NPT state is distillable**. At every point of the patch and for every fixed $m$, a smaller neighborhood passes all Schmidt-rank-two tests through $m$ copies, including on its NPT side. Consequently there are open sets of eventually distillable states passing arbitrarily long finite tests, with no symmetry imposed on perturbations. No NPT bound-entangled sequence of rank five can approach this patch.

**Baseline.** [Chen–Đoković, Lemma 7](https://arxiv.org/abs/1602.04416) gives the fixed-power positivity mechanism (see [the birank correction](https://github.com/OpenRSI-Foundation/physics-commons/issues/10786)). [Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/4191) gives finite windows; [Zeiss](https://hexagonmath.org/pdf/2612.04883v1) proves distillation and unbounded copy requirements on symmetric support. [Qian](https://github.com/OpenRSI-Foundation/physics-commons/issues/11015) uses one balanced pair for diagonal-sign-invariant states with rank-one pair blocks and positive cyclic product. We use that amplification lemma, not a new amplification protocol. The new step is to make exact balance persist for **all nearby kernels and negative directions independently**, even as the negative eigenvalue tends to zero. Openness at individual distillable states would not imply this.

## Matching a kernel vector to a negative direction

Identify matrices with vectors by row-first vectorization, write $W=\rho^{T_B}$, and let $J=E_{01}-E_{10}$ (also denoting its leading two-by-two block by $J_2$). Suppose for some invertible $S$ the kernel of $\rho$ contains
$$
K=S J\overline S^{-1}.
$$
If $\langle I|W|I\rangle<0$, the state is distillable. Indeed put $a_j=S e_j$, $b_j=S^{-\dagger}e_j$. Then $K=a_0b_1^t-a_1b_0^t$, and $I=x+y$ with $x=\sum_{j=0,1}a_j b_j^\dagger$, $y=a_2 b_2^\dagger$. Writing $f=\langle x|W|x\rangle$, expansion gives
$$
\sum_{i,j=0,1}\langle a_i,b_j|\rho|a_i,b_j\rangle-f
=\langle K|\rho|K\rangle=0.
$$
If $f<0$ one copy suffices. Otherwise $g=\langle y|W|y\rangle\ge0$ and $h=\langle x|W|y\rangle$ satisfy $|h|^2>fg$. For completeness choose $N$ with $|h|^{2N}>2(fg)^N$. Tensor the two-column lists to obtain $a_L,b_L$ and form the product vector $u=(\sum_L z_L a_L)\otimes\overline{(\sum_L z_L b_L)}$ with independent standard complex Gaussians. Its mean is $x^{\otimes N}$. The two fourth-moment pairings give $\mathbb E\langle u|W^{\otimes N}|u\rangle=2f^N$ by the displayed balance; the expected squared cross term with $y^{\otimes N}$ is at least $|h|^{2N}$ by Jensen. The expected two-column determinant is negative, giving a negative vector of Schmidt rank at most two for some realization.

It suffices to find a PPT boundary point with $W I=0$ (operator action on the vectorized identity), simple kernel, and with $\ker\rho$ transverse at $J$ to the cone
$$
\mathcal O=\{cS J\overline S^{-1}: c\in\mathbb C^\times,\ S\in GL_3(\mathbb C)\}.
$$
Here transversality means the real derivative of this parametrization plus the kernel spans all matrices. Indeed the implicit function theorem applied to the quotient by a varying kernel gives an intersection near $J$ for every nearby four-dimensional complex kernel. For nearby NPT states the negative eigenmatrix $V$ can be chosen close to $I$, hence invertible. Filter $\rho$ by $V^\dagger\otimes I$ on the left and its adjoint on the right. The new partial transpose is negative on $I$, and the new kernel is still nearby. The preceding argument applies, and invertible filtering preserves distillability by pulling back the witness.

## Constructing the transverse point

Set $a=\sqrt{3/2}$ and use these real matrices:
$$
D_i=E_{ii}+a E_{22}\ (i=0,1),\quad X=E_{01}+E_{10},\quad
P=E_{02}-3E_{20},\quad Q=3E_{12}-E_{21}.
$$
Write $[B]=|B\rangle\langle B|$. Start with the unnormalized state
$$
\rho_0=2[D_0]+2[D_1]+[X]+[P]+[Q].
$$
Its partial transpose on the diagonal sector is the matrix with rows $(2,1,-3),(1,2,-3),(-3,-3,6)$, with eigenvalues $0,1,9$. On the $01$ pair it is identity; on the other pairs the diagonals are $1,9$ in some order and the off-diagonal is $2a$, so the determinant is $3$. Its null vector is $I$. The original kernel has basis
$$
J,\quad L=E_{22}-a(E_{00}+E_{11}),\quad U=3E_{02}+E_{20},\quad T=E_{12}+3E_{21}.
$$

Let $Z=E_{00}-E_{11}$, $D=D_0+D_1$. For small real $t,s_0,s_1$ prescribe the kernel
$$
J,\quad L,\quad U+tD+i s_0 P,\quad T+t(X+iZ)+i s_1 Q. \tag{1}
$$
We show one can choose $s_i=s_i(t)$ and positive weights on the complementary space to keep $W I=0$. Here weights mean a general positive definite Hermitian coefficient matrix, not just diagonal entries.

Take the five original range vectors projected orthogonally to the complement of (1) as a moving frame. Vary the Hermitian coefficient matrix from $\operatorname{diag}(2,2,1,1,1)$. The target map $\rho\mapsto W I$ has values in the real 17-space of matrices with real trace, since $W$ is Hermitian. On a dyad $|B\rangle\langle C|$ its value is $B\overline C$. At the starting point the derivatives in the weights and the $s_i$ span this space:

* Real diagonals are spanned by $D_0^2,D_1^2,X^2$.
* For distinct real frame entries $B,C$, coefficient variations give $z BC+\bar z CB$. On positions $02,20$, use $(D_0,P)$ and $(X,Q)$. The first yields $(v,-3\bar v)$ with $v=z+a\bar z$ ranging over $\mathbb C$, the second $(3z,-\bar z)$. On $12,21$ use $(D_1,Q)$ and $(X,P)$, interchanging the two ratios. On $01,10$ use $(D_0,X)$ and $(P,Q)$, yielding $(z,\bar z)$ and $(-z,-9\bar z)$. Each pair spans both complex entries.
* Varying $s_0$ changes the projected frame vector $P$ to first order by $iU$ because $P,U$ are orthogonal of equal norm. The derivative of $W I$ is $i(UP-PU)$, a nonzero imaginary multiple of $E_{00}-E_{22}$. Likewise $s_1$ gives the independent $i(TQ-QT)$.

The implicit function theorem now supplies the claimed curve through zero (freeze redundant variables). Positivity on the range and the eight strictly positive partial-transpose eigenvalues persist. Normalize by trace.

For any sufficiently small **nonzero** $t$ this kernel is transverse. The tangent directions to $\mathcal O$ at $J$ are $cJ+B J-J\overline B$ for arbitrary complex $c,B$. The entries coupling the leading plane to the last coordinate are unrestricted and the $22$ entry vanishes. In the leading block the real part spans $J_2,X_2,Z_2$, while the imaginary part spans $iJ_2,iI_2$ (commutator and anticommutator with $J_2$). Thus the missing real coordinates are the complex $22$ entry, the real scalar in the leading block, and the imaginary $X_2,Z_2$ coefficients. The complex line of $L$ supplies the $22$ entry. After that entry is eliminated, the third kernel vector contributes $t(1+2a^2)I_2$ in the leading block; the last contributes $t(X_2+iZ_2)$, whose multiples by $1,i$ supply the imaginary $Z_2,X_2$ directions independently. This proves the requisite transversality.

## Boundary and scope

The simple zero eigenvalue crosses zero in the rank-five manifold: varying the coefficient of $[X]$ at the starting point has nonzero derivative by $\operatorname{Tr}(X^2)=2$, and this persists on the curve. Normalization does not change the nonzero crossing derivative at zero. The negative side therefore occurs arbitrarily close, and the simple-kernel boundary is smooth locally. Shrink around a nonzero transverse point as above.

At any boundary point in this neighborhood, the null eigenmatrix is invertible. By invertible local filtering put the null vector at $I$. The resulting partial transpose dominates a positive multiple of $I_9-|I\rangle\langle I|/3$. Its fixed tensor powers are strictly positive on unit Schmidt-rank-at-most-two vectors by [Chen–Đoković, Lemma 7, Eq. (12)](https://arxiv.org/abs/1602.04416). Filtering back preserves strict positivity; compactness and continuity give the asserted neighborhoods for each finite list of powers.

Finally the trace-one rank-five manifold has real dimension $2\cdot9\cdot5-25-1=64$. The earlier sign-block family even with invertible local filters has dimension at most $8+3\cdot3+36=53$ (rank-two diagonal block and three rank-one pair blocks). Filtered symmetric support also has dimension at most $2\cdot6\cdot5-25-1+18=52$, since a simultaneous congruence preserves symmetric support and leaves only one relative local filter. Neither restriction can cover the boundary patch of dimension 63. We do not decide the unrestricted minimum rank or the specific Chen–Đoković conjecture.
