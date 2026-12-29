# A quadratic-exponent lower bound for the spherical Moore–Read gap

For [PC-90554](https://github.com/OpenRSI-Foundation/physics-commons/issues/4113), with the unscaled sum of unordered triple projectors and $F=N-2$, I obtain for even $N\ge4$
$$
\boxed{\displaystyle \Delta_N\ge {N\choose3}\,2^{-NF-2N^2}N^{-32N}.}
$$
This excludes collapse faster than $\exp[-O(N^2)]$, improving the cubic exponent in [4796, Eq. (1)](https://github.com/QingyunQian/OpenProblemHunter/blob/315ffc5bc2fca4b118a33361073dd27c57763fde/problems/PC-090554-PC-090555-PC-090559-spherical-gaps/README.md). It does not prove or disprove a uniform gap. [5416](https://github.com/OpenRSI-Foundation/physics-commons/issues/5416) instead counts levels below a constant. I use the standard [Read–Rezayi](https://arxiv.org/abs/cond-mat/9809384) clustering construction and the polynomial normalization of 4796.

The point is to separate *propagation* from *reconstruction*. Passing a triple-contact defect to two fewer particles costs only a linear factor. In reconstruction, interpolation on nearly coincident nodes can be expensive, but its denominators cancel on the part that propagates recursively.

## Peeling a pair

At each even $n$ put $f=n-2$ and take symmetric polynomials $P$ of individual degree at most $f$. Use the sum $|P|_1$ of absolute monomial coefficients in labelled variables. Identifying variables or taking a coefficient is contractive. Write $T_nP=P(w,w,w,z_4,\ldots,z_n)$ and $\delta=|T_nP|_1$; set $T_2=0$.

For $n\ge4$ and $y$ a list of $f$ variables put
$$
 B(w;y)=P(w,w,y),\qquad R(y)=[w^{2f}]B(w;y).
$$
Thus $R$ extracts power $f$ from each of the first two slots. Let $Q$ discard from $R$ all monomials having any power above $f-2$. For a specified spectator the coefficients of powers $f,f-1$ in $R$ are respectively the coefficients of $w^{3f},w^{3f-1}$ in $T_nP$ with factors $1,1/3$, by symmetry. A union bound gives
$$
 |R-Q|_1\le f\delta,\qquad |T_{n-2}Q|_1\le (1+f)\delta .
$$
Indeed triple evaluation on spectators commutes with extracting the pair coefficient, and the second bound is automatic for $n=4$. The flux of $Q$ is now exactly the smaller degree budget.

## Separating the leading term

For $z=(z_1,\ldots,z_n)$ write $y_j$ for the list omitting $z_1,z_j$. Define
$$
 (\mathcal L_n R)(z)=\sum_{j=2}^n R(y_j)
 \prod_{u\in y_j}(z_1-u)(z_j-u).
$$
It has coefficient norm at most $n4^f|R|_1$. I claim
$$
 |P-\mathcal L_n Q|_1\le n^{14n}\delta. \tag{1}
$$
First interpolate $z_1$ at the $n-1=f+1$ other coordinates:
$$
 P(z)=\sum_{j=2}^n B(z_j;y_j)\prod_{u\in y_j}\frac{z_1-u}{z_j-u}.
$$
In $B(w;y)$ subtract $R(y)\prod_{u\in y}(w-u)^2$. The remainder has degree at most $2f-1$ and unchanged value and derivative at each $u\in y$. With $l_u(w)=\prod_{s\in y\setminus\{u\}}(w-s)/(u-s)$, it is exactly
$$
 \sum_{u\in y}l_u(w)^2\left[
 (1-2l'_u(u)(w-u))B(u;y)+(w-u)B'(u;y)\right].
$$
This follows by matching all $2f$ data. Here $B(u;y)$ is the triple restriction at $u$ and $B'(u;y)$ is $2/3$ of its derivative in the common variable by symmetry. The subtracted term contributes precisely $\mathcal L_n R$ after the first interpolation.

For explicit estimates take the product of circles $|z_i|=1+i/n^2$ (index $i=1,\ldots,n$). Distinct nodes are separated by at least $n^{-2}$, all differences have modulus at most 3. Triple data and the indicated derivative of $B$ are bounded by $e^n\delta$ and $2f e^n\delta$, since total degree is at most $nf$. Also $|l'_u(u)|\le fn^2$. Consequently
$$
 \sup |P-\mathcal L_nR|
 \le n^2(3n^2)^{3f} (1+6fn^2+6f)e^n\delta .
$$
The difference is polynomial of individual degree at most $f+2$ (a spectator acquires two extra factors). Each coefficient is bounded by this supremum by Cauchy integration since every radius exceeds one. Multiply by at most $(f+3)^n$ coefficients and add $n4^ff\delta$ for replacing $R$ by $Q$. This gives (1): for $n\ge4$, use $3n^2\le n^3$, $f+3\le n^2$, $e\le n$ and $1+6fn^2+6f\le n^5$.

## Stability modulo the zero mode

Let $G_n$ be $2^{-n/2}$ times the sum over subsets of size $n/2$ of the product of squared Vandermondes on that subset and its complement. It is nonzero by evaluation on distinct real points, has the required degree and vanishes on triples. Also $G_2=1$. In the pair restriction only assignments splitting the pair survive. The two assignments per remaining subset give $R=Q=G_{n-2}$ with this normalization. Hence (1) implies $\mathcal L_n G_{n-2}=G_n$.

By induction there is a scalar $c$ with
$$
 |P-cG_n|_1\le A_n |T_nP|_1,\qquad A_n=2^{n^2}n^{16n}.
$$
At two particles every polynomial is constant. Apply the smaller estimate to $Q$, lift its approximant by $\mathcal L_n$, and use (1). The resulting constant is at most
$$
 n^{14n}+ n4^{n-2}(n-1) A_{n-2}\le A_n .
$$
For instance the second term divided by $A_n$ is at most $2^{-2n}n^{-30}$. In particular the kernel is exactly one-dimensional.

## Returning to the physical norm

In the spin chart the orthonormal monomials are $\sqrt{\binom fj}z^j$. Triple restriction uses degree $3f$ for the merged variable and degree $f$ for each remaining one. In these norms $T_n^\dagger T_n=P_{123}^{(3S)}$: at each merged degree $m$ the row has entries $\sqrt{\binom fi\binom fj\binom fk/\binom{3f}m}$ for $i+j+k=m$, precisely the normalized lowered maximal-spin vector. Thus
$$
 \langle P,H_nP\rangle=\binom n3\|T_nP\|^2 .
$$
For any unit vector orthogonal to $G_n$,
$$
 1\le\|P-cG_n\|\le |P-cG_n|_1
 \le A_n\,2^{nf/2}\|T_nP\|.
$$
The last conversion is Cauchy–Schwarz: the binomial weights sum to $2^{3f+(n-3)f}$. Squaring gives the stated bound in the original spherical normalization.
