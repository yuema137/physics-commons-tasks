# Point symmetry costs no length for a radius-insensitive rolling half-turn

**Theorem.** For the tracks in [Zhang and Cui's question 9028](https://github.com/OpenRSI-Foundation/physics-commons/issues/9028),
$$
L_{\rm all}=L_{\rm sym}.
$$
In fact every feasible length admits a point-symmetric solution of no greater length.

The [proposers' note](https://github.com/DelicateNorman/robust-rolling-loops/blob/15c21309465667dee336e3c44b4e471ab057e67a/proof.pdf) and [Qian's two-scale comparison and construction, 10059](https://github.com/OpenRSI-Foundation/physics-commons/issues/10059) give bounds on these lengths. I do not use the ordinary angle comparison or any numerical bound. The proof below compares polynomials, not the two halves of a given track. The factorization step is a planar quaternion version of polynomial synthesis for [equiangular composite gates (Low, Yoder and Chuang)](https://arxiv.org/abs/1603.03996); it is proved here.

## 1. A stationary peak comparison

Take $m=2k+1$, $k\ge3$. For $0<a<1$ minimize
$$
 E(a)=\min_H\ \max_{a\le y\le1}|h(y)|,\qquad
 h(y)=y^{3/2}H(y),\qquad \deg H\le k-1,\quad h(a)=1,\quad h'(a)=0
$$
over real polynomials. The prescribed jet fixes $H(a),H'(a)$; the remaining freedom is $(y-a)^2$ times polynomials of degree at most $k-3$. A minimum exists by finite dimensionality. For fixed $k$, $E$ is continuous in the open interval: for the upper limit transport a minimizing polynomial by keeping the coefficients in powers of $y-a$ of order at least two and updating the jet. For the lower limit bounded norms bound all coefficients by evaluation at $k$ fixed distinct points strictly to the right of the limiting $a$, so one may pass to a convergent subsequence. Also $E(a)\to\infty$ as $a\downarrow0$, by the same coefficient bound and $H(a)=a^{-3/2}$.

Suppose $E=E(a)>1$ and take a minimizer. It has at least $k-1$ alternating contacts of magnitude $E$ in $(a,1]$. Indeed the contact set is finite by the polynomial equation $y^3H^2=E^2$. If there were at most $k-2$ consecutive sign blocks, place a simple root in each gap between blocks. The resulting polynomial of degree at most $k-3$, with suitable overall sign, times $y^{3/2}(y-a)^2$ strictly matches the signs at all contacts. Subtract a sufficiently small positive multiple, using compactness away from their neighborhoods, to contradict minimality.

Now $h'(y)=\sqrt y\,(\tfrac32 H+yH')$. Its polynomial factor of degree at most $k-1$ already has the root $a$ and at least $k-2$ interior contact roots. Consequently the alternating contacts are exactly $b_1<\cdots<b_{k-1}=1$, all derivative roots counted above are simple and exhaust the degree, and $h$ increases from zero to $1$ on $[0,a]$. It decreases immediately after $a$, so $h(b_1)=-E$. Thus $H$ has precisely $k-1$ simple roots $z_i$, with
$$
 a<z_1<b_1<z_2<b_2<\cdots<z_{k-1}<b_{k-1}=1 .
$$
In particular $|h|$ increases beyond $1$ in the argument $y>1$, since there are no more critical points and the final leg goes from a zero to a contact.

**Comparison.** If $p(y)=y^3P(y)$, $\deg p\le m$, $0\le p\le B$ on $[a,1]$ and $p'(a)=0$, then
$$
 p(a)\le B/E(a)^2 \qquad(E(a)>1). \tag{1}
$$
To see this, let $D=P-BH^2/E^2$, of degree at most $2k-2$. At the ordered nodes $(x_1,\ldots,x_{2k-2})=(z_1,b_1,\ldots,z_{k-1},b_{k-1})$, its values alternate weakly starting nonnegative. Also $D'(a)+3D(a)/a=0$. Interpolating at $a$ and all the $x_i$ and differentiating at $a$ gives
$$
 0=\left(\frac3a-\sum_i\frac1{x_i-a}\right)D(a)
 +\sum_i\frac{D(x_i)}{x_i-a}\prod_{j\ne i}\frac{a-x_j}{x_i-x_j}.
$$
The terms in the second sum are nonnegative. The coefficient of $D(a)$ is **strictly positive**: the logarithmic derivative of $H$ at $a$ gives $\sum_i(z_i-a)^{-1}=3/(2a)$, and $b_i>z_i$ termwise. Hence $D(a)\le0$, proving (1).

## 2. Realization by a palindrome

For any such minimizer with $E>1$ put $y=\sin^2 t$. We construct $m$ horizontal unit axes such that the product of the successive unit quaternions $\cos t+\sin t\,v_j$ has horizontal part exactly
$$
 \sin^3 t\,H(\sin^2 t)\,\mathbf i/E . \tag{2}
$$
Here $\mathbf i,\mathbf j,\mathbf k$ are Hamilton units, with $\mathbf k$ vertical. Write complex numbers in the plane spanned by $1,\mathbf k$. Put
$$
 R(s)=\frac{1-(1-s)^3H(1-s)^2/E^2}{s}.
$$
This is a polynomial of degree at most $2k$ by the contact at $y=1$. It is nonnegative on the entire real axis. For $0<s\le1$ use the norm bound including the increasing leg $[0,a]$; for $s>1$ the cube is negative; for $s<0$ use the final increasing magnitude at $y>1$. Use continuity at zero. Thus $R=G\overline G$ on the real line for a complex polynomial of degree at most $k$, by splitting conjugate roots and halving real multiplicities. Choose the phase so $G(1)=1$.

With $x=\cos t$, set
$$
 A(x)=xG(x^2),\qquad B(x)=(1-x^2)H(1-x^2)/E .
$$
Then $U(t)=A(x)+\sin t\,B(x)\mathbf i$ is unit, $A(1)=1$, and the degrees of $A,B$ are bounded by $m,m-1$ with those respective parities.

For completeness these properties suffice to factor $U$. At degree bounds $n,n-1$ let $\alpha,\beta$ be the coefficients of those top powers in $A,B$. The identity $|A|^2+(1-x^2)|B|^2=1$ gives $|\alpha|=|\beta|$ for $n\ge1$. Choose $\lambda$ of modulus one with $\beta=\alpha\lambda$ (arbitrary if both vanish). Multiply on the right by $x-\sin t\,\lambda\mathbf i$. Since $\mathbf i\lambda=\bar\lambda\mathbf i$, the new polynomials are
$$
 xA+(1-x^2)B\bar\lambda,\qquad xB-A\lambda .
$$
Top powers cancel, so parity gives bounds $n-1,n-2$ with the corresponding parities; negative degree means zero. Unit norm and normalization persist. At $n=0$ the remainder is $1$. Undoing the steps gives the claimed product, with horizontal unit axes $\lambda\mathbf i$ in the appropriate order.

The derivative of $U$ at $t=0$ vanishes by (2) and the even vertical and scalar parts. Hence the sum of the axes is zero. Append the same axes in reverse order. Reversal acts on $U$ by the anti-automorphism fixing $1,\mathbf i,\mathbf j$ and negating $\mathbf k$. The full product therefore has scalar
$$
 c_{\rm pal}(t)=1-2y^3H(y)^2/E^2 . \tag{3}
$$
The $2m$ equal segments close, and their palindromic directions give zero signed area by reflection in time and point inversion. At $t=\arcsin\sqrt a$ the scalar is $1-2/E^2$ and stationary. In the problem's units the total length is $4m\arcsin\sqrt a$, since each quaternion angle is half a segment length at nominal radius. For nearby radii replace $t$ by $\rho t$.

In particular feasible palindromes exist even without invoking earlier constructions: for $m=9$ the function $\sin^3(3t)=y^{3/2}(3-4y)^3$ on $0\le t\le\pi/2$ shows $E(1/4)=1$. By continuity a smaller argument has $E=\sqrt2$.

## 3. From an arbitrary feasible track to polynomials

Fix a feasible length $T$ and control $u$. Let $c(\rho)$ be its final scalar. Besides $c(1)=c'(1)=0$, we have
$$
 (1-c(\rho))/2=O(\rho^6)\quad(\rho\to0). \tag{4}
$$
Indeed the first quaternion coefficient vanishes by closure. In the ordered second coefficient the vector part is proportional to $\int Jx\cdot u$ and the scalar part to $-|\int u|^2$, both zero. Now use $2(1-c)=|Q(1)-1|^2$ for real $\rho$. The expansion follows by iterating the integral equation for bounded controls.

For odd $m\to\infty$ approximate $u$ in $L^1$ by unit directions constant on $2m$ equal intervals. For instance normalize each interval average, choosing any unit direction at zero; this at most doubles the $L^1$ approximation error of ordinary averaging. Keep length $T$ and denote the new scalar by $c_m$. The endpoint and every fixed number of its scale derivatives converge locally uniformly by the ordered integral series (terms bounded by $(|\rho|T/2)^j/j!$ before differentiation). No constraints are imposed on these approximations.

Write
$$
 t=\rho T/(4m),\qquad y=\sin^2t,\qquad a_m=\sin^2(T/(4m)).
$$
Then $(1-c_m)/2$ is a real polynomial in $y$ of degree at most $m$: a scalar term uses an even number of horizontal factors and the remaining cosine power is also even. It lies in $[0,1]$ on the entire $y$ interval $[0,1]$.

We need exact polynomial jets, but not exact rolling approximants. Here are details to ensure that imposing the jets costs only $o(1)$ **uniformly on the entire interval**. For integers $j\le m$, $b_j=1-\cos(2jt)$ is a polynomial in $y$ of degree at most $j$ bounded by 2 there. Add a linear combination of $b_{\lfloor m/3\rfloor},b_{\lfloor 2m/3\rfloor}$ to cancel the second and fourth $\rho$ derivatives at zero. The coefficients are $o(1)$ by (4): the two derivative columns are $(\omega_j^2,-\omega_j^4)$ with $\omega_j=jT/(2m)$ tending to distinct positive frequencies. The constant term remains zero, so the polynomial is divisible by $y^3$.

Next fix $0<\alpha<1/3$ with $0<\alpha T/2<\pi$. Add a multiple of $b_{\lfloor\alpha m\rfloor}^3$ to cancel the $\rho$ derivative at one. This preserves divisibility and degree; the multiplier is $o(1)$ because the derivative of this cube tends to $3(1-\cos\omega)^2\omega\sin\omega>0$, $\omega=\alpha T/2$. For large $m$, $dy/d\rho$ at one is nonzero. Thus the corrected polynomial $p_m$ satisfies
$$
 y^3\mid p_m,\quad \deg p_m\le m,\quad p_m'(a_m)=0,\quad
 p_m(a_m)\to\tfrac12,\qquad -\epsilon_m\le p_m\le1+\epsilon_m
$$
on $[0,1]$ for some $\epsilon_m\to0$. The lower bound here is not yet the one in (1).

To restore nonnegativity at no fixed cost, use a **stationary floor** on $[a_m,1]$. Choose $N=\lfloor m/5\rfloor$ and put
$$
 b(y)=1-\frac1N\sum_{j=1}^N\cos(2jt),\qquad t=\arcsin\sqrt y .
$$
Then $0\le b\le2$ and $b$ is bounded below by a positive constant independent of large $m$ on $[a_m,1]$. Indeed for $N\sin t\ge2$ the geometric sum gives $b\ge1/2$. Otherwise $Nt$ stays bounded and bounded away from zero since $t\ge T/(4m)$; the Riemann sums converge uniformly on this compact range of $v=Nt$ to $\int_0^1(1-\cos(2vx))dx>0$. Set
$$
 F_m(y)=\int_0^{b(y)} z^2(z-b(a_m))^2\,dz .
$$
This polynomial has degree at most $5N$, is divisible by $y^3$ since $b(0)=0$, and has zero derivative at $a_m$. It is uniformly bounded and is at least a fixed $\eta>0$ on $[a_m,1]$: the integral is continuous and strictly positive for upper endpoints bounded away from zero and $b(a_m)\in[0,2]$, on a compact parameter set. Replacing $p_m$ by $p_m+\epsilon_m F_m/\eta$ therefore gives all the hypotheses of (1) at $a_m$ with $B_m=1+o(1)$ and value still tending to $1/2$.

## 4. Passing to an exact symmetric track

Write $E_m$ for the minimum in section 1 at degree parameter $m$. Whenever $E_m(a_m)>1$, (1) now yields $E_m(a_m)^2\le 2+o(1)$. If $E_m(a_m)\le\sqrt2$, use continuity and divergence at zero to choose $0<a_m^*\le a_m$ with $E_m(a_m^*)=\sqrt2$. Otherwise take $a_m^*=a_m$. In both cases
$$
 E_m(a_m^*)\ge\sqrt2,\qquad E_m(a_m^*)\to\sqrt2,\qquad
 T_m=4m\arcsin\sqrt{a_m^*}\le T
$$
for all sufficiently large $m$. Apply section 2 at $a_m^*$. The palindromes have exact closure and zero area. By (3) their nominal scalars tend to zero and their scale derivatives at one are exactly zero.

For precision, on $[0,1]$ let $v_m$ be their directions multiplied by $T_m$. Pass to a weak-star limit $v$ in $L^\infty$ with $|v|\le T$. Then $v(1-s)=v(s)$ a.e. and $\int v=0$. The nominal quaternions and their first scale derivatives converge along a further subsequence uniformly in time to those for $v$. Indeed the equations for the two fields are
$$
 Q'=Qv_m/2,\qquad Z'=(Zv_m+Qv_m)/2,\qquad Q(0)=1,\quad Z(0)=0
$$
with horizontal vectors identified with pure quaternions. They give uniform bounds and equicontinuity; pass in the integral equations by uniform convergence of the fields and weak-star convergence of the velocities. Uniqueness identifies the limits. Thus both endpoint scalar conditions hold exactly for $v$.

Finally $L=\int_0^1|v|>0$ since zero velocity would give scalar one. Reparametrize the primitive by normalized arclength $\tau(s)=L^{-1}\int_0^s|v|$. Its arclength representative has velocity $L u$ with $|u|=1$ a.e., and reparametrization preserves the quaternion endpoint at every scale by substitution in the integral equation (constant portions contribute nothing). Since $\tau(1-s)=1-\tau(s)$ and the closed primitive takes opposite values at reflected times, the new primitive does too, hence $u(1-\tau)=u(\tau)$ a.e. The signed area vanishes by this symmetry. Dividing the primitive by $L$ gives the normalized $x$ in the question. This is a feasible symmetric track of length $L\le T$. The reverse infimum inequality is inclusion, proving equality.
