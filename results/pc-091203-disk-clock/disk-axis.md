# Two axial moment identities and a narrow interval for the Ising disk clock

Partial result for [PC-91203](https://github.com/OpenRSI-Foundation/physics-commons/issues/10737). For the prescribed deterministic flow and mobility, with $T=\pi/2$, I obtain
$$
1.4481<V(T)<1.4527,\qquad
0.362025<V(T)/4<0.363175 .
$$
This sharpens the enclosure in [the earlier contribution, Theorem 4](https://github.com/OpenRSI-Foundation/physics-commons/issues/11334). It bounds the *proposed* variance, not the variance of a proved extinction limit. In particular it does not control accelerated extinction after a split, the missing direction in Zhang and Cui's [Sections 21–23](https://github.com/DelicateNorman/ising-droplet-clock/blob/3a9c88868c87fcd75ca10cf296c49499bff0e353/proof.md).

## Axial moments

Let $a(t)$ be the positive horizontal intercept. The two identities are
$$
V(T)=4\int_0^T a(t)\,dt-8/3,\qquad
J:=\int_0^T a(t)^2\,dt=(T^2+T-1)/4 .
$$
Use the convex flow of Lacoin, Simenhaus and Toninelli ([Theorem 2.1](https://arxiv.org/abs/1112.3160v2)); the diagonal heat representation and exponential profiles are classical, cf. also their (2.12)–(2.16). By uniqueness the disk symmetries persist. Write the first-quadrant arc in **unscaled** coordinates $q=x-y$, $w=x+y$ as $w=w(q,t)$, $-a\le q\le a$. It is even, strictly concave, $w(\pm a)=a$, $w_q(\pm a)=\mp1$. Here
$$
w_t=w_{qq}/2,\qquad a'=w_{qq}(a,t)/4 .
$$
Indeed the rotated orthonormal coordinates are $(q,w)/\sqrt2$, the curvature is $-\sqrt2 w_{qq}/(1+w_q^2)^{3/2}$, and the sum of absolute tangent components is $\sqrt{2/(1+w_q^2)}$. Equating inward velocities gives the heat equation, and differentiating the endpoint value gives the second identity. We only use interior heat regularity and continuous curvature up to the endpoints on compact pre-extinction intervals. In particular the boundary slope derivatives used below are continuous in time: uniform spatial Lipschitz bounds on curvature and the positive curvature bounds in Theorem 2.1 give compactness in spatial $C^2$ for the rescaled arcs, with unique limit by continuity of the flow.

The Jacobian is $1/2$, and area decreases at rate two by integrating the normal speed in angle. Thus, with all spatial integrals below over $[-a,a]$,
$$
\int(w-|q|)\,dq=T-t,\qquad V'(t)=\int(1-w_q^2)\,dq .
$$
The latter follows by substituting $dx=(1+w_q)dq/2$, $-dy=(1-w_q)dq/2$ into the mobility on each of four arcs. Put
$$
F=\tfrac12\int(w^2-q^2)\,dq,\qquad G=\int q^2(w-|q|)\,dq .
$$
Endpoint terms vanish on differentiation. Integration by parts gives
$$
F'=-a-\tfrac12\int w_q^2\,dq=V'/2-2a,\qquad
G'=-a^2-2a^2+\int w\,dq=T-t-2a^2 .
$$
Both moments vanish at extinction; $w(q,0)=\sqrt{2-q^2}$ gives $F(0)=4/3$ and $G(0)=\pi/4-1/2$ (substitute $q=\sqrt2\sin z$). Integration proves both identities.

## Ordering the normalized slopes

Set $ds/dt=a^{-2}$, $s(0)=0$, $v(z,s)=-w_q(az,t)$ for $0\le z\le1$. Then
$$
v_s=\tfrac12 v_{zz}-b(s)zv_z,\qquad b=-aa'=v_z(1,s)/4,
\qquad v(0,s)=0,\quad v(1,s)=1 .
$$
In particular $v_z>0$. I claim $v$ increases in $s$ and
$$
d(z):=\frac{z}{\sqrt{2-z^2}}\le v(z,s)\le
g(z):=\frac{\int_0^z e^{\lambda y^2}\,dy}{\int_0^1 e^{\lambda y^2}\,dy},\qquad \lambda=3/10.
$$
For $L_b=\tfrac12\partial_{zz}-bz\partial_z$, one has
$L_bd=z d'(3/[2(2-z^2)]-b)$ and $L_bg=(\lambda-b)zg'$. In particular $d\le g$ by the ordinary maximum principle at $b=\lambda$. Also $g'(1)>1.2164>4\lambda$ (arithmetic below).

Initially $v=d$ and $b=1/2$. While $\lambda<b<3/5$, parabolic comparison gives the stated barriers. At the common right endpoint they imply $g'(1)/4\le b\le d'(1)/4=1/2$, excluding a first exit by continuity. The strict subsolution inequality for $d$ in the interior and the parabolic boundary point lemma give $v>d$ inside and $b(s)<1/2$ for every $s>0$. No initial compatibility of second derivatives at the endpoints is required.

Fix a positive shift $h$ in normalized time. Initially $v(\cdot,h)\ge v(\cdot,0)$ and $b(h)<b(0)$. Up to a putative first equality $b(s+h)=b(s)$, the difference $U=v(\cdot,s+h)-v(\cdot,s)$ satisfies
$$
U_s-L_{b(s+h)}U=(b(s)-b(s+h))zv_z(z,s)\ge0
$$
with zero boundary data. At that positive first equality the strong maximum principle and boundary point lemma give $U_z(1,s)<0$, a contradiction. This works on every compact interval where both times exist. Hence $v$ increases.

Writing $r=T-t$ and $c(r)=a(t)^2/r$, integration of the area formula gives
$$
c(r)=\left(1+2\int_0^1 z v(z,s)\,dz\right)^{-1}.
$$
Thus $c$ is nondecreasing in $r$ and
$$
l:=0.61<c(r)\le C:=1/T .
$$
Indeed the upper endpoint is the disk value. Substituting $g$ gives the lower bound $[2-(g'(1)-1)/(2\lambda)]^{-1}>0.61$ by integration by parts using $g''=2\lambda zg'$. For the numerical comparison, let $e_j=\lambda^j/j!$. Then
$$
g'(1)\ge\frac{\sum_{j=0}^8 e_j}{\sum_{j=0}^8 e_j/(2j+1)+2e_9}>1.2164372
$$
by the geometric tail bound. The last, more precise inequality is used for $0.61$.

## Conversion to a variance interval

Let $m=2J/T^2$, $f=(m-l)/(C-l)$ and $I=\int_0^T a(t)\,dt$. Then
$$
\sqrt l\,(1-f)^{3/4}+\sqrt C\,\big[1-(1-f)^{3/4}\big]
\ \le\ \frac{I}{(2/3)T^{3/2}}\ \le\ \sqrt m .
$$
Indeed $m$ averages $c$ with density $2r/T^2$. The middle expression averages $\sqrt c$ with density proportional to $\sqrt r$, which puts more mass at small $r$ (compare cumulative distributions). Monotonicity followed by Jensen gives the upper bound. For the lower bound use the chord of the square root on $[l,C]$. Under the first density $(c-l)/(C-l)$ has mean $f$ and lies in $[0,1]$. Its mean under the second density is minimized by placing ones on $r\ge T\sqrt{1-f}$ and zeros elsewhere: the density ratio is decreasing, so subtracting the ratio at the cutoff makes the signed difference from this step nonnegative after multiplication. Integrating the step gives the displayed bound.

For reproducibility, $1.5707963<T<1.5707964$ gives $f>0.21290$, $(1-f)^{3/4}<0.83565$, $1.968701<T^{3/2}<1.968702$, $\sqrt l>0.781024$, $\sqrt C>0.797884$, and $\sqrt m<0.784646$ by taking powers and cross-multiplying. Substitution into $4I-8/3$ proves the stated strict enclosure.

The same barriers also give a shrinking-window estimate without stochastic assumptions: since $g$ is convex with endpoint values 0 and 1, $v\le z$. Thus
$$
\tfrac43\sqrt{l r}\le V'(T-r)
=2a\int_0^1(1-v^2)\,dz\le2\sqrt{C r}\int_0^1(1-d^2)\,dz .
$$
In particular the remaining deterministic clock is of order $r^{3/2}$; this does not bound the actual time deficit due to microscopic defects.
