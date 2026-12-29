# The additive contrast asymptotic for neutral circular coatings

For the insulated core and unit logarithmic coating thickness in [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/9405), we prove
$$
C_N=2H_N-H_{2N}+o(1).
$$
We use the transfer and cost ideas of [Zhang and Cui (ZC), §§1–6 and 9–10](https://github.com/DelicateNorman/neutral-coating-contrast/blob/21635d2a6edbb0ca807dea9f2ebd88e0b2105106/proof.tex). We include the lower bound for completeness and do not assume their upper estimate. [Soga's obstruction](https://github.com/OpenRSI-Foundation/physics-commons/issues/10130) to zero excess at finite order is compatible with this result.

The new construction first interpolates only large indices, with a few artificial indices among them. The tail of a finite Blaschke product gives a polynomial close to one at a delay just above the sum of reciprocal indices. Replacing the artificial factors by the missing low factors then recovers the desired spectral weight. A separate estimate on *all* intermediate reversed polynomials keeps the virtual conductivities bounded as $N$ grows at fixed cutoff. The cutoff is sent to infinity last.

## 1. Transfers and cost

In outward log radius the radial amplitude and scaled current obey
$$
u'=zv/k,\qquad v'=zku,\qquad k=\sigma .
$$
Let $E,Q$ be the two column sums of the resulting transfer matrix. Starting at $(1,0)$ gives exterior reflection $E(-z)/E(z)$ by parity, so neutrality requires $E(-j)=0$ for $1\le j\le N$. Write $S=\int(k+k^{-1})/2$ on any virtual interval. Then
$$
S=E'(0)+\frac1\pi\int_0^\infty
             (|E(iy)|^{-2}-1)\,\frac{dy}{y^2}. \tag{1}
$$
Indeed $E(0)=Q(0)=1$, $E'(0)=\int k$, $Q'(0)=\int k^{-1}$, and parity and determinant one give $\Re(Q/E)(iy)=|E(iy)|^{-2}$. The quotient is bounded analytic in the right half-plane: transport the terminal data $u=-v=1$ inward and put $p=-v$. At the inner end $u/p=Q/E$. The ratio $(ku-p)/(ku+p)$ starts strictly inside the disk, is multiplied by $e^{-2zh}$ through thickness $h$ inward and transformed by fixed disk automorphisms at interfaces. Finitely many operations keep it in a compact subdisk even on the imaginary axis. Apply the half-plane Poisson formula to $Q/E$ on the positive real axis, subtract one, divide by the real argument and let it decrease to zero. The boundary difference is $O(y^2)$ near zero and bounded elsewhere, giving (1).

For clarity, the ZC lower argument is as follows. Replace each thin step $h$ by the two shears $v\gets v+zhku$, then $u\gets u+zhv/k$. Their products converge locally uniformly by the first-order product formula. The polynomial column sums $P,Q_0$ have the same derivatives at zero as above, and $P$ is stable (roots strictly in the left half-plane): each shear weakly increases $\Re(\bar u v)$ for $\Re z\ge0$, so $u+v=0$ from first-column data would violate invertibility. Also $\deg Q_0<\deg P$ by the shear order. Thus (1) holds with $P$ by the same Poisson argument. For normalized stable polynomials
$$
P'(0)=\pi^{-1}\int_0^\infty\log|P(iy)|^2\,dy/y^2
$$
by integrating $\log P(z)/z^2$ on a right half-annulus, with the branch zero at zero. Hence the cost integrates $\log |P|^2+|P|^{-2}-1$ against $dy/(\pi y^2)$.

Put $D_N(z)=\prod_{j=1}^N(1+z/j)$ and $w_N(y)=|D_N(iy)|^{-2}$. Convexity of $t+e^{-t}-1$ at $t=\log |D_N|^2$ bounds the cost difference below by the integral of
$(1-w_N)(\log|P|^2-\log|D_N|^2)$. Each normalized real linear or conjugate-pair factor of $P$ contributes nonnegatively before subtraction: its log modulus squared is nonnegative or changes sign once from negative to positive (expand the modulus squared in $y^2$), its unweighted integral against $dy/(\pi y^2)$ is positive by the derivative formula, and $1-w_N$ increases. Retain only factors in small disjoint disks about $-1,\ldots,-N$ containing no other zeros of $E$. By Rouché these converge in groups to the corresponding factors of $D_N$ with multiplicities at least one. Their weighted integrals converge by the uniform quadratic bound at zero and logarithmic bound at infinity for these groups. This proves
$$
S\ge H_N+\pi^{-1}\int_0^\infty(w_N-1)\,dy/y^2=2H_N-H_{2N}. \tag{2}
$$
For the equality, partial fractions give $w_j=2\sum_{i=1}^j(-1)^{i-1}(j!)^2 i^2/[(j-i)!(j+i)!(i^2+y^2)]$. Thus $\pi^{-1}\int w_j\,dy=j/[2(2j-1)]$ on the positive half-line, using the coefficient of $x^{j-1}$ in $(1+x)^{2j}(1+x)^{-2}$. Telescope $w_{j-1}-w_j=y^2 w_j/j^2$, $w_0=1$. On the physical interval $S\le(K+K^{-1})/2$, proving the lower bound.

## 2. High-index interpolation at nearly harmonic delay

Fix a large integer $m$ and take $N\ge 3m$. Define
$$
b_i=m+i-\tfrac12\quad(1\le i\le m),\quad
\mathcal J=\{m+1,\ldots,N\}\cup\{b_1,\ldots,b_m\},\quad
h=\sum_{j\in\mathcal J}1/j.
$$
Set $\Delta=N^{-2}$, $\epsilon=m^{-1/6}$, $M=\lceil(h+\epsilon)/\Delta\rceil$, $T=M\Delta$, $q_j=e^{-2j\Delta}$. We will construct
$$
C(q)=1+\sum_{l=1}^M c_l q^l,\qquad C(q_j^{-1})=0\quad(j\in\mathcal J),
\qquad \sum_{l=1}^M |c_l|^2 e^{l\Delta}\le \Delta\,\eta_m^2,\tag{3}
$$
where $\eta_m\to0$ independently of $N$. In particular by Cauchy–Schwarz $\sum |c_l|e^{l\Delta/4}\le C_0\eta_m$ for an absolute constant $C_0$. Constants implicit below are absolute unless marked by $m$.

Write $\lambda_j=j-1/4$, $a_j=e^{-2\Delta\lambda_j}$ and
$$
B(q)=\prod_{j\in\mathcal J}\frac{q-a_j}{1-a_jq}=\sum_{l\ge0}\beta_l q^l .
$$
We claim $\sum_{l\ge M}|\beta_l|^2\le \Delta\,o_m(1)$ uniformly. Put $s=m^{1/3}$ and $\rho=e^{2s\Delta}$. The logarithm of the modulus of the $j$-th factor at $\rho e^{i\theta}$ is
$$
\frac12\log\frac{\sinh^2((\lambda_j+s)\Delta)+\sin^2(\theta/2)}
{\sinh^2((\lambda_j-s)\Delta)+\sin^2(\theta/2)}
=\int_{\lambda_j-s}^{\lambda_j+s}
\frac{\Delta\sinh(v\Delta)\cosh(v\Delta)}
{\sinh^2(v\Delta)+\sin^2(\theta/2)}\,dv .
$$
Bounding the integrand by $\Delta\coth(v\Delta)\le 1/v+O(v\Delta^2)$ gives a summed upper bound
$$
2s h+O\big(s(s+1)/m+s\Delta^2N^2\big)=2s h+O(1),
$$
since $\sum_{\mathcal J}j^{-2}=O(1/m)$. More precisely, for each ordinary integer $m<j\le U=\min(N,\lfloor|\theta|/(100\Delta)\rfloor)$, $|\theta|\le\pi$, one can save at least $s/j$ from the bound $2s/j+O(s(s+1)/j^2+sj\Delta^2)$. Indeed $v\le2j$, $\sin(|\theta|/2)\ge|\theta|/\pi$ and $\sinh(v\Delta)\cosh(v\Delta)\le2v\Delta$ for large $m$, giving integrand at most $1/(2j)$. Therefore
$$
|B(\rho e^{i\theta})|^2\le
O(1)e^{4sh}\min\left(1,\left(\frac{m+1}{U+1}\right)^{2s}\right).
$$
The angular integral of the last minimum is $O(m\Delta)$: up to $U=N-1$ sum intervals of length $100\Delta$ and use the integral test; the saturated part is bounded by $2\pi((m+1)/(N+1))^{2s}=O(m/N^2)$ for $N\ge3m$ and large $m$. Parseval on this circle, inside all poles, now gives
$$
\sum_{l\ge M}|\beta_l|^2\le O(m\Delta)e^{-4s(T-h)}
\le O(m\Delta)e^{-4m^{1/6}}. \tag{4}
$$

In the Hardy space of square-summable Taylor coefficients the span of $(a_j^i)_{i\ge0}$ is orthogonal to $B H^2$ by evaluation. The vectors $q^l B$, $l\ge0$, are orthonormal since $|B|=1$ on the circle. Thus the squared length of the projection of $q^M$ onto the span is at most $1-\sum_{i=0}^M|\beta_i|^2$. More generally at index $M+r$ it is at most $\sum_{i>M+r}|\beta_i|^2$. For a vector $f$ in the span we need to control its first $M$ coordinates. Summing these projection estimates over $r\ge0$ costs at most
$$
\frac{O(m\Delta)e^{-4m^{1/6}}}{1-\rho^{-2}}=o_m(1),
$$
by the same Parseval bound with the additional factor $\rho^{-2r}$. Hence $\|f\|_2\le 2\|(f_i)_{0\le i<M}\|_2$ for large $m$. Evaluation at $M$ on the truncated span therefore has a real representing vector $(d_i)_{i<M}$ of norm at most $O(\sqrt{m\Delta})e^{-2m^{1/6}}$. In particular $a_j^M=\sum_{i<M}d_i a_j^i$. Set $c_l=-d_{M-l} e^{-l\Delta/2}$, since $a_j=q_j e^{\Delta/2}$. This proves (3).

## 3. Replace the artificial roots

Form the real polynomial
$$
A(q)=C(q)\prod_{i=1}^m\frac{1-q_i q}{1-q_{b_i}q}.
$$
The denominators divide $C$ by (3). Thus $\deg A\le M$, $A(0)=1$, and $A(q_j^{-1})=0$ for $1\le j\le N$. It has no zero in the closed unit disk. We will use the following bounds with constants depending on $m$ but not $N$:
$$
\sup_{|q|=1}(|A|+|1/A|)\le C_m,\qquad
\sum_{l\ge1}|[q^l]A|^2 e^{l\Delta/2}\le C_m\Delta . \tag{5}
$$
Indeed $C$ is uniformly close to one on $|q|\le e^{\Delta/4}$. Each rational factor minus one has coefficients $(q_{b_i}-q_i)q_{b_i}^{l-1}$ for $l\ge1$, with weighted $\ell^1$ norm $O_m(1)$ and weighted $\ell^2$ norm $O_m(\sqrt\Delta)$ using weights $e^{l\Delta/4}$. The reciprocal has the same bounds by interchanging the indices. Convolution and (3) give (5).

## 4. Uniform control of virtual layers

Start with $A_M=A$ and recursively set
$$
d_n=[q^n]A_n,\qquad
A_{n-1}=\frac{A_n-d_n q^n A_n(1/q)}{1-d_n^2}\qquad(n=M,\ldots,1).
$$
These $d_n$ are new interface parameters. Each $A_n$ has constant one, degree at most $n$, and is zero-free on the closed disk: factorization gives $|d_n|<1$, and Rouché gives the induction. The reversed ratio $q^n A_n(1/q)/A_n(q)$ is obtained from the preceding ratio $R$ at $n-1$ by $(d_n+qR)/(1+d_nqR)$. Thus with $q=e^{-2\Delta z}$, this realizes $M$ virtual layers of thickness $\Delta$, numbered outside in, with
$$
k_i=\prod_{n=M-i+1}^{M}\frac{1-d_n}{1+d_n}.
$$
Indeed the local ratio $(u-v/k)/(u+v/k)$ propagates by $q$ through a layer and the interface to an outer conductivity $k_0$ uses $d=(k_0-k)/(k_0+k)$. The initial ratio is one. Tracking the denominator gives
$$
E(z)=e^{Tz}A(e^{-2\Delta z})/A(1). \tag{6}
$$
Explicitly, the growing component $u+v/k$ gains $e^{\Delta z}$ through a layer and $(1+d_n qR)/(1+d_n)$ at its outer interface; $A_n=A_{n-1}+d_n q^n A_{n-1}(1/q)$ gives the telescope.

We prove $k_i+k_i^{-1}\le C_m$ uniformly. Use circle norm with weight $|A|^{-2}$ and normalized angular measure. Each $A_n$ minimizes this squared norm among polynomials of degree at most $n$ with constant one. For $n=M$ it is orthogonal to $q,\ldots,q^M$ by analyticity of $1/A$. Reversing shows $q^n A_n(1/q)$ is orthogonal to $1,\ldots,q^{n-1}$, proving the induction by the recursion. The forward identity in (6)'s derivation gives
$$
\|A_n\|_w^2=(1-d_n^2)\|A_{n-1}\|_w^2,
$$
since $A_n$ is orthogonal to $q^n A_{n-1}(1/q)$, whose norm equals that of $A_{n-1}$. As $\|A_M\|_w=1$ and $\|1\|_w^2-1=\|1-A\|_w^2=O_m(\Delta)$ by (5), we get $\sum d_n^2\le O_m(\Delta)$ by taking logs.

For $n\Delta\le L$ fixed, $A_n(1)=\prod_{j\le n}(1+d_j)$ is bounded above and away from zero by Cauchy–Schwarz and $\max |d_j|=O_m(\sqrt\Delta)$ for large $N$. For $n\Delta>L$, orthogonality of $A$ makes $A_n$ a best approximation to $A$ in the same affine space. Using the Taylor truncation as competitor and (5) yields
$$
\|A_n-A\|_2\le C_m\sqrt\Delta\, e^{-n\Delta/4}.
$$
At one, the first $n+1$ coefficients of the difference thus contribute at most $C_m\sqrt{(n+1)\Delta}\, e^{-n\Delta/4}$, and the remaining tail at most $C_m e^{-n\Delta/4}$ by weighted Cauchy–Schwarz. Choose $L=L(m)$ large and use (5) at one. This bounds $A_n(1)$ on both sides for all $n$. Finally
$$
k_i=\frac{A_{M-i}(1)^2}{A_M(1)^2}\prod_{n=M-i+1}^M(1-d_n^2)
$$
gives the assertion.

## 5. Cost and order of limits

By (6),
$$
E'(0)=T-2\Delta C'(1)/C(1)
+\sum_{i=1}^m\left(\frac{2\Delta}{e^{2i\Delta}-1}
-\frac{2\Delta}{e^{2b_i\Delta}-1}\right)
= H_N+\epsilon+O(\eta_m)+o_{N\to\infty;m}(1).
$$
Here $i$ in the sum is an integer index. We used (3), $T=h+\epsilon+O(\Delta)$ and fixed $m$ in the last limit. In (1) the weight from (6) is
$$
\frac{C(1)^2}{|C(e^{-2\mathrm i y\Delta})|^2}
\prod_{i=1}^m
\frac{1+\sin^2(y\Delta)/\sinh^2(b_i\Delta)}
     {1+\sin^2(y\Delta)/\sinh^2(i\Delta)} .
$$
The prefactor differs from one by at most $O(\eta_m)\min(y^2,1)$: (3) bounds the first two derivatives in $y$ of $C(e^{-2\mathrm i y\Delta})$ by $O(\eta_m)$ by weighted Cauchy–Schwarz, and the squared modulus is even. The product lies in $[0,1]$, and its difference from one is bounded by $\min(1,y^2\sum_{i\ge1}i^{-2})$ by telescoping. For fixed $m$ it converges as $N\to\infty$ to
$$
W_m(y)=\prod_{i=1}^m\frac{1+y^2/b_i^2}{1+y^2/i^2}.
$$
As $m\to\infty$ this has the same pointwise limit as $w_m$, since $\sum b_i^{-2}\to0$. Dominated convergence twice and (2) give
$$
\lim_{m\to\infty}\limsup_{N\to\infty}
|S-(2H_N-H_{2N})|=0.
$$

## 6. Exact finite physical realization

For every fixed sufficiently large $m$, take $N$ sufficiently large that $S>1$ and $K=S+\sqrt{S^2-1}$ exceeds all $k_i,1/k_i$, possible by (2) and Section 4. We detail the finite correction from ZC to avoid any relaxation of neutrality. Vary the coefficients of $q^1,\ldots,q^N$ in $A$ near their constructed values. Stability, all strict margins and smooth dependence persist at fixed $N,M$. The reflection at mode $j$ is $q_j^M A(1/q_j)/A(q_j)$. Its derivative row at the zero is $(q_j^{M-l}/A(q_j))_{1\le l\le N}$, an invertible system by Vandermonde.

Recompute $S,K$ for each perturbation. Replace virtual layer $i$ by physical thickness $h_i=\Delta(k_i+k_i^{-1})/(2S)$, summing to one. Use fraction $(\Delta k_i/h_i-K^{-1})/(K-K^{-1})$ of conductivity $K$, the rest $1/K$. The strict margins make both fractions positive; the integrals of conductivity and reciprocal are $\Delta k_i,\Delta/k_i$. Divide into $p$ equal periods, each with these two fractions in fixed order. The transfer converges in $C^1$ in the coefficient parameters to the virtual transfer: a period is identity plus the integrated virtual generator divided by $p$, with $O(p^{-2})$ error also in first derivatives, so use the matrix logarithm near identity and multiply the fixed finite list. Consequently the physical reflection vector converges in $C^1$ to the virtual one. Subtracting the physical vector multiplied by the inverse limiting Jacobian from the parameter vector gives a contraction on a sufficiently small closed ball about the constructed point for large $p$, with center displacement tending to zero. Its fixed points converge to that point. These are exact finite neutral coatings with symmetric contrasts tending to $S$. Thus $C_N\le S$ for each such $m,N$.

Combining the two limits with (2) proves the claimed asymptotic, and $C_N-\log N\to\gamma-\log2$. No uniform bound in $m$ on layer conductivities, nor any bound on the number of physical layers, is required.
