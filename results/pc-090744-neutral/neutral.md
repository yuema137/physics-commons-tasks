# An individual eigenfunction obstruction at the dipolar decay threshold

For the [original three-dimensional dipolar operator](https://github.com/OpenRSI-Foundation/physics-commons/issues/5754), fix any $\lambda\ne0$. Almost surely **every nonzero eigenvector**, at every energy, satisfies for each $p>1$
$$
 \sum_x (1+|x|)^3 [\log\log(e^e+|x|)]^p |\psi(x)|^2=\infty. \tag{1}
$$
In particular no eigenvector can have a finite moment of any order greater than three, or even obey $|\psi(x)|\le C(1+|x|)^{-3}\log^{-1/2-\epsilon}(2+|x|)$ with $\epsilon>0$. This is not a claim of absence of point spectrum: slower square-summable tails are allowed.

[The fractional moment obstruction](https://github.com/OpenRSI-Foundation/physics-commons/issues/6291) assumes a pure point phase. [The later work](https://github.com/ShivanshuPurohit/borderline-hopping/blob/a37711a1878034e7640baeb4672df11fda532609/submission/borderline-hopping.tex) gives divergent averaged logarithmic transport and, in a pure point interval, infinite mean eigenstate entropy for the exact kernel; its absence theorem changes the hopping. Neither mean divergence forces divergence for any individual state. Here no change of hopping or phase hypothesis is made.

## A stationary auxiliary resolvent

Write $T$ for convolution by $K$. On the probability space of the iid potentials put $U_x f(\omega)=f(\tau_x\omega)$, with $V_y(\tau_x\omega)=V_{x+y}(\omega)$. By joint spectral calculus form the bounded self-adjoint operator
$$
 \mathcal H=V_0+\lambda\widehat K(U)
$$
on $L^2(\mathbb P)$, with the symbol assigned value zero at the origin. Set $F(z)=(\mathcal H-z)^{-1}1$, $F_x(z)=U_x F(z)$ for $\operatorname{Im}z>0$. There are simultaneous samplewise analytic versions: use local norm-convergent resolvent power series on countably many disks, absolutely convergent almost surely on each smaller disk by summability of the $L^2$ norms, and identify on overlaps by countable dense sets. Almost surely $F_0$ is not identically zero by its expansion at infinity, starting with $-1/z$.

For every finitely supported $f$ with $\sum f=0$, almost surely
$$
 \sum_x ((H-z)f)(x) F_x(z)=0. \tag{2}
$$
Indeed $Tf\in\ell^1$ by the $O(|x|^{-4})$ first-difference decay, so its continuous symbol agrees with $\widehat K\widehat f$ also at the origin by boundedness and neutrality. Thus $\sum_x(Tf)(x)U_x=(\sum_x f(x)U_x)\widehat K(U)$ (the kernel is even). The potential term uses $U_x(V_0 F)=V_x F_x$ and the right side is $\sum f$. Use the countable basis $\delta_x-\delta_0$ first; absolute locally uniform convergence follows from the same series or local analytic mean-value bounds and $\ell^1$ summability. This gives one full event on which even sample-dependent finite neutral tests work, with bilinear pairing.

## Dyadic neutralization at real energy

Fix a sample and real $E$. Suppose $(H-E)u=\delta_0$ with finite sum as in (1). Use shells $S_0=\{|x|<2\}$ and $S_k=\{2^k\le |x|<2^{k+1}\}$ for $k\ge1$, and put
$$
 a_k(v)=2^{3k/2}\|v\|_{\ell^2(S_k)},\qquad
 w_k=(1+\log(1+k))^p,\qquad a_k=a_k(u).
$$
Then $\sum w_k a_k^2<\infty$. The same holds for $Tu$ by the equation. Write $\chi_j$ for the indicator of the first $j+1$ shells and $s_j=\sum\chi_j u$. We claim
$$
 \sum_j w_j |s_j|^2<\infty. \tag{3}
$$
On shell $k\ge3$, subtract $K(x)s_{k-2}$ from $Tu$. The remaining shell norm $a_k(\cdot)$ is bounded by $C\sum_l2^{-|k-l|}a_l$. Indeed for $l\le k-2$ use $|K(x-y)-K(x)|\le C2^{-4k}2^l$ and $\|u\|_{\ell^1(S_l)}\le C a_l$. For $|l-k|\le1$ use boundedness on $\ell^2$, and for $l\ge k+2$ use $C2^{-3l}$ for the kernel. Since $a_k(K)$ is bounded below for large $k$ by counting sites in a fixed nonvanishing cone, (3) follows by weighted convolution (ratios of weights grow at most polynomially in index separation).

Let $b_j$ be uniform probability on shell $j$, $f_j=\chi_j u-s_j b_j$ and $q_j=(H-E)f_j-\delta_0$. There are $c>0$ and $d_j\ge0$ with $\sum w_j d_j^2<\infty$ such that
$$
 a_k(q_j)\le C 2^{-c|j-k|}d_j . \tag{4}
$$
Here and below constants in deterministic estimates can depend on $E,\lambda$. For $k\le j-2$ use $q_j=-\lambda T((1-\chi_j)u)-s_j(H-E)b_j$ there, at cost $C2^{-3(j-k)}(|s_j|+\sum_{l>j}2^{-3(l-j)}a_l)$. For $k\ge j+2$ use the zero sum of $f_j$ and the first-difference bound, at cost $C2^{j-k}(|s_j|+\sum_{l\le j}2^{l-j}a_l)$. For $|k-j|\le1$ use $q_j=\lambda[T,\chi_j]u-s_j(H-E)b_j$. Near shells cost $C\sum_{|l-j|\le 3}a_l+C|s_j|$ by the $\ell^2$ bound since $a_j(b_j)\le C$. Distant outer shells cost the geometrically weighted tail as before. Distant inner shells, when present, give $K(x)s_{j-4}$ plus the first-difference error. Take negative-index sums as zero. Thus $d_j$ may be chosen as a constant times the convolution of $a_l+|s_l|$ with $2^{-|j-l|/2}$, proving (4).

For $n\ge1$ let $M=2^n$ and average $f_j,q_j$ over $M\le j<2M$, calling the results $f^{(n)},q^{(n)}$. Then
$$
 \begin{aligned}
 a_k(f^{(n)})&\le (a_k+C|s_k|)\mathbf1_{k\le2M},\\
 a_k(q^{(n)})&\le C M^{-1} e_k\,2^{-c'\operatorname{dist}(k,[M,2M])},
 \end{aligned} \tag{5}
$$
where $e$ is a fixed exponentially decaying convolution of $d$ (halve the exponent in (4)), so $\sum w_k e_k^2<\infty$. The averaging is over shell **indices**, not sites. The factor $M^{-1}$ is crucial.

## A full nontangential boundary limit

Take the box $|\operatorname{Re}z-E|\le 2/M$, $1/M\le\operatorname{Im}z\le 2/M$. Put
$$
 B_{kn}(E,\omega)=2^{-3k/2}
 \left(\sum_{x\in S_k}\sup_{z\ {\rm in\ box}}|F_x(z)|^2\right)^{1/2}.
$$
Uniformly in $k,n$,
$$
 \int_{\mathbb R}\mathbb E B_{kn}^2\,dE\le C M .
$$
Indeed the analytic submean bound on disks of radius $1/(4M)$ dominates the squared supremum by $C M^2$ times the area integral on a fixed enlargement. Integrating in $E$ costs $C/M$, and at each height $y$ the spectral theorem gives $\int\|F(t+iy)\|_2^2dt=\pi/y$. Use stationarity and the shell cardinality bound.

Now
$$
 \sum_{n\ge1} M^{-2}\sum_{k\ge0}
 \frac{(\mathbf1_{k\le2M}+2^{-c'\operatorname{dist}(k,[M,2M])}) B_{kn}^2}{w_k}
 <\infty \tag{6}
$$
almost everywhere in $(E,\omega)$, since its integral is bounded by $C\sum_n(1+n)^{-p}$ (split $k\le2M$ at $\sqrt M$). On this full set **if** the weighted solution exists, substitute $f^{(n)}$ in (2):
$$
 F_0(z)=(z-E)\sum_x f^{(n)}(x)F_x(z)-\sum_x q^{(n)}(x)F_x(z).
$$
By shell Cauchy–Schwarz and then weighted Cauchy–Schwarz in $k$, (5) bounds the supremum of the right side by a finite sample-dependent constant times the square root of the $n$th summand of (6). Hence $F_0$ has angular limit zero there (repeat for any integer multiple of the horizontal width, taking a countable intersection). By the Lusin–Privalov boundary uniqueness theorem a nonzero analytic function in the upper half-plane cannot have angular limit zero on a set of positive Lebesgue measure. Consequently for almost every sample the real energies admitting such a solution form a null set. This reasoning needs no independence between the solution and the auxiliary field.

## Passing from a source to individual eigenvectors

For clarity, the weighted-solvability set is measurable: take the union over integer radii of images of closed weighted balls under the equation constraint, using weak compactness and coordinate tests (the rows of $T$ are square summable). Equivalently on compact energy and potential product spaces each such projection is compact, by uniform control of row tails. The same applies with a prescribed value $u(0)=1$ and the equation imposed off zero.

Fix the environment outside zero. For almost every such environment choose a reference value $v$ at zero for which the preceding null-set conclusion holds. Every energy admitting a weighted solution $\psi(0)=1$ of the eigen-equation off zero belongs either to this null set (divide by the nonzero residual at zero for $H_v$) or to the countable point spectrum of $H_v$. This enlarged off-zero solvability set is independent of the actual site value. Rank-one spectral averaging $\int_{\mathbb R}\langle\delta_0,\mathbf1_B(H_v)\delta_0\rangle\,dv=|B|$ now excludes almost surely every weighted eigenvector nonzero at zero. Translate to each site and use countably many $p\downarrow1$; the weights at different fixed centers are comparable. This proves (1).
