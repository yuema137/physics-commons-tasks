# A planar field-line obstruction to anomalous Elsässer energies

Consider the [two-dimensional ideal MHD question](https://github.com/OpenRSI-Foundation/physics-commons/issues/7741), with its tensor convention, zero means, and joint $C^\alpha$ regularity on the closed time interval times the torus. Write $z_\pm=u\pm b$. The obstruction below concerns an additional regularity property achieved in **three** dimensions by [Giardi and Székelyhidi Jr., Theorem 1.2](https://arxiv.org/abs/2609.19506), not an assumption of the question.

**Theorem.** Let $0<\alpha<1/3$, and suppose at each time both $f=u,b$ satisfy
$$
 |f(\Gamma(s))-f(\Gamma(s'))|\le C|s-s'|^\beta,\qquad
 \Gamma'=b(\Gamma),\quad |s-s'|\le1,
 \qquad \alpha<\beta\le\alpha/(1-\alpha)
$$
on regular magnetic lines, uniformly in time and line. Put
$$
 m=\frac{(1+\alpha)\beta}{1+\beta}.
$$
If $2\alpha+m>1$ and for some $0<q\le1$
$$
 \int_0^T\!\int_{\mathbb T^2}|b|^{-q}\,dx\,dt<\infty,\qquad
 3\alpha+q(m-\alpha)\ge1,                                      \tag{1}
$$
then both Elsässer energies are constant, including at the endpoints.

In particular for the equal-exponent longitudinal gain $\beta=\alpha/(1-\alpha)$, one has $m=\alpha+\alpha^2$. For
$$
 (\sqrt{13}-3)/2<\alpha<1/3
$$
even a finite inverse moment of order $(1-3\alpha)/\alpha^2<1$ suffices. Thus a planar example in this range with that longitudinal gain must have divergent inverse moment of this order. This allows magnetic nulls in the rigidity theorem: for example uniformly simple isolated zeros with a uniform linear lower bound and bounded count pose no problem. In contrast the cited three-dimensional theorem allows that gain, a nowhere-zero magnetic field and anomalous energies simultaneously. A nowhere-zero continuous mean-free planar field is already impossible by the magnetic stream function; the inverse-moment formulation matters here.

This is partial progress only. Neither longitudinal gain nor the inverse moment follows here from the hypotheses of the question. The result does not decide general existence. Unlike the isotropic commutator criteria discussed in [the previous submission and review](https://github.com/OpenRSI-Foundation/physics-commons/issues/8474), the improvement below comes from comparing fluxes through two neighboring magnetic graphs in the plane, not from assuming separate better isotropic exponents for the two fields.

## Planar increment estimate

Work at fixed time, suppress time arguments, and let $B=|b(x)|>0$. Use lifted orthonormal coordinates centered at $x$ with first direction $e=b(x)/B$ and second direction $n=e^\perp$. Subscripts denote components in these **fixed** coordinates. For small $r$ we claim for $f=u,b$ that
$$
 \sup_{|y-x|\le r}|f_2(y)-f_2(x)|\le C r^m/B,\qquad
 |\partial_1 f_r(x)|\le C r^{m-1}/B,                         \tag{2}
$$
where $f_r$ is convolution with a fixed smooth unit-mass kernel supported in the radius-$r$ ball, obtained by dilation. Constants are uniform; take the kernel radial for convenience. We have
$$
 \alpha<m\le\alpha+\alpha^2<2\alpha,\quad
 L=r^{(1+\alpha)/(1+\beta)},\quad L^\beta=r^m,\quad r^{1+\alpha}/L=r^m .
$$
If $B\le K r^\alpha$ for a fixed large $K$, the ordinary Hölder bounds suffice since $m\le2\alpha$. Hence assume $B>K r^\alpha$.

Set $\ell=L\min(1,B)$. If $\ell<4r$, ordinary Hölder bounds give (2) since for small $r$ we then have $B<4r/L=4r^{m-\alpha}$. Thus assume $\ell\ge4r$. For each $a\in[-4r,4r]$ follow the magnetic graph $(s,g_a(s))$ from $(0,a)$, $g_a'=b_2/b_1$, for $-\ell\le s\le\ell$. On these graphs
$$
 B/2\le b_1\le 2B,\quad |g_a'|\le C r^\alpha/B,\qquad
 |f(s,g_a(s))-f(0,a)|\le C (|s|/B)^\beta.                    \tag{3}
$$
Indeed, up to the first departure from $|b-b(x)|<B/2$ the magnetic time elapsed is at most $2|s|/B\le 2L<1$ for small $r$. Thus the variation from the starting point is at most $C r^m$, which together with the initial $C r^\alpha$ error closes the bootstrap for large $K$. Graphs exist and are unique there: a local $C^1$ stream function $A$ with $\partial_2 A=b_1$, $\partial_1 A=-b_2$ makes them implicit level curves. Continuation follows from the strict bootstrap and bounded slope. Moreover
$$
 \partial_a g_a(s)=b_1(0,a)/b_1(s,g_a(s))\in[1/4,4].
$$
This follows locally by implicit differentiation and continuation along each compact graph. Hence each vertical cap between $g_0$ and $g_a$ has length at most $16r$. For $|s|\le r$ the family covers $|y_2|\le r$ since slopes are at most $1/2$ for $K$ large.

Set $w=f-f(x)$. On the two graphs $|w|\le C r^\alpha$ by (3), and on the caps the same follows by spatial Hölder continuity and their length bound. Apply the divergence theorem to $w$ on the strip between $g_0$ and $g_a$, $0\le s\le\ell$ (or mollify $w$ first). The difference of the integrals of $w_2-g_i'w_1$ on the graphs $i=a,0$, with measure $ds$, is bounded by $Cr^{1+\alpha}$ from the caps. Dividing by $\ell$, replacing $w_2$ along each graph by its initial value via (3), and estimating the slope terms yields
$$
 |w_2(0,a)|\le C(r^{1+\alpha}/\ell+r^m+r^{2\alpha}/B)
 \le C' r^m/B.
$$
Following the graph to any point of the ball proves the first bound in (2).

For the second bound write the convolution derivative up to sign as $\int w(y)\partial_1 K_r(y)\,dy$ with the kernel centered at $x$. Change variables to $(s,a)$, with Jacobian $J=\partial_a g_a$. Replace $\partial_1 K_r$ by the full graph derivative of $K_r(s,g_a(s))$ minus $g_a'\partial_2 K_r$. The latter contributes at most $Cr^{2\alpha-1}/B$. In the former, subtract $w(0,a)$ from $w(s,g_a(s))J$ since the full derivative integrates to zero along each graph. By (3) and $|J-1|\le C r^m/B$, the resulting factor is bounded by $C(r^m+r^\alpha r^m/B)$. The integrated absolute graph derivative is $O(r^{-1})$ after integrating in $a$ as well. This proves (2).

## Energy balance

Let $z=z_\pm$ and $v=z_\mp$. Spatial mollification and testing by $z_r$ give the time derivative of $\tfrac12\int |z_r|^2$ as the integral of
$$
 D_r=\sum_{i,j}\partial_i(z_r)_j\big[(v_i z_j)_r-(v_r)_i(z_r)_j\big].
$$
Indeed testing the induction equation only against solenoidal fields suffices since its antisymmetric tensor has divergence with zero divergence; the pressure drops out after the Leray projection. Spatial smoothing gives a continuous time derivative after projection, and the resolved transport integrates to zero.

Evaluate this scalar contraction at each point in the fixed frame used in (2); no derivative of the frame occurs. The $i=1$ terms gain from the derivative estimate, and the $i=2$ terms from the normal increment in the covariance (write both factors as increments from the center and subtract the product of their averages). Thus
$$
 |D_r|\le C r^{3\alpha-1}\min(1,r^{m-\alpha}/B),
$$
using also the ordinary Hölder bound. Under (1) this is dominated almost everywhere by $C B^{-q}$ since $\min(1,h)\le h^q$. As $2\alpha+m>1$, it tends to zero wherever $B>0$. Dominated convergence in space-time and uniform convergence of the mollified fields therefore give conservation between any two times.
