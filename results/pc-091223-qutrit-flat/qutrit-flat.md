# A sharp bound and equality classification on the singular-difference boundary

In [PC-91223](https://github.com/OpenRSI-Foundation/physics-commons/issues/10946), suppose **on just one side** every pairwise difference of marginals is singular. Then
$$L\le 4/(3\sqrt3).$$
At equality, up to local unitaries and phases, the coefficient matrices are exactly $(6P_i-I)/(3\sqrt3)$ for a qutrit SIC (nine rank-one projectors with mutual overlap $1/4$).

Equivalently this resolves the entire boundary where mean marginal purity is $1/3+8L^2/9$. No spectral degeneracy, covariance, support pattern or real structure is assumed. [Yu](https://github.com/OpenRSI-Foundation/physics-commons/issues/11630) obtained the sharp bound when each smaller Schmidt pair is equal; [the adjugate and cyclic-triple result](https://github.com/OpenRSI-Foundation/physics-commons/issues/12378) gives $L<0.81$ generally and the sharp bound for a specified cyclic family. Here the central step is a stability estimate: a necessary near-rank-one remainder of the leading product frame cannot accommodate even a small splitting of the lower weights. A counterexample must have a nonsingular difference on **each** side; the positive mean determinant-defect case remains open.

## Simplex and spectrum

Use the coefficient convention of the problem, with orthonormal matrices $X_i$, and work with $R_i=X_iX_i^\dagger$ or $X_i^\dagger X_i$ (transpose on the second side does not matter). On either side $\sum R_i=3I$. For a traceless Hermitian difference the extreme absolute eigenvalue is $L$, the other two magnitudes are $b,L-b$ of opposite sign to the extreme. Its squared Hilbert-Schmidt norm is $2L^2-2b(L-b)$, maximal exactly for singular differences when $L>0$. The sum over unordered pairs equals $9\sum_i\operatorname{tr}R_i^2-81/3$, identical on the two sides. Thus saturation on one forces it on both.

Suppose $L\ge4/(3\sqrt3)$. The $A_i=R_i-I/3$ form a centered regular simplex with Gram $L^2(I-J/9)$, $J$ all ones, in the eight-dimensional real traceless Hermitian space. Thus $p=\operatorname{tr} R_i^2=1/3+8L^2/9$ and $\sum A_i^2$ is scalar: it is $L^2$ times the sum of squares of an orthonormal basis, invariant under all unitary conjugations. Summing $\operatorname{tr}(A_i-A_j)^3=0$ over $j$ gives $9\operatorname{tr}A_i^3=\sum_j\operatorname{tr}A_j^3$. So the spectra coincide by the first three moments.

Write the common weights as $\lambda\ge\mu\ge\nu$, $d=\mu-\nu$, $s=(3\lambda-1)/2$, $s_0=8/9$, $\lambda_0=25/27$. Then
$$p=1/3+2s^2/3+d^2/2,\qquad s^2+3d^2/4\ge s_0^2.$$
Since $p\le\lambda^2+(1-\lambda)^2$ and $\lambda\ge p$, we have $\lambda>.924$, $0\le d<.076$, $s>.88$. All terminating decimals below are rational bounds.

## Fourth moment from below

Let $P_i,Q_i$ be the leading left and right singular projectors, and $Y_i=P_i X_i/\sqrt\lambda=X_i Q_i/\sqrt\lambda$. Regard $Y,X$ as nine-by-nine matrices of vectorized columns. Put $q=\operatorname{tr}(Y^\dagger Y)^2$ (trace of the square). We claim
$$q\ge13.5-24d^2.$$
Indeed, on either side the matrix $F$ of centered leading projectors as columns differs from $B=(A_i/s)_i$ by Frobenius norm $3d/(\sqrt2 s)$, since the lower eigenvalue deviations from their mean are $\pm d/2$. Also $\|B\|_{\rm op}=L/s=\sqrt{3/4+9d^2/(16s^2)}<.87$. Hence
$$
\|F^\dagger F-B^\dagger B\|_F
\le(2\cdot.87+.19)\,3d/(\sqrt2\cdot.88)\le\sqrt{22}\,d.
$$
Write $U,V$ for the Gram matrices of the two sets of uncentered projectors. As the squared product overlaps are $U_{ij}V_{ij}$, expand $q=\langle U,V\rangle_F$ around $U_0=3I/4+J/4$, of squared norm $13.5$. The linear terms are nonnegative since each off-diagonal sum is at least 18 by Cauchy-Schwarz on the sum of projectors. Each deviation has norm at most $\sqrt{24}d$: indeed $B^\dagger B+J/3-U_0=9d^2(I-J/9)/(16s^2)$, whose norm is at most $.157d$, and $\sqrt{22}+.157<\sqrt{24}$. Cauchy-Schwarz on the cross term now proves the claim.

## A rank-one remainder forced by the fourth moment

Put $a=\sqrt3/2$, $C=Y-aX$, $T=\|C\|_F^2=9(1+a^2-2a\sqrt\lambda)$, and let $t_j$ be its squared singular values, descending. We have
$$T\le.75+2.31d^2<.764.$$
Indeed $T=.75$ at $\lambda_0$, and if $\lambda<\lambda_0$ use $\lambda_0-\lambda\le d^2/[2(s_0+s)]$ and $\sqrt{\lambda_0}+\sqrt\lambda>1.92$.

Expand $Y^\dagger Y=a^2I+a(X^\dagger C+C^\dagger X)+C^\dagger C$. Using unitarity of $X$, the Hermitian cross term without $a$ has squared Frobenius norm at most $4T$ and its trace against $C^\dagger C$ is at most $2\sum t_j^{3/2}$ by singular value decomposition. Thus with $E=T^2-\sum t_j^2$,
$$
q\le f(T)-(1+2a/\sqrt T)E,\qquad
f(T)=9a^4+2a^2(9(1-a^2)-T)+6a^2T+4aT^{3/2}+T^2.
$$
Here $\sum t_j^{3/2}\le\sqrt{T(T^2-E)}\le T^{3/2}-E/(2\sqrt T)$, and $T>0$ since $a<1$. Now $f(.75)=13.5$ and $3\le f'(T)<9.1$ on $[0,.764]$. Consequently $T\ge.75-8d^2>.703$ and
$$E\le(24+9.1\cdot2.31)d^2/2.98\le15.2d^2.$$
For $r=T-t_1$ we have $T\cdot r\le E$ since $\sum t_j^2\le t_1T$, so $r<.125$, $t_1>.578$. Then $2t_1 r\le E$ gives $r\le13.2d^2$.

## Isotropy rules out splitting

The marginal of $CC^\dagger$ is exactly $TI/3$: indeed summing $C_i C_i^\dagger$ for the reshaped columns gives $(1-2a\sqrt\lambda)\sum P_i+3a^2I$, and $\sum P_i=3I$ since each $P_i$ is the same quadratic polynomial in $R_i$ and both first and second matrix sums are scalar.

Let $W$ be the normalized leading left singular vector of $C$, reshaped as a matrix, and $\rho=WW^\dagger$. Partial tracing the remaining positive part of trace $r$ shows $\|\rho-I/3\|_F\le\sqrt{2/3}\,r/t_1$. Choose a normalized unitary $U/\sqrt3$ by polar decomposition of $W$. Its squared overlap with $W$ is $(\operatorname{tr}\sqrt\rho)^2/3$, whose deficit from one is at most $\|\sqrt\rho-I/\sqrt3\|_F^2\le3\|\rho-I/3\|_F^2$. Therefore the expectation of $CC^\dagger$ on this vector is at least $t_1-2r^2/t_1$.

On the other hand each reshaped column has singular values $z=(1-a\sqrt\lambda,a\sqrt\mu,a\sqrt\nu)$. Trace duality bounds that expectation by $3(\sum z_i)^2$. Hence
$$
3\sum_{i<j}(z_i-z_j)^2=T-3(\sum z_i)^2
\le r+2r^2/t_1<19d^2
$$
for $d>0$. But the left side is at least $(9/2)(z_2-z_3)^2\ge(9/2)a^2 d^2/(2\cdot.076)>22d^2$, a contradiction.

Thus $d=0$, $T=.75$, $\lambda=\lambda_0$ and $L=4/(3\sqrt3)$. Also $C$ has rank one and $W$ is proportional to a unitary. By column phases and a right unitary make every $C_i=I/6$ (each squared column norm is $T/9$). Since $P_i C_i=(1-a\sqrt\lambda)Y_i=Y_i/6$, we have $Y_i=P_i$. Solving for $X_i$ gives the claimed matrices; the simplex Gram gives the SIC overlaps. Conversely these matrices attain equality by the computation in the original problem.
