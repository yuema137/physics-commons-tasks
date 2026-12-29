# A uniform enclosure and event-horizon area floor for initially trapped data

**Partial result for [PC-90843](https://github.com/OpenRSI-Foundation/physics-commons/issues/6873).** Write $\Sigma$ for the data slice. Suppose a closed future-trapped surface lies in $\Sigma$. For **each** partial future null infinity $\mathcal I$ in the question put
$$
H=\partial I^-(\mathcal I)\cap\mathcal M,\qquad S_0=H\cap\Sigma ,
$$
using the conformal completion for the past. Then for some $a=a(B_0,B_1)>0$,
$$
\mathcal H^2_g(S_0)\ge a,\qquad
\operatorname{Area}(H\cap\Sigma')\ge a
$$
for any achronal $C^2$ spacelike hypersurface $\Sigma'$ with
$S_0\subset J^-(H\cap\Sigma')$. In particular one can take any later spacelike Cauchy slice. Neither completeness of $\mathcal I$ in Bondi time nor completeness of the horizon generators is assumed.

The distinction between this and the area of the trapped surface itself matters. Haoyu Sun's [submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/8425) discussed the initial-surface bound and a conditional reduction. The [review comment](https://github.com/OpenRSI-Foundation/physics-commons/issues/8425#issuecomment-8089918282) identified the invalid inference from enclosure to area ordering and suggested a minimum enclosure. I implement that suggestion by a perimeter variation argument and check the partial-infinity hypothesis of the horizon theorem. I do not assume that a future horizon cut has more area than the trapped surface.

## 1. Perimeter of every enclosure

On all of $\mathbb R^3$ there are constants $c,C>0$ depending only on $B_0,B_1$ with
$$
c\delta\le g\le C\delta,\qquad |\partial g|_\delta+|k|_\delta\le C .
$$
Indeed outside the ball the Kerr-Schild formulas have uniformly bounded coefficients and first metric derivatives: after scaling a point of radius $r$ to the unit sphere the dimensionless parameters are $M/r,|a_{\rm Kerr}|/r\le1/10$, a compact regular range including zero, with an extra $1/r$ for derivatives and second fundamental form. The spatial metric is Euclidean plus a positive semidefinite term.

Take a connected component $T$ of the trapped surface and let $O$ be its bounded inside by separation in $\mathbb R^3$. The two strict signs $\operatorname{tr}_T k\pm H_T<0$ imply $|H_T|\le K$ with $K=K(c,C)$, using trace mean curvature. I claim
$$
P_g(G)\ge a(c,C,K)>0
$$
for every bounded finite-perimeter set $G$ containing $O$ up to null sets. Nothing about a uniform normal injectivity radius of $T$, its genus or the volume of $O$ is required.

Minimize full perimeter among $O\subset E\subset B_L(0)$ up to null sets, with $L$ sufficiently large to contain $G$ and the Euclidean ball of radius 4 about a point of $O$. Existence follows by BV compactness and lower semicontinuity; extend by zero outside the box. Let $\mu$ be the perimeter measure of the minimizer. For every smooth vector field $X$ supported strictly inside the box,
$$
\left|\int \operatorname{div}_{T_x\partial^*E}^g X\,d\mu\right|
\le (K+1)\int |X|_g\,d\mu . \tag{1}
$$
Here and below we use the standard BV structure, Gauss-Green, perimeter submodularity and area formulas (e.g. Maggi, *Sets of Finite Perimeter and Geometric Variational Problems*, Chapters 12, 15-17; smooth metric weights enter by the area formula).

Indeed put $F=\Phi_t(E)$ for the flow of $X$. Minimality against $F\cup O$ gives
$$
P_g(E)-P_g(F)\le P_g(O)-P_g(F\cap O)
\le (K+1)\operatorname{Vol}_g(O\setminus F).
$$
For the second inequality calibrate $O$ by its outward signed-distance gradient in a tubular collar, smoothly cut off farther away with norm at most one. Its divergence is at most $K+1$ on a sufficiently narrow collar, since it equals the outward mean curvature on $T$. For small enough $|t|$ the lost part lies there because $F$ contains $\Phi_t(O)$. The collar and allowed time may depend on $T$. Finally
$$
\operatorname{Vol}_g(O\setminus F)\le\operatorname{Vol}_g(E\triangle F)
\le |t|\,(1+o(1))\int |X|_g\,d\mu .
$$
For the last bound integrate the derivative of $\int_{\Phi_s E}\psi\,dV_g$ for smooth $|\psi|\le1$: it is the boundary flux of $\psi X$ by Gauss-Green, and pullback of the boundary integral gives the bound uniformly in $\psi$. Take the supremum. Differentiating perimeter by the tangential area formula for both signs proves (1).

If $E$ fills the radius-2 ball about the chosen point up to null sets, Euclidean isoperimetry and metric comparison already give a fixed positive bound. Otherwise that ball has positive perimeter measure inside it (the indicator is not constant there). Take a reduced-boundary point $p$ there of unit surface density. Make a linear coordinate change centered at $p$ with $g(p)=I$, uniformly controlled in both directions. In these coordinates $g=I+O(r)$, $\Gamma=O(1)$, $r=|x|$, uniformly on a fixed small ball within the box.

For precision, apply (1) to $X=\phi(r)x$, with $\phi$ nonnegative, nonincreasing, constant near zero and supported in that ball. On any two-plane the tangential divergence is
$$
(2+O(r))\phi+r\phi'\big(|\operatorname{proj}_{\rm Eucl}(x/r)|^2+O(r)\big),
$$
where the projection is onto the plane. Thus
$$
\int (2-C_1r)\phi\,d\mu\le\int (1+C_1r)r(-\phi')\,d\mu .
$$
For $m(s)=\mu(\{r\le s\})$, integrating cutoffs $\phi(r)=\int_r^\infty\psi(s)\,ds$ with arbitrary nonnegative smooth $\psi$ supported away from zero in this range gives
$(2-C_1s)m(s)\,ds\le (1+C_1s)s\,dm(s)$ as measures. Hence $e^{3C_1s}m(s)/s^2$ is nondecreasing there. Its limit at zero is $\pi$ by the choice of $p$. Evaluation at a fixed small radius proves the claim since $P_g(G)\ge P_g(E)$. This proof works on any such controlled slice, independently of how it was obtained.

## 2. Causal control at the early end

I use Chrusciel, Delay, Galloway and Howard ([CDGH, *Regularity of Horizons and the Area Theorem*](https://arxiv.org/abs/gr-qc/0001003)), Definition 4.3, Remark 4.5, Proposition 4.8 and Theorem 1.1(a). In particular a claim that a boundary point on infinity is joined to a compact source by a generator needs justification.

For every compact physical set $C_0$, $I^+(C_0)$ misses all sufficiently early cuts. Here are details of the spatial-infinity avoidance used in this assertion. Use a Cauchy temporal function with $\Sigma$ at time zero. The causal past on $\Sigma$ of the part of $C_0$ at nonnegative time, and the causal future on $\Sigma$ of the part at nonpositive time, are compact by global hyperbolicity. Thus for $L$ large $C_0$ misses the future domain of dependence of $\{|x|>L\}\subset\Sigma$, and no future curve from $C_0$ can enter that domain: before $\Sigma$ it would have to cross the exterior on $\Sigma$, and after $\Sigma$ use past closure of the domain relative to the future of $\Sigma$.

For each such $L$ a physical collar of every sufficiently early point of $\mathcal I$ lies in that domain. To see the exterior comparison explicitly use Kerr Boyer-Lindquist radius $r$, $dr_*/dr=(r^2+a_{\rm Kerr}^2)/\Delta$, $\Delta=r^2-2Mr+a_{\rm Kerr}^2$. On a large-radius end
$$
U=t_{BL}-r_*-1/r
$$
is increasing on future causal curves: multiplying its inverse-metric squared gradient by $r^2+a_{\rm Kerr}^2\cos^2\theta$ gives
$a_{\rm Kerr}^2\sin^2\theta-2(r^2+a_{\rm Kerr}^2)/r^2+\Delta/r^4<0$.
On the initial Kerr-Schild slice $t_{BL}=r-r_*+\mathrm{const}$, so $U\to-\infty$ there. At a fixed large inner radius $r_0>L+1$ above that slice, $U$ is bounded below by its value on the slice. Consequently points above the slice with $r>r_0$ and $U$ below this value have all past causal curves down to the slice staying outside $r_0$ (the regular Kerr-Schild time is temporal there; on a finite time strip coordinate speeds are bounded). Domain-of-dependence uniqueness embeds this Kerr region in the development. Its early end is precisely the prescribed Kerr piece, since $U$ limits to the specified retarded time up to translation. This proves avoidance. Also all sufficiently distant initial points can send timelike signals to the early piece: for example follow the outgoing principal null curves with $dt_{BL}/dr=(r^2+a_{\rm Kerr}^2)/\Delta$, $d\varphi/dr=a_{\rm Kerr}/\Delta$, $\theta$ fixed, increasing $dt_{BL}/dr$ by $1/r^2$ to make them timelike with finite retarded delay (timelike also at the conformal endpoint in outgoing coordinates).

If $I^+(C_0)$ meets $\mathcal I$, its trace there has a closure in $\mathcal I$ with a minimum of Bondi time by avoidance and compactness of the angular sphere. Such a minimum is a boundary point by openness and is a past point of the boundary relative to $\mathcal I$, since nonconstant future causal curves in $\mathcal I$ follow generators with increasing time. This is CDGH's H-regularity, with the entire physical spacetime as neighborhood. Moreover $\mathcal I\subset I^+(\Sigma)$ by the early Kerr piece and push-up along its generators. Proposition 4.8 therefore applies with $\Sigma$ Cauchy and, as in its proof, with any compact source in $J^+(\Sigma)$ meeting $I^-(\mathcal I)$. In particular if $T$ were visible, a null generator of $\partial I^+(T)$ from $T$ would reach $\mathcal I$. It has infinite physical affine length by smooth conformal completion, but negative initial expansion in either future normal direction forces a focal point in finite affine length by vacuum Raychaudhuri. Thus $T$ misses $I^-(\mathcal I)$.

## 3. Filling and comparison

The bounded closed set $G=\Sigma\setminus I^-(\mathcal I)$ contains **all** of $O$. Indeed if an interior point could reach $q\in\mathcal I$ timelike, some exterior point of $\Sigma$ could also reach $q$ timelike, using the early portion of the same generator and push-up. Both points would be chronologically before a common physical point $p$ very near $q$ by openness. But $I^-(p)\cap\Sigma$ is path connected: project each timelike path from $\Sigma$ to $p$ back onto $\Sigma$ along a timelike Cauchy flow. The projected paths stay in $I^-(p)$ and end at the same projection. A crossing of $T$ contradicts invisibility.

Now $\partial_\Sigma G\subset S_0$. If its two-dimensional measure is finite, the finite-boundary-measure criterion for BV sets and the reduced-boundary formula give $P_g(G)\le\mathcal H_g^2(S_0)$; if infinite the desired lower bound is immediate. Section 1 applies. CDGH Theorem 1.1(a) applies by physical global hyperbolicity, H-regularity just verified and vacuum null convergence. Their horizon agrees with ours by push-up along the open-ended null generators of $\mathcal I$. It gives the second inequality for the stated ordering, which for later Cauchy slices follows from future inextendibility of the horizon generators in the physical spacetime.

**Scope.** This controls actual ordered event-horizon sections for each partial infinity, not arbitrary apparent horizons. It does not construct a hypersurface to each prescribed Bondi cut or prove a Bondi-Penrose inequality. If each cut's energy dominates $\sqrt{\operatorname{Area}(H\cap\Sigma')/(16\pi)}$ for some such ordered section, the initial-trapping subclass has a uniform remaining fraction at least $\min(1,10\sqrt{a/(16\pi)})$. The main task also allows trapping only in the development, where no corresponding uniform slice bounds have been established here. Neither the full radiation bound nor either disproof milestone follows.
