# Compactness modulo a moving cut for a square-lattice crack

**Claim.** The answer to [the atomistic Griffith-load question](https://github.com/OpenRSI-Foundation/physics-commons/issues/11274) is yes. The argument uses planar Mumford--Shah classification. No symmetry, loading history, local equilibrium branch or restriction on the damage set is imposed.

## 1. Conventions and strategy

Write \(\sigma=1/6,\ K=\sqrt{2/(3\pi)},\ h=K\Im\sqrt z,\ G=K\Re\sqrt z\) (so here the loading is included). Use the principal branch. On the half-integer square lattice write \(t_b=D_bu,\ p_b=D_bh,\ \phi(t)=\sigma(1-e^{-3t^2})\). On integer dual vertices use \(G\); its rotated differences \(P\) are bottom minus top for rightward bonds and right minus left for upward bonds. Thus \(P\) is divergence free and zero across the negative real axis. We use the following facts from [Zhang and Cui, fixed analysis, pp. 5–10](https://github.com/DelicateNorman/griffith-lattice-ground-state/blob/5e84479d54a036f84f3e148d3f08c0c2e6f1ea46/proof.md):

* On fields \(h+v\) with square summable differences of \(v\) off the slit, the continuous relative energy is
\[
 {\cal E}(u)=\sum_b(\phi(t_b)-\phi(p_b)-P_b(t_b-p_b)).
\]
It gives the physical change for compact variations, and compact corrections are dense in energy. The set \(B=\{b:|t_b|>2\}\) differs finitely from the slit.
* Integer horizontal translations preserve the class and the energy (the increment is \(\sigma-\pi K^2/4=0\)). Away from the slit \(p=P+O(r^{-5/2})\) at large radius. On the slit \(\sigma-\phi(p)\) decays exponentially.

We also use the following continuum results. For
\[
 M(v;D)=\tfrac12\int_D|\nabla v|^2+\sigma{\cal H}^1(J_v\cap D)
\]
the planar cracktip \(h\) is an absolute minimizer (Bonnet–David, [Astérisque 274](https://www.numdam.org/item/AST_2001__274__R1_0.pdf)). A locally bounded \(SBV_{\rm loc}\) absolute minimizer on the whole plane, of locally finite energy, is either piecewise constant with zero gradient or the cracktip up to rigid motions, sign and constant. Here we use the De Giorgi–Carriero–Leaci essential closure theorem and [Deangelis, Solution of the Mumford–Shah conjecture, v2, global classification](https://arxiv.org/html/2609.26732v2). An ordinary absolute minimizer requires no separation restriction; for the strong formulation take the reduced closure of the jump set. Bounded competitors suffice locally by clipping to the exterior range, and bounded strong competitors of finite energy on a rectifiable cut are SBV with jump length at most the cut length. The usual normalization \(\int|\nabla v|^2+{\cal H}^1(J_v)\) uses \(v/\sqrt{2\sigma}\); indeed \(K/\sqrt{2\sigma}=\sqrt{2/\pi}\). For SBV compactness, slicing, and the equivalence of weak and strong minimum values we use the standard results in Ambrosio–Fusco–Pallara, *Functions of Bounded Variation and Free Discontinuity Problems*, Chapters 4 and 7.

More explicitly, the classification input is Theorem 3.4 of the cited v2 preprint. In the direction needed for comparison with the cracktip, the strong minimality statement (also [Theorem 1.1 here](https://arxiv.org/html/2610.33900v1)) applies to bounded-on-compacts SBV competitors as follows. Enclose the modification in a disk, leaving an outer collar where the competitor equals the cracktip. Apply [Cortesani–Toader polyhedral density](https://www.sciencedirect.com/science/article/pii/S0362546X98001321) on the disk: convergence in \(L^2\) and of approximate gradients in \(L^2\), with upper limit of closed polyhedral jump lengths at most the original jump length. Cut the approximants back to the cracktip in a fixed subcollar of width \(\delta\), with a smooth cutoff. The gradient error from differentiating the cutoff tends to zero for fixed \(\delta\); the additional closed cut required in the collar has length at most \(\delta\) for concentric disks centered at the cracktip. Take the approximation limit before \(\delta\downarrow0\). This rules out any strict SBV improvement.

The key is **not** to measure mismatch against a fixed row: a long parallel excursion by one row can have two ends and very large symmetric difference. We use the total variation of the height of a reference cut. A signed dual potential estimates the far field without charging for the entire length of such excursions. If our optimized scale diverges, rescaling by that scale gives a continuum absolute minimizer with no energy lost on compact sets. Recovering a new discrete cut from this limit will contradict the definition of the scale.

All constants denoted by \(C,c\) below are positive and independent of the field and scale; they may change. Use the maximum norm for squares and comparability estimates. A column means a half-integer abscissa \(x\).

## 2. The scale

Choose an integer origin in **both** coordinates. After the horizontal translation (which preserves relative energy), use the new vertical coordinate as a relabeling: the physical reference is now \(h_m(x,y)=h(x,y-m)\) for an integer \(m\), not necessarily zero. Its conjugate is \(G_m\). The symbols \(h,G,p,P\) without subscript continue to refer to the centered comparison fields. For each \(x<0\) choose an integer \(a_x\), equal to \(m\) eventually to the left. The designated set \(A\) has just the upward bond at height \(a_x\) in each such column. Extend the height by zero for \(x>0\); count its full total variation \(V\), including the last step to zero, so \(|m|\le\sup|a|\le V\).

Use the following vector of sampled strains \(q^a\). Start with the midpoint gradient of \(h\) on each bond in its direction, using zero for the vertical derivative on the negative axis. For a rightward bond starting at \((x,y)\) with \(x<0\) multiply by \({\rm sign}(y-a_x){\rm sign}(y)\). Values at a bounded number of edges near zero may be set to zero. Thus \(|q^a|\le C(1+r)^{-1/2}\). Below, the unmodified sampling is \(q^0\). In particular away from the origin \(q^0-P=O(r^{-5/2})\), including on the slit.

Minimize, to within one, over origins and heights the number
\[
 V+\#(A\triangle B)+E,\qquad E=\sum_{b\notin B}|t_b-q^a_b|^2 .
\]
This is finite for each admissible field. Let \(R\) be one plus the ceiling of the chosen value. Thus \(R\) is within three of the infimum. Write \(E(D)\) for the corresponding partial sum. In the chosen coordinates all three costs are at most \(R\).

Take a minimizing sequence for \({\cal E}\), allowing provisionally infimum \(-\infty\), with energies at most 1. We will show \(R\) stays bounded. First we record why this suffices. With \(R\) bounded, pass to a subsequence so the heights and bond indicators stabilize locally. The limiting height has finite integer variation and hence is eventually constant on the left. There are only finitely many mismatches in the limit. Pass also to extended limits of all stretches. Infinite limiting stretches can occur only on the limiting bad set. In fact **each fixed** designated bond sufficiently far left with no nearby mismatch still needs a finite bypass; the following argument treats all fixed bonds together.

In the graph with the limiting bad bonds removed there is one infinite component and only finitely many vertices outside it: beyond a large box it is the square lattice cut along one horizontal ray. Thus the graph of finite limiting stretches also has one infinite component and at most finitely many vertices outside it. Any infinite stretch has endpoints in distinct components by telescoping. For a finite component, every boundary stretch tends to infinity in modulus. Translating all its values by a constant to match across one boundary edge saves asymptotically at least \(\sigma\), since the other boundary terms are already saturated. To justify using near-minimality even if the infimum were \(-\infty\), first note that bounded \(R\) bounds the energies below: the exterior estimate in Sections 3–5 below applies with any sufficiently large multiple of a bound for \(R\), and the interior and its boundary work are bounded below there (use a clean contour as in Section 5). Thus the infimum is finite in this case. The translation is then impossible. Taking a common additive normalization gives local convergence to a real field. Every compact variation has nonnegative change by passage to the limit in a finite sum. Translate vertically to return the eventual ray to height zero. Off it, Fatou's lemma gives the required square summability: away from a finite set the sign-corrected samples for constant height differ from the vertically translated gradient by \(O((1+r)^{-3/2})\), using the smooth one-sided continuation. This proves the claim once divergence of \(R\) is excluded.

## 3. Dual cut construction

Here and below estimates on an exterior of size \(S\gg R\) concern bonds **not internal** to the square of primal sites \(|z|_\infty<S\), where \(S\) is an integer. A dual edge for such a bond is on or outside the boundary of the integer square of radius \(S\). Internal dual edges are the other ones. Exterior sums use exhaustion by internal bonds of larger concentric squares. We construct a real potential \(F\) on the dual lattice with rotated differences \(Q\). For \(S\ge C_0R\) we require
\[
\begin{split}
 &Q=0\text{ on exterior }A\cup B,\qquad |Q_b|\le C r^{-1/2},\\
 &\sum_{\rm ext}|Q-q^a|^2+
 \sum_{\rm ext}(Q^2-P^2)\ \le C R^2(1+\log(S/R))/S . \tag{1}
\end{split}
\]
The two sums have **separate upper bounds** of the indicated size. On the boundary we will use a further description of \(F\).

First work outside \(100R\). For \(x<0\) let \(s(x,y)={\rm sign}(y)G(x,y)\), smooth through zero there. On \(|y|\le|x|\) it has derivative bounds \(C_j |x|^{1/2-j}\) for \(j=1,2\). Extend \(a\) as a step function constant on each unit column interval, of total variation at most \(2R\) on the full line. Let \(\bar a(x,y)\) be its average on the interval centered at \(x\) of radius \(w=\max(R,|y|)\). On the left set
\[
 T(x,y)=\chi(y/|x|)\,s(x,\bar a(x,y)),\qquad F_0=|s-T|,
\]
where \(\chi\) is even Lipschitz, one up to \(1/4\), zero from \(1/2\) on. Elsewhere \(F_0=G\). Thus \(T\) is even in \(y\) and \(|T|\le CR/\sqrt r\). On a dyadic shell \(r\asymp d\ge100R\) its nearest-neighbor differences are bounded by
\[
 C R d^{-3/2}+\frac{C}{\sqrt d\,w}|Da|([x-3w,x+3w]).
\]
Indeed changing center or radius by at most one changes an average by at most a constant times local oscillation divided by radius. At fixed \(y\), the sum over \(x\) of the squared local variations is at most \(CwR^2\), by counting intervals containing each jump and using the supremum bound \(2R\). Consequently
\[
 \sum_{\text{shell}}|\Delta T|^2\le C(R^2/d)(1+\log(d/R)).
\]
Here \(\Delta\) denotes edge differences, not a Laplacian. On the symmetric exterior the cross term of \(\Delta s\) and \(\Delta T\) cancels by odd/even symmetry; and absolute value contracts differences. Since \(|\Delta s|=|\Delta G|\) on these edges before subtraction (the zero row is integral), this proves the second bound in (1) for \(F_0\).

For the first bound, on horizontal dual edges near the cut both \(|\Delta_x s|\) and \(|\Delta_x G|\) are at most \(CRd^{-3/2}\) for \(|y|\le 3R\). On vertical dual edges in that band the sign of \(s-T\) at integer endpoints is the sign relative to the smoothed height. Comparing with the sign relative to the starting primal column's height, discrepancies, including possible crossings within an edge, affect at most \(C |Da|([x-12R,x+12R])\) edges at each integer \(x\). Indeed, if the variation is zero the kink is at an integer and causes no crossing error; otherwise the variation is at least one and bounds the range of heights. The resulting \(O(R^2)\) edges cost \(O(R^2/d)\) in squared error. Elsewhere one uses \(\Delta T\) and the midpoint estimate. This proves the first bound for \(F_0\).

We detail a Lipschitz repair to make these approximate boundary values exact. Work on the dual graph outside \(100R\) with length \(r^{-1/2}\) per edge (midpoint radius), except that the at most \(R\) edges crossing \(B\setminus A\) have length zero. Prescribe zero on the set \(D\) of endpoints of dual edges crossing \(A\). Retain \(F_0\) on trusted vertices of radius at least \(200R\), discarding:

1. vertices \(z\) for which some maximum-norm ball about \(z\) of integer radius \(m\ge1\) contains at least \(m/10\) endpoints of zero-length edges (counting multiplicity);
2. vertices near the negative axis, \(x<0,\ |y|\le 4R\), where the ordinary maximum-norm distance to \(D\) is at most \(10 |Da|([x-20R,x+20R])\) and that variation is nonzero.

The first set has \(O(R^2)\) vertices: select disjoint witnessing balls greedily in decreasing radius and cover the rest by their triple dilates; the selected radii sum to \(O(R)\). The second has \(O(R^2)\) vertices as well: at fixed \(x\) with variation \(v>0\), a nearest designated endpoint within \(10v\le10R\) has height in a range of length at most \(v\). Sum \(C v\) over columns. At a retained point near the axis, \(F_0\le C\,{\rm dist}(z,D)/\sqrt r\): compare the smoothed height with a nearest designated height if the distance is \(\le 3R\), otherwise use \(|T|\le CR/\sqrt r\) and \(G\le C|y|/\sqrt r\) on the left. The same bound holds elsewhere by distance from the ray.

These prescriptions are uniformly Lipschitz in the path metric. Indeed from a trusted point of radius \(r\), to reach ordinary distance \(n\le r/2\) a simple path up to first exit pays at least \(c n/\sqrt r\) by test 1. Use the local difference bound \(C/\sqrt r\) for \(F_0\) or the distance estimate to \(D\). For larger separations use the same argument from the larger-radius trusted endpoint if both are trusted; if only one is trusted its value is \(O(\sqrt r)\). For comparable radii and separation comparable to the larger radius one may take a fixed fraction of that radius in the exit test. Extend by the infimum of prescribed values plus a sufficiently large constant times distance, and fill the interior arbitrarily. The extension is constant on zero-length edges. Outside \(C_0R\) each altered vertex differs from \(F_0\) by \(O(R/\sqrt r)\): within \(CR\) there is a trusted vertex by the cardinality bound, with a path of ordinary length \(O(R)\). Only \(O(R^2)\) vertices there are altered. This changes both shell estimates by \(O(R^2/d)\). Summing symmetric shells gives (1); the linear cross term is canceled before taking limits.

## 4. Paying for holes

For \(j=-x\) a positive half-integer much larger than \(R\), write \(E_x\) for the error on good vertical bonds in that column. Fix a sufficiently small absolute \(\eta>0\). If \(E_x\le c_0/\eta\), where \(c_0>0\) is sufficiently small independently of \(\eta\), the following holds for \(j/R\) sufficiently large depending on \(\eta\):

* There is a bad vertical bond at height \(|y|\le \eta j/2+2\).
* If there is only one bad vertical bond in the column, its signed upward jump is at least \(c\sqrt j\).

To see this use integer \(k\) between \(\eta j/4\) and \(\eta j/2\). From \((-j,k+1/2)\) go left \(k\) steps, around the long part of the square of radius \(j+k\) via its top, right and bottom to the reflected height, and back to the original column. These middle routes are edge-disjoint: the short connectors have distinct heights, well inside the top and bottom levels; perpendicular crossings are harmless. They miss \(A\), and at most \(R\) meet other bad bonds. On some remaining route the squared error is \(\le CR/(\eta j)\). Here \(q^a=q^0\) and summing the midpoint errors costs \(O(j^{-3/2})\). Thus the upper endpoint minus the lower is at least \(2K\sqrt j-C\sqrt{R/\eta}-O(j^{-3/2})\). The good part of the vertical segment between them contributes at most \(C\eta\sqrt j+C\sqrt{c_0 j}\). Choosing \(c_0,\eta\) small proves both assertions, also if the vertical energy test uses only the segment \(|y|\le\eta j\).

On the exterior of the square of radius \(S\) define \(N_S\) to count **all** bad bonds there except for one per negative column \(j>S\) containing at least one bad bond. All vertical bonds in those columns are exterior. Write \(E_S=E({\rm ext})\). With \(S/R\) sufficiently large,
\[
 \sum_{\rm ext}\big(\phi(t)-Qt-\phi(p)+Pp\big)
 \ \ge\ c(E_S+N_S)- C R^2(1+\log(S/R))/S-C. \tag{2}
\]
Indeed for \(|t|\le2\) and \(Q\) small, Taylor expansion near zero and positivity away from zero give
\[
 \phi(t)-Qt\ge -Q^2/2-3Q^4/4+c|t-Q|^2-C|Q|^6 .
\]
For example on \([-1/4,1/4]\) expand about \(Q\) using uniform convexity and absorb the \(O(Q^3)(t-Q)\) term; use compactness on the rest. For bad bonds \(Q=0\) and one keeps the exact cost. The reference is \(-P^2/2-3P^4/4+O(r^{-3})\) plus \(\sigma\) on the centered slit up to exponential error. Use (1) and \(|\,|q^a|-|P|\,|=O(r^{-5/2})\) to pay the quartic difference by Cauchy–Schwarz against \(Cr^{-3/2}\). This leaves \(cE_S\) and the surface difference. In columns with two or more bad bonds their cost minus \(\sigma\) pays at least \(\sigma/2\) per extra. In single-bond columns satisfying the test, the deficit is exponentially summable. Empty columns and failing single columns cost at most \(\sigma \eta E_S/c_0\) in total. Fix \(\eta\) small enough to absorb this. All other bad bonds pay at least \(\phi(2)\). Infinite slit subtractions here are paired columnwise; eventually both cuts have one bond per column. This proves (2).

## 5. Comparison on a clean square

Let \(\partial_s\) be the primal circuit of radius \(s=S-1/2\). Choose \(S/R\) large such that:

1. the only bad circuit edge is the designated one on the left, at \(a=a_{-s}\);
2. \(E(\partial_s)\le\epsilon R/S\);
3. at most \(C R^2/S\) dual boundary vertices of radius \(S\) are altered in the Lipschitz repair.

For any integer \(k\) sufficiently large we can find such a square in
\[
 2^k R\le S\le 2^{2k}R,\qquad \epsilon=C/k.
\]
Indeed choose one dyadic band where the total circuit error is \(\le R/k\), use averaging for conditions 2 and 3, and exclude at most \(R\) circuits by condition 1. One can take disjoint ranges by using \(k=3^m\). In particular the bounded-scale assertion in Section 2 follows already from (2): summing by parts as below, the boundary pairing only sees good differences, of bounded total variation for bounded \(S\), and the raw internal energy is nonnegative.

For a circuit oriented counterclockwise let \(\delta u\) denote its oriented increments and \(z_b\) the outer dual endpoint of the crossing edge. Cancellation of interior terms gives
\[
 \sum_{\rm int} Q_b t_b=\sum_{\partial_s}F(z_b)\delta u .
\]
The bad edge has coefficient zero. We justify the change from the physical reference at height \(m\) to the centered subtraction. On internal squares of radius \(N\to\infty\) for **one fixed field**, the raw sums for \(h_m,h\) differ by \(o(1)\): vertical reindexing exchanges fixed-width top and bottom strips, paired by reflection with per-edge error \(O_m(N^{-2})\). The same holds for the internal sums of \(P_mDh_m\) and \(PDh\). Further,
\[
 \sum_{\rm int(N)}(Q-P_m)t=\sum_{\partial_{N-1/2}}(F-G_m)\delta u\longrightarrow0.
\]
Indeed on the far circuit the sole crossing at height \(m\) has both weights zero, and \(|F-G_m|\le C_R/\sqrt N\). The contribution of \(u-h_m\) tends to zero by square summability off that crossing. For the remaining regular increments of \(h_m\), replace them by the regular tangential derivative of \(h\) at the edge midpoints (vertical derivative taken as zero on the slit), at cost \(O_R(1/N)\) in the pairing. This derivative is even under reflection of the oriented circuit. Outside \(|y|\le 3R\) on the left side, \(F-G_m\) is odd up to \(O_R(N^{-3/2})\) by Taylor expansion and evenness of \(T\); the repair is finitely supported. The exceptional band costs \(O_R(1/N)\). Thus the stated limit holds. This is a work calculation, not vertical translation invariance of the admissible class. Splitting the resulting exhaustion into internal and exterior sums, (2) yields
\[
 {\cal E}(u)\ge
 \sum_{\rm int}(\phi(t)-\phi(p))
 -\sum_{\partial_s}(F\delta u-G\delta h)
 +c(E_S+N_S)-C R^2(1+\log(S/R))/S-C . \tag{3}
\]

Suppose now \(R\to\infty\). In coordinates rescaled by \(R\), divide values by \(\sqrt R\) and energies by \(R\). Pass to subsequences for each fixed \(k\) with \(s/R\to l,\ a/R\to b\), so \(|b|\le1\). Put \(D_l=(-l,l)^2,\ h_b(x,y)=h(x,y-b),\ G_b(x,y)=G(x,y-b)\). The scaled trace is interpolated linearly along the circuit, leaving the one jump at the midpoint of its bad edge and extending constantly on its two half-edges. Up to an additive constant it converges uniformly on the cut-open contour and weakly in \(H^1\) there to a trace \(f\), with
\[
 \|\partial_\tau(f-h_b)\|_2^2\le C(\epsilon/l+1/l^2).
 \tag{4}
\]
Here and below varying intervals can be identified by linear scaling on the five pieces separated by corners and jump. For (4) the squared derivative error integral equals the sum of squared discrete errors before scaling. On top, bottom and right the gradient changes under the shift by \(O(R/S^{3/2})\); on the left the tangential derivative is a vertical derivative, continuous through the slit with the same Lipschitz bound on its change. Midpoint sampling and the two missing half-edges have vanishing error in the limit. Even the weaker \(1/l^2\) term in (4) is sufficient.

We give the boundary work estimate explicitly, because a first-order error in the height shift would not be negligible. Relative to \(G\), on the scaled boundary the unmodified \(F_0\) differs by at most \(C/\sqrt l\); outside the left band \(|y|\le 3\) this difference is odd under \(y\mapsto-y\), by evenness of \(T\). The repair changes values by at most \(C/\sqrt l\) on a rescaled length \(O(1/l)\). These bounds apply to the piecewise constant weights on trace intervals up to an error tending uniformly to zero from the half-grid offsets. Consequently
\[
 \limsup\left| R^{-1}\sum_{\partial_s}F\delta u-
             \int_{\partial D_l}G_b\,\partial_\tau f\right|
 \le C\left(l^{-1}+\sqrt{\epsilon/l+1/l^2}\right).
 \tag{5}
\]
In fact the \(L^2\) norm of the weight difference is \(O(1)\), so use (4) on the residual trace. On the derivative of \(h_b\), replace it by the ordinary tangential derivative of \(h\) off its jump at cost \(O(1/l)\) by the same derivative comparison. This derivative is even under reflection of the oriented circuit. Outside the left band, \(G_b-G\) is odd up to \(O(l^{-3/2})\) by Taylor expansion. The band and repaired portion contribute \(O(1/l)\), using \(|\partial_\tau h|\le C/\sqrt l\). The omitted jump contributes nothing since the dual weights vanish there. The reference pairing converges to \(\int_{\partial D_l}G\partial_\tau h=\int_{D_l}|\nabla h|^2\); the latter follows by integration by parts, with zero flux on the cut. Likewise \(\int G_b\partial_\tau h_b=\int_{D_l}|\nabla h_b|^2\). These two bulk integrals differ by \(O(1/l)\), by translating the square and pairing top and bottom strips using evenness of \(K^2/(4|z|)\). Both reference surface lengths are \(l\).

The reference raw internal energy divided by \(R\) converges to \(M(h;D_l)\): count slit bonds directly and use Riemann sums off the cut, with the contribution of radius \(\rho R\) bounded by \(C(\rho+1/R)\). Combining (3)–(5) and \({\cal E}(u)\le1\) gives
\[
 \limsup R^{-1}\big(\sum_{\rm int}\phi(t)+c(E_S+N_S)\big)
 \le M(h_b;D_l)+\int_{\partial D_l}G_b\partial_\tau(f-h_b)+o_k(1).
 \tag{6}
\]
Here \(o_k(1)\) tends to zero as \(k\to\infty\), uniformly in the selected limiting radii. The trace on the right has a useful continuation: subtract a constant \(c_f\) from \(f-h_b\) to give it zero mean on the cut-open boundary and extend this difference by radial linear cutoff on the square annulus homothetic about \((0,b)\) between factors 1 and 2. Add \(h_b+c_f\) there and beyond. Denote the result outside \(D_l\) by \(W\). There is no additional cut besides the straight ray. By the one-dimensional Poincare inequality on the opened perimeter and the uniformly controlled rescaled annular coordinates, the added Dirichlet integral of the difference is at most \(Cl\|\partial_\tau(f-h_b)\|_2^2=o_k(1)\). The cross integral is exactly
\(-\int_{\partial D_l}G_b\partial_\tau(f-h_b)\) by Green's formula, since \(G_b=0\) at the cut and \(h_b\) has Neumann data there. Thus the **exterior** energy increment relative to \(h_b\) is bounded above by minus the work term in (6) plus \(o_k(1)\).

## 6. Compactness, with no loss of scaled energy

We spell out the limit argument. Use a diagonal subsequence for the chosen increasing clean squares. On each fixed compact rescaled square the unmodified raw energies divided by \(R\) are bounded: there are \(O(R)\) bad bonds there, and the sum of \(t^2\) on good ones is \(O(R)\) by the definition of \(E\) and the pointwise bound on \(q^a\). Constants here may depend on the compact square. Use a single additive normalization at one site on the smallest selected circuit. The scaled values on each fixed selected circuit are bounded uniformly in the sequence. Indeed along each opened contour the variation is bounded after scaling, and any two successive circuits can be joined along a positive horizontal row at height between \(2R\) and the smaller radius, on the right side. Among these rows all but at most \(R\) avoid bad horizontal edges; choose one with bounded sum of squared increments by averaging, and use Cauchy–Schwarz.

For compactness only, clip the scaled values inside each selected contour to \([-M_k,M_k]\), with increasing finite bounds covering its boundary values and all earlier ones. Equivalently at each site take the smallest applicable bound. The contours themselves are unchanged. Every bond contracts or is unchanged, since a bond crossing into a smaller box touches its boundary. This operation is only used on the approximating functions, **not** to change the scale or the exterior estimate.

Let \(\mu\) be a local weak limit of the *original* energy measures \(\sum \phi(t_b)\delta_{z_b' /R}/R\) with \(z_b'\) bond midpoints. The clipped functions, represented as piecewise constants on cells of side \(1/R\), converge in \(L^1_{\rm loc}\) along a subsequence to a locally bounded SBV function \(U\). The following more precise lower bounds hold:

* For each fixed \(T\ge2\), the directional counts of bonds \(|t|>T\), divided by \(R\), have limiting measures at least \(|\nu_i|{\cal H}^1\lfloor J_U\) in direction \(i\), where \(\nu\) is a jump normal.
* For fixed \(0<\delta<1\), the fields of scaled original gradients \(\sqrt R\,t_b\,1_{|t_b|\le\delta}\) in each direction have bounded local \(L^2\) norms. For **clipped** differences on those same bonds the weak limit is \(\nabla U\). The squares of the original fields therefore dominate the squares of the limit in the measure lower bound.

Here are details. Triangulate primal cells on squares of four sites whose four sides satisfy \(|t|\le\delta\); on the other \(O_\delta(R)\) squares use quadrant constants from the four corners. The jump length on this exceptional area including its boundary is bounded, and the affine gradient has bounded \(L^2\) norm. The resulting functions differ in local \(L^1\) from the cell constants by \(o(1)\), by the gradient bound and vanishing exceptional area. SBV compactness gives the assertion and weak gradient convergence. On good squares the integral of a directional derivative is the average of the two parallel edge slopes times area. For smooth compact tests replacing the test by its cell value gives \(o(1)\) by Cauchy–Schwarz; omitting good edges adjacent to exceptional squares costs \(o(1)\) by the same inequality. This proves the clipped field assertion. For the directional count, slice the piecewise constant functions into rows parallel to that direction. On each such row interpolate the clipped values linearly on intervals with \(|t|\le T\), leaving each larger edge as a possible jump. Their integrated one-dimensional derivative energy is locally bounded since \(t^2\le C_T\phi(t)\) on these intervals. The interpolants have the same \(L^1\) limit. On almost every slice along a subsequence use the lower limit of jump counts plus \(\lambda>0\) times derivative energy: on a subsequence realizing a finite lower limit, the bounded number of jumps has convergent positions and the limit is \(H^1\) off those positions. Fatou, followed by \(\lambda\downarrow0\), yields the directional bound on rectangles, hence on open sets by localization and SBV slicing. This proof counts original large bonds even if clipped.

Combining the disjoint small and large contributions and sending \(\delta\downarrow0,\ T\uparrow\infty\) gives
\[
 \mu\ \ge\ \tfrac12|\nabla U|^2\,dx+
 \sigma(|\nu_1|+|\nu_2|){\cal H}^1\lfloor J_U
 \ \ge\ M(U;\cdot).
 \tag{7}
\]
There is also a boundary version for the **internal** energies in (6): their lower limit dominates \(M(U;D_l)\) plus the cost of joining \(U\) to \(f\) on \(\partial D_l\), and retains any defect \(\mu-M(U;\cdot)\) on compact subsets strictly inside. To see the boundary cost, slice normally to each open side away from the corners and boundary jump. Extend the slice constantly beyond its last internal value. The end values converge to \(f\) by uniform trace convergence; thus a mismatch counts as a jump by the same one-dimensional argument, with no exterior bond charged. Use disjoint thin side strips, take their inner complements for the bulk bound, then shrink the strips and remove the corner and jump exclusions. This gives the stated lower bound without an assumption of convergence of interior traces.

Apply continuum cracktip minimality to \(U\) inside and \(W\) outside, joined with this possible jump. By (6) and the exterior calculation, for any fixed compact interior region the excess in (7), plus \(c\limsup(E_S+N_S)/R\), is at most \(o_k(1)\). Here one may first select a subsequence realizing the upper limit of the exterior cost; the interior lower bound still holds. Moreover any compact replacement of \(U\) lowering \(M\) by a fixed positive amount would violate the same comparison for large \(k\). Hence
\[
 \mu=M(U;\cdot),\quad U\text{ is an absolute minimizer},\qquad
 \lim_{k\to\infty}\limsup (E_S+N_S)/R=0 . \tag{8}
\]

We record the consequences of equality to avoid assuming convergence of damage sets from convergence of functions alone. On compact continuity regions for \(\mu\), the counts of bad bonds divided by \(R\) converge directionally to the two jump measures above. Indeed the portion \(2<|t|\le T\) has vanishing scaled count for fixed \(T\), by reserving it at cost \(\phi(2)\) in (7) while using an arbitrarily large cutoff for the jump lower bound. Likewise any fixed \(\delta<|t|\le2\) costs a positive amount per edge and has vanishing scaled count. The bad energy thus converges to the full surface measure. On good edges the original scaled gradients (zero on bad edges) converge **strongly** in local \(L^2\) to \(\nabla U\): their squared norms converge by the small-strain expansion and the preceding vanishing intermediate counts. Clipped slopes are sign-preserving contractions, have weak limit \(\nabla U\), and the squared difference from original slopes is bounded by the difference of their squares. This gives the claim.

There is nonzero bulk gradient: on any large right-hand square of side \(d\) at distance comparable to \(d\) in rescaled coordinates, \(\int|\nabla h|^2\) grows linearly in \(d\), whereas the squared error on good edges is at most 1 after scaling and the omitted edges have vanishing area there. By planar classification \(U\) is a cracktip. Its ray must run to the left: outside the band \(|y|\le1\) and in the right half-plane the total limiting jump length away from the designated region is at most 1, by the mismatch count. The sign is positive by the same right-hand bulk comparison for arbitrarily large \(d\). Consequently, for fixed \(p=(p_1,p_2)\) and constant \(c_*\),
\[
 U(z)=h(z-p)+c_* .
\]

## 7. Recovering heights on compact intervals

Weak convergence of the surface measure alone would not control oscillations by one lattice row. We use the displacement opening to control these oscillations. In this section lengths in the description of compact intervals refer to the rescaled variables, but counts and integer heights are unscaled.

Fix a large compact box and a closed interval of abscissas strictly left of \(p_1\), with the corresponding ray segment interior to the box. In a strip of height \(2d\) centered at \(p_2\) above this interval the two limiting face values \(c_*\pm K\sqrt{p_1-x}\) are separated uniformly, also between different columns. For sufficiently small fixed \(d>0\), all but \(o(R)\) columns have the following properties:

* there is a single bad vertical edge in the strip;
* the clipped scaled values between heights \(p_2-d/2\) and \(p_2+d/2\) below that edge are \(<c_*-\beta\), and those above it \(>c_*+\beta\), for some fixed \(\beta>0\); the edge itself is in this middle strip.

Here is the justification. By local \(L^1\) convergence, on all but \(o(R)\) columns the upper and lower quarter strips each have a sample close to the respective limiting values, and likewise for bands at distances \(d/4\) to \(d/2\) from the ray. The sum of squared original good vertical increments in the strip, per column, is bounded by \(C d+o(1)\) outside \(o(R)\) columns: strong \(L^2\) convergence gives convergence in \(L^1\) of the column integrals of the squared fields to those of the smooth one-sided gradients, which are bounded on the strip. Thus the scaled variation along any consecutive good portion there is at most \(C d+o(1)\) by Cauchy–Schwarz. A bad edge is necessary in the middle strip. The total count in the full strip is the interval length times \(R+o(R)\) in the sense \(|I|R+o(R)\), by (8); hence multiple edges affect only \(o(R)\) columns. The same argument for arbitrarily small \(d\), or convergence of the counts outside narrower strips, lets us retain anchors in all but \(o(R)\) columns with heights \(p_2R+o(R)\) uniformly, keeping the fixed separation \(\beta\).

List these anchor columns consecutively. The largest gap \(g_{\max}\) in lattice units is \(o(R)\), including gaps to the interval ends. For two successive anchors separated by \(g\), each of the rows between their integer jump heights has clipped endpoint difference at least \(2\beta\) in scaled units. It contains either a bad horizontal edge on the segment or good original squared increments of sum at least \(4\beta^2R/g\). The horizontal segments counted are edge-disjoint. Since bad horizontal counts are \(o(R)\) and the total good squared energy is \(O(R)\) on the box, the sum of absolute height changes is
\[
 o(R)+\frac{g_{\max}}{4\beta^2R}O(R)=o(R).
\]
Fill gaps by constant continuation and use constant heights at the two ends. This gives a graph with variation \(o(R)\), missing or adding only \(o(R)\) edges in the box along that interval. The argument uses the clipped functions only for detecting separated endpoint values: every horizontal step after clipping is bounded by the original step.

In particular, on a fixed box containing the tip we can take the new origin to be the nearest integer point to \(Rp\), filling a last interval of width \(\delta\) in scaled units by one constant height. Its mismatch is at most \(2\delta R+o(R)\), by surface convergence; send \(\delta\downarrow0\) diagonally. The same convergence shows there are \(o(R)\) other bad edges in the box away from the ray. On the box the good strain error relative to this new origin and height graph is \(o(R)\): the rescaled samples converge strongly in \(L^2\) to \(\nabla h(\cdot-p)\). Indeed the sign correction affects only a shrinking band in rescaled variables, since the heights relative to the new vertical origin are uniformly \(o(R)\). The midpoint rule away from the tip and the integral bound \(C(\rho+1/R)\) on squared samples in a ball of radius \(\rho\) about the new tip prove this convergence.

## 8. Joining the tail and contradiction

Return to a selected square for fixed large \(k\). Call a column \(j>S\) regular if it has exactly one bad vertical edge and \(E_x\le c_0/\eta\). The number of irregular columns is at most
\[
 C(E_S+N_S)
\]
by Section 4, including empty columns. We will retain the actual jump heights of regular columns sufficiently far to the left. Here all heights and coordinates are still expressed in the old frame until the new origin is subtracted.

We claim the sum of the absolute height changes between consecutive regular columns in this tail is \(\le C(E_S+N_S)\). For two such columns, with distances \(j,j+g\) from the vertical axis, \(g\le 1+C(E_S+N_S)\le CR\) (also \(N_S\le R\)). Both jump heights have modulus \(< 3\eta j/4\) for sufficiently large \(k\). In either column, any value above its jump and any value below it within \(|y|\le 2\eta j\) differ, upper minus lower, by at least \(c\sqrt j\). Indeed the jump lower bound in Section 4 loses at most \(C(\eta+\sqrt{c_0})\sqrt j\) on the good segments, still small with the choices there.

On some common row in \(\eta j<y<2\eta j\) the two values differ by \(o_k(1)\sqrt j\): at most \(R\) rows meet a bad horizontal edge, and on one remaining row the squared error on the joining segment is \(\le CR/(\eta j)\). Its reference increments sum in modulus to at most \(Cg/\sqrt j\). The same holds on a common negative row. For each row between the two heights we need a **cross-column** separation. In each column the variation on either single side of its jump within the band is at most \(C(\eta+\sqrt{c_0})\sqrt j\). Comparing to the common upper row and using the separation in the column in which the intermediate row is below the jump gives the desired \(c'\sqrt j\) separation. Thus every intermediate row either meets a bad horizontal bond or costs at least \(c j/g\) in squared error (subtract \(Cg/\sqrt j\) first). These segments are disjoint over all pairs and rows and lie in the exterior. Since \(g/j\le CR/S\), the claim follows. The estimate also covers adjacent columns.

Choose a joining anchor with \(S+R<j<S+2R\), both regular and among the anchors of Section 7. This is possible for large fixed \(k\) followed by large sequence index: the compact argument applies on a slightly larger scaled interval around \([l+1,l+2]\) in distance, and the upper limit of the irregular fraction tends to zero by (8). Up to that anchor use Section 7, then continue along regular columns and fill gaps by the previous height. The height is eventually \(m\), since eventually the actual cut is at \(m\) and the column errors tend to zero. Subtract the new vertical origin for the new height variable. In the old frame all these heights have modulus \(O_p(R)\) by the variation estimate. The cost of the final step to zero in the new frame near the tip is \(o(R)\).

The variation and mismatch of the new graph are bounded by
\[
 o_{R\to\infty;k}(R)+ C(E_S+N_S).
\]
Indeed outside the joining column the irregular columns and their extra edges cost at most this amount, and nonvertical bad edges there are included in \(N_S\). Inside, use a fixed scaled box of radius \(l+4\), larger than the joining distance. The remaining bad bonds beyond its top, bottom or right edge not already counted in tail columns are extra exterior bonds (if their column is in the overlap \(S<j\le S+2R\), the designated height is inside the box; a sole bad edge outside the box there would require a failing column test, or be counted by compact surface convergence on a larger fixed box since Section 4 places a regular jump at \(|y|\le\eta j/2+2\)).

For clarity the good strain error has the same bound with an additional \(C_p R^2/S\). On the core use Section 7 up to the joining distance. Beyond it use \(2E_S\) plus twice the squared change of samples. For \(r>S\) this latter change is \(O_p(Rr^{-3/2})\) pointwise except for horizontal signs between the old and new heights on the far left. This follows by differentiating the smooth one-sided gradient, reflecting the horizontal component in height before comparing magnitudes on the negative side; the vertical component is continuous there. On the right there is no cut, and near the vertical axis at large height both fields are smooth. Beyond the joining distance heights can differ only in irregular columns or where the old graph missed the unique bad bond. There are \(O(R)\) such columns, each with \(O_p(R)\) affected rows costing \(O(1/S)\) apiece. In the part above and below the core with abscissa up to the joining distance, heights are \(O_p(R)\), so no such sign exception occurs. Boundary columns may equivalently be included in either estimate, charging \(O_p(R/S)\) for one column of sign exceptions. Summing the smooth error gives \(O_p(R^2/S)\).

Divide the new total cost by \(R\), take the upper limit along the sequence and then send \(k\to\infty\). By (8) the result is zero, contradicting the lower bound \(1-3/R\) for **every** choice of origin and graph. Thus there is no diverging subsequence. Section 2 now gives an admissible field resisting every finite rearrangement, with all physical bonds included.
