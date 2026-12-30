# PC-2675 · r1 · partial result

**English translation.** The [Chinese source](original-zh.txt) controls. See the [line map](README.md), [sources](SOURCES.md) and the separate [post hoc review](review/README.md).

### 1. Setup and the two assertions

Fix $d\ge2$, a finite number $b\ge1$ of orbitals per cell, and translation-invariant complex finite-range hopping matrices $H_a$ on $\mathbb Z^d$. The intracell matrix is included. For integer $L\to\infty$, take a deterministic sequence of finite cell sets $D_L$ with $n_L=|D_L|\ge c_0L^d$, contained in translated cubes of side at most $C_0L$, with boundary layers of each fixed thickness of size $o(n_L)$. This includes lattice dilates of bounded Jordan-measurable shapes of positive volume, including disks and nonconvex Lipschitz domains. There is no self-tiling requirement. Take the open principal compression on whole cells.

Restrict one infinite field to every volume. The diagonal perturbation is either $tX_x I_b$ with independent variables across cells, or $t\,\mathrm{diag}(X_{x,1},\ldots,X_{x,b})$ with independent variables across all cell-orbital pairs. All variables are real uniform on $[-1,1]$. For physical strength use $t=\delta>0$; the complex continuation changes the common amplitude, not the distribution of the variables. Count eigenvalues with algebraic multiplicities and divide by $bn_L$.

**I.** For each fixed model, choice of noise scheme, prescribed sequence and fixed $t\ne0$, the empirical measures converge weakly almost surely to a deterministic $\nu_t$. Then $\nu_t\Rightarrow\nu_*$ as $t\to0$, independently of the phase of approach. Both laws are independent of the admissible shape for the fixed scheme. We assert no common probability-one event over uncountably many amplitudes or sequences, no field-selected domains, no equality between the two schemes and no limit along $t=t_L$. No skin or winding assumption is required.

**II.** Suppose in addition that $H_{-a}=H_a^T$ for every $a$, **including $a=0$**, in the very orbital basis in which the diagonal variables are independent. Transpose does not mean conjugate transpose. Then

$$
\nu_*=\int_{\mathbb T^d}\frac1b\sum_{j=1}^b\delta_{\lambda_j(H(e^{ik}))}\,\frac{d^dk}{(2\pi)^d}.
$$

Its support is the clean Amoeba spectrum defined by the full determinant. Self-adjointness, separate coordinate reflections and normal Bloch blocks are unnecessary. For $b=1$ the schemes coincide.

### 2. One-sided deletion and the complement of a domain

Fix $z$ and $t\ne0$. Write $P_D=\det(H_D+tX_D-zI)$ and $F(D)=\mathbb E\log|P_D|$. A variable shared by $k$ diagonal positions enters as a polynomial of degree $k$ with leading coefficient $t^k$ times the noisy principal minor deleting the group. This coefficient is nonzero almost surely by induction from the empty determinant. For a complex root $u$ and $s\ge0$,

$$
\Pr(|X-u|<e^{-s})\le e^{-s}.
$$

Let $Y=\max\{0,-\log|X-u|\}$ be the negative part of $\log|X-u|$. Integrating the tail bound $\Pr(Y>s)\le e^{-s}$ gives $\mathbb E Y\le 1$ and $\mathbb E Y^2\le 2$. Factoring the polynomial and conditioning gives an expected increment at least $k(\log|t|-1)$ on adding the group. A matrix norm bound controls the positive part; induction controls the negative part. Delete a whole cell by removing all its groups. As in Liu's argument, the shifted functional

$$
g(D)=F(D)/b-|D|(\log|t|-1)
$$

is nonnegative, monotone under inclusion, translation invariant, additive for sets separated by more than the maximum coordinate hopping range $R$, and at most $C(z,t)|D|$. No upper deletion estimate is assumed.

