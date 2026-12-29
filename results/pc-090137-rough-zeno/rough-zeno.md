# An analytic sheet of finite-time accumulations for the driven rough disk

Partial result for [PC-90137](https://github.com/OpenRSI-Foundation/physics-commons/issues/1702). Use exactly its wall, spin convention and transverse first-contact law. Work modulo spatial rotation. Put
$$
 \rho=R'/R,\quad K=(RR')',\quad k=K',\quad
 b_*=\sqrt{RR''},\quad H=\tfrac43(\rho b_*^2+b_*U').
$$
Unless given a time argument these are evaluated at a proposed accumulation time $\tau$. Consider the terminal phases in $(\pi-0.14,\pi]$ modulo $2\pi$ (phase is $20\tau$) satisfying
$$
 H>2k\ge0. \tag{1}
$$
This includes an open interval immediately before every radius minimum, since at the minimum $H=8b_*>0$ and $k=0$.

**Theorem.** Locally at every such terminal time, all sufficiently late accumulating post-impact states form a single real analytic sheet parametrized by $(\tau,\delta)$, where $\delta=\tau-t>0$ is remaining physical time. More precisely there is an analytic family extending to $\delta=0$, every member on the indicated side with small positive $\delta$ gives an actual infinite sequence of transverse first returns to $\tau$, and every accumulation with such terminal time eventually lies in this family. The sheet has a boundary at the minimum phase. For $k>0$ its remaining times satisfy
$$
 \delta_{i+1}=r\delta_i+O(\delta_i^2),\qquad
 r+r^{-1}=3(H/k-1),\qquad 0<r<1 .
 \tag{2}
$$
At $k=0$, $\delta_{i+1}=(-k'(\tau)/(12H))\delta_i^2+O(\delta_i^3)$.

For the **specified speed-30 launch curve**, the angles giving transverse accumulation in (1) are a countable union of intervals and points. In particular positive measure in this sector requires an entire open interval of launches to accumulate; a positive-measure exceptional set with empty interior in this sector is impossible. We do not rule out such an interval or classify the other terminal phases. No assertion of divergence of the equal-time mean follows.

**Baseline.** [Yu and Qian, PCR-3684, §§1, 3, 4 and 4.1](https://github.com/hmyuuu/OP/blob/52a2117632f6d9bd0276c5066324867805874a74/problems/PC-090137-driven-rough-circle-energy/proof.md) prove countability of finite-index grazings, the necessary conditions $0\le k\le H$, terminal phase as above and both limiting tangential labels equal to $b_*$, and construct accumulation for other initial data at the isolated minimum phase. We use those necessary conditions and flight identities. The new conclusions are existence throughout a nonzero phase interval, rigidity of **all** tails there, and the analytic exceptional-set alternative for the original ensemble. The geometric regime is different from the previously constructed quadratic recurrence.

## Exact equations

Use the continuous tangential labels of PCR-3684. On each flight the active label $b_a$ is angular momentum divided by $R(t)$ and the inactive one is $b_d=b_a/3-2s/3+2U/3$. Their roles exchange at impact, and
$$
 b_a'=-\rho b_a,\qquad b_d'=-\rho b_a/3+2U'/3.
$$
For each label $p$ put $D_p=b_p^2-RR''$. Direct differentiation gives
$$
 (R^2D_p)'=R^2(-k+\mathbf1_{p\ {\rm inactive}}H_p),\qquad
 H_p=2b_p[\rho(b_p-b_{\rm other}/3)+2U'/3].
$$
Both $H_p$ tend to $H$. Let $x_i=t_{i+1}-t_i$, $w_i=R_i(R'_i-n_i^+)$ and $D_i$ be the active deficit at departure. With $k_i(z)=k(t_i+zx_i)$ the exact equations are
$$
 w_i-w_{i+1}=x_i^2\int_0^1z(1-z)k_i(z)\,dz,\qquad
 D_i=\frac{2w_i}{x_i}+x_i\int_0^1(1-z)^2k_i(z)\,dz+
 2\rho_i w_i-w_i^2/R_i^2 . \tag{3}
$$
They follow by integrating the squared radial gap twice. On a proposed partition ending at $\tau$ integrate the label equations backwards from $(b_*,b_*)$ and sum the first equation from terminal zero. Only the second equation remains to be imposed.

## A bound on all late flight ratios

Set $S_i=\sum_{j\ge i}x_j^2$, $\delta_i=\sum_{j\ge i}x_j$, $y_i=\delta_{i+1}/\delta_i$. First take $k>0$. Integration gives, uniformly for late indices,
$$
 3D_i/k=(1+O(\delta_i))S_i/x_i+x_i+O(\delta_i^2).
$$
In particular $S_i/x_i=O(\delta_i)$ since $D_i=O(\delta_i)$. Adding the two deficits at $t_i$ and propagating the inactive one to $t_{i+1}$ gives
$$
 D_i+D_{i+1}=k x_i+(2k-H)\delta_{i+1}+O(\delta_i^2).
$$
Thus with $x=x_i$, $z=x_{i+1}$ and $S=S_{i+1}$,
$$
 x=S/x+S/z+z+3(H/k-2)\delta_{i+1}+O(\delta_i^2).
$$
By strict (1) the last error is absorbed by the positive $\delta_{i+1}$ term when $\delta_{i+1}\ge\delta_i/2$; otherwise it is $o(x)$. Hence $(1+o(1))x\ge S/x+2\sqrt S$, so $X_i=x_i/\sqrt{S_{i+1}}\ge1+\sqrt2-o(1)$. Moreover $x_i\ge c\delta_i$ by the same equation, so $d_i=\delta_i/\sqrt{S_i}$ is bounded. The recursion
$$
 d_i=(X_i+d_{i+1})/\sqrt{1+X_i^2}
$$
is decreasing in $X_i$ here since $d_{i+1}\ge1$. Taking limsups gives $\limsup d_i\le L/(\sqrt{1+L^2}-1)$ with $L=1+\sqrt2$. Consequently
$$
 \limsup y_i=\limsup\frac{d_{i+1}}{X_i+d_{i+1}}
 \le 1/\sqrt{1+L^2}<0.383 .
$$
At $k=0$, the deficit identity integrated backwards and $D_i\ge0$ from (3) imply total future inactive time of the current label is $O(\delta_i^2)$: $k(t)=O(\delta_i)$ and $H_p$ is bounded below. This bounds $x_{i+1}$; applying the same observation at $i+1$ bounds the sum of $x_{i+2},x_{i+4},\ldots$. Thus $y_i=O(\delta_i)$.

## Limiting recurrence and uniqueness of the asymptotic ratio

Let $B_i$ be the fraction of remaining time inactive for the current label, $s_i=S_i/\delta_i^2$. Then exactly
$$
 B_i=y_i(1-B_{i+1}),\qquad s_i=(1-y_i)^2+y_i^2 s_{i+1}. \tag{4}
$$
For $k>0$ put $h=H/k$. Substitution into (3), using $D_i/\delta_i=k-HB_i+O(\delta_i)$, gives
$$
 1-[3h(1-B_{i+1})-2]y_i-s_{i+1}y_i^2/(1-y_i)=O(\delta_i).
 \tag{5}
$$
The constant solution at zero error is $y=r$ from (2), $B=r/(1+r)$, $s=(1-r)/(1+r)$ by substitution. It has $r<(3-\sqrt5)/2$.

Here are explicit contraction details. For inputs $(B,s)$ solve the zero-error equation (5) for $y$, then return $(y(1-B),(1-y)^2+y^2s)$. On $0\le B\le0.39$, $0<s\le1$ the root in $(0,1)$ is unique. When comparing inputs whose roots are at most $0.39$, the whole joining segment has that property by affinity in the inputs at fixed $y$. Write
$$
 D=3h(1-B)-2+s\,y(2-y)/(1-y)^2=1/y+s\,y/(1-y)^2 .
$$
Then $y_B=3hy/D$, $y_s=-y^2/((1-y)D)$. The absolute first-row derivatives of the return map are bounded by $0.31,0.098$: the first equals $y|2-sy(2-y)/(1-y)^2|/D\le2y^2$ and the second is at most $y^3/(1-y)$. Since $3h/D\le(1+2y)/(1-B)$, the second-row bounds are $2.29,0.35$ using $|{-2(1-y)+2ys}|\le2$. Thus in the norm $\max(|\Delta B|,|\Delta s|/4)$ the Lipschitz factor is below $0.93$. The late inputs have $B\le0.39$, $s\ge(1-0.39)^2$ and their exact roots are within $O(\delta_i)$ of $y_i$ by (5) and the derivative lower bound. Therefore (4) differs from the contraction by $O(\delta_i)$. Iterating towards the tail gives $(B_i,s_i)=(B,s)+O(\delta_i)$ with the constant solution above, and (2) follows.

## Solving the infinite sequence, not just its leading terms

Use the Banach space of bounded real sequences with sup norm, taking $y=(y_0,y_1,\ldots)$ near the constant $r$ (zero at the endpoint). Set $\delta_0=\delta$, $\delta_i=\delta\prod_{j<i}y_j$, $x_i=\delta_i(1-y_i)$. For each index evaluate the second equation of (3), left minus right divided by $\delta_i$, using the prescribed backwards construction. Denote this sequence by $F(\tau,\delta,y)$.

This is analytic even at $\delta=0$ and zero ratios. To see the removable factors, at index $i$ use the relative times $p_j=\prod_{i\le l<j}y_l$, so each later length is $\delta_i p_j(1-y_j)$. The sum for $w_i$ has a factor $\delta_i^2$, and the deficit vanishes at zero local duration. The backwards affine label flows, written in fixed label order and augmented by a constant coordinate, have matrices $I+O(|\delta_i|\,|p_j|)$ with analytic entries, by the linear flight equations. Their ordered products converge uniformly since $|p_j|\le q^{j-i}$ for some $q<1$ in a complex neighborhood. The same argument after removing one factor $\delta_i$ applies by telescoping products against the identity; the terminal deficit cancels exactly. All bounds are uniform in $i$, and $1-y_i$ is bounded away from zero. Finite relative truncations are analytic bounded-sequence maps (coordinatewise products and shifts, with the cumulative products defining $\delta_i$ uniformly analytic by geometric decay). Uniform convergence on smaller complex neighborhoods proves the assertion.

At zero duration $F_i$ equals
$$
 \frac{k}{3}(1+2y_i-s_{i+1}y_i^2/(1-y_i))-H y_i(1-B_{i+1}).
$$
Here (4) defines the future fractions by convergent series. At the minimum the derivative in $y$ at zero is $-H I$. For $k>0$ it is also invertible: given a bounded right side in the linearized equations, solve each scalar equation for the variation of $y_i$ using the nonzero derivative $-kD/3$ at fixed future inputs. Substituting in (4) gives a backward linear recursion for the variations of $(B_i,s_i)$ whose matrix is precisely the return derivative bounded above by $0.93$, plus a bounded forcing. Its unique bounded solution is obtained by the geometric series. Recovering the variations of $y_i$ gives a bounded inverse: the recovered fraction variations really are the derivatives of (4) because for fixed ratio variations that recursion itself has unique bounded solution (diagonal factors $-r,r^2$).

The analytic implicit function theorem gives a unique nearby sequence depending analytically on $(\tau,\delta)$. Shifting it gives the same solution at the next remaining time by uniqueness. All actual accumulations enter the uniqueness neighborhood by the ratio estimates. At the minimum, setting all ratios to zero in (3) gives $F_0=(-k'(\tau))\delta/12+O(\delta^2)$: the three linear coefficients in units of $-k'(\tau)$ are $1/2,-1/6,-1/4$. This proves the stated quadratic law. Positivity of the ratios on the physical side follows by continuity for $k>0$; near the endpoint the initial ratio at $\delta=0$ is nonnegative and its $\delta$ derivative is strictly positive, and the shift property applies at every index.

Thus the time partition is genuine. All $w_i>0$ by the positive integrands in (3) on this left neighborhood. The gap vanishes at the prescribed return with positive derivative $2w_{i+1}$. As in PCR-3684 §4.1 the squared gap divided by elapsed flight time $l$ has second derivative $-2\int_0^1 z^2 k(t_i+zl)\,dz<0$, so it increases to its zero and no earlier contact intervenes. The two labels recover the physical spin and tangential speed, and the normal component is $R'-w_i/R$. This verifies first contacts under the original elastic rule.

## Pullback to the given ensemble

The analytic parametrization in the reduced post-impact coordinates $(t,b_a,b_d,w)$ is locally embedded even up to zero duration: $t=\tau-\delta$ and
$$
 D_a+D_d=(2k-H)\delta+O(\delta^2)
$$
by the integrated deficit identity. These two observables give independent coordinates by (1). Thus in each sufficiently small chart membership is given by analytic equalities and interval restrictions on the recovered parameters. Use countably many charts, shrinking to the physical side. For each fixed finite impact index, the regular first-contact map from launch angle is locally analytic by transversality and strict interior gaps, as in PCR-3684 §3. Its preimage of each chart's physical sheet is locally a union of intervals and isolated points by one-variable analyticity (identically zero equations are allowed). Countable covers of the regular angle domains and the union over indices give the assertion, since every accumulation in (1) eventually enters such a chart and every physical sheet member accumulates. This argument uses the given angular parameter, not ambient phase volume or collision-count sampling.
