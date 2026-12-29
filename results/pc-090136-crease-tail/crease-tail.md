# A scale-by-scale tail obstruction at the sharp half-plane crease threshold

Partial result for [PC-90136](https://github.com/OpenRSI-Foundation/physics-commons/issues/1698). Use the reference lower half-plane $H$ and the full smooth admissible class in that problem. Write $\psi=\mathrm{id}+u$ **before** the imposed stretch, and put
$$
 X=\int_H|\nabla u_1|^2,\qquad Z=\int_H|\nabla u_2|^2,\qquad
 q=\frac{2\int_H\det Du-Z}{X},\quad A=\lambda_c^4=\sup q,\quad
 \delta=A-q .
$$
All statements concern nonidentity tests. In particular $X>0$. Set $e=|Du|^2$.

**Theorem.** There are absolute $c,c_0>0$ such that whenever $0\le\delta\le c_0$, for **any** two centers $p,b\in\mathbb R^2$ and
$$
 m(x)=\max\{|x-p|,|\psi(x)-b|\},
$$
one has
$$
 \int_{\{m>R\}} e\,dx\ \ge\ c\,\frac{X^2}{R^2}
 \qquad\left(\sqrt X\le R\le c_0\sqrt{X/\delta}\right).
 \tag{1}
$$
The upper endpoint means infinity for zero deficit. In particular:

* No admissible test attains the supremum. More quantitatively, if the disturbance and its image fit in disks of radius $R$, then $\delta\ge c\min(1,X/R^2)$, with a possibly different absolute constant.
* Even allowing the support radius to diverge, every maximizing sequence has
$$
 \inf_{p,b}\frac{\int_H m^2 e\,dx}{X^2}
 \ \ge\ c\log(1/\delta)-C .
 \tag{2}
$$
  This normalization is unchanged by a common spatial dilation. For uniformly Lipschitz $\psi$ the same divergence holds for the **reference moment alone**, and (1) holds in reference coordinates with constants depending on the Lipschitz bound.

**Comparison.** [Song, PCR-7718](https://github.com/OpenRSI-Foundation/physics-commons/issues/7718) gives $0.6474<\lambda_c\le0.76$ for the smooth class and bounds for a relaxed class. We use only $0<A\le1$ with an absolute positive lower bound. [Hohlfeld and Mahadevan](https://arxiv.org/abs/1111.1494) describe an inverse-distance dipole displacement in a matched asymptotic analysis of sulci. Its gradient would have an inverse-square integrated energy tail. That analysis does not give a necessary tail bound for arbitrary variational maximizing sequences. Here no crease profile, symmetry, contact, equilibrium equation, uniform gradient bound or control of the number of cores is assumed in (1). In particular even sparse truncations that would keep the normalized second moment bounded cannot approach the sharp quotient. This is a restriction at the unknown sharp constant, not an improvement to its numerical enclosure. Without a bound on stretch the result concerns the union of reference and image tails, not either tail separately.

## Proof

We may assume $q\ge A/2$. Cauchy–Schwarz gives $Z\le2\sqrt{XZ}$, hence $\int e\le5X$. Write $B=\operatorname{diag}(A,1)$. The functional
$$
 J(\psi)=\int_H\big(\operatorname{tr}(B D\psi D\psi^t)-\operatorname{tr}B\big)=\delta X
$$
is nonnegative on the entire class: use $\operatorname{div}u=-\det Du$ and $\int\partial_1u_1=0$. In particular it remains nonnegative under all compactly supported area-preserving postcompositions of the plane. We exploit this on each scale separately.

### A nearly stationary stress test

Let $S=\operatorname{diag}(1,-1)$. Take a smooth divergence-free field $\xi$ on the image plane equal to $S(y-b)$ on $|y-b|\le R$, vanishing for $|y-b|\ge2R$. For example use $(\partial_2,-\partial_1)$ on $(y_1-b_1)(y_2-b_2)$ times a fixed smooth radial cutoff at scale $R$. Then $|\xi|\le CR$, $|D\xi|\le C$, $|D^2\xi|\le C/R$. Its flow $\Phi_s$ gives admissible tests $\Phi_s\circ\psi$ for either sign of $s$, including at the free edge. Put $G=D\xi(\psi)$ and
$$
 I=\int_H\operatorname{tr}(B G D\psi D\psi^t).
$$
For $|s|\le1$,
$$
 J(\Phi_s\circ\psi)=\delta X+2s I+O(s^2(R^2+X)).
$$
Indeed $D\Phi_s=I_2+sD\xi+O(s^2)$ uniformly by the flow equation and the scale bounds. Only the preimage of the image disk of radius $2R$ contributes; its area is at most $4\pi R^2$ by injectivity and unit Jacobian. Thus taking either sign with $|s|=\sqrt{\delta X/(R^2+X)}$ gives
$$
 |I|\le C\sqrt{\delta X(R^2+X)}. \tag{3}
$$
For zero deficit use the derivative at zero.

### Recovering the full diagonal variation without a support assumption

Simply replacing $G$ by $S$ inside the integral would leave a constant background and linear terms whose absolute integrals cannot be estimated by tail energy on an unbounded set. We remove them first. With $U=Du$, use $\operatorname{tr}G=0$ and
$$
 0=\int_H\partial_1[\xi_1(\psi)]
   =\int_H(G_{11}+G_{11}U_{11}+G_{12}U_{21})
$$
by compact support in the horizontal direction. Expanding $D\psi=I_2+U$ now gives $I=\int_H L(G,U)$ where
$$
 L(G,U)=\operatorname{tr}\big(BG(U+U^t+UU^t)\big)
 -(A-1)(G_{11}U_{11}+G_{12}U_{21}).
$$
In particular
$$
 L(S,U)=(A+3)U_{11}+2\det U+
 A|\nabla u_1|^2-|\nabla u_2|^2,
$$
using $U_{22}=-U_{11}-\det U$. Its integral is $(A+q)X$.

Let $\theta$ be a smooth reference cutoff equal to one on $B_R(p)$ and zero outside $B_{2R}(p)$, with $|\nabla\theta|\le C/R$. Put $T_R=\int_{m>R}e$. The difference $G-\theta S$ vanishes where $m\le R$ and is supported in a union of area at most $8\pi R^2$ by the same area bound. Since $L$ is linear in its first slot,
$$
 \left| I-\int_H\theta L(S,U)\right|
 \le C(R\sqrt{T_R}+T_R).
 \tag{4}
$$
The quadratic terms omitted by $\theta$ cost at most $CT_R$. To estimate $\int_H\theta U_{11}$, integrate horizontally by parts, subtracting a constant from $u_1$. For centers on the edge the half-annulus Poincaré inequality immediately gives $CR\sqrt{T_R}$. For general centers one can avoid any dependence on the cut geometry as follows: replace $p$ by its projection onto the closed half-plane if it lies above it, and use the next argument for centers in the closed half-plane. Projection only decreases distances, so a lower bound for the projected tail suffices.

For $p\in H$ at depth at most $2R$, use a reference cutoff centered at the edge point directly above $p$, equal to one up to radius $3R$ and vanishing beyond $6R$. Its transition half-annulus lies outside $B_R(p)$, and its inner disk contains $B_R(p)\cap H$. This changes only the area constant in (4). For depth greater than $2R$ use the original full annulus. In both cases subtract the mean of $u_1$ on the transition annulus in $H$; the integral of $\partial_1\theta$ is zero, its $L^2$ norm is bounded, and Poincaré gives the claimed $CR\sqrt{T_R}$. Hence
$$
 (A+q)X\le C\left(\sqrt{\delta X(R^2+X)}+R\sqrt{T_R}+T_R\right).
 \tag{5}
$$

### Consequences

For $R\ge\sqrt X$ and $R\le c_0\sqrt{X/\delta}$ take $c_0$ sufficiently small to absorb the first term in (5). Since $T_R\le5X$, the remaining terms imply (1). Taking $R$ large proves nonattainment at $\delta=0$, and setting the tail to zero in (5) gives the quantitative support penalty (smaller $q$ already has a fixed gap). Integrating (1) against $2R\,dR$ proves (2) by the layer-cake identity. Finally if $\psi$ is $K$-Lipschitz take $p\in H$, $b=\psi(p)$ so $m\le\max(1,K)|x-p|$, which gives the reference statements after rescaling radii. Above-edge centers again follow by projection.

The same proof applies with the supremum taken separately over compactly disturbed Lipschitz maps of unit Jacobian injective off a null set: this class is preserved by the flows, the area formula gives the same bound, and horizontal integration by parts is unchanged. It does not identify the two suprema. Nor does the obstruction determine whether an unbounded-support limiting profile exists or what the exact critical stretch is.
