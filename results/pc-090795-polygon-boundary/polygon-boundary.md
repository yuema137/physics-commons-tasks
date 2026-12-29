# The polygon gyration series: one boundary singularity and a sharp annular transfer test

Use the square-lattice translation convention and vertex radius of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5822). Set
$$
 z=(\mu x)^2,\qquad F(z)=\sum_{m\ge2}m S_{2m}z^m,\qquad B=5/(16\pi^2).
$$
The following is a partial result on the passage from the Cardy–Guttmann generating function to individual coefficients.

1. **Unconditionally**, the radius is one and the only singularity on the circle is $1$. In fact there is $c>0$ such that $F$ continues to
$$
 0\le r<1+c\theta^2,\qquad z=r e^{i\theta},\quad -\pi\le\theta\le\pi .
$$
For $1/2\le r<1+c\theta^2$, writing $d=1-r+c\theta^2$, one has
$$
                    |F(z)|\le C d^{-3}\log(2/d).                 \tag{1}
$$
2. **Transfer test.** Milestone 3 of the question implies the desired coefficient limit if
$$
 \sup_{0<t<1/4} t\int_{t<|\theta|<2t}|F(e^{i\theta})|\,d\theta<\infty . \tag{2}
$$
This is solely an estimate on the continued boundary values, not a two-dimensional complex asymptotic or an estimate on Poisson averages. No constant in (2) has to be identified.
3. **Sharpness in the positive pattern-mixture class.** Even given Milestone 3 and the continuation and bound in part 1, replacing the constant in (2) by *any* prescribed increasing unbounded loss $\omega(1/t)$ does not suffice in general, even for positive mixtures of the same binomial shell polynomials with uniformly linear slot counts. This is not a counterexample for polygons.

