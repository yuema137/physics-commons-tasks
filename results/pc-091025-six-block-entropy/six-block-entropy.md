# A six-step compression bound for half-filled fermion seas

**Partial theorem.** Let $N\ge3$, $R=N-1$, and let $E$ be a union of at most $R$ arcs of total length $\pi$. Write $k$ for the first positive nonzero Fourier frequency of its indicator. If $N\le6k$, then
$$ S_N(E)\le S_N(\{\theta:\sin(R\theta)>0\}), $$
with equality only for a rotation of the displayed sea up to null sets. In particular this proves the unrestricted comparisons $(N,R)=(5,4),(6,5)$. For larger $N$ it requires a Fourier gap, not periodicity.

The [original question](https://github.com/OpenRSI-Foundation/physics-commons/issues/9153) concerns every $N>R$. I use the strip representation and entropy integral of [Qian](https://github.com/QingyunQian/OpenProblemHunter/blob/e04af41689b8b5a290ff2fb8ff812f9084ea820d/problems/PC-091025/proof.md) ($N\le3k$) and the supporting inequality of [Kuang](https://github.com/fykuang02/open-problem/blob/11d973c9649c08559271ccb1d6b40acf7d7a0541/problems/PC-91025/README.md) ($N=4$). The new ingredient is a pair of dimension-independent path estimates controlling both cubic and quintic powers.

## Reduction

For $s=2\mathbf1_E-1$, set $F(z)=2\sum_{j>0}\hat s_j z^j$ with the Fourier convention $e^{-ij\theta}$ and $B=\tan(\pi F/4)$. The real part of $F$ is the Poisson extension of $s$, so $B$ maps the disk into itself and has unit boundary modulus almost everywhere. The logarithm series gives
$$ e^{i\pi F/2}=\prod_{(a,b)}(1-ze^{-ib})/(1-ze^{-ia}) $$
over the oriented arcs. Thus $B$ is rational inner of degree at most $R$ by a Cayley transform, with a zero of order $k$ at zero.

For the nilpotent forward shift $J$ on $N$ coefficients put $T=B(J)$. This compression of multiplication by $B$ is a contraction. Writing $B=P/Q$ in reduced form of degrees at most $R$, the vector $Q$ and its image $P$ fit without truncation and have equal norm, so $T$ has a unit singular value. Its rank is $N-k$ by factoring off $J^k$. Partition the indices into consecutive groups of size $k$ (last possibly shorter), appending empty groups to reach six. Then $T$ is strictly lower block triangular, $T^6=0$, and
$$A=\arctan T=T-T^3/3+T^5/5,\qquad H=\pi(C_N(E)-I/2)=A+A^*.$$
Indeed the lower diagonals use the positive Fourier coefficients in the stated convention. The regular pattern has $T$ a phased $J^{N-1}$, a rank-one partial isometry with square zero.

## Entropy cost

Take a unit right singular vector $v$ for singular value one, put $U=Tvv^*$, $V=T-U$ and $x=\|V\|_F^2$. Then $\langle U,V\rangle_F=0$ and $\|T\|_F^2=1+x$. For $0<t<2/\pi$ put $Y_\pm=A(I\mp tA)^{-1}$. Congruence by $(I\mp tA)^{-1}$ takes $I\mp tH$ to $I-t^2Y_\pm^*Y_\pm$, preserving determinant by triangularity. Positivity follows from $0\le C_N\le I$. On $t\|Y\|_{\rm op}<1$ set $\Phi_t(Y)=-\log\det(I-t^2Y^*Y)$. Its series after subtracting $t^2\|Y\|_F^2$ is convex by the Schatten norm powers. Taking the tangent at $U$ gives
$$
\frac{\Phi_t(Y)-\Phi_t(U)}{t^2}
\ge \frac{2}{1-t^2}\Re\langle U,Y-U\rangle_F+\|Y-U\|_F^2.
$$
Here $\Phi_t(U)=-\log(1-t^2)$ is the regular value for either sign.

Average over signs. The midpoint is $T+dT^3+eT^5$ where $d=t^2-1/3$ and $e=t^4-t^2+1/5$. By convexity the mean squared distance is at least the squared distance of the midpoint, which is at least $x+2\Re\langle V,dT^3+eT^5\rangle_F$. Now take the uniform average in $t$, denoted by brackets. The averaged left side equals $\pi^2/4$ times the entropy advantage of the regular pattern, by the scalar series identity
$$\log2-h(1/2+y)=-\tfrac12\int_0^1\log(1-4u^2y^2)\,du/u^2$$
with $t=2u/\pi$. For each $f=d,e$ the coefficient matrix of the corresponding power is
$2\langle f/(1-t^2)\rangle U+2\langle f\rangle V$.
The two scalar coefficients have absolute values below $0.43$ for $d$ and $0.22$ for $e$. Indeed put $z=4/\pi^2$, $L=\langle1/(1-t^2)\rangle$. Then $0.404<z<0.406$ and $1.18<L<1.20$ by summing $\sum z^j/(2j+1)$ through $j=4$ for the lower bound (use $z>49/121$), and using $1+z/3+z^2/[5(1-z)]$ for the upper bound. The coefficients are respectively $4L/3-2,2(z/3-1/3)$ and $2(L/5-z/3),2(z^2/5-z/3+1/5)$.

Orthogonality and Cauchy–Schwarz thus give the following lower bound for the scaled advantage:
$$ x-\sqrt{1+x}\left(0.43\|T^3\|_F+0.22\|T^5\|_F\right). \tag{1} $$

## Path estimates

Put $w_{ij}=\|T_{ji}\|_F^2$ for block indices $1\le i<j\le6$. For $m=3,5$ let $W_m$ be the sum over increasing paths of $m$ edges of the product of edge weights. Between given endpoints there are at most $\binom4{m-1}$ paths. Cauchy–Schwarz in each block and Frobenius submultiplicativity give
$$ \|T^m\|_F^2\le\binom4{m-1}W_m. $$

First, $W_m\le\|\bigwedge^m T\|_F^2$. For a path $i_0<\cdots<i_m$, select one scalar row in each block $i_1,\dots,i_m$ and one scalar column in each block $i_0,\dots,i_{m-1}$. The minor is lower triangular, with the selected edge entries on the diagonal. Row and column choices at internal vertices are independent. Summing squared moduli gives precisely the path weight, with no duplicated minor since its block indices recover the path. The sum over all minors is the elementary symmetric function of the squared singular values. Separating one unit singular value and using the multinomial expansion on the rest gives
$$ W_m\le x^{m-1}/(m-1)!+x^m/m!. $$

Second, $W_m\le((1+x)/m)^m$. To see this maximize the path sum over nonnegative edge weights of total $1+x$ and take a maximizer with smallest support. Any two positive edges must occur together in a path of positive weight: otherwise transferring their combined mass to one or the other endpoint of the transfer interval cannot decrease the objective, which is affine along this interval. This contradicts minimal support. Consequently the positive edges can be ordered from left to right with their index intervals having disjoint interiors. A positive path consists of consecutive edges in that order because adjacent path edges meet at a vertex. Color the ordered edges cyclically with $m$ colors. Each positive path uses every color once, so its monomial occurs in the product of the $m$ color sums. Distinct paths give distinct monomials. AM–GM proves the second bound.

## Strict margins

For $x>0$ divide the subtracted quantity in (1) by $x$.

* For $x\le 11/25$ the exterior-power bounds give at most
$$0.43\sqrt{(1+x)(3+x)}+0.22x\sqrt{(1+x)(1/24+x/120)}<0.983.$$
Both terms increase; at $11/25$ the respective square roots are below $2.226$ and $0.256$ by squaring.
* For $11/25\le x\le2$ the color bounds give at most
$$0.43(0.472)(1+x)^2/x+0.22(0.018)(1+x)^3/x,$$
since $\sqrt{6/27}<0.472$ and $5^{-5/2}<0.018$. The expression is convex by expansion, and both endpoint values are below $0.985$.
* For $x\ge2$ contraction gives $\|T^m\|_F\le\sqrt{1+x}$, hence a bound $0.65(1+x)/x\le0.975$.

Thus (1) is positive for every $x>0$. If $x=0$, rank one forces $k=N-1=R$. The rational inner function of degree at most $R$ is then a phased monomial (divide by $z^R$ and use the maximum principle for the zero-free factor and its reciprocal). Taking the boundary sign of $\Re B$ recovers a rotated regular sea, which attains equality. This proves the stated comparisons but does not address general $R<N-1$ or arbitrary longer blocks.
