# A necessary infinite-dragging-ratio limit on the vacuum annuli

**Partial result for [PC-90656](https://github.com/OpenRSI-Foundation/physics-commons/issues/5022).** Work in the asymptotically nonrotating stationary rest frame, with time translation of unit norm at infinity. Write the circular metric off the axis as
$$
h-N^2dt^2+F^2(d\varphi-\omega\,dt)^2,\qquad W=NF .
$$
Thus $F$ denotes the circumferential radius **at the running point**, not the radius at the density maximum. Let $m$ be the stationary mass (one in the problem's mass normalization). For any putative sequence with $0<\alpha<1$, on every fixed compact subannulus in the question's rescaled coordinates, uniformly,
$$
\frac{W}{m}=O(1),\qquad
\frac{|J|}{F^2}\longrightarrow0,\qquad
\frac{2J\omega}{m}\longrightarrow1,
$$
and
$$
N\longrightarrow0,\qquad \frac{|\omega|F}{N}\longrightarrow\infty .
$$
In particular the whole compact subannulus must eventually lie in the ergoregion. This excludes families without ergoregions and even a single nonergoregion point remaining at bounded nonzero rescaled radius. It does not exclude the strongly dragged regime. No local flatness of the spacetime, exact distance foliation, kinetic ansatz or velocity bound uniform in the sequence is used.

The context is Liang Yan's formulation and the numerical study of [Ames, Andreasson and Logg](https://arxiv.org/abs/1803.11224), especially their equations (2.5)-(2.9) and Section III. The argument combines a vacuum scalar equation on the punctured limit with the global Brill integral. Merely replacing the Komar mass by the lapse flux on an inner torus would miss the essential term.

## Geometry and normalizations

Here are details on the global facts used in the argument. The stationary and axial fields are denoted by $X,Y$; $F=|Y|$, $\omega=-g(X,Y)/F^2$. Global hyperbolicity excludes closed null orbits as well. Only local circular charts are needed for the differential equations.

The quotient is a half-plane with one regular axis line. To spell out the reduction, $Z=X+\omega Y$ is timelike off the axis. The time field is timelike also on the regular axis: the following local argument is the one behind [Chrusciel and Costa, (5.41)-(5.44)](https://arxiv.org/abs/0806.0016), not an invocation of their global vacuum uniqueness hypotheses. On the timelike fixed surface $X$ is causal by continuity, since $g(X,Y)=O(s^2)$ at normal distance $s$ and $F^2\sim s^2$. A zero of $X$ would have nonzero boost derivative on the fixed surface (otherwise its derivative is just a normal rotation, so subtraction of a multiple of $Y$ gives zero Killing data). A boost gives spacelike values there in some directions, impossible. For a nonzero null value, take a normal geodesic $\gamma$ leaving the axis and an axis-tangent field $T$ extended along it with $g(T,X)=1$, $g(T,Y)=0$ (project a parallel extension off $Y$ and normalize). Circularity gives $d(w/W^2)=0$ for $w=X^\flat\wedge Y^\flat$, immediately in block coordinates. Contracting with $\dot\gamma,T,Y$, using the two zero Killing momenta, gives
$$
(N^2)'=N^2\left(dX^\flat-\frac{g(X,Y)}{F^2}dY^\flat\right)(\dot\gamma,T).
$$
The coefficient stays bounded, precluding zero initial value. Thus the timelike orbits of $Z$ identify the spatial orbit labels with a Cauchy surface: use an invariant Cauchy surface obtained by averaging a Cauchy temporal function over the circle (divergence at either end along causal curves is uniform over the compact group by monotonicity). Each maximal timelike orbit meets it once. The $Z$ flow and the circle span exactly the group orbits, and the circle action on the spatial labels has the usual asymptotic rotation. The one-ended simply connected circle-action classification gives the half-plane and no exceptional orbits; see [Chrusciel, Section 2.1](https://arxiv.org/abs/0710.3680). Equivalently compactify the rotation end by a fixed point and use the circle action on the three-sphere with fixed points. In particular an enclosing simple circle bounds a disk away from the axis.

Use global isothermal coordinates $h=e^{2\mu}(d\rho^2+dz^2)$, $\rho>0$, and put $u=\log(F/\rho)$. We detail the normalization because $\rho$ is **not** assumed to equal $W$ in matter. On the stationary vacuum end use the standard Weyl coordinates $(W,Z_*)$ with $Z_*$ harmonic conjugate. The usual stationary vacuum monopole expansion in these end coordinates is
$$
N=1-m/s+o_1(s^{-1}),\quad F/W=1+m/s+o_1(s^{-1}),\quad
h=(1+2m/s+o_1(s^{-1}))(dW^2+dZ_*^2),
$$
where $s^2=W^2+Z_*^2$ and one derivative has one more power of decay. Here one uses only the classical stationary vacuum asymptotics (Simon and Beig, *The multipole structure of stationary space-times*, J. Math. Phys. 24 (1983), 1163-1171): in asymptotically Cartesian mass coordinates the spatial monopole is $2m\delta/s$, the time component is $-1+2m/s$, and the time-space terms are $O(s^{-2})$. In cylindrical coordinates the two monopoles cancel in $W$ divided by cylindrical radius; the conjugate differential is obtained by the two-dimensional Hodge star, insensitive to the conformal monopole. This gives the stated leading terms, with axis regularity understood in the rotation-adapted coordinates.

Double the quotient by reflection at the regular axis, and add the point at infinity using the reciprocal of the complex Weyl coordinate on the doubled end. The reflection is regular by axial symmetry (locally quotient by the timelike $X$ first, then use signed normal radius). Uniformization of this genus-zero surface gives a complex coordinate on the complement of infinity with reflection acting by conjugation. Normalize its linear coefficient at infinity to one; the Laurent expansion is then $z+i\rho=Z_*+iW+c+O(1/s)$ with real $c$. In particular $W-\rho\to0$ and, now with $s^2=\rho^2+z^2$,
$$
\mu=m/s+o_1(s^{-1}),\qquad u=m/s+o_1(s^{-1}),\qquad
\mu=u\quad\text{on the axis}.
$$
The Laurent correction to $W/\rho$ is $O(s^{-2})$ even near the axis by reflection. This construction uses smooth vacuum asymptotics only on the end and isothermal charts for the $C^2$ metric in the interior; the high global differentiability assumptions in some versions of the Brill coordinate theorem are not needed.

## Integral and local identities

Set $b=\log F$, $l=\log W$, $n=\log N$ and $Q=F^2N^{-2}|d\omega|_h^2$. Write $E$ for energy in the normal frame $Z/N$, $P_\varphi$ for azimuthal pressure and $P_\perp$ for the sum of the two meridional pressures. All are nonnegative by the mass-shell formula. With derivatives in $h$,
$$
\begin{split}
K_h&=\Delta b+|db|^2+8\pi E+Q/4,\\
\Delta W&=8\pi W P_\perp,\\
\Delta n+dl\cdot dn&=4\pi(E+P_\varphi+P_\perp)+Q/2 .
\end{split} \tag{1}
$$
Indeed a circular time slice is maximal with squared second fundamental form $Q/2$ (only the mixed axial entries $-F^2\omega_i/(2N)$ up to sign). Its scalar curvature is $2K_h-2F^{-1}\Delta F$, giving the first equation by the constraint. The mixed Killing-block Ricci trace is $-\Delta W/W$ by the block Christoffel formula, hence the second equation by Einstein's equation. The third is the stationary maximal lapse equation $\Delta_3 N=N(Q/2+4\pi(E+P_\varphi+P_\perp))$ with $\Delta_3=\Delta+db\cdot d$. The maximum principle gives $W\le\rho$ by the end and axis values.

The first equation gives the Brill identity
$$
\int_{\rho>0}\rho\left(|du|_h^2+8\pi E+Q/4\right)dA_h=4m . \tag{2}
$$
Indeed the density in flat coordinates is $-\rho\Delta_0(\mu+u)-2u_\rho$. Its boundary flux is $-\rho\partial_\nu(\mu+u)+(\mu-u)\nu_\rho$, zero on the axis and integrating to $4m$ at infinity. This is the untwisted spatial case of [Chrusciel, (3.9)](https://arxiv.org/abs/0710.3680); here the rotational extrinsic curvature still contributes. The mass is positive for nonempty matter.

## Loss of variation in the cone chart

Pull functions back by the prescribed maps and use $\bar h=r_0^{-2}\Phi^*h$. On fixed compact subannuli the equations are vacuum. Since $\Delta l+|dl|^2=0$, (1) gives $\Delta b+dl\cdot db=-Q/2$ and thus
$$
\Delta_{\bar h} F^2-dl\cdot_{\bar h} dF^2=4K_{\bar h}F^2 . \tag{3}
$$
Fix a base point on $r=1$, using subscript $*$ for its value. The positive harmonic function $W/W_*$ converges to one in $C^1_{\rm loc}$: interior Harnack and elliptic estimates give subsequential limits, and the full punctured flat cone admits only constant positive harmonic functions. Indeed in $t=\log r$ the angular mean is positive affine on the entire real line, hence constant; every Fourier coefficient is bounded by that mean, excluding both growing exponentials for nonzero modes. By (3) the same argument applies to $F^2/F_*^2$, since the drift tends to zero and $K_{\bar h}\to0$ uniformly locally. For both compactness statements one may use interior $W^{2,p}$ bounds with $p>2$ after Harnack on slightly larger compact annuli. Thus $db,dn,dl=o(1)$ locally in the rescaled metric. Integrating the vacuum $b$ equation over any fixed subannulus gives
$$
\int Q\,dA_h=o(1)
$$
there by scale invariance and the vanishing boundary fluxes. Also $\rho/\rho_*\to1$ in $C^1_{\rm loc}$ by precisely the same positive harmonic argument.

## The deficit forces a bounded cylindrical position

Let $D$ be the disk inside the image of $r=1$ (not just the matter region). Gauss-Bonnet gives
$$
\int_D K_h\,dA_h\ \ge\ 2\pi(1-\alpha)-o(1)
$$
since the absolute value of the integrated geodesic curvature tends to $2\pi\alpha$ by chart convergence. On the other hand $\int_D\Delta b=o(1)$ by the boundary estimate, and
$$
\int_D|d\log\rho|^2\,dA_h=-\int_{\partial D}\partial_\nu\log\rho\,ds_h=o(1).
$$
The minimum principle gives $\inf_D\rho\ge(1-o(1))\rho_*$. Applying (1), $|db|^2\le2|du|^2+2|d\log\rho|^2$ and (2) now yields
$$
2\pi(1-\alpha)-o(1)\le o(1)+\frac{8m}{(1-o(1))\rho_*}.
$$
In particular $\limsup\rho_*/m\le4/[\pi(1-\alpha)]$ and $W_*\le\rho_*$. No control on curvature in the shrinking matter core was assumed.

## Komar flux and dragging

Choose a circle with chart radius in $[1,2]$ on which $\int \sqrt Q\,ds_h=o(1)$ by the annular estimate, coarea in the uniformly controlled chart, and Cauchy-Schwarz. For the outward quotient normal $\nu$ the torus fluxes with the usual positive Kerr spin convention are
$$
dJ=-\frac18\frac{F^3}{N}\partial_\nu\omega\,ds_h,\quad
J=\oint dJ,\qquad
m=\frac12\oint W\partial_\nu n\,ds_h+2\oint\omega\,dJ. \tag{4}
$$
These follow from the Komar integrals for $Y,X$ with factors $1/(16\pi),-1/(8\pi)$, respectively: the area element after rotation is $2\pi F\,ds_h$, and $X=Z-\omega Y$. Equivalently the normal derivative term is $\partial_\nu N$ and the angular momentum term uses $-F^2\partial_\nu\omega/(2N)$. The torus encloses the entire source; vacuum Stokes gives the asymptotic charges. A circular section exists over the open half-plane by flatness of the circular connection and simple connectivity, or one can integrate the invariant flux forms in local circular gauges. Axis tubes contribute zero in the regular limit.

Consequently $\oint |dJ|=o(F_*^2)$ and the first mass term is $o(W_*)$. On this circle $\operatorname{osc}\omega=o(W_*/F_*^2)$ since $|d\omega|=(N/F)\sqrt Q$. For any value $\omega_c$ there,
$$
m=2\omega_c J+o(W_*)=2\omega_c J+o(m).
$$
To transfer this to the whole chart, the vacuum momentum constraint reads $\operatorname{div}_h((F^3/N)d\omega)=0$ (identifying one-forms with vectors). The function $(\omega-\omega_c)F_*^2/W_*$ has vanishing local Dirichlet energy and solves a uniformly elliptic equation on each compact subannulus after dividing the coefficient by $F_*^3/N_*$. Subtract its mean on a connected larger annulus containing $[1,2]$; Poincare and the interior local boundedness estimate give uniform $o(1)$ on the smaller one. The zero on the chosen circle then fixes the mean to $o(1)$. Thus the mass relation holds uniformly. Finally $|J|>m^2$ and $|J|=o(F_*^2)$ give $F_*/m\to\infty$, so $N=W/F\to0$, and
$$
\frac{|\omega|F}{N}=\frac{|\omega|F^2}{W}
=(1+o(1))\frac{m}{2W}\frac{F^2}{|J|}\longrightarrow\infty .
$$
This is the asserted ergoregion obstruction since $g(X,X)=N^2((\omega F/N)^2-1)$. It does not say that a spacelike stationary field makes the axial circles timelike; their norm remains positive. Whether regular equilibria can realize these simultaneous degenerations is not settled here.
