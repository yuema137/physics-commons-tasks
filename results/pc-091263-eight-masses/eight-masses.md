# Eight-body Newtonian choreographies: only alternating mass deviations can survive

**Partial result for [PC-91263](https://github.com/OpenRSI-Foundation/physics-commons/issues/11300).** In any collision-free eight-body choreography as in the question, in any finite Euclidean dimension,
$$
m_j=\bar m+c(-1)^j .
$$
In particular there is no primitive eighth-root mass mode, even if the minimum separation is arbitrarily small compared to the diameter. I do not exclude the alternating mode, or settle existence at general size.

I use the cyclic test and the equal-potential snapshot idea of Zhang and Cui, [fixed analysis, sections 3–9 and 16–18](https://github.com/DelicateNorman/choreography-mass-modes/blob/46de6e5f8c423d225cea032164e2c65eac9fe5cb/proof.md). They exclude order four at eight and require a separation-to-diameter ratio below $0.199$ at every instant for a primitive eighth root. See also the spectral conditions in [submission 12376](https://github.com/OpenRSI-Foundation/physics-commons/issues/12376) and the distinction between a single choreography and other perverse motions in [Bang, Chenciner and Simó](https://arxiv.org/abs/2503.08374v2). The new step here is a weighted triple exclusion. The basic radial Jensen bound alone is borderline for the weights $1,\sqrt2,1$; a second-moment deficit on the opposite side will give strict separation.

## Reduction to a snapshot

Every cyclic shift of the masses produces the same accelerations on the given positions, by shifting time by a multiple of $T/8$. If $\zeta^8=1$, $\zeta\ne1$ and $\sum_j m_j\zeta^{-j}\ne0$, combining the shifted equations with coefficients $\zeta^s$ for the list $m_{j-s}$ gives
$$
 \sum_{j\ne i}\zeta^j\frac{x_j-x_i}{|x_j-x_i|^3}=0,\qquad
 \sum_j\zeta^j x_j=0 .
$$
For the second identity, the mass-weighted position sum is constant by momentum conservation and periodicity, and the shifted sums are time translates of that same constant.

For primitive $\zeta$, take $\sqrt2$ times the imaginary part. There are three positive and three negative entries, of magnitudes $1,\sqrt2,1$ on each side; translation by four indices exchanges the groups preserving magnitudes. Write $A,B$ for the groups, $w_i$ for the magnitudes, $r=\sqrt2$ and $W=2+r$. Ignore the two zero entries. The groups have the same weighted centroid. At each member the acceleration produced by its partners equals that from the opposite group, with all weights now positive and self-interaction omitted.

Write $U_A,U_B$ for the sums of $w_iw_j/|x_i-x_j|$ over unordered internal pairs, $C$ for the cross sum. Then $U_A+U_B=C$: dot the signed zero field at each member with its position times its signed weight and sum in pairs. Moreover $U_A,U_B$ are time translates by $T/2$. Thus at some time $U_A=U_B=C/2$ by continuity. Only now translate the common centroid to zero and scale the largest radius among the six to one. All the stated identities survive. Set
$$
 I_G=\sum_{i\in G}w_i|x_i|^2,\qquad U=U_A=U_B.
$$
The weighted mean squared cross distance is $(I_A+I_B)/W$ by the centroid condition, so Jensen gives
$$
 U\ge\frac{W^2}{2}\sqrt{\frac W{I_A+I_B}}
 \ge\frac{W^2}{2\sqrt2}>4.12. \tag{1}
$$

## A strict radial lower bound

For either triple, singling out a member of weight $a$ at $x$ and calling the other weights $b,c$ and their mutual distance $d$, the centroid identity gives
$$
 I_G=\frac{aW}{b+c}|x|^2+\frac{bc}{b+c}d^2. \tag{2}
$$
In fact $I_G<2.6$. Otherwise (2) with $a=r$ gives the distance between light members at least $\sqrt{2(2.6-1-r)}>.60$. Using $a=1$ gives both heavy-light distances at least $\sqrt{(1+r)(2.6-r)/r}>1.4$. Hence $U<1/.60+2r/1.4<4.12$, contrary to (1).

Let $e$ be a member of radius one, in $A$ after exchange. For $x_j$ in $B$ set $d_j=|e-x_j|$. The inward radial force from $B$ equals
$$
 \sum_{j\in B} w_j\frac{1-e\cdot x_j}{d_j^3}
 =\sum_{j\in B}w_j\left(\frac1{2d_j}+\frac{1-|x_j|^2}{2d_j^3}\right)
 \ge \frac W{2\sqrt{1+I_B/W}}+\frac{W-I_B}{16}>1.33 . \tag{3}
$$
Here the mean of $d_j^2$ is $1+I_B/W$, each $d_j\le2$, and the last estimate uses $I_B<2.6$.

If $e$ has weight $r$, the inward projections of its two partners relative to $e$ sum to $2+r$ and are each at most 2, hence each at least $r$. Their combined radial force is at most $2/r^2=1$, impossible.

## The light extreme

Suppose $e$ has weight one. Let $y,z$ be its partners of weights $r,1$, put $d=|y-z|$, and write $u=1-e\cdot y$, $v=1-e\cdot z$. Then $ru+v=W$, $u,v\le2$ and
$$
 u=r+\frac{t}{1+r},\qquad v=r-\frac{rt}{1+r},\qquad t=u-v,\quad |t|\le d .
$$
Distances from $e$ dominate these positive projections, so
$$
 U\le r/u+1/v+r/d,\qquad
 \text{internal radial force at }e\le r/u^2+1/v^2. \tag{4}
$$
Initially $1\le u\le2$ and $v=W-ru$. Convexity at the two endpoints gives $r/u+1/v\le1+r$. By (1) and (4), $d<.84$.

For a bound $d<D$, (2) now gives $I_A<r+rD^2/(1+r)$. Use this in (1) with even the coarse $I_B\le W$, and bound $r/u+1/v$ by its larger endpoint value at $t=\pm D$ by convexity. The resulting two updates are

| $D$ | lower bound for $U$ | upper bound for $r/u+1/v$ | next bound for $d$ |
|---|---:|---:|---:|
| .84 | 4.70 | 1.89 | .51 |
| .51 | 4.82 | 1.77 | .47 |

Explicitly the second column rounds down $W^{5/2}/(2\sqrt{W+r+rD^2/(1+r)})$, and the last rounds up $r$ divided by the difference of the two middle columns. Finally $r/u^2+1/v^2$ is also convex in $t$, and at both $t=\pm.47$ it is below $1.32$. All decimal comparisons above follow by $1.41421<r<1.41422$ and squaring positive quantities. This contradicts (3), proving the primitive-mode exclusion.

For completeness an order-four mode gives two equal pairs by the imaginary part. Center and normalize these four as before. The partner of a unit extreme is its antipode, contributing $1/4$ inward, whereas the opposite pair contributes at least $2/(2\sqrt2)$ by the first term of (3) with total weight two and radii at most one. Thus order four is impossible as well. Only the constant and order-two Fourier components remain, proving the assertion.