For a cube $Q_m$ of side $m$, set $p=m+R$, $a_m=g(Q_m)/p^d$ and $c=\sup_m a_m$. Place a side-$m$ core in each full side-$p$ grid cell inside $D_L$. For fixed $m$ this gives $\liminf g(D_L)/n_L\ge a_m$. For cubes the definition of $c$ gives $g(Q_q)/q^d\le c(1+R/q)^d$, hence convergence to $c$.

For the reverse bound enclose $D_L$ in a cube $Q$ of volume $V=O(n_L)$ and side comparable to $L$. Keep only whole grid cells inside $Q$ at distance greater than $R$ from $D_L$. Their volume is at least $V-n_L-o(n_L)$, since only fixed-width boundary strips are lost. Add their separated cores to the **uncut** domain. Monotonicity and additivity give

$$
g(D_L)\le cV+o(n_L)-(V-n_L-o(n_L))a_m.
$$

First let $L\to\infty$ with $m$ fixed, then approximate $c$ by $a_m$. The bounded ratio $V/n_L$ yields the desired upper bound. In particular $f(t,z)=\lim F(D_L)/(bn_L)$ exists independently of shape.

### 3. From mean potentials to random counting laws

Resampling one group cancels the common leading coefficient. For $|u|>2$ the absolute log difference per root is bounded by $\log 3$. For $|u|\le 2$, each individual logarithm, $\log|X-u|$ or $\log|X'-u|$ for the independent replacement $X'$, has positive part bounded by $\log 3$ and negative part with second moment at most 2. Thus their difference has uniformly bounded second moment. Cauchy–Schwarz gives a second moment $O(k^2)$ for the change. The Efron–Stein variance bound after normalization is $O(1/n_L)$, uniformly in $z,t$. This uses the resampling method of PCR-1047.

For fixed $t$, integrate over energy disks and sum over $L$. Since $\sum_L1/n_L<\infty$, Tonelli's theorem gives almost-sure local $L^2$ convergence of the centered potentials to zero, using countably many disk radii. The means are locally bounded by the preceding estimates and converge in local $L^1$ to $f$. The spectra stay in a bounded disk. The identity $\Delta_z\log|z-\lambda|=2\pi\delta_\lambda$ in distributions and tightness identify a unique weak probability limit $\nu_t$, also the limit of the expected laws.

### 4. Removing disorder after the volume limit

Do not assume that the real-amplitude potential is monotone. Let $m(r,z)$ be the angular mean of $f(re^{i\theta},z)$. Almost surely the finite determinant is a degree-$bn_L$ polynomial in the amplitude. Each root $\alpha$ contributes $\log\max(r,|\alpha|)$ to the circular mean of its log factor, and for $0<r<s$,

$$
\log|re^{i\theta}-\alpha|\le\log\max(s,|\alpha|)+\log(1+r/s).
$$

The integrability bounds of §2 allow exchange of expectation and angular integration and passage to the volume limit at fixed radius. Hence $m$ is nondecreasing in radius and $f(re^{i\theta},z)\le m(s,z)+\log(1+r/s)$. Write $m_0(z)=\lim_{r\downarrow0}m(r,z)$ in the extended reals. Taking $s=\sqrt r$ gives a uniform upper limit, including uniform decay to $-\infty$ when $m_0=-\infty$.

To control the lower limit, change the amplitude phase one independent group at a time. Other groups may have mixed phases. The leading coefficient keeps its modulus; the conditional roots rotate. Define

$$
U(u)=\tfrac12\int_{-1}^1\log|x-u|\,dx,\qquad
\omega(h)=\sup_u|U(e^{ih}u)-U(u)|.
$$

On compact sets truncating the logarithm below at $\log\epsilon$ costs at most $\epsilon$ in the integral average and gives a continuous function. At infinity $U(u)-\log|u|\to0$ uniformly. Thus $\omega(h)\to0$. Summing $k$ root bounds per group and dividing by $bn_L$ gives the same modulus for $f$. At finite $m_0$, a fixed downward deviation along any sequence of phases would persist on an arc of uniformly positive length. Together with the uniform upper bound this contradicts convergence of the circular means.

