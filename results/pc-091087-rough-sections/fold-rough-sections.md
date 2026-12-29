# A frequency-independent obstruction to three-dimensional crease gains

Partial result for [PC-91087](https://github.com/OpenRSI-Foundation/physics-commons/issues/9585). Use exactly its smooth compact disturbances, injection on the closed lower half-space and unit Jacobian. Choose any orthonormal tangential axes $x,y$, and write $z$ for depth coordinate ($z<0$). Set
$$
 X=\int|\nabla u_x|^2,\quad Y=\int|\nabla u_y|^2,\quad
 Z=\int|\nabla u_z|^2,\quad E=X+Y+Z,\quad B=Z+2\int\partial_z u_z.
$$

**Theorem.** There are universal $\epsilon>0,C<\infty$. Suppose
$$
 \|\partial_y u_y\|_\infty\le\epsilon,\qquad
 \int|Du|^8\le K E,\quad K\ge1 .
$$
For nonidentity maps with $B<0$,
$$
 \frac{-B}{X+Y}\le A_2+C\left(\frac{KY}{X+Y}\right)^{1/4}.
 \tag{1}
$$
In particular an equal-weight gain of at least $\delta>0$ over the planar supremum requires $Y/(X+Y)\ge c\delta^4/K$ in **every** direction satisfying the first condition. No bound on peak shear, support geometry, or derivatives of the sectional area ratio is needed. With the alternative assumption $\|Du\|_\infty\le M$, $M\ge1$, in place of the moment bound, the error in (1) can be taken to be $CM^2\sqrt{Y/(X+Y)}$.

**Comparison.** [Zhang and Cui, fixed note, sections 3–13](https://github.com/DelicateNorman/fold-dimension/blob/3883da9f0905f2cae1be8c6710c29d2f09df003f/proof.md) give $A_2\le A_3<1$, the planar comparison for $Y=0$, and an anisotropic limit via $A_2X+B\ge-e^{CM^4}\sqrt{YE}$ under a full gradient bound, transverse monotonicity and $R\|\nabla_{x,z}J\|_\infty\le M$ in image sections of projected radius $R$. Their argument permits large Jacobian contrast. We require small contrast but remove the frequency restriction entirely and allow even unbounded peak gradients along a sequence. [Song's planar bounds](https://github.com/OpenRSI-Foundation/physics-commons/issues/7718) do not compare three-dimensional tests.

Thus arbitrarily rapid sectional oscillation cannot sustain a fixed equal-weight advantage in the near-one-component limit under the stated moment and contrast controls. The small-gradient theorem does not cover this: even the dominant planar part need not be small. For example, one can combine a fixed finite-amplitude negative planar extrusion of length $n$ with a disjoint unit-size cluster of $n^3$ scaled copies of a fixed small solenoidal-flow disturbance of scale $1/n$. Choose the flow with nonconstant transverse stretch varying in $x$ (e.g. a small time flow of $(\partial_y h,-\partial_x h,0)$ for a generic interior bump). The cluster has bounded total energy and order-$n$ sectional derivative, while the dominant energy grows like $n$ and $Y$ stays bounded. The original sectional control is not uniform even with bounded gradients. The theorem is not restricted to disjoint disturbances.

The new ingredient is an area correction estimate insensitive to frequency. We retain the image-coordinate slicing and remote mass correction of Zhang and Cui.

## Planar relabeling

Let $J$ be positive and smooth up to the edge of the lower half-plane, equal to one off a bounded set, $\int(J-1)=0$, and $\|J-1\|_\infty$ sufficiently small. There is a $C^1$ diffeomorphism $T$ of the closed half-plane onto itself, smooth inside and the identity off a bounded set, with
$$
 \det DT=J,\qquad
 \int (|DT-I|^2+|DT-I|^4+|(DT)^{-1}-I|^2+|(DT)^{-1}-I|^4)
 \le C\int |J-1|^2. \tag{2}
$$
Here the inverse matrix is evaluated at the original point. The assertion for $J=1$ is immediate.

Extend $J$ evenly to the plane. By [Bao, Xiong and Zhou, Theorem 1.2, (1.9)–(1.10)](https://arxiv.org/pdf/1809.05421v2), there is a unique convex solution $\det D^2v=J$ with quadratic part $|p|^2/2$, zero affine remainder at infinity and zero logarithmic coefficient by mass balance. In particular $w=v-|p|^2/2$ and its derivatives of orders $j=0,1,2$ are $O(|p|^{-1/2-j})$ at infinity (only a small positive decay exponent is needed). By uniqueness $v$ is even in $z$. The usual interior Monge–Ampère regularity applies: sections are bounded by quadratic growth, hence strict convexity by localization for positive bounded densities; the reflected density is locally Lipschitz, giving $C^{2,\alpha}_{\rm loc}$ for $0<\alpha<1$, and smoothness away from the edge. See [De Philippis and Figalli, section 2](https://arxiv.org/pdf/1310.6167). Thus $T_0=\nabla v$ is a global diffeomorphism by positivity of the Hessian and properness, preserving each half-plane.

Write $D=D^2v$, with positive eigenvalues $\lambda_i$. The nonnegative defect
$$
 L=\operatorname{tr}D-2\sqrt J+(J-1)^2
   =(\sqrt{\lambda_1}-\sqrt{\lambda_2})^2+(J-1)^2
$$
satisfies
$$
 \int L=\int[(\sqrt J-1)^2+(J-1)^2]\le C\int(J-1)^2
$$
by integrating $\Delta w$ at infinity and using mass balance. Also $|D-I|\le C(\sqrt L+L)$ by comparing each eigenvalue to $\sqrt J$. This alone gives only linear control of large Hessians.

Here is the upgrade to fourth powers. Fix a sufficiently small absolute $\eta>0$. At each point with $L>\eta$, choose the largest radius $r$ at which the centered ball has average $L$ equal to $\eta$; at larger radii the average is smaller. In coordinates centered there and scaled by $r$ (divide potentials by $r^2$), on $B_{32}$ the mean of $|D-I|$ is at most $C\sqrt\eta$. After subtracting an affine function the rescaled potential is uniformly within 1 of $|p|^2/2$ on $B_{20}$ for $\eta$ small enough. Indeed two Poincaré inequalities give $L^1$ closeness on $B_{32}$, and convex functions converging in $L^1$ to a finite convex function converge locally uniformly (upper bounds by ball averages, lower bounds by convexity and the upper bounds, then interior equicontinuity).

The sublevel set at height 72 therefore contains $B_{11}$ and lies in $B_{14}$ by convexity. Subtract 72 and rescale by 11, dividing values by $11^2$. This gives zero boundary values on a normalized convex domain between $B_1$ and $B_2$. [Caffarelli's interior estimate, as stated in De Philippis and Figalli, Theorem 2.20](https://arxiv.org/pdf/1310.6167), with $p=4$, gives
$$
 \int_{B_{5r}} |D|^4\le C r^2
$$
in original coordinates, provided the initial contrast is below its universal threshold. The selected radii are bounded by integrability of $L$. Select disjoint balls whose fivefold enlargements cover the bad set by the covering lemma. Their squared radii sum to at most $\int L/(\pi\eta)$. This bounds both desired powers of $D-I$ on the bad set, and on its complement both are bounded pointwise by $CL$. In dimension two $D^{-1}=\operatorname{adj}D/J$ with linear adjugate, giving the same estimates for the inverse.

To compactify without changing the Jacobian, write $(X',Z')=T_0(x,z)$ and use mixed coordinates $(x,Z')$, global since $v_{zz}>0$ and $Z'\sim z$ at infinity. In the exterior of a large disk in these coordinates,
$$
 (z-Z')\,dx+(X'-x)\,dZ'
$$
is closed by unit Jacobian there. Its period is zero since its coefficients are $O(|p|^{-3/2})$ and circles can be taken arbitrarily large. Its primitive $S$ normalized to vanish at infinity is odd in $Z'$ by reflection, with derivatives of orders $j=0,1,2$ bounded by $O(|p|^{-1/2-j})$ by the asymptotics and implicit differentiation. Multiply it by a smooth radial cutoff equal to one up to radius $R$ and zero beyond $2R$, with derivatives of orders $j=1,2$ of size $O(R^{-j})$. Use the resulting primitive in
$$
 z=Z'+S_x,\qquad X'=x+S_{Z'}
$$
on the exterior, retaining the original mixed formulas inside. Both triangular coordinate changes remain increasing in their changed coordinate since the new mixed second derivative is small in the annulus. They are proper on each fiber, preserve the edge, and their Jacobians agree in the modified region. The new map thus still has prescribed determinant and is compactly disturbed. The annular derivative errors from identity are $O(R^{-5/2})$, so choosing $R$ sufficiently large for each datum preserves (2) with an absolute enlargement of the constant. Restrict to the lower half-plane.

## Sectional inequality

For a smooth injection $P=\mathrm{id}+f$ as in the planar problem except that its Jacobian is $1+h$ with small $\|h\|_\infty$, put
$$
 Q(Df)= A_2|\nabla f_x|^2+|\nabla f_z|^2-2\det Df .
$$
There is no requirement $\int h=0$. As in section 9 of the fixed note, add a remote vertical bump $g=-(\int h)L_0^{-1}\chi((x-D_0)/L_0,z/L_0)e_z$ with compact smooth profile of unit edge integral. Choose $L_0$ arbitrarily large, then $D_0$ large enough to avoid both disturbed support and image in horizontal projection. This preserves injection by strict vertical monotonicity on the remote fibers. The additional Jacobian defect $\partial_z g_z$ cancels the mass and $\|Dg\|_2+\|Dg\|_4+\|Dg\|_\infty\to0$.

Apply (2) to this corrected Jacobian and compose $\mathrm{id}+f+g$ on the right with $T^{-1}$. The result is an admissible area-preserving injection up to $C^1$ edge regularity, sufficient by evaluating the displacement a distance $\tau>0$ inward then taking $\tau\downarrow0$ (translation of domain and image). Its integrated $Q$ is nonnegative by the definition of $A_2$ and unit determinant. Pulled back by $T$, its displacement gradient differs from $D(f+g)$ by $(I+D(f+g))((DT)^{-1}-I)$. Hölder and (2) bound the $L^2$ error, in the limit of large bumps, by
$$
 D_f=C(\|h\|_2+\|Df\|_4\|h\|_2^{1/2}).
$$
The change of measure on the original quadratic form costs at most $C\|h\|_2\|Df\|_4^2$ in the limit. Since the weights are bounded, quadratic expansion gives
$$
 \int Q(Df)\ge-C(\|Df\|_2 D_f+D_f^2). \tag{3}
$$
Alternatively $D_f=C(1+\|Df\|_\infty)\|h\|_2$ works, bounding the weight error by $C\|h\|_2\|Df\|_\infty\|Df\|_2$. No measurable choice of relabelings will be needed.

## Equal weights

Use the image section $s=y+u_y$ at fixed $x,z$ as in sections 12–13 of the fixed note. Writing $a=1+\partial_y u_y$, the planar displacement is $f=(u_x,u_z)$ evaluated at the inverse coordinate, injectivity of the planar map follows from fixed output $s$, and its Jacobian is $1/a$ by the chain rule. Thus $h=1/a-1$ has the required small contrast. In what follows norms of sectional data use $dx\,ds\,dz=a\,dx\,dy\,dz$. With $U=D_{x,z}(u_x,u_z)$,
$$
 Df=U-a^{-1}\partial_y(u_x,u_z)\otimes\nabla_{x,z}u_y,\quad
 \|h\|_2^2\le CY,\quad \|Df\|_4^4\le CKE .
$$
The last bound uses $|Du|^4\le |Du|^2+|Du|^8$. Also
$$
 \|Df-U\|_2\le C(KE)^{1/4}Y^{1/4}
$$
by Hölder on $|Du|\,|\nabla u_y|^{1/2}|\nabla u_y|^{1/2}$ with exponents $8,8,4$. Put $d=(KEY)^{1/4}$. Integrating (3) in $s$ costs at most $C(\sqrt E\,d+d^2)$: indeed $\int D_f^2\,ds\le C(Y+\|Df\|_4^2\|h\|_2)\le Cd^2$ by Cauchy–Schwarz, and $\|Df\|_2\le C\sqrt E+Cd$.

The determinant term integrates to $2\int\partial_z f_z$ with the sectional measure because $\det Df=h-\partial_x f_x-\partial_z f_z$ and $\int h\,dx\,ds\,dz=-\int\partial_y u_y=0$. The difference from $2\int\partial_z u_z$ in material measure costs at most $C\sqrt{YZ}$ by the displayed chain rule. The squared terms are bounded above by $A_2 X+Z+C(\sqrt E\,d+d^2)$ by expansion about $U$; changing the weight on $U$ costs at most $C\sqrt Y(KE)^{1/2}=Cd^2$. Consequently
$$
 A_2 X+B\ge-C(\sqrt E\,d+d^2).
$$
For $B<0$, the geometric rigidity estimate of section 4 of the fixed note gives $E\le C(X+Y+B)\le C(X+Y)$. When $KY/(X+Y)\le1$ this proves (1); otherwise use $A_3<1$. Under the peak bound instead, $\|Df\|_\infty\le CM^2$, $\|Df-U\|_2\le CM\sqrt Y$, and the weight error on $U$ is at most $CM\sqrt{YE}$. The alternative (3) thus gives the same proof with $d=M^2\sqrt Y$.

This leaves open a gain from genuinely two-component tangential motion, large transverse compression or concentration beyond the moment control. Neither equality nor strict separation of the unrestricted suprema follows.
