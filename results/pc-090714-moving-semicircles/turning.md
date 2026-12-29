# Moving semicircles in the planar Vicsek chain

Consider the exact labeled chain of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5693), including self, unit metric neighborhoods, old-heading displacement, and uniform angular noise of full width $\eta$. Assume
$$
                 \pi-0.136\le\eta<2\pi.
$$
The bounds below are uniform in the starting configuration, including ties. Angles are in radians.

**Results.** For every finite torus in the question with $N\ge1$ the invariant law is unique and convergence to it is geometric in total variation. More specifically:

* From any state one can force all headings into any prescribed narrow arc in $O(1+\log N)$ steps, using controls with a fixed positive error tolerance independent of $N,L$. For a prescribed arc the implied constant may depend on its width. The steering works even if positions are arbitrarily reassigned between steps.
* For every fixed $0<z<1$ there are $k_z<\infty,C_z<\infty$ independent of $N,L,v$ such that from every state, at every $t\ge k_z$, the probability of signed mean velocity (in units of speed) greater than $z$ along any prescribed axis is at least $\exp(-C_zN)$. In particular for $s=\sin(\eta/2)/(\eta/2)<z<1$, the stationary probability of $\Phi>z$ is $\exp[-\Theta_z(N)]$ (constants may depend on noise). This also holds for the long-time averaged probabilities in the question.

[Kuang, sections 1–2](https://github.com/fykuang02/open-problem/blob/dbab02641ef6087b715c84a9287a1d47bf9c5419/problems/PC-90714/README.md) proves existence of the inner Cesàro limit throughout, and uniqueness by a common cone for $\eta>\pi$. [Chen, Lemma 4.2, Remark 4.3 and section 5](https://arxiv.org/abs/1412.0556) uses half-width $>\pi/2-\pi/N$ for circular-mean steering, also discussing the new-heading position convention. Neither condition covers any fixed width below $\pi$ for arbitrarily large populations. Here even a dense set of initial mean directions, for which one-step semicircle steering is impossible below $\pi$, poses no such obstruction. The metric equal-weight assumption matters. We also obtain the volume rather than a super-volume cost for any fixed near-perfect polarization threshold, without requiring every particle to comply at the end.

## A moving axis

If $B$ is a subset of labels, at most $10|B|$ centers have at least half of their neighbors in $B$. Indeed take a maximal set of such centers at pairwise distances strictly greater than one. Their unit balls cover the counted centers. The sum of their populations is at most twice the sum of their $B$-populations. Every label lies in at most five selected balls: lift their centers to the unit disk about that label. Euclidean separations exceed one, so the angular gaps exceed $\pi/3$ (a center at the origin must be alone). This counts labels even at coincident positions.

Put $m=0.070$, $a=1.425$, $b=0.001$. Maintain an axis $u$ such that each heading is within $\pi/2+m$ of it, and mark as bad those farther than $\pi/2-m$. With $B$ the bad set, a neighborhood sum with nonpositive projection on $u$ requires at least half bad, since the projections are at least $\sin m$ on good labels and at least $-\sin m$ on the others. This includes zero sums.

Choose the next axis $w$ within $a$ of $u$. Call a mean direction exceptional if within $2m$ of the antipode of $w$. Since $a+2m<\pi/2$, only the at most $10|B|$ centers just identified can be exceptional. For uniform choice of the axis on that arc each has exceptional probability at most $2m/a$. Thus we can select an axis with at most
$$
                   q|B|,\qquad q=20m/a<1
$$
exceptions. One can use the first qualifying midpoint of the finitely many intervals cut out by the exceptional-arc endpoints, ignoring isolated endpoints.

Turn each mean toward $w$ by its distance to $w$ capped at $\pi/2-0.069$, using either shortest direction at a tie. Require the actual noise within $b$ of this signed turn. These intervals are allowed and have joint conditional probability at least $(b/\pi)^N$. The resulting distances are at most $\pi/2+m$, and at most $\pi/2-m$ for nonexceptions, by subtracting the capped turn and adding $b$. Thus each successful step contracts the bad count by $q$, without any assumption about the next graph. Initialize with the same capped turn toward any axis and count at most $N$ bad. After $r$ further steps there are at most $q^rN$ bad.

## Finishing and the two probability scales

For full steering take $q^rN<1$. More generally suppose there are $D$ bad. All but at most $10D$ mean directions lie within $\pi/2$ of the current axis by the projection argument. One more capped turn leaves all but $10D$ headings within $m$ of that axis.

We give details to keep the exceptional population under control during recentering. Whenever all but $D'$ headings are within $m$ of an axis, all but $40D'$ centers have less than $1/8$ outsiders, by the same ball proof. Their means are within $0.3$ of the axis: the absolute transverse to forward ratio is at most
$$
                (7\sin m+1)/(7\cos m-1)<\tan(0.3).
$$
Move the axis toward the prescribed one in four equal steps of size at most $\pi/4$. At each step the indicated means can be turned exactly to the new axis with any tolerance $0<d\le b$, since $0.3+\pi/4+b<\eta/2$. Leave other noises unrestricted. After four steps all but at most $10\cdot40^4D$ headings are within $d$ of the desired direction. This proves full steering for $D=0$.

For the signed bound choose $d$ with $\cos d>z$, then choose a fixed $r$ with
$$
           2\cdot10\cdot40^4 q^r < \cos d-z .
$$
The signed mean exceeds $z$ on success. The $k_z=r+6$ steps cost at most $C_zN$ in negative log probability with $C_z=k_z\log(\pi/d)$. Apply this to the last $k_z$ steps of any longer run. Conversely the conditional expected mean vector has norm at most $s$ by integrating the fresh noises. If $\Phi>z>s$, some Cartesian component deviates from its conditional expectation by more than $(z-s)/\sqrt2$. Conditional independence and Hoeffding give the upper bound $4\exp[-N(z-s)^2/4]$.

## From steering to uniqueness

For clarity we spell out the minorization step following Kuang. Steer into the fixed arc of radius $b$ about zero in a fixed number of steps depending only on $N$, with the preceding uniform positive probability. As long as headings stay there, every local mean stays there. Each new heading kernel dominates normalized uniform law on this arc times $b/\pi$ per particle. Hence we may use a product of independent arc draws over any fixed number of steps, paying this factor per label per step. The first position displacement uses the old heading and is absorbed into the starting offset.

The sum of two independent length-$v$ arc steps dominates a positive constant times Lebesgue measure on some open ball of radius $R>0$: use two distinct interior angles, where the Jacobian is $v^2|\sin(\theta_1-\theta_2)|>0$. For $j\ge2$ the $j$-fold convolution of this ball indicator is continuous and positive on the interior of the sum ball (split any interior point equally and perturb the first $j-1$ summands). Its minimum on the concentric closed ball of radius $jR/2$ is positive. Choose $jR/2>L$. Wrapping gives a uniform positive lower density on the torus for every offset. With $2j+1$ fresh heading draws the last is independent of those $2j$ displacements. Thus a fixed power of the transition kernel dominates a positive multiple of product uniform positions and product arc headings, independently of the starting state. Total variation contraction for that power gives a unique fixed probability by completeness; its one-step image is another fixed probability for the power and hence equal to it. This proves geometric convergence and the stated transfer to time averages.

No minorization constant uniform in volume is asserted. The exponential lower bound for rare order does not imply a nonvanishing typical polarization; neither the sign of the requested double limit nor arbitrary-small-noise reachability is resolved.