For $|t|\le1$ the expected finite potentials are uniformly bounded in local $L^2$ in energy by Jensen's inequality and local square integrability of translated log kernels with centers in a common bounded disk. Fatou passes this bound to $f$ and then $m_0$, finite almost everywhere. Vitali gives local $L^1$ convergence to $m_0$ as $t\to0$. Taking distributional Laplacians and using tightness proves I. This argument does not identify the general nonreciprocal limiting potential.

### 5. Periodic comparison under the assumptions of II

Use independent diagonal coordinates and $0<\delta<1$. Following the two-sided deletion method of the review of PCR-1047, deleting one coordinate costs at most $C_K(1+|\log\delta|)$ in expected log modulus for $|z|\le K$, including principal minors and periodic blocks. Indeed, the remaining matrix $B$ has symmetric inverse $G$. Conditional scalar Schur complementation gives a diagonal inverse tail at threshold $T$ of at most $1/(\delta T)$, also for further principal minors. **Only for $j\ne k$**, elimination and transpose symmetry give

$$
G_{jk}^2=G_{jj}\bigl(G_{kk}-(B_{\widehat j}^{-1})_{kk}\bigr).
$$

Use the direct diagonal estimate for $j=k$. Without symmetry the product is $G_{jk}G_{kj}$. A union bound over the bounded neighbor set bounds the needed entries by $\sqrt2 e^s/\delta$ outside probability $C e^{-s}$. The determinant ratio is the deleted diagonal entry minus $a^TGa$, with $a$ the remaining hopping column of bounded $\ell^1$ norm. Integrating the positive log tail gives the upper bound; §2 supplies the other direction.

Cut a large open cube into blocks of side $m>2R$. Delete width-$R$ shells and the remainder. Deleting the same shells from periodic side-$m$ blocks leaves cores with identical laws. After the large-volume limit the difference between $f(\delta,z)$ and the expected normalized periodic potential is $O_K((1+|\log\delta|)/m)$.

Only now choose $m=\lfloor\delta^{-1/(4bd)}\rfloor$ and $\tau=\delta^{1/(2b)}$. Fourier transformation gives $m^d$ clean blocks of size $b$. Outside radius-$\tau$ disks around their eigenvalues, the determinant modulus is at least $\tau^b$ per block. The adjugate estimate bounds the inverse norm by $C_K\tau^{-b}$ even for defective blocks. The relative perturbation is $O_K(\sqrt\delta)$, so the identity plus that perturbation has all singular values within $O_K(\sqrt\delta)$ of one. The normalized log difference is $O_K(\sqrt\delta)$. The excluded area is at most $\pi b m^d\tau^2\to0$; the local $L^2$ bounds control both potentials there in $L^1$. The shell cost also vanishes. The clean Fourier grids converge to the stated Bloch average because the unordered multiset of roots is continuous with multiplicities. This identifies $\nu_*$. The comparison size $m$ is not the original volume scale $L$.

### 6. Exact support

The union of Bloch eigenvalues is compact and each neighborhood of any point in it receives positive angular measure by continuity of the root multiset. For $p_z(w)=\det(H(w)-zI)$, transpose reciprocity gives $p_z(w)=p_z(w^{-1})$ under simultaneous inversion. For a nonzero Laurent polynomial, complementary components of the amoeba are convex and have distinct order vectors, given by coordinate windings. Inversion reverses those orders. A zero-order component, if present, is therefore centrally symmetric and contains the origin. Conversely a component containing the origin has order zero. Thus absence of a zero-order component is equivalent to a hit on the real angle torus. An identically zero determinant has no complementary component and hits every angle. This proves II, not the general pure-critical support identity.
