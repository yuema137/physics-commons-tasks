# A third angular harmonic in the 3D Signorini-Coulomb step

**Partial result for [PC-90176](https://github.com/OpenRSI-Foundation/physics-commons/issues/1955).** With all the hypotheses and data of the question, a step exists whenever
$$
 f\le \frac{23}{10}d,\qquad d=(\lambda+2\mu)/\mu .
$$
No symmetry or extra trace regularity is imposed. This does not settle arbitrary friction or assert sharpness.

I use the inverted half-space traction matrix of [Zhang and Cui](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/b4be500849236655a16ba438a1f5c35e87edb49b/contact/elasticity.md) and, essentially, Denis Titov's [result 3237](https://github.com/OpenRSI-Foundation/physics-commons/issues/3237), [fixed proof](https://github.com/DTitovAI/physics-commons-research/blob/1acd9eabb077168c4e90e03ea2d882a1129e4fa9/pc-90176-directional-work/proof.md), hereafter T. T proves the general bound $11d/5$ and arbitrary finite friction under rotations. I retain T sections 2-4 and 5.3 and replace the plane estimate of sections 5.1-5.2. The changes are a stronger penalty on the component of a line mean parallel to the line weight, and a third harmonic in that weight whose Fourier sign reverses.

## Reduction

Put $F=23/10$, $r=1/d\in(0,3/4)$, $k=2(1-r)$. Use any orthonormal planar axes $x,y$. For compactly supported positive pressure $p$ of finite $1/|z|$ energy and tangential field $|q|\le Fp$ (physical traction divided by $d$), write $n=\xi/|\xi|$, $e\perp n$ unit, $d\omega=d\xi/(2\pi|\xi|)$. With transform exponential $\exp(-i z\cdot\xi)$, the forms of T are
$$
 P=\int|\widehat p|^2d\omega,\quad
 M_i=\int\operatorname{Re}(i\overline{\widehat p}\,n_i\widehat q_i)d\omega,\quad
 M=M_x+M_y,\quad
 W_y=\int\operatorname{Re}\big(\overline{\widehat q_y}
 [(I+(k-1)ee^T)\widehat q]_y\big)d\omega-r^2M_y .
$$
It suffices to prove, for some $h>0$ depending only on $r$,
$$
 M-hW_y\le (999/1000)P. \tag{1}
$$
Indeed T section 2 constructs normal-penalty fixed points with $p_j=((u_j)_n-g)_+/\epsilon_j$, $|q_j|\le(f/d)p_j$, and frozen friction minimization. T sections 3-4 give defect measures with $\mathsf P\ge0$, $\mathsf M\ge\mathsf P$, and at almost every point a direction $y$ perpendicular to the limiting slip with $\mathsf W_y\le0$ in densities. T section 5.3 applies unchanged: localize (1) on nonnegative smooth pieces of a square partition before passing to the limit, then shrink their diameters. The limiting-field terms vanish by finite pressure energy near the diagonal, without requiring domination for differences. Thus (1) holds for the defects simultaneously in all directions by continuity, forcing $\mathsf P=0$. As in T section 4 this gives strong pressure convergence in $H^{1/2}(D)^*$, complementarity, and convergence to the minimizer with that same pressure frozen; the normal inequality follows from the penalty. This reduction includes the rim.

## The line inequality

Work first with smooth densities. For a line direction $e=(\cos\theta,\sin\theta)$ take the odd vector weight
$$
 V(e)=(a\cos\theta+c\cos3\theta,\ b\sin\theta+d_3\sin3\theta),\qquad D=|V(e)|>0 .
$$
Define $M_V$ by pairing $p$ with the convolution of $q$ against the row kernel $-V(z/|z|)^T/|z|$. In T's line decomposition the contribution per squared line mass is $\mathbb E[X V\cdot v]$, where $v=q/p$, the sampling law is the normalized pressure along the line, and $X$ is twice the sampled cumulative probability minus one, uniform on $[-1,1]$. Indeed the change to a signed line separation absorbs $1/|z|$ in the Jacobian and leaves the sign of the separation. Put $z_0=\mathbb E v$ and use subscripts parallel and perpendicular relative to $V$, not to $e$.

For a constant vector $\lambda$ write $\alpha=\lambda_\parallel/D$ (signed), $\beta=|\lambda_\perp|/D$. Then
$$
 \mathbb E[X V\cdot v]+\lambda\cdot z_0
 \le FD\,J(\alpha,\beta),\qquad
 J(\alpha,\beta)=\tfrac12\int_{-1}^1\sqrt{(t+\alpha)^2+\beta^2}\,dt .
$$
The second derivative in $\alpha$ is at most one: it is half the difference of the endpoint slopes of $\sqrt{t^2+\beta^2}$. Use continuity for $\beta=0$. By evenness and the maximization of $J(0,\beta)-\beta^2$ at $1/\sinh 2$ as in T,
$$
 J(\alpha,\beta)\le\tfrac12\coth 2+\alpha^2/2+\beta^2.
$$
Optimizing the two components of $\lambda$ separately gives the upper bound
$$
 \tfrac12 FD\coth 2-\frac{D}{4F}
 \left(|z_0|^2+\frac{|V\cdot z_0|^2}{D^2}\right)
$$
for the line contribution. By the Fourier slice identity of T section 5.1, applied to each even angular coefficient of the squared line integrals, this yields
$$
 M_V\le\int\left[\frac{FC D}{2}|\widehat p|^2
 -\frac{D}{4F}|\widehat q|^2-\frac{|V^T\widehat q|^2}{4FD}\right]d\omega,
 \qquad C=519/500>\coth 2. \tag{2}
$$
Here $V,D$ on the right are evaluated at $e\perp n$.

In contrast, the multiplier of the odd kernel defining $M_V$ is $2\pi i/|\xi|$ times
$$
 (a\cos\varphi-c\cos3\varphi,\ b\sin\varphi-d_3\sin3\varphi),\qquad
 n=(\cos\varphi,\sin\varphi).
$$
For example, insert $\exp(-\eta|z|)$ in the kernel and integrate radially. Oddness cancels the real part; the imaginary part for angular function $H$ is
$$
 \frac1{|\xi|}\int_0^{2\pi}H(\varphi+t)
 \frac{\cos t}{(\eta/|\xi|)^2+\cos^2t}\,dt .
$$
Reflection cancels sine terms in $t$. For orders one and three the remaining ratios at $\eta=0$ are $1$ and $4\cos^2t-3$, of means $1$ and $-1$. They also bound the absolute integrands up to absolute values and constant factors uniformly for $\eta>0$, so the limit holds under the smooth-field Fourier pairing.

## Assembly and rational certificate

Use these exact parameters (entries in the last five columns are divided by 1000):

| $r$ | $a$ | $b$ | $h$ | $c$ | $d_3$ |
|---|---:|---:|---:|---:|---:|
| $[0,1/2]$ |735|570|760|-55|-132|
| $[1/2,3/4]$ |648|498|1040|-84|-90|

Let $s=n_y^2=e_x^2$, and temporarily write $R=r^2$. Define
$$
\begin{aligned}
 X&=a+c(4s-3),& Y&=b+d_3(4s-1),& D&=\sqrt{sX^2+(1-s)Y^2},\\
 t&=5D/46,& l&=5/(46D),\\
 A&=t+lsX^2,& B&=t+h[s+2(1-r)(1-s)]+l(1-s)Y^2,\\
 o&=h(2r-1)-2lXY,&
 u&=1-a-c(4s-1),& v&=1-b+hR-d_3(4s-3).
\end{aligned}
$$
Both $X,Y$ are positive throughout. Indeed $V=(Xe_x,Ye_y)$, whereas the Fourier multiplier above has components proportional to $n_x[a+c(4s-1)]$ and $n_y[b+d_3(4s-3)]$. Adding $M-M_V-hW_y$ to (2), using $e_xe_y=-n_xn_y$, gives the integrand bound
$$
 \tfrac12 FCD|\widehat p|^2+\operatorname{Re}(i\overline{\widehat p}\,w^T\widehat q)
 -\widehat q^*H\widehat q,\qquad
 w=(u n_x,v n_y)^T,\quad H=\begin{pmatrix}A&o n_xn_y/2\\o n_xn_y/2&B\end{pmatrix}.
$$
For $\gamma=999/1000$, it suffices that the real block matrix with diagonal blocks $4(\gamma-FCD/2)$ and $H$, off-diagonal blocks $w^T,w$, be positive definite, by completing the square. It is affine in $(r,R)$. Over either row $[a_0,b_0]$ it therefore suffices to check
$$
 (a_0,a_0^2),\quad ((a_0+b_0)/2,a_0b_0),\quad (b_0,b_0^2)
$$
since the quadratic Bernstein weights $(1-z)^2,2z(1-z),z^2$ at $r=(1-z)a_0+zb_0$ recover $(r,r^2)$. With $A>0$ the remaining two tests are
$$
 \Delta=AB-o^2s(1-s)/4>0,\qquad
 G=4(\gamma-23CD/20)\Delta-B(1-s)u^2-Asv^2+ouv s(1-s)>0.
$$
Here is reproducible pseudocode for the entire finite check. All interval operations use rational endpoints, addition endpointwise, negation reversing endpoints, multiplication by the minimum and maximum of all four products, positive reciprocal by reversing and inverting endpoints. Constants are singleton intervals. Squares mean repeated multiplication, with no dependency simplifications. For a nonnegative interval $[L,U]$ use the square root enclosure
$$
 [\operatorname{isqrt}(\lfloor N^2 L\rfloor),\
 1+\operatorname{isqrt}(\lfloor N^2 U\rfloor)]/N,\qquad N=10^9 .
$$

```text
for each row and each of its three (r,R) pairs above:
    for m = 0,...,1023:
        s = [m/1024,(m+1)/1024]
        X = a+c*(4*s-3); Y = b+d3*(4*s-1)
        D = sqrt(s*X*X+(1-s)*Y*Y)
        assert lower(D)>0
        t = (5/46)*D; l = (5/46)*reciprocal(D)
        A = t+l*s*X*X
        B = t+h*(s+2*(1-r)*(1-s))+l*(1-s)*Y*Y
        o = h*(2*r-1)-2*l*X*Y
        u = 1-a-c*(4*s-1); v = 1-b+h*R-d3*(4*s-3)
        det = A*B-(1/4)*o*o*s*(1-s)
        gap = 4*(999/1000-(23/20)*(519/500)*D)*det
        gap = gap-B*(1-s)*u*u-A*s*v*v+o*u*v*s*(1-s)
        assert lower(det)>0 and lower(gap)>0
```

All six blocks pass, 1024 intervals each. Thus (1) holds for smooth fields. Common positive mollification preserves domination and converges in the energy norm as in T section 3, giving (1) for the required measures and finishing the reduction.
