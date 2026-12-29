# Poisson triples in almost microscopic parameter windows

Partial result for [PC-90570](https://github.com/OpenRSI-Foundation/physics-commons/issues/4143). Write $q=(a,b,c)$, $Q_q(x)=q\cdot (x_1^2,x_1x_2,x_2^2)$ and $d(q)=\pi/\sqrt{4ac-b^2}$. Let $P_N(q;I,J)$ denote exactly the question's normalized ordered triple statistic, including the three sharp index cutoffs, using energies $d(q)Q_q(x)$ on nonzero integral vectors modulo sign.

**Theorem.** For almost every center $q$ in the positive cone, simultaneously for all bounded half-open intervals $I,J$, along the full sequence,
$$
 \frac1{|B(q,r_N)|}\int_{B(q,r_N)} P_N(p;I,J)\,dp
 \longrightarrow |I|\,|J|,\qquad r_N=\frac{(\log N)^8}{N}.                 \tag{1}
$$
Here $B$ is the Euclidean ball in coefficient space. The same assertion holds with the radius multiplied by any fixed positive constant.

[Aistleitner, Blomer and Radziwiłł, Theorem 1](https://arxiv.org/abs/1809.07881) give the averaged result for fixed parameter regions. [The angular exclusion](https://github.com/OpenRSI-Foundation/physics-commons/issues/4855) and [joint-index exclusion](https://github.com/OpenRSI-Foundation/physics-commons/issues/5384) discard exceptional subfamilies almost surely. Here the average of the **whole** statistic is evaluated in windows shrinking to almost every specified metric, within logarithms of the scale $1/N$ at which a typical high-energy gap moves by order one. In particular for almost every center the fixed-metric problem is equivalent to vanishing of the difference between the statistic and this local average. We do not bound that difference.

## 1. Setup and bad triples

Work on a closed coefficient box $K$ in the cone, enlarging it slightly whenever needed. All constants may depend on these boxes and fixed bounded test ranges. First use raw energies, fixed intervals $I,J$, and a cutoff $TN$ on each raw energy, $T>0$ fixed. Write $A_N$ for this ordered distinct-mode count divided by $N$. Its proposed local mean is
$$
 m(q)=T d(q)^3 |I|\,|J|.
$$
Write $h=(\log N)^{9/4}$. Also consider independently adding a uniform error in $[-h,h]$ to each of the three energies, and averaging the resulting count, retaining the three upper cutoffs and imposing lower cutoffs zero. Call this $A_N^h$. In either version contributing modes have norm $\le C\sqrt N$. We give details also for terms with repeated modes in the smoothed integrals; their three errors are then still independent.

Let $R$ denote dyadic maximum norm, and $l,m_1$ the dyadic minimum and maximum of the three projective distances $\min(|x-y|,|x+y|)$. For distinct modes, $1\lesssim l\lesssim m_1\lesssim R$. For $0<\delta<1/2$ call a triple bad if its maximum norm is below $\sqrt{N\delta}$ or some pair has absolute sine of its angle below $\delta$. In either version the integral over $K$ of the bad contribution is
$$
 O\left(\delta\log(2/\delta)+(1+h)^6/N\right).                       \tag{2}
$$
The same estimate holds for the integrated sum divided by $N$ of the weights
$$
 W_q(x,y,z)=\int_0^{TN}\prod_{v=x,y,z}\frac{\mathbf1_{|E-Q_q(v)|\le h}}{2h}\,dE ,        \tag{3}
$$
where the product is over three slots.

Indeed, for $R\le C_0(1+h)$ trivial counting suffices. For larger $R$, taking $C_0$ sufficiently large, contributing raw energies differ by $O(1+h)$ and are comparable to $R^2$. The three transformed lengths under the square root of the form differ by $O((1+h)/R)$, smaller than half the uniform lower bound for transformed projective distances of distinct modes. Thus $|\det(x,y)|\asymp R\min(|x-y|,|x+y|)$ by the acute-angle cosine rule, and likewise for the other pairs. The middle distance is at least half the largest. As in [the per-mode estimate](https://github.com/QingyunQian/OpenProblemHunter/blob/b5f4a1e6ad9c8f1fe0b8c032e7e33d4cde31469d/problems/PC-090570-torus-triples/README.md), the matrix $M$ taking coefficients to the three energies has absolute determinant equal to the product of the three absolute pair determinants. Hence the integrated contribution per triple before normalization is at most $C/(Rl m_1^2)$: for fixed errors the three-energy target volume is $O(R^2)$ by the two bounded gaps. For (3) integrate first at fixed $E$ in all three energies, canceling $(2h)^3$, with relevant $E$ range $O(R^2)$.

There are $O(R^2 l^2 m_1^2)$ choices in a bin by choosing a shortest pair and then the third point. This gives $O(Rl)$ before normalization. Sum first over $l\lesssim m_1$ and then $m_1\lesssim R$ for $O(R^2)$ per shell; restricting $l\lesssim\delta R$ gives $O(R^2\delta\log(2/\delta))$. Summing the shells proves (2).

Repeated-mode terms in (3) and in the independent-error version of the gap count contribute in integrated normalized mass
$$
 O(1/h+(1+h)^6/N).                                                \tag{4}
$$
Indeed either weight before normalization is $O(h^{-2})$ (for gaps condition on the anchor error). All equal slots therefore cost $O(h^{-2})$. For two distinct modes in a large shell with projective distance $\asymp l$, the raw gap must be $O(h)$, a slab of measure $O(h/(Rl))$ since the difference of coefficient rows has norm $\gtrsim Rl$. This follows also by factoring the difference of rank-one matrices using $x-y,x+y$, one of which has length at least $R$. There are $O(R^2l^2)$ choices. Summation gives (4).

## 2. Mesoscopic density concentration in the third moment

Let $\rho_q(E)=\sum_v (2h)^{-1}\mathbf1_{|E-Q_q(v)|\le h}$ with the same modes. We claim, for any fixed $T$,
$$
 \int_K \frac1N\int_0^{TN}|\rho_q(E)-d(q)|^3\,dE\,dq
 \ll 1/h+N^{-1/200}.                                             \tag{5}
$$
It suffices first to upper bound the integral of $\rho^3$ by $T\int_K d^3$ plus this error. Expand using (3), remove repeats by (4) and bad triples by (2) with $\delta=N^{-1/100}$. For every remaining contributing triple,
$$
 \|M^{-1}\|\le C/(N\delta^4).
$$
Indeed all lengths are $\gtrsim\sqrt{N\delta}$; divide the rows by their squared lengths, then the normalized determinant is at least $\delta^3$ and the cofactors are bounded.

For precision in the continuum comparison, count all signed integral triples with factor $1/8$. Move each vector anywhere in its centered unit square, producing matrix $M'$. Then $\|M'-M\|\ll\sqrt N$, so changing $q$ to $p=(M')^{-1}Mq$ preserves the three energies exactly, moves the parameter by $O(N^{-1/2}\delta^{-4})$ and has Jacobian $1+O(N^{-1/2}\delta^{-4})$. This works uniformly over the entire box for each retained triple. Integrate the inequality for the enlarged parameter box over the three unit squares. These cells have disjoint interiors for different signed triples. By positivity extend the resulting vector integrals to all of $(\mathbb R^2)^3$. At fixed $p$ the pushforward of half planar area by $Q_p$ is exactly $d(p)\,dE$ on the positive half-line, by the ellipse area formula. Thus the continuous integral is bounded by $T$ times the integral of $d^3$ on the enlarged box, since convolution with the uniform probability kernel can only reduce the constant density at the boundary. The enlargement and Jacobian errors are $O(N^{-1/2}\delta^{-4})$. This proves the asserted upper estimate.

Uniformly in $q$, elementary unit-cell comparison for ellipses gives $\#\{v:Q_q(v)\le E\}=d(q)E+O(1+\sqrt E)$ for $E\ge0$. In particular $\int_0^{TN}\rho_q(E)\,dE=TN d(q)+O(\sqrt N+h+1)$. Now use
$$
 |r-d|^3\le (r-d)^2(r+2d)=r^3-3d^2 r+2d^3,\qquad r,d\ge0 ,
$$
to obtain (5).

In fact the integrated absolute error of the smoothed statistic satisfies
$$
 \int_K |A_N^h(q)-m(q)|\,dq\ll 1/h+N^{-1/200}.                      \tag{6}
$$
By (4) we can use the product $\rho(E)\rho(E+u)\rho(E+v)$ integrated over $u\in I,v\in J$ and the common range with all three arguments in $[0,TN]$, divided by $N$. Expand each factor as $d+(\rho-d)$. The linear terms cost $O(N^{-1/2}+h/N)$ by the same ellipse count on intervals with bounded endpoint shifts. Quadratic terms are bounded using $2|xy|\le x^2+y^2$ and the bound on the integral of $(\rho-d)^2(\rho+2d)$ just proved, since $d$ is bounded away from zero. The cubic term is controlled by (5) and Hölder. The constant term gives $m$ up to $O(1/N)$. This proves (6).

## 3. Returning to the microscopic gaps

Now take $\delta=(\log N)^{-9/8}$ and $r=c(\log N)^8/N$ for fixed $c>0$. For a good triple that contributes anywhere in the enlarged box in either version, $\|M^{-1}\|\le C/(N\delta^4)$ as before. For each vector of errors $\epsilon\in[-h,h]^3$, translation by $M^{-1}\epsilon$ changes all three energies by exactly those errors. Its length is at most
$$
 w=C h/(N\delta^4),\qquad w/r=O((\log N)^{-5/4}).
$$
Consequently the **integral** of the good sharp count on $B(q,r)$ is between the integrals of the good smoothed count on $B(q,r-w)$ and $B(q,r+w)$. Indeed apply the inclusions separately for each triple and each fixed error and then average. Goodness here is purely a property of the lattice vectors, not the parameter. The lower energy cutoff is automatic for the unperturbed positive form.

Divide by the central ball volume. By Fubini the $L^1(K)$ costs of locally averaging the two bad parts are bounded by (2) on an enlarged box times bounded volume ratios. The same applies to (6). The mean $m$ is Lipschitz there. Writing $\mathcal A_r$ for normalized ball averaging, we get
$$
 \|\mathcal A_r A_N-m\|_{L^1(K)}
 \ll (\log N)^{-9/8}\log\log N+(\log N)^{-5/4}+r.                 \tag{7}
$$
In particular the errors are summable on every geometric sequence $N_j=\lfloor\alpha^j\rfloor$, $\alpha>1$. Hence convergence holds almost everywhere along these sequences, simultaneously for rational $\alpha>1$, positive rational $c,T$, rational test intervals, and an exhaustion by boxes.

For $N_j\le N\le N_{j+1}$ the unnormalized raw counts increase with cutoff, and $r_N$ eventually decreases. For the upper bound use the count at $N_{j+1}$ and a radius $c_+r_{N_{j+1}}$ with rational $c_+>c\alpha$; for the lower use $N_j$ and rational $0<c_-<c/\alpha$ times $r_{N_j}$. These contain or are contained in the desired ball for large $j$. The normalization factors are ratios of indices and cubed radii, tending uniformly to one as $\alpha\downarrow1$ and $c_\pm\to c$. This proves the raw result for all $N$ and every $c>0$ on the same full-measure set.

## 4. Unfolding and sorting

On the shrinking balls $d(p)\to d(q)$ uniformly. The ellipse count implies that the $N$th raw energy is $N/d(p)+O(\sqrt N)$ uniformly. Therefore the first $N$ modes are sandwiched between raw cutoffs $T_-N$ and $T_+N$ for any rationals $T_-<1/d(q)<T_+$. The unfolded gap conditions likewise admit fixed inner and outer rational intervals tending to $I/d(q),J/d(q)$, including when an endpoint is negative or zero. Apply the raw result and let the sandwiches close. The limit is
$$
 d(q)^3\frac1{d(q)}\frac{|I|}{d(q)}\frac{|J|}{d(q)}=|I||J|.
$$
This gives (1) for overlapping intervals as well; empty intervals are immediate. The scale in (1) still averages over many order-one changes of the gaps, so the argument gives no interchange with evaluation at the center.
