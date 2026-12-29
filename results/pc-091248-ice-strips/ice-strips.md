# A threshold-uniform small-diffusion bound for spherical ice climates

Use the notation and full strict stability test of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/11177). Write $M=(1+c)/2$, $J=(1-c)/2$.

**Theorem.** For every fixed allowed obliquity and absorptivity ratio there exists $d_0>0$ such that for **all** $0<d<d_0$ and **all** $h>0$ there are at most thirteen strictly stable profiles. If insolation is monotone on each hemisphere the bound is five.

In particular there is no regular-value restriction, even on the limiting value of $h/M$. The bound does not control sequences with varying obliquity or contrast, or settle arbitrary diffusion.

We use Zhang and Cui's [fixed analysis](https://github.com/DelicateNorman/thirteen-ice-climates/blob/aec07307cbc765024b97e42e6c4ebdbd96b46038/proof.md), abbreviated ZC: their Theorem 1, stability matrix, orbital calculation and polar and line compactness arguments. Their Theorem 2 treats a fixed transverse example. See also [the other partial submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/12253) for large diffusion and weak contrast. Our main step is a one-sided comparison of stable zeros even when the diagonal stability margins have no uniform lower bound. The comparison uses an extension through formal edge collisions, not a claim that physical profiles exist there.

## 1. Localization and the single-edge test

Argue by contradiction along $d\to0$ with more than the asserted number of profiles, retaining just one more than the bound. The two constant-phase patterns each have a unique linear solution. Thus there are margins, and $h$ stays in $[c\min S,\max S]$ by comparison. Pass to a subsequence fixing all pattern lengths and signs, with $h/M\to H$ and every edge converging. There are at most four edges per profile by ZC.

Every distance to a pole and every consecutive spacing, divided by $d$, tends to infinity, and limiting edges satisfy $S=H$. Indeed the arguments in ZC from “A margin cannot hide at the pole” through “The only possible limiting locations” apply before their substitution of the specific level: the log cutoff uses a positive lower bound on $(1-c)S$ and bounded forcing; on the radial scale the limiting step heights are $cS_p,S_p$ and the common crossing value is $MH$. Stability bounds the scaled slope away from zero at finite positive radii by a fixed bump test. The radial derivative gives the strictly negative test from the extra $1/r^2$ potential. On the line scale the same slope test prevents mergers, and the absolute value of the derivative of a multiple-step limit would be a nonnegative null solution with an interior zero between opposite slopes. Thus only one step remains and matching gives $MH=MS$ at its center. These arguments use neither transversality nor a fixed threshold along the sequence.

In any oriented latitude coordinate $x$ (also inward distance at a pole), write $\sigma=+1$ for a rising absorptivity step and $-1$ for a falling one. Define $A_\sigma(x)$ as the temperature at $x$ for the **single** prescribed step there, on the entire sphere, without testing consistency. It uses absorptivity $M+J\sigma\,\mathrm{sign}(y-x)$ at source point $y$. At an actual stable edge
$$
                    \sigma A_\sigma'(x)>0.                       \tag{1}
$$
Indeed the diagonal $\sigma\partial_x U(x)$ with the edge moving (other edges fixed) is strictly positive by ZC (8),(10). Relative to the single step the forcing difference on the left has sign $\sigma$ or is zero, and on the right has sign $-\sigma$ or is zero. These differences are supported away from the moving edge. The Green function decreases to the right of its source and increases to the left by the homogeneous flux equation. Hence the differences contribute nonpositively to that diagonal. This argument does not discard a small but possibly decisive interaction.

## 2. Local estimates for the single step

Here are details of the estimates used below. In a smooth interior patch, with $w=\cos x$ in latitude, one has locally in $C^2$
$$
 A_\sigma=M S+\sigma Jd\big(S'+(w'/2w)S\big)+O(d^2).          \tag{2}
$$
At inward distance $r\to0$ with $d/r\to0$ the same formula holds with $w=\sin r$ and error in derivative $j=0,1,2$ bounded by $C(d/r)^2 r^{-j}$.

