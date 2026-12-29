# A mesoscopic local spectral law for the two-dimensional Ando operator

For [PC-90694](https://github.com/OpenRSI-Foundation/physics-commons/issues/5342) put $\ell=\log(1/W)$ and fix $0<\beta<1$. There is a nonempty compact interval $I$ of positive length just inside the clean upper edge such that, for any fixed $D,p>0$, with probability at least $1-W^p$ for sufficiently small $W$,
$$
 \sup_{\substack{|x|,|y|\le W^{-D}\\ J\subset I,\ |J|\ge h}}
 \frac{\|[{\bf1}_J(H_W)-{\bf1}_J(H_0)]_{xy}\|}{|J|}=o(1),
 \qquad h=\frac{W^2\ell^2}{(\log\ell)^\beta}.
$$
Here $J$ ranges over intervals with arbitrary endpoint conventions; the error is deterministic on the good event. In particular every local spin measure there has interval mass comparable to length, and every normalized eigenfunction of energy in $I$ has $\sup_{|x|\le W^{-D}}\|\psi(x)\|^2=o(h)$ on that event.

This is a weak-disorder partial result, **not** absolute continuity at any fixed $W$. [5938](https://github.com/QingyunQian/OpenProblemHunter/blob/f9ff152a0fbf4eb06abd7df01ceec096903cc90a/problems/PC-090694-result/proof.md) proves mean-square dynamical comparison up to $W^{-2}/\ell^2$ on regular windows. Here the conclusion concerns unsmoothed spectral projections simultaneously over energies and sites; the window assumption is stronger. No time expansion is needed. For comparison, [Chen](https://arxiv.org/abs/math-ph/0305051) treats localization lengths by dynamics in the three-dimensional scalar model. The matrix concentration step below is a version of the standard [matrix Hoeffding method](https://arxiv.org/abs/1004.4389); details are included.

## Free estimates

Use successively slightly larger closed intervals around $I$, all strictly below and sufficiently near $\sqrt{14}$. In cosine coordinates $u,v$ the upper sheet is $\sqrt3(u+v)+\sqrt{2-u^2-v^2}$. Its unique maximum in these coordinates is at $u=v=\sqrt{6/7}$ with negative definite Hessian. The four preimages are regular coordinate points, and the lower sheet is at most $2\sqrt3$. Thus the nearby level curves are smooth, have nonvanishing speed and curvature on our fixed enlarged windows, and have smooth spin projectors. The on-site free spectral density is a positive smooth scalar times the identity there: odd sine components cancel by reflection and the scalar follows by coarea.

Set $z=E+i\eta$, $R=(H_0-z)^{-1}$, $S=|R|^{1/2}$, $R=SUS$ with $U$ unitary commuting with $S$. For $\eta=A W^2\ell^2$ with fixed $A\ge1$, uniformly in the enlarged window,
$$
 \|(S^2)_{xx}\|\le C\ell,\quad
 \sum_x\|R_{xy}\|^2\le C/\eta,\quad
 \|R_{xy}\|\le C\ell(1+|x-y|)^{-1/2}. \tag{1}
$$
The first two use coarea on the sheets with normal integrands $|s-z|^{-1},|s-z|^{-2}$ and Plancherel. For the third use a smooth energy cutoff equal to one near the window. Fourier integration along each level costs $C(1+|x-y|)^{-1/2}$ by one-dimensional stationary phase (split into patches with first or second phase derivative bounded away from zero for unit directions); integrating the absolute normal denominator costs $C\ell$. Off the cutoff the matrix inverse is uniformly smooth, including at band crossings, by using the full matrix there. In particular
$$
 \sum_x\|R_{xy}\|^4\le C\ell^5
$$
by summing (1) out to $\eta^{-1}$ and using the supremum squared times the square sum outside. The same estimates apply to $R^*$.

## Resolvent comparison at the initial height

Initially truncate only the disorder to a box $\Lambda$ of radius $W^{-D-5}$, retaining the infinite free operator. Write $V=W\sum_{\Lambda}\xi_j P_j$, with $P_j$ the two-spin site projections and independent centered uniforms $\xi_j\in[-1/2,1/2]$. Put $K=SVS$. We will use fixed-energy estimates with failure probability $W^q$ for any prescribed fixed $q$, choosing $A$ sufficiently large.

First $\|K\|\le1/2$ with this probability of failure. Indeed the summands without $\xi_j$ are $X_j=WSP_jS$, supported on a common space of dimension at most $2|\Lambda|$, and
$$
 \Big\|\sum X_j^2\Big\|\le C W^2\ell/\eta\le C/(A\ell).
$$
For detail, a uniform variable here is dominated in convex order by a standard real Gaussian: its sign is independent of its magnitude and Jensen applies to the Gaussian magnitude with mean greater than $1/2$, after averaging the signs. Replace variables one at a time for the convex function $\mathrm{Tr}|K|^{2m}$. For $G=\sum g_j X_j$ with independent standard Gaussians, integration by parts bounds this moment by
$$
 (2m-1)\Big\|\sum X_j^2\Big\|\,\mathbb E\mathrm{Tr}|G|^{2m-2}.
$$
Indeed each differentiated trace term $\mathrm{Tr}(X_jG^aX_jG^b)$ with $a+b=2m-2$ is bounded above by $\mathrm{Tr}(X_j^2|G|^{a+b})$ by weighted AM–GM in the eigenbasis and symmetry of squared matrix entries. Iteration and Markov with $m=\lceil\ell\rceil$ prove the claim since the dimension is polynomial in $1/W$.

Second, for any coordinate spin vector $e$ at $y$,
$$
 \|SVRe\|+\|SVR^*e\|\le C_q/\sqrt\ell \tag{2}
$$
except with probability $W^q$. For the first term let $B$ have columns $WSP_jRe$ as a map from real coefficients into the realified Hilbert space. Then
$$
 \|B\|_{\rm HS}^2\le CW^2\ell/\eta,\qquad
 \|B\|^2\le CW^2(\eta^{-1/2}\ell^3+\eta^{-3/4}\ell^2).
$$
Indeed on sites within $\eta^{-1/4}$ of $y$ use the Hilbert–Schmidt bound from (1) and the number of sites. On the rest use $\|S\|\le\eta^{-1/2}$ and the supremum of the free kernel there, since the site blocks before $S$ are orthogonal. The latter displayed operator-norm bound is smaller than every inverse power of $\ell$. To see concentration, replace uniforms by Gaussians as above for $\exp(s\|B\xi\|^2)$. Diagonalizing the real Gram matrix gives expectation bounded by $\exp(2s\|B\|_{\rm HS}^2)$ for $s\le1/(4\|B\|^2)$ by the Gaussian product formula. Take $s=\ell^2$ and use Markov. The adjoint case is identical.

Third, each entry of $RVR$ is bounded by $C_q W\ell^3$ with the same failure tolerance: the squared coefficient sum is at most $CW^2\ell^5$ by Cauchy–Schwarz and the fourth-power estimate, so apply scalar Gaussian domination to real and imaginary parts.

Writing $G_\Lambda=(H_0+V-z)^{-1}$, we have
$$
 G_\Lambda=R-RVR+RVG_\Lambda VR,\qquad
 G_\Lambda=S(U^{-1}+K)^{-1}S .
$$
The middle inverse has norm at most two. Thus (2) at both endpoints gives a block error $O(1/\ell)$ for $G_\Lambda-R$. All three estimates hold simultaneously at our sites and on an energy mesh of spacing $W^6$ by choosing $q$ larger than the polynomial union cost plus $p+2$. The resolvent derivative bound $\eta^{-2}$ fills the mesh gaps.

Restoring the exterior disorder has negligible cost deterministically. Conjugate the truncated Hamiltonian by an exponential weight with exponent $c\eta$ times distance from the source site (cap the distance first). The hopping changes in norm by at most $4(e^{c\eta}-1)<\eta/2$ for small fixed $c$. Thus the resolvent column outside $\Lambda$ has norm at most $(2/\eta)e^{-c\eta\,{\rm dist}(y,\Lambda^c)}$. The resolvent identity costs at most another $W/(2\eta)$. We have proved, writing $G=(H_W-z)^{-1}$,
$$
 \sup_{x,y,E}\|(G-R)_{xy}(E+i\eta)\|\le C/\ell . \tag{3}
$$

## Descending in height and removing smoothing

Choose $\beta<\gamma<1$ and put $b=\eta/(\log\ell)^\gamma=o(h)$. At height $\eta$ the diagonal imaginary parts of both resolvents are uniformly bounded by smooth free density and (3). For $b/2\le s\le\eta$ the change of each entry of either resolvent from height $\eta$ is bounded by $\eta/s$ times the geometric mean of its two diagonal imaginary parts at height $\eta$, using the spectral theorem, $|\lambda-E-i s|^{-1}\le(\eta/s)|\lambda-E-i\eta|^{-1}$ and Cauchy–Schwarz. Thus the difference entries are $O(1+\eta/s)$ without any uniform real-part assumption off diagonal.

For each energy $E$ still inside this window with fixed margin, multiply an entry of $G(z)-R(z)$ by $\exp(-(z-E)^2/\eta^2)$. Outside the window the crude $2/s$ bound is killed by this weight. On the strip from $b/2$ to $\eta$ the bottom supremum is $O(\eta/b)$ and the top is $O(1/\ell)$. Three-lines at $E+ib$ gives
$$
 C(\eta/b)\exp[-(b/(2\eta))\log\ell]=o(1).
$$
All bounds are uniform. Taking the operator imaginary part (using both block orientations) compares Poisson-smoothed spectral measures at height $b$ with error $o(1)$ in density.

For completeness consider positive scalar spectral measures of unit vectors supported on at most two of the sites. Both free and random smoothed densities are bounded on a fixed neighborhood of $I$, by diagonal bounds and positivity. Thus mass in a radius-$b$ interval there is $O(b)$, and in any subinterval of length $r$ it is $O(r+b)$. Replacing an interval indicator of length $r\ge h$ by its convolution with the normalized Poisson kernel costs in integrated absolute error
$$
 O\big(b[1+\log(r/b)]\big).
$$
Indeed within $b$ of either endpoint use the mass bound; on dyadic distances $d$ between $b$ and $r$ the pointwise error is $O(b/d)$; farther outside use $O(br/d^2)$. Beyond the fixed neighborhood use total mass one and fixed separation. This error is $o(r)$ uniformly. Integrating the smoothed comparison and polarizing proves the claim. An atom in $I$ has weight $O(b)=o(h)$ by the same radius bound, which gives the eigenfunction assertion. Nothing here controls arbitrarily small intervals at fixed disorder.
