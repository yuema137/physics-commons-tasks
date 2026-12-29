# Superalgebraic indistinguishability at ground-state switch-on in Coulomb TDDFT

Use exactly the molecular assumptions of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/4117). Suppose the two drives vanish up to $t_*$ (for $t_*=0$ impose nothing at zero). Measure time from $t_*$ and put
$$
 A(t)=\sup_{0\le s\le t}\|u_1(s)-u_2(s)\|_\infty,\qquad
 B(t)=\max_j\sup_{0\le s\le t}\|u_j(s)\|_\infty .
$$
**Theorem.** Equal density histories imply, for every finite $p>0$,
$$
 A(t)\le C_p t^p B(t)^p
$$
for small $t$. In particular if $A(t_\ell)\ge c B(t_\ell)^q>0$ along any sequence decreasing to zero, with fixed $c,q>0$, the two density histories differ. This gives injectivity for pairs which, if distinct, have this finite-power separation at their common switch-on. There is no spectral gap, nondegeneracy, pointwise density positivity, or restriction on normalized spatial derivatives in this criterion. It applies to all particle numbers. With a nonzero initial drive the estimate in itself gives only time flatness.

For example the criterion distinguishes simultaneous flat switches with common part $e^{-1/t^2}f(x)$ and contrast $e^{-10/t^2}\phi((x-x_0)e^{1/t})$, with nonzero smooth compactly supported profiles, extended by zero for $t\le0$. Even the center $x_0$ is unrestricted, including nuclei and any hypothetical density zeros. One may multiply the bump by $\cos(e^{2/t}(x_1-x_{0,1}))$ taking $\phi(0)\ne0$. No common spatial scale of the pulses is needed.

