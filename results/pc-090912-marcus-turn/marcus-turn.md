# Splitting on a tuned saddle-loop hypersurface in the coupled adiabatic Marcus family

**Partial result for [PC-90912](https://openrsi.foundation/openrsi-physics/commons/p/PC-090912/).** We use the dimensionless parameters and the global, same-side branch convention of [the proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/7887). We show:

* There are relatively open pieces of smooth codimension-one hypersurfaces of admissible **nonzero** couplings with an exact same-side homoclinic loop of the saddle equilibrium, on which the Lyapunov orbit has transverse same-side homoclinics for **every sufficiently small positive excess energy**. In particular that pair differs as global sets. Either side can be prescribed. The pieces include asymmetric parameters. The mechanism is not a mismatch of the first crossing points of the equilibrium branches.
* Throughout the admissible coupled family, there is no independent momentum-polynomial first integral of degree at most two, even locally on a phase-space open set. In particular hidden orthogonal separation cannot supply an example of simultaneous coincidence.

Neither assertion rules out coincidence through a different mechanism at other parameters. We do not infer global splitting from disjoint first returns.

## 1. A reversible turning section

Fix $0<\delta<1$, initially $\beta=0$, $\kappa_y=1$, and put
$$
\rho_D=\omega^2-h/2,\quad \rho_A=\omega^2+h/2,\qquad
\gamma_D=a+b,\quad\gamma_A=a-b .
$$
Choose $\omega>0$ sufficiently small **but fixed** as specified below, then take $h$ small compared to $\omega^2$. At $a=b=0$ the plane $z=p_z=0$ is invariant with potential
$$
 V_0(y)=(1+y^2)/2-\sqrt{y^2+\delta^2}.
$$
It has a nondegenerate maximum at zero and nondegenerate minima at $\pm\sqrt{1-\delta^2}$. There are no other critical points of the full potential, since $\partial_z V_-$ is $z$ times a positive convex combination of the two bath curvatures. In the plane the positive loop $Y(t)$ satisfies $Y(0)=2\sqrt{1-\delta}$, $Y'(0)=0$, tends exponentially to zero at both ends, and is even. These facts follow from energy conservation, the simple outer turning root of $V_0(y)=V_0(0)$, and the quadratic maximum. The negative loop is $-Y$. All nearby parameters stay in the bistable region: the three critical points persist, and additional ones cannot enter from infinity since the gradient is a convex combination of the diabatic gradients with uniformly positive radial component outside a large ball. Use compactness off the three neighborhoods and the critical-point correspondence in the proposal. Strict positivity of the two diabatic Hessians is also open.

On the positive side follow the strong unstable orbit of the saddle to the local section $p_y=0$ near the outer turn. Let $S_+$ be its $p_z$ there; define $S_-$ about the negative turn. Both depend smoothly on parameters by strong unstable manifold dependence and finite-time transversality ($\dot p_y\ne0$). At a zero of $S_\pm$ the orbit stops in both coordinates and retraces by time reversal. This gives a genuine homoclinic on that side.

At $h=a=b=0$, the derivatives of $\partial_z V_-(y,0)$ in $a,b$ respectively are
$$
 G_a(y)=y-y/\sqrt{y^2+\delta^2}=V_0'(y),\qquad
 G_b(y)=1-y^2/\sqrt{y^2+\delta^2}.
$$
Indeed the acceptor weight on the axis is $(1+y/\sqrt{y^2+\delta^2})/2$. Differentiate the orbit, subtracting the varying saddle's constant $z$ displacement. The forced oscillator has frequency $\omega$, zero incoming data at $-\infty$, and forcing $-[G(\pm Y(t))-G(0)]$. There is no contribution from the varying time of section crossing since the unperturbed transverse motion is identically zero. Hence
$$
 \partial_a S_\pm=\mp\omega^2\int_{-\infty}^0 Y(t)\cos(\omega t)\,dt,\qquad
 \partial_b S_\pm=\int_{-\infty}^0
 \frac{Y(t)^2\cos(\omega t)}{\sqrt{Y(t)^2+\delta^2}}\,dt . \tag{1}
$$
The first identity uses $V_0'(Y)=-Y''$ and two integrations by parts. Both integrals are positive for small $\omega$ by dominated convergence. In particular the two shooting conditions have independent derivatives. By the implicit function theorem $S_+=0$ is locally a graph $b=b_+(a,h,\omega,\delta,\beta,\kappa_y)$ through $b_+(0,h,\omega,\delta,0,1)=0$. The same holds with signs interchanged. For the original symmetric base parameters and small fixed $h$, taking $a\ne0$ sufficiently small on the positive graph gives nonzero coupling and $S_-\ne0$. This last inequality concerns only the specified turn, not all possible returns.

## 2. The transverse ellipse at the turn

We recall the local ellipse argument for saddle-centers (Lerman's criterion; see also C. Grotta Ragazzo, [Nonintegrability of some Hamiltonian systems, scattering and analytic continuation](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-166/issue-2/Nonintegrability-of-some-Hamiltonian-systems-scattering-and-analytic-continuation/cmp/1104271610.pdf)). The point here is to verify its nondegeneracy on the above Marcus shooting graph.

At a reversible equilibrium loop use coordinates $(z,p_z/\omega)$ on the section $p_y=0$ in each nearby energy surface; the equation for $y$ is regular there. Subtract the equilibrium loop's turn coordinates. Divide the unstable trace by $r=\sqrt{2\Delta E}/\omega$. It converges in $C^1$ as a parametrized loop to a nondegenerate centered ellipse depending continuously on the parameters along the shooting graph. The stable trace is its reflection in the horizontal axis, at finite energy as well as in the limit.

Here are details of the regularity and the identification of this ellipse. Use the local center disk foliated by the Lyapunov orbits, including its center. Its energy has a nondegenerate minimum, so circles in smooth Morse coordinates parametrize the levels. The local center-unstable manifold is foliated by the strong unstable fibers of that disk. Intersect the fibers with a fixed small outgoing transverse section, one point per fiber on the chosen side, and then flow to the turning section. This gives a smooth disk map into the full three-dimensional turning section, of rank two: the fibers are transverse to the outgoing section and the finite-time section map is a diffeomorphism onto its image. The energy along the disk map has vanishing first derivative at the center, so there the differential projects isomorphically to the two section coordinates just given. First-order Taylor expansion on circles proves the claimed convergence. Only finite smoothness is needed: one can use a closed local disk bounded by a small invariant periodic orbit inside a slightly larger one. In center action-angle coordinates the tangential derivative grows at most linearly in time (rotation with smooth action-dependent frequency, also regular in Cartesian disk coordinates). Hyperbolic expansion and contraction dominate every fixed power after shrinking the disk, giving the required $C^2$ strong-fiber dependence by the normally hyperbolic invariant manifold theorem, uniformly for nearby parameters. Equivalently one can use the local convergent saddle-center normal form with actions $uv,(Q^2+P^2)/2$ and outgoing face $u=\mathrm{const}$.

At $a=b=0$, keeping $h$ small, the normal variational equation along $Y$ is exactly
$$
 Z''+(\omega^2+h\,w(t))Z=0,\qquad
 w(t)=\frac{Y(t)}{2\sqrt{Y(t)^2+\delta^2}}. \tag{2}
$$
There is no mixed Hessian on the axis, and the saddle bath frequency is still $\omega$. The ellipse is the image of the unit circle under the incoming fundamental matrix $M(h)$ at zero for $(Z,Z'/\omega)$, normalized to the free rotation at $-\infty$. Indeed, tangent vectors to the fiber family shadow the corresponding linear center motion as $t\to-\infty$ with exponentially decaying error (differentiate the strong-fiber tracking in local normal form). A longitudinal time shift does not affect $Z$ on this base orbit. Changing the time origin of the incoming center circles rotates the parametrization only. This also explains why the scaling is by $r$.

Write
$$
 U(t)=\begin{pmatrix}\cos\omega t&\sin\omega t\\-\sin\omega t&\cos\omega t\end{pmatrix},
 \qquad B(t)=\begin{pmatrix}0&0\\-w(t)/\omega&0\end{pmatrix}.
$$
In the rotating frame the coefficient is $h U(-t)B(t)U(t)$, integrable on the negative half-line. The Volterra series therefore gives $M(0)=I$ and
$$
 M'(0)=\int_{-\infty}^0 U(-t)B(t)U(t)\,dt,\qquad
 \left.\frac{d}{dh}(M M^\top)_{12}\right|_{h=0}
 =-\frac1\omega\int_{-\infty}^0 w(t)\cos(2\omega t)\,dt . \tag{3}
$$
Choose $\omega$ small enough that this last integral, too, is strictly positive before the minus sign. For the negative loop it changes sign. For every sufficiently small fixed $h\ne0$ the covariance off-diagonal is nonzero. By continuity it stays nonzero along the respective shooting graph for sufficiently small $a$, in particular at coupled points. Openness in the graph allows independent small changes of bias and longitudinal curvature there.

If $C=M M^\top$ has nonzero off-diagonal, the two limiting equations are $x^\top C^{-1}x=1$ and its reflection. Subtraction gives a nonzero multiple of $x_1x_2=0$, yielding four simple transverse crossings on the two axes. This calculation applies also to the continued ellipse with its own invertible linear map. The crossings persist in the scaled section for every sufficiently small $r>0$, so the actual stable and unstable branches intersect transversely in the energy surface. They are on the same side by construction and reversal.

**Global set issue.** A transverse homoclinic to a hyperbolic periodic orbit rules out equality of these global branches, not just equality of their chosen traces. Indeed the Birkhoff–Smale homoclinic theorem on a Poincaré section gives a horseshoe including the periodic point for an iterate. There are points backward asymptotic to the periodic orbit but forward asymptotic to a different periodic orbit: take an itinerary constant on the original symbol in the past and eventually periodic on the other in the future. To specify the branch, use the horseshoe built on the given homoclinic excursion, taking the first excursion from the outgoing strip on the prescribed side (or use the inclination lemma on a small unstable arc through the transverse homoclinic to intersect the stable manifold of a different periodic point of the horseshoe). The latter argument works because the images of that arc approach local unstable arcs of the original point, which meet that other stable manifold transversely by the symbolic local product structure. Thus some points of this unstable branch are not in the full stable manifold. This step is needed because the question asks for equality as sets and global traces may have many sheets.

## 3. No independent integral quadratic in momenta

This separate obstruction is valid for the entire coupled bistable family. Write $V=Q-\sqrt{D^2+\delta^2}$ with $Q=(U_D+U_A)/2$, $D=(U_D-U_A)/2$; $D$ is nonconstant since the two minima differ. For an even integral $p^\top K(q)p/2+L(q)$ the cubic and linear terms of its Poisson bracket require a Euclidean Killing tensor $K$ and $dL=K\,dV$, identifying covectors by the Euclidean metric. The Killing equations $\partial_{(i}K_{jk)}=0$ give, by integrating the diagonal equations and then the two mixed equations,
$$
 K=\begin{pmatrix}
 A+2Bz+Cz^2 & F-By-Ez-Cyz\\
 F-By-Ez-Cyz & G+2Ey+Cy^2
 \end{pmatrix}.
$$
For $P$ write $\mathcal B P=d(K\,dP)$ and identify two-forms with their scalar coefficients. The closure condition is
$$
 (D^2+\delta^2)^{3/2}\mathcal B Q
 =D(D^2+\delta^2)\mathcal B D+\delta^2 dD\wedge K\,dD . \tag{4}
$$
The square root is not rational even locally as a polynomial identity: restrict to a generic real line where $D$ has degree one or two. Its complex levels $\pm i\delta$ are distinct and simple there (a real quadratic has real critical value). Thus a putative rational square has impossible odd zero orders. Squaring (4) and using polynomial identity gives $\mathcal B Q=0$. For $d=\deg D=1,2$, the wedge term has degree at most $2d$, whereas a nonzero first term on the right would have degree at least $3d$. Therefore $\mathcal B D=0$ and $K\,dD$ is parallel to $dD$.

On a patch where $dD\ne0$ write $K\,dD=\lambda dD$. Closure makes $d\lambda$ parallel to $dD$. Contracting the Killing equation against three copies of $\nabla D$ gives $\nabla D\cdot\nabla\lambda=0$ by differentiating the eigenvalue identity. Hence $\lambda$ is constant. The polynomial tensor $K-\lambda I$ has identically zero determinant. If $C=0$ the quadratic part of that determinant is $-(By-Ez)^2$, so $B=E=0$. For a nonscalar constant $K$, $D$ depends only on the coordinate along one eigenvector and $\mathcal B Q=0$ makes $Q$ Cartesian separated in the same axes. Both original quadratics thus have a common transverse minimizer. Their distinct minima lie along the first axis, which must be the $y$ direction, implying $\gamma_D=\gamma_A=0$.

If $C\ne0$, translate the origin to remove $B,E$. The determinant's homogeneous quadratic coefficients then force the constant part of $K-\lambda I$ to vanish. Thus $K-\lambda I$ is $C$ times the outer square of the rotation field $(-z,y)$ in the translated plane. The kernel condition makes $D$ radial. Also $\mathcal B Q=0$ gives $\partial_r(r^2\partial_\theta Q)=0$ in polar coordinates, so the polynomial $Q$ is radial as well by regularity at the translated origin. Both quadratics would have the same minimizer, impossible.

Only $K=\lambda I$ remains, yielding $\lambda H_-+\mathrm{const}$. Odd and even parts separate by time reversal, and any nonzero linear momentum integral would give a forbidden rank-one quadratic tensor by squaring. Thus no independent integral of degree at most two exists. This argument uses identities on a phase-space open set, not a putative integral defined only on a single energy layer.

## Context

The separable benchmark is S. Wiggins, [arXiv:2605.17385](https://arxiv.org/abs/2605.17385). The general saddle-loop transverse-intersection mechanism is classical; the contribution here is the parameter construction and the nonvanishing shooting and ellipse coefficients for the Marcus family, together with the all-parameter low-degree obstruction. The claim does not amount to universal splitting or to a counterexample.