For clarity, scale a patch by $R=1$ in the interior or $R=r$ about the point at distance $r$ (use $[r/2,3r/2]$ in the latter case). In scaled coordinates $t$ put $\epsilon=d/R$, $W=w/R$, $D=\sqrt W$. On the patch $W$ is bounded above and below with bounded derivatives. Conjugation by $D$ gives $1-\epsilon^2\partial_t^2+\epsilon^2 D''/D$. Extend the smooth coefficients and source factor $DS$ with uniformly bounded derivatives to the line, keeping $D$ positive. With $K_\epsilon(s)=e^{-|s|/\epsilon}/(2\epsilon)$, the conjugated inverse is
$$
 (I+\epsilon^2 K_\epsilon*( (D''/D)\,\cdot))^{-1}K_\epsilon* .
$$
Translate the coordinate so the step stays at zero while the evaluation point moves. Up to two parameter derivatives fall only on the translated coefficients and $DS$, not the sign. The Neumann series beyond the first convolution is $O(\epsilon^2)$ with these derivatives. Taylor expansion of $DS$ in that convolution and division by $D$ give (2), since $\int |s|K_\epsilon(s)\,ds=\epsilon$.

The line replacement costs exponentially little on a smaller patch, also for the moving evaluation derivatives. Indeed the difference solves a homogeneous equation there with bounded end data; end data differentiated in the step position up to twice are at worst polynomial in $\epsilon^{-1}$. For the sphere this follows by differentiating the step integral at fixed endpoints: the first derivative uses the scaled Green kernel at the step times a bounded factor, the second also its source derivative. In scaled variables the kernel relative to $W\,dt$ is $O(\epsilon^{-1})$ on the diagonal by the local point evaluation inequality on intervals of length $\epsilon$ (energy $\int W(f^2+\epsilon^2 f'^2)$), hence also between patch points by Cauchy–Schwarz. Away from its source the scaled derivative costs $O(\epsilon^{-1})$ more by the homogeneous ODE on length $\epsilon$. The line bounds follow identically or by the convolution formula. Exponential decay from the endpoints follows by comparison with exponentials of rate $1/(2\epsilon)$ after conjugation; spatial derivatives cost only polynomial factors by the ODE. This proves the stated local errors.

At the two polar circles (not the poles) $S$ is $C^1$ with locally integrable second derivative. There $A_\sigma\to MS$ in $C^1$, and $A_\sigma''=O(1+|\log d|)$ locally. If the circle is a minimum at $x_*$, then $A_\sigma''$ is bounded below by a positive constant on a fixed small neighborhood and $A_\sigma'(x_*)=O(d(1+|\log d|))$. In fact
$$
 S''(x)=C_*\log(1/|x-x_*|)+O(1),\qquad C_*>0 .
$$
This follows from ZC (4),(5): near the colliding upper endpoints $s$ and $1/\sqrt{1+z^2}$ the singular integral is a smooth positive factor times $\int_0^\delta [v(v+\eta)]^{-1/2}dv$, where $\eta$ is the endpoint separation comparable to $|x-x_*|$. Replacing the factor by its limiting value costs $O(1)$ by the bound $O(v+\eta)$ on its variation. The change of latitude and prefactors preserve the positive leading sign. In the translated convolution above, the second derivative on $S$ thus gives the average of $S''$ against $K_d$ times the positive step weights and $D(x+s)/D(x)$; the remaining terms are bounded, and the Neumann correction is $O(d^2(1+|\log d|))$ since the first convolution of the absolute logarithm is uniformly $O(1+|\log d|)$ (split at distance $d$ from the singularity). These differentiations also follow by smooth approximation in local $W^{2,1}$ for fixed $d$. Consequently for any sequence $x\to x_*$ with $|x-x_*|/d\to\infty$ the sign of $A_\sigma'$ is that of $x-x_*$ at a circle minimum: the integrated second derivative has magnitude at least $c_1 |x-x_*|\log(1/(|x-x_*|+d))$ by restricting the convolution to $|s|\le d$, dominating the error at the center.

## 3. Slots and curvature

ZC's shape calculation gives either two or four strictly monotone arcs in latitude. Interior extrema other than the equator are minima, nondegenerate when smooth: the strict increase of $B(z)/z$ at its zero on the convex part follows from $zB'-B>0$, and $B'>0$ on the concave part in their notation. At the equator the extremum is quadratic unless $B'(0)=0$, when it is a quartic minimum: $B''(z)$ has positive linear leading term by differentiating ZC (5) on the initial part. At a pole $S=S_p+a r^k+O(r^{k+2})$, $a\ne0$, $k=2$ or $4$. Indeed the original orbital integrand is analytic there and the average even; if ZC's limit of $B$ vanishes, their formula for $R^3 A''$ on the outer part has a strictly positive coefficient of $R^{-2}$ after its constant term. Thus $B''$ has negative leading order $z^{-4}$, $B$ negative leading order $z^{-2}$, giving a quartic minimum.

At a regular level point (1) forces the slope orientation and hence at most one edge by alternation. At an interior extremum $x_*$ put $\tau=+1$ for a minimum and $-1$ for a maximum. At a quadratic extremum or circle minimum, (2) and the circle estimates imply
$$
                  \tau\sigma(x-x_*)\ge -O(d)
$$
for every stable edge converging there. Thus there are at most two such edges, and a pair must have signs $(-\tau,\tau)$ by separation on the $d$ scale. Moreover $\tau A_\sigma''$ is uniformly positive on a small neighborhood. At a quartic equatorial minimum, writing $S=S_0+a x^4+O(x^6)$, (2) gives
$$
 \sigma A_\sigma'=4Ma\sigma x^3+O(x^5)-Jd S_0/2+O(dx^2+d^2).
$$
Hence $\sigma x\ge c_2 d^{1/3}$ and $A_\sigma''\ge c_3 x^2$ on the interval between any two candidate positions of that orientation for sufficiently small $d$.

At a pole (1) in the inward coordinate gives
$$
 0<\sigma A_\sigma'= \sigma Mka r^{k-1}(1+O(r^2))
                   -\frac{J S_p d}{2r^2}(1+o(1)).
$$
Thus $\sigma=\mathrm{sign}(a)$, there is at most one edge, and $r\ge c_4 d^{1/(k+1)}$. With $\tau=\mathrm{sign}(a)$, on the interval between any two such positions
$$
 \tau A_\sigma''=M k(k-1)|a| r^{k-2}(1+O(r^2))
                       +J S_p d r^{-3}(1+o(1)).
$$
All small errors here follow from $d/r\to0$ in (2).

Assign one slot per monotone arc: at an extremal endpoint choose the adjacent arc with the edge's orientation, even if the actual edge lies slightly across the extremum. This is unambiguous since a strictly monotone arc has at most one point of level $H$ in its closure. Occupied slots occur in order and their signs alternate. Starting with either phase, at each slot one can stay or take the indicated transition if compatible. Starting counts $(1,1)$ for the two final phases are updated by adding one count to the other, in alternating directions. Totals after two and four slots are five and thirteen. Two selected profiles must therefore have the same slot assignment and starting phase. Retain this pair along a subsequence.

## 4. Comparison without a spectral gap

Use increasing latitude again. All extrema at the common level have the same type $\tau$: in the four-arc case the two equal minima are strictly below both kinds of maxima; in the two-arc case the endpoint and central values differ. If none are present take $\tau=1$. Set $y_i=\tau\sigma_i a_i$ for latitude $a_i$, and use equations $F_i=\tau(U(a_i)-h)=0$. At a regular limiting point replace $y_i$ by the increasing coordinate
$$
 t_i=\log(C+\tau A_{\sigma_i}(a_i))
$$
with a fixed sufficiently large $C$; elsewhere set $t_i=y_i$. The regular coordinate has derivative in $y_i$ bounded above and below by positive constants by the $C^1$ estimates; its inverse has second derivative at most logarithmic in $1/d$. Write $l_i=dy_i/dt_i$. At either solution
$$
 \operatorname{diag}(P_i l_i)\,D_t F
   =\operatorname{diag}(P_i l_i)\,\mathcal M\,\operatorname{diag}(P_i l_i)>0,
 \qquad P_i=(1-c)w(a_i)S(a_i),
$$
where $\mathcal M$ is ZC (8). The weights are bounded above and below by positive powers of $d$ up to constants (the lower bound uses Section 3).

Consider the entire coordinate rectangle between the two solutions. In row $i$ the single-step part is $\tau(A_{\sigma_i}-h)$. For $j>i$ add
$$
 \tau\sigma_j (1-c)\int_{a_j}^{\pi/2}G_0(a_i,s)w(s)S(s)\,ds ,
$$
and for $j<i$ add the analogous left tail with coefficient $-\tau\sigma_j(1-c)$. These expressions are exact for ordered edges. **Extend** the right-tail kernel throughout the rectangle as $L(a_i)R(s)/W_0$, the increasing left-regular and decreasing right-regular homogeneous solutions divided by their positive flux Wronskian, and interchange left and right for the left tail. Thus even a reversed formal pair causes no kink. All off-diagonal first derivatives in $t$ remain negative, by differentiating the integration limit.

For distinct limiting points each such tail and its derivatives up to order two are exponentially small in $1/d$. To detail the uniformity, $w$ at the candidate positions is bounded below by a power of $d$ and their pole distances are much larger than $d$. Local evaluation on intervals of length $d$ as in Section 2 bounds the kernel there by a polynomial in $1/d$. Between separated positions the increasing homogeneous factor grows by at least $\exp(c_5/d)$ across a fixed intervening compact subinterval: conjugate by $\sqrt w$, use $g''\ge g/(2d^2)$ and initial $g'/g\ge -C$ there, then use monotonicity of the original factor outside. The decreasing factor obeys the reflected estimate. This gives exponential smallness at the pair, hence for the whole tail by monotonicity in the source. Spatial derivatives of the homogeneous factors relative to their values cost at most polynomial factors by the ODE on length $d$ (a positive solution of the rescaled equation has bounded logarithmic derivative at the center, by the two fundamental solutions at small fixed opposite offsets). Differentiating the integral limits and the coordinate changes therefore preserves exponential smallness.

The only tails not covered are within a pair at an interior extremum. Both coefficients are then positive, and **all** their second partial derivatives in the two coordinates are nonnegative. Indeed in the left row $t_i=-a_i,t_j=a_j$ and the product is a positive multiple of
$$
 L(-t_i)\int_{t_j}^{\pi/2} R(s)w(s)S(s)\,ds.
$$
Both factors decrease and are convex on the relevant intervals: $L''=L/d^2-(w'/w)L'>0$ by the logarithmic derivative bound $O(1/d)$, and $(RwS)'<0$ since $R'/R\le-c_6/d$ on a compact interior patch. The latter follows by rescaling about any sequence of such points by $d$ and normalizing to value one: every limit is a positive nonincreasing entire solution of $g''=g$, hence $e^{-s}$, with local $C^1$ convergence by the same ODE bounds. The right row is the reflection. These sign statements hold on the extension as well.

The single-step part in every row has second derivative in its own coordinate bounded below by $c_7 d^N$ for some fixed $N$, by Section 3 or the exponential change of variable at regular points. Consequently for weights $p_i=P_i l_i$ frozen at either solution, any nonzero vector $v\ge0$, and every point of the rectangle,
$$
                 \sum_i p_i v_i D^2 F_i[v,v]>0 .
$$
Indeed the positive diagonal contribution dominates a power of $d$ times $\sum v_i^3$, the close-pair contributions are nonnegative, and the rest cost at most $C e^{-c_8/d}\|v\|^3$.

Call the two zeros $A,B$ in these coordinates, interchanging them so $v=(B-A)_+\ne0$ if they differ. Take $D=\max(A,B)=A+v$ componentwise. For $v_i>0$, $D_i=B_i$ and off-diagonal monotonicity gives $F_i(D)\le F_i(B)=0$. Freeze weights at $A$. The strictly convex function $\sum p_i v_i F_i(A+sv)$ starts at zero with strictly positive derivative by stability and ends nonpositive, impossible. Thus the zeros coincide. The prescribed linear problem then gives identical profiles, contradicting selection and proving the theorem.