[The weak-star criterion](https://github.com/OpenRSI-Foundation/physics-commons/issues/4839) can lose the entire sup-normalized signal for shrinking bumps. [The strong localization theorem](https://github.com/JD-AI-Research-Labs/physics-commons-pc90558/blob/7041ab2cf429eaf9ceeea6dc1d4e8d91405f5ef5/proof.md) controls the running $H^{-1}$ signal away from nodes, and gives unrestricted short-time uniqueness for two electrons. Here we use its commutator cancellation but measure **excitation energy**, not an equivalent $H^1$ norm. This gives a small factor from the common switch even for contrasts concentrating entirely at possible nodes. It does not exclude contrasts smaller than every power of the drive or settle separation after arbitrary common driving.

## 1. A polynomial lower bound on ball masses

For each compact ball $K$ there are $c,r_0,D>0$ with
$$
 \int_{|y-x|<r}\rho_0(y)\,dy\ge c r^D
 \qquad (x\in K,\ 0<r\le r_0). \tag{1}
$$
Here $\rho_0$ is the initial density. We include the argument to handle point nuclei without assuming pointwise positivity. Take a nonzero real or imaginary part $\psi$ of a spin component of the ground state. It solves the full configuration-space eigen-equation (antisymmetry is reducing). In dimension $d=3N$ put
$$
 F=-\sum_{i,A}Z_A |x_i-R_A|+\tfrac12\sum_{i<j}|x_i-x_j|,\qquad f=e^{-F}\psi .
$$
Distributionally $\Delta F=2V_{\rm Coul}$. Thus $\operatorname{div}(a\nabla f)=a q f$ with $a=e^{2F}$, $q=-2E_0-|\nabla F|^2$. On compact sets $a$ is positive Lipschitz with bounded inverse and $q$ bounded. The transformation holds in local $H^2$ by the product rule and Hardy's inequality for the inverse-distance second derivatives.

For clarity here is the local frequency argument. On balls of radius $r$ about a given center write
$$
 H=\int_{\partial B_r}a f^2,\quad D_1=\int_{B_r}a|\nabla f|^2,\quad
 I=D_1+\int_{B_r}a q f^2=\int_{\partial B_r}a f f_\nu .
$$
All bounds are uniform on slightly enlarged compact sets. The scaled trace Poincaré inequality gives $\int_{B_r}a f^2\le C(rH+r^2D_1)$ (integrate the divergence of $x f^2$ in centered coordinates and use Young's inequality). Hence $I\ge D_1/2-CrH$ at small radius. For almost every radius,
$$
 H'=(d-1)H/r+2I+O(H),\qquad
 I'\ge (d-2)I/r+2\int_{\partial B_r}a f_\nu^2-C(D_1+H).
$$
Indeed the divergence of $a x|\nabla f|^2-2a(x\cdot\nabla f)\nabla f$ is $(d-2)a|\nabla f|^2+(x\cdot\nabla a)|\nabla f|^2-2a q f(x\cdot\nabla f)$. Divide the integrated identity by $r$, apply the preceding volume estimate and bound the potential boundary term by $CH$. These identities follow by Sobolev approximation and coarea.

Where $H>0$, $P=rI/H$ satisfies $P\ge-Cr^2$ and $P'\ge-C(P+1)$ by Cauchy–Schwarz on the sphere, shrinking $r_0$ if necessary. Thus a positive $H(R)$ at a small radius gives a uniform upper bound for $P$ down to zero depending on $P(R)$, and integration of the first identity yields $H(r)\ge c H(R)(r/R)^{C'}$. This also prevents a first zero at any positive smaller radius by continuity. A ball with $H(R)=0$ has $f=0$ inside by the energy identity and zero-trace Poincaré for small $R$ (equivalently test the equation by $f$ there). Thus the support of $f$ is open as well as closed: every point near a support point has a small ball containing that point in its interior, hence positive boundary mass and nonzero mass on all smaller balls. So the support is full. For a common small $R$ on a compact set of centers, $H(R)$ is continuous and has positive minimum, and $I(R)$ is bounded; continuity follows also by translation in local $H^1$ and the trace theorem. The preceding polynomial estimate is therefore uniform. Integrate it in radius and use centers $(x,y_2,\ldots,y_N)$ with fixed remaining coordinates and $x\in K$; projection and local comparison with $\psi$ prove (1).

## 2. Excitation energy and the force

Remove the ground phase. Write $L=H_0-E_0$, $M_v=\sum_i v(x_i)$, $w=u_1-u_2$, $W=M_w$, $V=M_{(u_1+u_2)/2}$, $d=\Psi_1-\Psi_2$, $s=(\Psi_1+\Psi_2)/2$ in this frame. Thus
$$
 i\dot d=(L+V)d+Ws,\qquad i\dot s=(L+V)s+Wd/4 .
$$
For a fixed short interval $[0,t]$ let $A=A(t)$, $B=B(t)$, and $M=\max_j\sup_{[0,t]}\|u_j\|_{W^{2,\infty}}$. The graph norm of $L$ is equivalent to $H^2$ by Hardy and interpolation. Duhamel in this norm with bounded multiplication, and unitarity for the difference equation, give on this interval
$$
 \|s-\Psi_0\|_{H^2}+\max_j\|\Psi_j-\Psi_0\|_{H^2}\le CtM,\qquad
 \|d\|_2\le CtA . \tag{2}
$$
Here $\|\cdot\|_2$ denotes ordinary $L^2$. Constants may depend on the fixed smooth pair and system but not on $t$.

As in §§2–4 of the cited strong localization proof, equal densities give $\operatorname{Re}\langle d,M_g s\rangle=0$ for every real test function. Differentiation gives $\operatorname{Im}\langle d,[L,M_g]s\rangle=0$ since the multipliers commute. Insert the instantaneous $g=w$ after differentiation. With $E=\langle d,Ld\rangle\ge0$, this replaces $\operatorname{Im}\langle Ld,Ws\rangle$ by $\operatorname{Im}\langle d,W Ls\rangle$. Consequently
$$
 |E'|\le 2\|Ld\|_2\|Vd\|_2+2\|d\|_2\|W Ls\|_2 .
$$
For the first term one must not estimate $Ld$ by the separate graph norms. Instead use the form estimate
$$
 |\langle Ld,Vd\rangle|\le C\sqrt E\, M\|d\|_{H^1}
 \le C M\sqrt E(\sqrt E+tA),
$$
since $\|L^{1/2}v\|_2\le C\|v\|_{H^1}$ and $\|d\|_{H^1}\le C(\sqrt E+\|d\|_2)$. These form bounds are on the antisymmetric space; the sums of multipliers preserve it. Using (2) for $Ls$ gives $E'\le C E+C t^2 A^2(M^2+M)$ throughout $[0,t]$, hence
$$
 \sqrt{E(t)}\le C t^{3/2} A\sqrt M . \tag{3}
$$
The energy differentiation only needs graph continuity and strong $L^2$ differentiability, by polarizing the difference quotient.

Let $Q=\sum_i(\nabla g(x_i)\cdot\nabla_i+\Delta g(x_i)/2)$. Subtracting the second derivatives of the two expectations of $M_g$ yields
$$
 \left|\int \rho(t)\nabla w\cdot\nabla g\right|
 \le 2|\langle Ld,Q s\rangle|+2|\langle Qd,Ls\rangle|.
$$
Indeed $[L,M_g]=-Q$ and the external commutators are multiplication by $-\sum_i\nabla g\cdot\nabla u_j$; their common part cancels. The formula is valid as a commutator form on $H^2$ by skew symmetry, with the first derivative expectation differentiated by polarization. Bound the first term by $C\sqrt E\|Qs\|_{H^1}$ and the second by $C\|g\|_{W^{2,\infty}}\|d\|_{H^1}\|Ls\|_2$. Equations (2),(3) imply
$$
 \left|\int \rho(t)\nabla w\cdot\nabla g\right|
 \le C t^{3/2}A\sqrt M \|g\|_{W^{3,\infty}}. \tag{4}
$$
No gap was used to control a component in the ground eigenspace.

## 3. From spatial smoothness to arbitrary powers

Evaluate at a time $\tau\le t$ realizing $A>0$, taking $g=w(\tau)$ and all upper bounds on $[0,t]$. By interpolation with arbitrarily high bounded spatial derivatives, for every $0<\epsilon<1$,
$$
 \|g\|_{W^{3,\infty}}\le C_\epsilon A^{1-\epsilon},
 \qquad M\le C B^{1/2}.
$$
These follow for example from the sup-norm interpolation inequalities on lines and polarization. By (2) the $L^1$ density error from the initial density is at most $CtM$. Thus (4) gives
$$
 \int\rho_0|\nabla g|^2\le C_\epsilon t\sqrt M\, A^{2-2\epsilon}.
$$
On a fixed ball containing the support with a margin, the mean value theorem gives a point with $|\nabla g|\ge c A$ by comparison to a zero outside the support. By the Hessian bound this persists with half the constant throughout a ball of radius $c_\epsilon A^\epsilon$ (decrease the prefactor to fit (1)). Thus (1) bounds the same integral below by $c_\epsilon A^{2+D\epsilon}$. It follows that
$$
 A^{(D+2)\epsilon}\le C_\epsilon t B^{1/4}.
$$
Taking $\epsilon$ sufficiently small proves the theorem. All powers are obtained separately; the constants need not be uniform in $p$.
