# A growing branch-free equatorial window at arbitrary real gradient

Use the Neumann unit ball and sheet convention of [the problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3539). Write $m$ for the absolute azimuthal index, and $E_m$ for the lowest Neumann eigenvalue in **one signed sector**. There exist absolute $c>0,m_0$ such that for every $m\ge m_0$ and **every** real $g\ge0$, every sector eigenvalue with
$$
 \operatorname{Re}\lambda\le E_m+c m\log m
$$
is real and algebraically simple within that sector. More precisely in this window it lies within $m^{1-1/40}$ of
$$
 E_m+2mj+\frac{g^2}{4m^2},\qquad j=0,1,\ldots .
$$
Each such center up to the window ceiling has exactly one root in that disk (even if the disk straddles the ceiling).

Thus at a putative branch point all indices with $m\ge m_0$ and $E_m+c m\log m\ge\operatorname{Re}\lambda$ can be removed from the sheet count, including both signs, even in simultaneous coincidences. This eliminates a growing number of radial-ground angular levels per large sector, including gradients of order $m^{3/2}\sqrt{\log m}$; it is not an exclusion for the remaining sectors. The [earlier all-gradient classification](https://github.com/OpenRSI-Foundation/physics-commons/issues/4046) concerns $\operatorname{Re}\lambda\le30$ across all sectors. Here the window starts at energies asymptotic to $m^2$.

## 1. Radial and angular estimates

Use normalized spherical harmonics of degrees $l=m+j$, $j\ge0$, with fixed signed azimuth. Radial space has measure $r^2dr$ and the degree-$l$ form is
$$
 \int_0^1 (|f'|^2+l(l+1)r^{-2}|f|^2)r^2dr .
$$
Denote its normalized positive ground vector by $f_l$. The following elementary estimates suffice:
$$
 l(l+1)\le E_l\le l(l+1)+C l^{4/3},\quad
 E_{l,2}-E_l\ge c_1 l^{4/3},\quad
 \langle r^{-2}-1\rangle_{f_l}\le C l^{-2/3}. \tag{1}
$$
Here $E_{l,2}$ is the next radial eigenvalue. To verify the gap, put $u=rf$, subtract $l(l+1)$, divide by $l^{4/3}$ and scale $x=l^{2/3}(1-r)$ unitarily. The new form on $[0,l^{2/3}]$ has kinetic term $\int|u_x|^2$, Dirichlet at the right end, boundary term $-l^{-2/3}|u(0)|^2$, and potential
$$
 l^{-4/3}l(l+1)((1-l^{-2/3}x)^{-2}-1)\ge 2x .
$$
It converges locally to the half-line Neumann form with potential $2x$. The first two eigenvalues converge: compactly supported smooth form trials give the upper bounds, and the trace inequality after zero extension bounds the kinetic energy and first spatial moment on bounded-energy unit vectors. Rellich and the moment bound give strong $L^2$ subsequences; lower semicontinuity on bounded intervals and the vanishing trace term give the lower bounds by min-max on the first two vectors and their combinations. The limiting eigenvalues are simple by the ODE and Neumann condition. This proves (1), its last estimate following by positivity in the original form.

Writing $d_l=l(l+1)-m(m+1)$, comparison on $f_m$ and the pointwise centrifugal lower bound give
$$
 d_l\le E_l-E_m\le d_l(1+C m^{-2/3}).
$$
Likewise the expectation of the degree-$(l+1)$ operator on $f_l$ exceeds its ground energy by at most $C l^{1/3}$. By the gap and positivity $\|f_l-f_{l+1}\|\le C l^{-1/2}$. Also $\|(1-r)f_l\|\le C l^{-1/3}$.

Normalize the operator and coordinates by
$$
 A=(-\Delta_N-E_m)/m,\quad Z=\sqrt m\,r\cos\theta,\quad t=g/m^{3/2},\quad
 z=(\lambda-E_m)/m .
$$
Let $P$ retain the radial ground vector in each degree, identifying its range with $\ell^2(\mathbb N_0)$, and $Q=1-P$. Then $QAQ\ge c_1 m^{1/3}Q$ and $A\ge2\mathcal N$, where $\mathcal N$ multiplies by $j$. The angular link from $l$ to $l+1$ of $\sqrt m\cos\theta$ is
$$
 a_j=\sqrt{m((l+1)^2-m^2)/((2l+1)(2l+3))}\le C\sqrt{j+1}.
$$
This is the spherical harmonic recurrence; the signs of the basis can be chosen accordingly. Thus $\|Zu\|\le C\|(\mathcal N+1)^{1/2}u\|$. For $j\le m^{1/6}+2$,
$$
 |a_j\langle f_{l+1},r f_l\rangle-\sqrt{(j+1)/2}|
 \le C\sqrt{j+1}\,(m^{-1/3}+(j+1)/m). \tag{2}
$$

## 2. A gradient cutoff derived from the eigenvector

Let $(A+itZ)u=zu$, $\|u\|=1$, $\operatorname{Re}z\le R$, $1\le R\le 2\log m$. Then $\langle A\rangle\le R$. With $p=\cos\theta$, the form after subtracting $m^2$ shows
$$
 \|\partial_r u\|+\|r^{-1}\partial_\theta u\|\le C m^{2/3},\qquad
 \|p u/r\|\le C m^{-1/3}.
$$
For the improved angular bound use the angular energy at each radius **without** the radial factor $r^{-2}$: by (1) and $A\ge [l(l+1)-m(m+1)]/m$ degree by degree, the expectation of $-\Delta_{\mathbb S^2}-m^2$ is at most $C m(R+1)$. Hence $\|\partial_\theta u\|\le C\sqrt{m(R+1)}$ and $\|p u\|^2\le C(R+1)/m$.

The tangential vector field $X=(\nabla_{\mathbb S^2}p)\cdot\nabla_{\mathbb S^2}/\sqrt m$ has $XZ=r(1-p^2)$, of expectation at least $1/2$ for large $m$ (use $m^2\langle r^{-2}-1\rangle\le E_m+mR-m^2$). Integrate by parts on the sphere against $(Z-\langle Z\rangle)|u|^2$; $\operatorname{div}X=-2p/\sqrt m$ and $\|Xu\|\le C\sqrt{R+1}$ give
$$
 \operatorname{Var}_u Z\ge c_2/(R+1).
$$
The imaginary part of the weak eigen-equation tested against $(Z-\langle Z\rangle)u$ gives
$$
 t\operatorname{Var}_u Z
 \le m^{-1/2}\big(\|p u\|\|\partial_r u\|+
 \|u/r\|\|\partial_\theta u\|\big)\le C\sqrt{R+1}.
$$
In particular $t\le C(R+1)^{3/2}$, and $|z|\le R+t\|Zu\|\le C(R+1)^2$. This step makes the subsequent approximation uniform over the original unbounded gradient range.

## 3. Approximate eigenvector in the oscillator space

Put $b=Pu$ in sequence notation. The $Q$ equation and the link bound imply $\|Qu\|\le C m^{-1/3}t\sqrt{R+1}$, by taking real parts or inverting the diagonal $QAQ-z$. Also $\|\mathcal N b\|\le C(R+1)^2$ by the $P$ equation and $\|Zu\|\le C\sqrt{R+1}$. Let $b'$ truncate $b$ to $j\le K=\lfloor m^{1/6}\rfloor$. Its norm is at least $1/2$ for large $m$. Identify the sequence basis with the normalized Hermite functions on the line, so multiplication by $x$ has upper link $\sqrt{(j+1)/2}$. Then
$$
 H_t=-\partial_x^2+x^2-1+itx=2\mathcal N+itx,\qquad
 \|(H_t-z)b'\|\le C (1+\log m)^5 m^{-1/12}. \tag{3}
$$
Indeed the discarded radial term in the first $K+1$ equations costs $Ct\sqrt{K+2}\|Qu\|$; the diagonal error is at most $C(Km^{-2/3}+(K+1)^2/m)$, and (2) costs $Ct\sqrt{K+1}(m^{-1/3}+(K+1)/m)$. At the angular cut the two boundary entries cost at most $Ct\sqrt{K+1}(|b_K|+|b_{K+1}|)\le Ct C(R+1)^2/\sqrt K$. This proves (3) without assuming convergence of nonnormal finite sections.

## 4. Uniform nonnormal oscillator estimate

For $\operatorname{Re}z\le R$, $R\ge1$, and distance at least $0<d\le1$ from all $2j+t^2/4$, we use
$$
 \|v\|\le C e^{C R}d^{-1}\|(H_t-z)v\| \tag{4}
$$
for finite Hermite sums, uniformly in real $t$. Here are details since a normal-operator spectral distance argument would be invalid.

Let $K_s$ be the Mehler kernel of $2\mathcal N$, and put $a=t/2$. Completing the square gives the evolution kernel
$$
 e^{-a^2s}K_s(x+ia,y+ia)
 =e^{-a^2(s-\tanh s)} e^{-ia(x+y)\tanh s} K_s(x,y).
$$
Indeed the exponent of $K_s$ is $-[(x+y)^2\tanh s+(x-y)^2\coth s]/4$. The identity solves the heat equation by differentiation, tends strongly to the identity at zero and has operator norm at most $e^{-a^2(s-\tanh s)}$ by the unitary phase factors. Denote this operator by $U_s$. Integration by parts in $y$ gives $\partial_s U_s v=-U_s H_t v$.

If $a^2>2(R+1)$, integrating $e^{zs}U_s(H_t-z)v$ from zero to infinity gives $v$ with norm cost $\le C e^{2R}$ (split at $s=2$). Otherwise $a^2\le2(R+1)$. For a sufficiently large fixed $s_0$, expand $U_{s_0}$ by Mehler's formula as $\sum_j e^{-s_0(2j+a^2)}P_j$, where $P_j$ has kernel $h_j(x+ia)h_j(y+ia)$ for normalized Hermite functions $h_j$. The expansion converges in operator norm: $\|P_j\|\le e^{C(j+1+a^2)}$, since the Hermite polynomial translation formula expands $h_j(x+ia)$, up to a phase and $e^{a^2/2}$, in $h_{j-k}(x)$ with coefficients of modulus $\sqrt{j!/(j-k)!}(\sqrt2|a|)^k/k!$. The sum is bounded by $e^{\sqrt{2j}|a|}$. The kernel series thus converges also in Hilbert–Schmidt norm and agrees with the analytic Mehler formula. By integration by parts $P_j H_t v=(2j+a^2)P_j v$. Therefore
$$
 v=\left(\int_0^{s_0}e^{zs}U_s\,ds+
 \sum_{j\ge0}\frac{e^{s_0(z-2j-a^2)}}{2j+a^2-z}P_j\right)(H_t-z)v .
$$
The preceding estimates give (4).

## 5. Counting by continuation

Take $R=c\log m+2$ with $c$ small enough that $e^{C R}m^{1/40-1/12}(1+\log m)^5\to0$ in (4). Equations (3),(4) force every eigenvalue with real part at most $R$ in scaled units to lie strictly within $d=m^{-1/40}$ of a center $2j+t^2/4$. For any center at most $R-1$ move its radius-$d$ circle continuously from gradient zero to the given gradient. The center only increases, and all these contours stay in the proved region and meet no other disk. Thus the Riesz rank is constant by bounded perturbation and compact resolvent. At zero it is one by the diagonal comparison, radial gap and $A\ge2\mathcal N$ (for $j=O(\log m)$ the diagonal error is $o(d)$). Within one signed sector reflection $z_{\rm spatial}\mapsto-z_{\rm spatial}$ and conjugation of the meridional amplitude give conjugation symmetry of the spectrum. A rank-one disk with real center must therefore contain a real simple eigenvalue. Every root in the claimed smaller window lies in such a disk. Analytic perturbation now makes it an analytic spectator in the full operator, as asserted.
