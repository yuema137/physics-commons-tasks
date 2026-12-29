# A thermodynamic attraction bound from bounded local flows in two electron layers

For the exact model of [PC-90845](https://github.com/OpenRSI-Foundation/physics-commons/issues/6882), at every fixed $n>0$ there is $c(n)>0$ such that
\[
                 e^+(d)\le -c(n)d^{-5/2}\qquad(d\ge1).
\]
In particular an asymptotically weaker attraction, including any strictly faster power law, is impossible. This is a one-sided partial result, **not** Milestone 1: the coefficient is not sharp. There is no matching lower energy bound here.

The [revision 2 submission 8405](https://github.com/DavetheSlayer/physics-commons-solutions/blob/b255dac21ab6bb4d5d68239e84cf3eca0cdfa57f/pc-90845/proof.md), Theorems 3 and 5, gives strict finite-system attraction and evaluates quadratic displacement functionals. Neither strictness surviving division by area nor a bound on the actual energy at the quadratic scale follows from those statements. Below we use disjoint gradient flows with saturated parameters. The generator of each flow stays the same on differentiating the trial state in the other layer. A bounded commutator test guarantees enough signal survives saturation, without upper bounds on long-wave density variance.

## Single-layer estimates

Write $A=\ell^2=N/n$, and use the problem's zero-mode-subtracted kernels $v_\ell,w_{\ell,d}$ and kinetic energy $T=-\sum_i\Delta_i/2$. Constants may depend on $n$ and on a fixed real nonconstant $f\in C_c^\infty(B(0,1))$. We take $\ell\ge 10d$, later sufficiently large at each fixed $d$. Use as single-layer state a real normalized ground eigenfunction averaged over all its translates as a **mixture**. Reality is possible since conjugation preserves the operator and particle antisymmetry. Expectations below average the mixture; when a norm of a vector involving $\psi$ is squared and averaged, $\psi$ denotes a constituent. All components have energy $E_N$. In particular the one-particle intensity is $n$.

We record uniform estimates
\[
 \langle T\rangle\le CA,\quad
 \left\langle\sum_{i\ne j}\sum_{m\in\mathbb Z^2}
 g(|x_i-x_j+\ell m|)\right\rangle\le CA,\qquad
 g(r)=r^{-1}-(1+r^2)^{-1/2}.
 \tag{1}
\]
Indeed $v_\ell-w_{\ell,1}$ is the periodization of $g$ minus $2\pi/A$ by Fourier coefficients. The smooth positive-type kernel $w_{\ell,1}$ costs at worst $-Nw_{\ell,1}(0)/2$ after diagonal removal, with $w_{\ell,1}(0)\le C$ by summing reciprocal lattice annuli. A determinant of $N$ distinct bounded-momentum plane waves has kinetic energy $O_n(N)$ and nonpositive potential energy (zero direct term, nonnegative exchange integral before subtraction). This proves (1).

Let $N(B)$ count particles in a set. In a partition into squares of side between one and two, (1) controls the sum of expected squared occupancies by $CA$, since $g$ is bounded below on distances up to three. Translation invariance gives a uniform second moment in every unit square, also for its periodic copies. Thus $\|N(B(z,r))\|_{L^2}\le C r^2$ for $r\ge1$ counting in the periodically repeated configuration, by the triangle inequality. More generally a nonnegative weight on the plane costs at most $C$ times the sum of its unit-square suprema in this same $L^2$ estimate.

Define $k_d(r)=r^{-3}\min(1,r/d)^2$. Then
\[
 \left\langle\sum_{i\ne j,m} k_d(|x_i-x_j+\ell m|)\right\rangle\le CA/d. \tag{2}
\]
Below unit distance use (1) with factor $C/d^2$. For dyadic distances $[r,2r)$, $r\ge1$, the expected number of ordered pairs including images is at most $CAr^2$: partition the first points into unit-size squares and use Cauchy-Schwarz with the count in a radius $O(r)$ disk for the second. Sum $Cr^2 k_d(r)$ over the dyadic radii. Restricting the first point to a patch of area $O(d^2)$ therefore costs at most $Cd$ in (2), by translation invariance.

## Flow costs and current fluctuations

Choose centers $z$ whose radius-$d$ disks are disjoint on the torus. Write $F_z(x)=d f((x-z)/d)$, extended periodically from the disk, $u_z=\nabla F_z$. Given real $|s_z|\le a\le1$, let $\Phi$ be the time-one flow of $u=\sum_z s_z u_z$. Denote by $U$ the wave-function pushforward (inverse composition with the square root inverse Jacobian on every particle). It is real, unitary and preserves antisymmetry. With $P$ disks we have
\[
  \mathbb E_\psi\langle U\psi,(H_N-E_N)U\psi\rangle\le C P d a^2. \tag{3}
\]
Here and below operator energy expressions are forms. We give the details since the estimate must include nonlinear errors.

At flow time $t\in[0,1]$, the map is the identity outside the disks. Its derivative and inverse derivative are bounded, and its displacement and its first two spatial derivatives are bounded by $Ca,Ca/d,Ca/d^2$ respectively. More precisely, for $j=0,1,2$ the $j$-th spatial derivative of $\Phi_t-\mathrm{id}-tu$ is bounded by $Ca^2 d^{-1-j}$. These follow by scaling each disk to radius one and Taylor expanding the smooth fixed flow in time $ts_z/d$. In the pulled-back kinetic energy each gradient becomes
\[
 (D\Phi_t)^{-T}\left(\nabla_i\psi-\tfrac12(\nabla\log\det D\Phi_t)(x_i)\psi\right)
\]
with the matrix evaluated at $x_i$. After its constant and linear terms, the squared norm has error at most $Ca^2d^{-2}(|\nabla_i\psi|^2+d^{-2}|\psi|^2)$ inside the disks and zero elsewhere. Translation averaging and (1) give cost $CPa^2$.

For the pair potential, off the lattice its Hessian is the absolutely convergent sum of the free Coulomb Hessians over images. This follows also by first taking $w_{\ell,b}$ for $b>0$ (periodize the integrable second derivatives by Fourier coefficients), then sending $b$ to zero away from the lattice. For each image separation $r$, its length along the flow stays comparable to $r$ by the bi-Lipschitz bound on the periodic lift. The relative speed is at most $Ca\min(1,r/d)$. Thus the Hessian contribution to the second time derivative costs $Ca^2 k_d(r)$, with at least one initial point in the disks. For the acceleration contribution one needs the gradient, not its absolutely summed images. At torus distance $r_0$ from zero,
$|\nabla v_\ell|\le C/r_0^2$ by scaling and smoothness off zero. Relative acceleration is at most $Ca^2 d^{-1}\min(1,r_0/d)$ since the acceleration field is $Du\,u$. The product for $r_0\le d$ is bounded by $Ca^2 k_d(r_0)$; for $r_0>d$ the crude bound would give a logarithm.

To avoid this term, use translation averaging **before** integrating the acceleration. For fixed initial pair separation $r$ (now a vector modulo the torus), the initial common shift is uniform. The average of
$\nabla v_\ell(r)\cdot(\ddot\Phi_t(x)-\ddot\Phi_t(y))$
is zero, since the two acceleration functions have identical spatial means. Subtract this frozen gradient. By integration along the flow, the gradient difference is bounded by
$Ca\sum_m |r+\ell m|^{-3}\min(1,|r+\ell m|/d)$.
Multiplication by the relative acceleration now costs at most $Ca^3 d^{-1}\sum_m k_d(|r+\ell m|)$, still supported on pairs touching the disks. The frozen expression is integrable at fixed volume by (1) and the relative acceleration bound. This proves a second-order error $CPda^2$ by (2). Differentiation under the expectation at fixed volume is justified by the same near-diagonal $C/r_0$ domination. The total first variation is zero by ground-state minimality for both signs of time. This proves (3).

For a single disk put $G_z=\sum_i (u_z\cdot p_i+p_i\cdot u_z)/2$, $p_i=-i\nabla_i$. We need
\[
                    \mathbb E_\psi\|G_z\psi\|^2\le C d^{3/2}. \tag{4}
\]
Indeed the flow is $e^{-isG_z}$, differentiable in norm on $H^1$ by smooth approximation. Taking the difference quotient in (3) and using form lower semicontinuity and Fatou gives $\mathbb E_\psi\|(H_N-E_N)^{1/2}G_z\psi\|^2\le Cd$. On the other hand for $B=\sum_i F_z(x_i)$, $(H_N-E_N)B\psi=-iG_z\psi$ by the weak product rule (the right side is in $L^2$), and
$\mathbb E_\psi\|(H_N-E_N)^{1/2}B\psi\|^2=n\int |u_z|^2/2\le Cd^2$
by testing the eigenvalue equation with $B^2\psi$. Cauchy-Schwarz between spectral moments one and three of $B\psi$, including mixture averaging, gives (4).

## A signal that survives clipping

For a configuration of the second layer define
\[
 b_z(y)=\int_{\mathbb T_\ell}u_z(x)\cdot\nabla_x w_{\ell,d}(x-y)\,dx,
 \qquad Z_z=\sum_j b_z(y_j),\qquad D_z=\sum_j u_z(y_j)\cdot\nabla b_z(y_j).
\]
The first variation of the interlayer energy after averaging the first layer is $n\sum_z s_z Z_z$. The following estimates use the unmodified second-layer law:
\[
 \langle D_z\rangle\ge c_0 d,\qquad
 \|D_z\|_{L^2}\le C d,\qquad
 \left\langle\sum_j|\nabla b_z(y_j)|^2\right\rangle\le C . \tag{5}
\]
Indeed $b_z=-w_{\ell,d}*\Delta F_z$, so $\langle D_z\rangle=n\int \nabla F_z\cdot\nabla b_z$. With $\widehat f(k)=\int e^{-ikx}f(x)\,dx$, this divided by $d$ tends as $\ell/d\to\infty$ to
\[
 n\int_{\mathbb R^2} 2\pi |k|^3 e^{-|k|}|\widehat f(k)|^2\,\frac{dk}{(2\pi)^2}>0
\]
by the reciprocal lattice Riemann sum, since $\widehat F_z(q)=d^3e^{-iqz}\widehat f(dq)$. The same scaling with multiplier $(2\pi)^2|k|^4 e^{-2|k|}$ gives the bounded gradient integral in (5). Also $\|\nabla b_z\|_\infty\le C/d$ by integrating the absolute periodized Hessian bound $C\sum_m(d+|x-y+\ell m|)^{-3}$ against bounded $u_z$. Use the disk count bound for the middle estimate.

Let $M_z=\langle|Z_z|\rangle$. We claim $M_z\ge c_1 d^{1/4}$. Take a smooth real $\chi$ equal to the identity on $[-1,1]$, with $0\le\chi'\le1$ and constant on each outer ray beyond $[-2,2]$. For $R>0$, the expectation of $i[G_z,R\chi(Z_z/R)]$ in the second layer is $\langle\chi'(Z_z/R)D_z\rangle$. By (5), Markov and Cauchy-Schwarz it is at least $c_0d-Cd\sqrt{M_z/R}$. By (4) its modulus is at most $CRd^{3/4}$. Choose $R=\delta d^{1/4}$ with fixed sufficiently small $\delta>0$; this forces the claim. Consequently for $r=c_1d^{1/4}/2$,
\[
        \langle Z_z\tanh(Z_z/r)\rangle\ge M_z-r\ge c_1d^{1/4}/2, \tag{6}
\]
using $x(1-\tanh x)\le1$ for $x\ge0$.

## The trial state

For independent constituents $\psi,\varphi$ of the two mixtures, take
\[
 \Psi(x,y)=(U(s(y))\psi)(x)\,\varphi(y),\qquad
 s_z(y)=-a\tanh(Z_z/r).
\]
This is normalized, separately antisymmetric and in the form domain: at fixed finite volume the conditional coordinate change is a smooth diffeomorphism with smooth Jacobian on the compact configuration torus. The $x$ energy costs at most (3), conditional on $y$. The $y$ potential is unchanged. In the $y$ kinetic energy the mixed term vanishes by reality and normalization of the conditional vector. Since the disks are disjoint the flows commute, and the remaining cost is
\[
 \frac12\sum_{z,z'}\langle\nabla_y s_z\cdot\nabla_y s_{z'}\rangle
 \,\mathbb E_\psi\operatorname{Re}\langle G_z\psi,G_{z'}\psi\rangle .
\]
To control this sum without assuming current decorrelation, we verify a uniform matrix bound. For any real coefficients $t_z$,
\[
 \left\langle\left|\sum_z t_z\nabla_y s_z\right|^2\right\rangle
 \le C a^2 r^{-2}\sum_z t_z^2 . \tag{7}
\]
In fact $|\nabla b_z(y)|\le C d^{-1}h_z(y)$ where $h_z(y)=\sum_m(1+|y-z+\ell m|/d)^{-3}$, by integrating the Hessian over the disk. The separated centers and all their lifts give $\sum_z h_z\le C$ by annulus counting, and $\int h_z\le Cd^2$. Apply weighted Cauchy-Schwarz pointwise for each particle, using $|\tanh'|\le1$, then integrate with intensity $n$. This proves (7) even though the scalar clipping factors depend on all particles. Taking the trace against the positive current Gram matrix and using (4) gives cost $CPa^2d^{3/2}/r^2\le CPa^2d$.

Finally at fixed $y$ the averaged interlayer energy is
$n\sum_j\int w_{\ell,d}(\Phi(x)-y_j)\,dx$.
Its constant term vanishes. Taylor expand in the actual displacement. The Hessian error is bounded after averaging by $CPa^2d$, since shifts are at most $Ca\le Cd$, the periodized Hessian majorant above stays comparable under such shifts, and its integral is $O(1/d)$. For the difference between the actual displacement and $u$, one must not integrate the absolute Coulomb gradient out to the torus size. Instead, on each disk use the **exact** identity
\[
 \Phi(x)-x-s_z u_z(x)=s_z^2\int_0^1(1-t)(Du_z\,u_z)(\Phi_t(x))\,dt .
\]
The spatial mean of this error need not vanish for a general patch. Choose from the outset a nonconstant **radial** $f$; all preceding estimates apply. The error is then odd about the center and has zero integral on that disk for each $y$. In pairing it with $\nabla w_{\ell,d}(x-y_j)$ subtract the gradient at the center. The gradient difference is bounded by $Cd\sum_m(d+|z-y_j+\ell m|)^{-3}$, while the error itself is at most $Ca^2/d$. Integrating over each disk and averaging with the second-layer intensity gives another $CPa^2d$. The surviving linear term by (6) is at most $-cPa d^{1/4}$.

Thus the true energy difference is at most $P(Ca^2d-ca d^{1/4})$ by the variational principle applied to the mixture. Set $a=\gamma d^{-3/4}$ with $0<\gamma\le1$ fixed sufficiently small. A periodic square grid with $\lfloor\ell/(3d)\rfloor$ centers per side gives $P\ge cA/d^2$. Dividing by area and taking the upper limit first in $N$ proves the assertion. No uniformity in density, phase assumption, or harmonic replacement is used.