We use [Kuang's prior submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/10281), [fixed manuscript](https://github.com/fykuang02/open-problem/blob/8d1d16e7770af1fa09548c3d7cfb43025fb5b704/problems/PC-90795/README.md), Sections 1–2, for its span-block bound and marked-shell construction. Its Poisson criterion is different. The question of other circle singularities is motivated by [Cardy and Guttmann, discussion of (6)–(7)](https://arxiv.org/abs/cond-mat/9303035). Neither the real-axis limit nor (2) is established here for the actual polygons.

## 1. Positive shells give a parabolic continuation

Let $D$ be the larger coordinate span and $u_n=\mu^{-n}\sum_{|P|=n}D(P)$. The span-block estimate cited above gives $\sum_{M\le n<2M}u_n=O(\log(2M))$. Since $R^2(P)\le2nD(P)$, it follows that
$$
             \sum_{M\le m<2M} m S_{2m}\le C M^3\log(2M).        \tag{3}
$$
The radius is exactly one by Hammersley's polygon growth theorem as in the question and the polynomial upper and lower bounds on the radius of gyration (the pair formula alone gives $R^2\ge (n-1)/(2n)$). Positivity implies singularity at one by Pringsheim's theorem.

For clarity the shell series is for $F$ itself. Root and orient the polygon, delete the closing edge and mark a vertex $v$, weighting by $|v|^2$ with the root at zero. The sum at length $n$ including $\mu^{-n}$ is $4n S_n$: both orientations and all ordered vertex pairs are counted. Thus divide by eight at $n=2m$. As in the cited construction using [Hammond, Section 4.2](https://arxiv.org/abs/1808.09597), freeze the slot of the marked vertex if any. Remaining disjoint switches preserve the endpoints and marked position and add two edges each. A whole shell therefore contributes
$$
                    w z^l (1-p+pz)^k,\qquad p=(1+\mu^2)^{-1},
$$
where $l$ is the shortest half-length, $k$ the free slot count and $w\ge0$ its total critical weight. Disjointness gives $k\le 2l$. Discard **whole** shells with $k<\epsilon l$ for small fixed $\epsilon>0$: at every represented length these have fewer than $\epsilon m+1$ slots before freezing, so the exponential pattern-theorem estimate on the open walks gives an analytic remainder on $|z|<1+\epsilon'$ for some $\epsilon'>0$. Polynomial weights and marks do not affect this conclusion. Positivity and (3) give total $w$ at $M\le l<2M$ bounded by $CM^3\log(2M)$, since all contributions occur at $M\le m\le6M$.

For $1/2\le r\le 3/2$,
$$
 |1-p+pre^{i\theta}|^2=(1-p+pr)^2-2p(1-p)r(1-\cos\theta).
$$
Consequently the modulus of each retained monomial without $w$ is bounded by $\exp(l(r-1)+kp(r-1)-c_1 k\theta^2)$. Choosing $c$ small in terms of $p,\epsilon,\epsilon'$ bounds this by $\exp(-ld)$ throughout the stated region. Normal convergence on compact subsets follows; summing the dyadic bounds times $e^{-Md}$ gives (1) by splitting at $M=1/d$. Decrease $c$ if needed so $d\le1$. In the original fugacity variable the two possible circle points are precisely $\pm x_c$ by evenness.

## 2. Boundary test without a dented-domain hypothesis

The expression in Milestone 3 equals $2(1-\sqrt z)^2 F(z)/z$ on the real axis. Thus that milestone says $(1-z)^2F(z)\to B$ from below. Put $a_m=[z^m]F$. Positivity gives the vague convergence on $[0,\infty)$
$$
 \xi_n=n^{-2}\sum_{m\ge0}a_m\delta_{m/n}\longrightarrow B y\,dy .
$$
Indeed Laplace transforms at each $v>0$ converge to $B/v^2$; alternatively weight by $e^{-y}$ and use polynomial approximation in $e^{-y}$, including the constant. Also $\xi_n([0,A])\le C(1+A)^2$ by testing at $v=1/(1+A)$. Thus Schwartz tests are allowed.

Take $J=8$. By (1), $(1-z)^J F(z)$ is continuous up to the closed disk with value zero at one: $|1-z|^2\le C d$ there. Since $a_0=0$, for each positive integer $n$,
$$
 \frac{a_n}{n}=\frac1{2\pi n}\int_{-\pi}^{\pi}
  e^{-in\theta}(1-e^{in\theta})^J F(e^{i\theta})\,d\theta .        \tag{4}
$$
This uses the ordinary boundary Fourier coefficient of the continuous product, not a formal boundary series.

Fix a smooth cutoff $\chi$ equal to one on $[-1,1]$ and zero outside $[-2,2]$. In (4) insert $\chi(n\theta/A)$ for fixed $A>1$. The error is $O(1/A)$ uniformly for large $n$: sum (2) on dyadic annuli starting at $A/n$, and use continuity away from zero. The truncated integral equals
$$
 \int H_A(y)\,d\xi_n(y),\qquad
 H_A(y)=\frac1{2\pi}\int_{\mathbb R}\chi(u/A)e^{i(y-1)u}(1-e^{iu})^J\,du .
$$
Indeed first replace $F(e^{i\theta})$ by $F(r e^{i\theta})$ and let $r\uparrow1$ with $n$ fixed. Bound (1) and the order-$J$ zero give dominated convergence; rapid decay gives the series limit. Hence as $n\to\infty$ the truncated expression tends to $\int H_A(y)B y_+\,dy$. Expanding the finite power gives an approximate identity of mass one at $1$ and translated copies at $1-j$, $1\le j\le J$, with signed binomial weights. The latter have zero limiting contribution by continuity of $y_+$, including at zero. Letting $A\to\infty$ proves $a_n/n\to B$.

## 3. An obstruction even with linear binomial smoothing

Let $\omega\ge1$ be nondecreasing and unbounded. Write $P(z)=1-p+pz$, $Q(z)=zP(z)$. Start with
$$
 F_0(z)=B(1+p)^2 Q(z)^2/(1-Q(z))^2 .
$$
It has positive shell weights by geometric expansion, no constant or linear term, and coefficients $Bn+O(1)$ by its double pole at one (the other root of $Q=1$ is $-1/p$). It satisfies (2).

For $j\ge2$ choose integers $w_j$ growing so fast that $\omega(\sqrt{w_j})\ge 2^j j$, $w_j\ge 2^{2j}$ and $n_j=jw_j$ grows by at least a factor ten at each step. Add the packets
$$
 F_j(z)= n_j w_j z^{n_j}P(z)^{n_j}
          \left(\frac{1+z+\cdots+z^{w_j-1}}{w_j}\right)^4 .
$$
Expanding the last power gives only positive shells with $k=n_j$, $n_j\le l\le n_j+4w_j$. Total weights per dyadic block of shortest lengths are $O(M^2)$ including the baseline. The proof of part 1 applies with these uniform slot ratios and gives the same continuation and (1). At real $r\uparrow1$ the packet contribution after multiplication by $(1-r)^2$ is bounded by
$$
 \sum_{j\ge2}j^{-1}[(1-r)n_j]^2 e^{-(1-r)n_j}=o(1):
$$
without $j^{-1}$ the sum is uniformly bounded by lacunarity, and each fixed term vanishes. Yet a fixed fraction of the mass $n_j w_j$ lies in an interval of $O(w_j)$ consecutive indices about $(1+p)n_j+2(w_j-1)$ by the binomial variance and $n_j/w_j^2\to0$. Thus some coefficient divided by its index exceeds the baseline by a fixed positive amount infinitely often.

Finally for $0<t<1/4$ the packet contribution to the left-hand annular quantity in (2) is at most
$$
 C j\min\{(tw_j)^2,(tw_j)^{-2}\}
$$
by the geometric sum formula. For $1/t\ge\sqrt{w_j}$ this is at most $C2^{-j}\omega(1/t)$; otherwise it is at most $Cj/w_j$. Summation proves the claimed relaxed bound. In particular circle uniqueness by itself cannot justify the coefficient inference, even together with the positive real asymptotic and the kind of smoothing used here.
