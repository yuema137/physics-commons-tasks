# A sharp damping threshold for one excursion of the stiffness

Partial result on [PC-90970](https://github.com/OpenRSI-Foundation/physics-commons/issues/8670). Use its exact periodic covariance equations, bounds $1\le k,T\le4$, and power $P=\langle kY\rangle$. For fixed stable stiffness and period write $p(k)$ for the best power over measurable temperatures, $p_m(k)$ for the supremum with temperature four on at most $m$ arcs of the time circle and one elsewhere. Empty and full arcs can be admitted by closure. In particular the problem's $P_2$ is the supremum of **$p_1$** over stiffness and period.

**Results.**

1. For $\gamma\ge4$, if the periodic stiffness has at most $m$ rises alternating with $m$ falls, then $p(k)=p_m(k)$, at every period. Plateaus, jumps and singular monotone parts are allowed. In particular the two global optimizations agree when both are restricted to cyclically unimodal stiffness (one rise and one fall).
2. For every $0<\gamma<4$ and every $m\ge1$ there is a stable two-level stiffness with just one rise and one fall for which $p(k)>p_m(k)\ge p_1(k)>0$. Thus the threshold four is sharp for the fixed-stiffness statement. The optimal temperature can require arbitrarily many intervals even with only two stiffness jumps.
3. For $\gamma\ge4$ a quantitative bound for general periodic bounded-variation stiffness is
$$
 0\le p(k)-p_m(k)\le \frac{3}{2\tau}
 \inf_{A}\left\{(dk)^+(A)+(dk)^-(A^c)\right\}, \tag{1}
$$
where $A$ ranges over unions of at most $m$ arcs (allow arbitrary endpoint conventions), and $(dk)^\pm$ are the Jordan parts. In particular any positive excess over the unrestricted-stiffness $P_2$ requires at least $2\tau(P-P_2)/3$ wrong-way stiffness variation for **every** choice of a single falling arc.

These are not statements of strict inequality between the unrestricted suprema. The stiffness in a competing two-bath protocol need not be the one constructed here.

### Power as an adjoint filter

We use the stability and linear temperature optimization in [Zhang and Cui, original analysis, “Two temperatures suffice, but how many intervals?”](https://github.com/DelicateNorman/brownian-bath-switches/blob/96969b30a891ebdc1fe4be7c77ba64b80b9ebfe9/proof.tex). For stable $k$ the unique periodic covariance is positive definite for every admissible $T$: the velocity noise propagated over any interval spans both coordinates, since a velocity impulse has position response $h+o(h)$ after time $h$. Denote this response from $s$ to $t$ by $G(t,s)$, solving $x''+\gamma x'+k x=0$ with data $(0,1)$ at $s$. Then
$$
 X_T(t)=2\gamma\int_{-\infty}^t G(t,s)^2 T(s)\,ds,\qquad
 P=\frac1{2\tau}\int X_T\,d\mu,\qquad \mu=-dk .
$$
The second identity is periodic integration by parts using $X'=2Y$. In particular the switching weight, up to the positive multiplier $\gamma/\tau$, is
$$
 W(s)=\int_{(s,\infty)}G(t,s)^2\,d\mu(t), \tag{2}
$$
with periodically repeated measure. This follows by absolute convergence and period folding. It is continuous, including at jumps since $G(s,s)=0$. The sign chooses four for positive and one for negative.

### A cascade that cannot add sign changes

For $\gamma\ge4$ put $r_j=(\gamma-\sqrt{\gamma^2-4j})/2$ for $j=1,4$. There is a periodic absolutely continuous solution of
$$
 q'=q^2-\gamma q+k,\qquad r_1\le q\le r_4.
$$
Indeed the vector field points inward at both ends almost everywhere. Scalar comparison gives invariance and the continuous time-$\tau$ map has a fixed point. Writing $w=x'+qx$ gives $x'=-qx+w$, $w'=-(\gamma-q)w$ for the homogeneous motion. Both rates are uniformly positive, proving stability even at the threshold. With $B=\mathbb E[xw]$ and $D=\mathbb E[w^2]$, the covariance equations become
$$
 D'+2(\gamma-q)D=2\gamma T,\qquad B'+\gamma B=D,\qquad X'+2qX=2B .
$$
These follow also by direct substitution of $B=Y+qX$, $D=Z+2qY+q^2X$.

For positive periodic rate $a$ bounded away from zero let $R_a$ invert $\partial_t+a$ periodically. Its adjoint on a finite signed circle measure $\nu$ solves $-h'+ah=\nu$, with the periodic BV solution. Thus the objective has temperature weight proportional to
$$
 R_{2(\gamma-q)}^* R_\gamma^* R_{2q}^*\mu . \tag{3}
$$
Each stage preserves the bound of $2m$ cyclic sign changes. Here a measure has that bound if it is alternately nonnegative and nonpositive on a partition into at most $2m$ consecutive arcs, allowing zero portions, isolated atoms and one-sign measures. To see the assertion, take cyclically ordered continuity points of $h$ with alternating strict signs. On each intervening lifted interval,
$$
 d(e^{-\int^t a}h)=-e^{-\int^t a}\,d\nu .
$$
The consecutive disjoint intervals must therefore contain alternating strictly positive and strictly negative masses of $\nu$ (in the sense of its Jordan parts). Their endpoints have no atoms. This precludes more alternations than the input. For the next stage the input is $h\,dt$: continuity points suffice since BV functions have only countably many discontinuities. Equivalently, ignoring zeros, more sign runs would supply more alternating continuity points. The final continuous weight can therefore be optimized by at most $m$ hot arcs, filling zero gaps as needed. This proves result 1.

For (1), keep only the positive part of $\mu$ on $A$ and its negative part on $A^c$. This auxiliary measure need not have zero total mass; (3) still applies. Optimize the retained objective with at most $m$ hot arcs. The omitted measure can change the difference of two objectives by at most its total variation times $\sup_t|X_T-X_{\widetilde T}|/(2\tau)$. This supremum is at most three: by the impulse formula it is bounded by $3\sup X_1$, and $X_1\le1$. Indeed the triangular motion gives $G\ge0$, and variation of constants about constant stiffness one gives
$$
 G_1(t-s)-G(t,s)=\int_s^t G_1(t-u)(k(u)-1)G(u,s)\,du\ge0 .
$$
The constant unit-stiffness unit-temperature equilibrium has position variance one. Taking the infimum proves (1).

### Exact oscillatory obstruction below four

Fix $\gamma<4$ positive and choose $\max(1,\gamma^2/4)<b<4$. Let $\omega=\sqrt{4-\gamma^2/4}$ and $\nu=\sqrt{b-\gamma^2/4}$. Use stiffness four on $[-H,0)$ and $b$ on $[0,d)$, periodically, with
$$
 H=N\pi/\omega,\qquad d=(M+1/2)\pi/\nu ,
$$
for large positive integers $N,M$. In coordinates $(x,x'+\gamma x/2)$ the propagator with frequency $u$ over time $t$ is
$$
 e^{-\gamma t/2}
 \begin{pmatrix}\cos ut&\sin(ut)/u\\-u\sin(ut)&\cos ut\end{pmatrix}.
$$
Ignoring damping and overall signs, the high segment is the identity and the low segment is $Q(x,y)=(y/\nu,-\nu x)$, with $Q^2=-I$. Hence the period map has spectral radius $e^{-\gamma(H+d)/2}<1$.

For a velocity impulse at $-s$, $0<s<H$, put $x=\sin(\omega s)/\omega$, $y=\cos(\omega s)$, $A=e^{-\gamma d}$, $B_0=e^{-\gamma H}$. The first downward and upward jumps contribute, after dividing (2) by $(4-b)e^{-\gamma s}$, respectively $x^2$ and $-A y^2/\nu^2$. The next pair contributes $AB_0(y^2/\nu^2-A x^2)$. Subsequent pairs repeat these two with ratio $(AB_0)^2$. Thus exactly
$$
 \frac{W(-s)}{(4-b)e^{-\gamma s}}=
 \frac{(1-A^2 B_0)x^2-A(1-B_0)y^2/\nu^2}{1-(AB_0)^2}.
$$
There are $N$ positive peaks in sign at half-integer multiples of $\pi/\omega$, separated by strict negative values at integer multiples, including the seam $s=0$ by continuity. Choose $N>m$. No union of $m$ hot arcs matches all these strict signs even almost everywhere. The maximum over such unions is attained in the closure by compactness of their starting points and lengths and continuity of the integrated weight. Hence the loss is strictly positive, not merely nonattainment.

Finally the single hot arc coinciding with the high stiffness has work per period $(4-b)(X(0)-X(d))/2$. As both durations grow the two endpoint variances tend respectively to $1$ and $1/b$: each constant segment maps a covariance to its equilibrium plus the propagated deviation, with propagator norm tending to zero, so the periodic fixed point has these endpoint limits. Since $b>1$, the work is positive for sufficiently large $N,M$. This proves result 2.

### Relation to the free control question

The [high-damping expansion](https://github.com/OpenRSI-Foundation/physics-commons/issues/9481) and [weak-damping gain bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/10231) concern reoptimized stiffness. Here the comparison is exact at finite damping but controls the number of temperature intervals via the stiffness variation. Neither unimodality of globally optimizing stiffness nor a bound beating all two-bath competitors follows from these results.
