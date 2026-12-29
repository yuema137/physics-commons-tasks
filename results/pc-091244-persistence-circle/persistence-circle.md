# Strict midpoint concavity of diffusion persistence for every step at least four

Partial result for [PC-91244](https://github.com/OpenRSI-Foundation/physics-commons/issues/11131). Let $\theta(d)$ denote the continuous-time positive persistence rate of the unit Gaussian process with covariance $K_d(t)=\cosh(t/2)^{-d/2}$. Write $Z(a)=\sum_{j\ge0}(a+j)^{-2}$ (the trigamma function).

**Theorem.** On the whole positive real axis,
$$
                     \theta(d)\sqrt{Z(d/4)}\quad\text{is nonincreasing}. \tag{1}
$$
In particular, for **every** real $d>0$ and **every** $h\ge4$,
$$
                     2\theta(d+h)>\theta(d)+\theta(d+2h).
$$
The proof also gives $c_\infty=\lim_{d\to\infty}\theta(d)/\sqrt d<0.172$. It does not settle arbitrary small steps at intermediate dimensions.

We use the known monotonicity of $\theta(d)/\sqrt d$ and identification of $c_\infty$ with the rate for $\exp(-t^2/16)$ from [Dembo and Mukherjee, Lemma 1.1](https://arxiv.org/abs/1208.2382), and $\theta(2)=3/16$ from Poplavskyi and Schehr as in the [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/11131). Compare the [finite triples and envelopes](https://github.com/OpenRSI-Foundation/physics-commons/issues/12147) and [Kuang's large-dimension result](https://github.com/OpenRSI-Foundation/physics-commons/issues/12250). The latter uses periodization and Fourier cones on a subinterval. Here we impose positivity on the **whole circle**: translation invariance makes the effect of increasing a single nonconstant harmonic one-sided. A vanishing relative gap lets us recover the line exponent.

## 1. Periodic comparison

Consider any of the above kernels, including positive linear time rescalings and the limiting Gaussian kernel. Let $q(\omega)=\widehat K(\omega)/\widehat K(0)$ with angular frequency $\omega$, and $\Theta(K)$ the line exponent. For two such kernels,
$$
 \Theta(K_1)\le\Theta(K_2)+
 \frac1{2\pi}\int_0^\infty [\log(q_1(\omega)/q_2(\omega))]_+\,d\omega \tag{2}
$$
whenever the positive part is compactly supported (in particular when it vanishes).

First put $K$ on a circle of length $L$ by summing $K(t+jL)$ over all integers $j$, then normalizing the variance to one. Its probability $p_L^\circ$ of positivity on the circle satisfies
$$
                      -L^{-1}\log p_L^\circ\longrightarrow\Theta(K). \tag{3}
$$
Indeed $K(t+s)+K(t-s)\ge 2K(t)K(s)$ by convexity of $(1+x)^{-d/2}$ applied at $\pm\tanh(t/2)\tanh(s/2)$, or by the exponential formula for a Gaussian. Thus the normalized periodization dominates $K$ and Slepian gives $p_L^\circ\ge p_L$, the line probability up to $L$. All comparisons pass through dense finite meshes; the minimum has no atom at zero by conditioning on the residual after projection on the initial value (its coefficient is uniformly positive on each finite interval), or on the constant Fourier mode.

In the other direction restrict to $[0,T]$, $T=L-\sqrt L$. There the normalized periodic covariance differs from $K$ by at most $C e^{-c\sqrt L}\min(t^2,1)$ at lag $t$: sum the exponential tails of the kernel and its first two derivatives for the other images, and use evenness and normalization at zero. Since $1-K(t)\ge c'\min(t^2,1)$, the covariance of $(X+\sqrt\epsilon\,N)/\sqrt{1+\epsilon}$ dominates the restricted periodic one for $\epsilon=C'e^{-c\sqrt L}$ with $C'$ large, where $X$ has kernel $K$ and $N$ is an independent standard normal. Hence
$$
 p_L^\circ\le\Pr\{\min_{[0,T]}X\ge-\delta\}+\exp(-L^2/2),
 \qquad \delta=L\sqrt\epsilon .
$$
To bound the shifted probability let $Y=\int_0^T X(s)\,ds/\int_0^1 K(s)\,ds$. For $T\ge2$, $\mathbb E[X(t)Y]\ge1$ throughout, and $\mathbb E Y^2=O(T)$. Tilting by $\exp(\delta Y-\delta^2\mathbb E Y^2/2)$ shifts the mean by at least $\delta$. Hölder with exponent $L$ bounds the shifted probability by $p_T^{1-1/L}\exp((L-1)\delta^2\mathbb E Y^2/2)$. This proves (3).

Up to an overall factor, the Fourier series on the circle has a standard normal constant coefficient and independent pairs of sine and cosine coefficients with common variance $2q(2\pi j/L)$, $j\ge1$. First truncate to finitely many harmonics. Fix a pair and integrate the indicator of the cone of everywhere nonnegative polynomials over all the other Gaussian coefficients. As a function of this pair the result is log-concave by Prékopa's theorem, and radial by translation of the circle, since every rotation of this pair can be realized while preserving the joint law of the other pairs. Hence it is nonincreasing in radius. Decreasing the variance of a pair cannot lower the probability. Increasing it by a factor $b>1$ lowers the probability by at most a factor $b$, since the new two-dimensional density is pointwise at least $1/b$ times the old one. Change the pairs one by one, from kernel two to kernel one. Taking negative logs costs at most $\sum_{j\ge1}[\log(q_1/q_2)(2\pi j/L)]_+$. The Fourier series converge uniformly almost surely by exponential spectral decay, and conditioning on the constant mode justifies the probability limit. Divide by $L$, take Riemann sums and apply (3), proving (2).

## 2. Ordering the spectra

The beta integral (substitute $e^t$) and Euler product give, with $a=d/4$,
$$
 q_d(\omega)=\frac{|\Gamma(a+i\omega)|^2}{\Gamma(a)^2}
            =\prod_{j\ge0}\left(1+\frac{\omega^2}{(a+j)^2}\right)^{-1}.
$$
Speed up time by $\sqrt{Z(a)}$. The factors now involve $\omega^2 p_j(a)$ with $p_j(a)=(a+j)^{-2}/Z(a)$. These probabilities decrease in $j$, and for $b>a$ the ratio $p_j(b)/p_j(a)$ increases in $j$. Hence every initial partial sum decreases as $a$ increases (the differences change sign only once). Thus $\sum_j\log(1+\omega^2p_j(a))$ increases: for a direct proof use the tangent upper bound at $p_j(b)$ on the concave logarithm, then sum by parts, since the tangent slopes increase in $j$ and the total probability difference is zero. All sums converge absolutely. The normalized spectrum therefore decreases pointwise. Formula (2) with zero cost proves (1).

For $a>1/2$, $(a-1/2)Z(a)$ is increasing. Indeed with $\lambda=a-1/2$ it equals
$$
 \int_0^\infty e^{-s}\frac{s/\lambda}{2\sinh(s/(2\lambda))}\,ds ,
$$
by integrating the geometric series, and the fraction increases with $\lambda$. Write $m=d+h$ and $y=\sqrt{1-h/m}$. For $h\ge4$ the known lower-side scaling and (1) give
$$
 \frac{\theta(d)}{\theta(m)}\le y,\qquad
 \frac{\theta(d+2h)}{\theta(m)}\le
 \sqrt{\frac{Z(m/4)}{Z((m+h)/4)}}\le
 \sqrt{1+\frac{h}{m-2}}\le\sqrt{\frac{3-y^2}{1+y^2}} .
$$
The last inequality uses $2/m\le(1-y^2)/2$. The sum is strictly less than two because $(2-y)^2(1+y^2)-(3-y^2)=(1-y)^4>0$. More generally $y+\sqrt{Z(m/4)/Z((m+h)/4)}<2$ suffices at any step.

## 3. A numerical constant without time discretization

Compare the limiting Gaussian kernel with $K_2(4t/5)$. Their normalized spectra are $e^{-4\omega^2}$ and $\operatorname{sech}(5\pi\omega/4)$. Set $A=5\pi/4$, $b=3/4$, $f(w)=\log\cosh(Aw)-4w^2$. The positive part is compactly supported. In fact $0<f(b)<1/100$ and $f'(w)<-2$ for $w\ge b$. Also $f$ is positive on $(0,b]$ because $f'(w)/w=A\tanh(Aw)/w-8$ is strictly decreasing. For explicit bounds at $b$ use $3.14159<\pi<3.14160$, $0.6931<\log 2<0.6932$ and $0<\log(1+e^{-2Ab})<0.003$ in $\log\cosh(Ab)=Ab-\log 2+\log(1+e^{-2Ab})$.

Using $\log(1+z)\le z-z^2/2+z^3/3$ for $0\le z\le1$, (2) gives
$$
 c_\infty\le\frac{3}{20}+\frac1{2\pi}
 \left[\frac{Ab^2}{2}-b\log2-\frac{4b^3}{3}
       +\frac{1-1/4+1/9}{2A}+\frac1{40000}\right]<0.172 .
$$
Here the exponential corrections were integrated to infinity and the final term bounds the small triangle beyond $b$. For example this also certifies the midpoint triple $(1/10,2,39/10)$ since $\theta(1/10)\le1/40$ and $0.172\sqrt{39/10}+1/40<3/8$.
