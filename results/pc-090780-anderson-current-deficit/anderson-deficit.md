# A strong-coupling lower bound on the backscattering denominator

Partial result for [PC-90780](https://github.com/OpenRSI-Foundation/physics-commons/issues/5798). Use precisely its Lorentzian leads, preparation, spin multiplicity and symmetrized current. Put
$$
 a=eV/2,\qquad u=U/2,\qquad
 b=65536\Gamma+8u,\qquad L^2=32768\Gamma b .
$$
Here $u$ is an energy, not a dimensionless coupling.

**Result.** At fixed $a>0$, take any cluster value of the time-averaged mean current at each finite $D,T$, then any cluster value as $D\to\infty$, then as $T\downarrow0$. Such choices exist. Denote the result by $I_*$ and put $B_*(a)=2a-hI_*/(2e)$. For every choice,
$$
 B_*(a)>0,\qquad
 \liminf_{a\downarrow0}\frac{B_*(a)}{2a^3/(3\Gamma^2)}
 \ \ge\ \left(1+\frac{u^2}{2L^2}\right)^2.                 \tag{1}
$$
In particular this holds for the problem's ordinary current limits whenever defined, since ordinary convergence implies Cesàro convergence. In that case $(2e/h)B_*=I_b^0$. The bound is sharp at zero interaction and forces at least quadratic growth in $U/\Gamma$ of the normalized lower coefficient at strong coupling. The constants are deliberately coarse. No regularity in bias or choice of cluster state is assumed.

[Cornean, Moldoveanu and Pillet](https://arxiv.org/abs/1707.03524) give a nonperturbative transient current formula; their [steady-state expansion](https://arxiv.org/abs/1305.4410) requires sufficiently small interactions and spectral hypotheses. The issue gives the free cubic coefficient and discusses the stronger physical predictions based on Fermi-liquid theory. Here the new point is a bound on **every** limiting current at arbitrary interaction, including the growth in (1), without a Fermi-liquid assumption. This settles the sign obstruction independently of uniqueness, not ordinary convergence, noise or the Fano factor.

## 1. Extracting the current without assuming relaxation

Fix $D,T$ and pass along a subsequence of Cesàro times to an invariant state $\varphi$ by weak-star compactness (the CAR algebra is separable). Spin symmetry and particle-hole transformation combined with lead exchange preserve the preparation and commute with the evolution. For the latter map send $d\mapsto d^\dagger$ and $c_L(\omega)\mapsto-c_R^\dagger(-\omega)$ and conversely, for each spin. This preserves the centered dot interaction up to an irrelevant scalar and uses $f_L(\omega)=1-f_R(-\omega)$. Thus $\varphi(n_\sigma)=1/2$.

Use the Hilbert space obtained by quotient and completion for
$$
 (A,B)=\varphi(\{A^\dagger,B\}),\qquad W(t)A=\tau^t(A)=e^{-itH_1}A .
$$
The norm is at most $\sqrt2$ times operator norm; invariance gives a strongly continuous unitary group. For one spin let $\mu$ be the probability spectral measure of $H_1$ at $d$, so $(d,W(t)d)=\int e^{-itx}d\mu(x)$. With $g=f_L-f_R$ the mean cluster current is
$$
 I_{D,*}=\frac{2e}{h}\pi\int g(x)\Gamma_D(x)\,d\mu(x),
 \qquad \Gamma_D=2\pi v_D^2 .                              \tag{2}
$$

Here is a derivation to address the initial state and normalization. Write $c_\pm=(c_L\pm c_R)/\sqrt2$. Only the plus field couples, with amplitude $\sqrt2v_D$; the minus field evolves freely. For any odd dot/plus polynomial $A$, Wick expansion of $\omega_0(c_-^\dagger(v_D,t)A)$ contracts the first field only against plus annihilators, with weight $e^{ixt}v_D(x)g(x)/2$. The signed deletion of these annihilators is $\{c_+^\dagger(x),A\}$, in smeared notation. This extends by norm continuity after smearing. For $A=d(t)$ the anticommutator in this identity is
$$
 -i\sqrt2\,v_D(x)\int_0^t e^{-ixs}\{d^\dagger(s),d(t)\}\,ds .
$$
Indeed solve the linear lead-creation equation up to $t$ for its initial field and use the vanishing equal-time anticommutator. All such identities can first be paired with $L^2$ test functions; the finite time source is bounded since $v_D\in L^2$.

The current per spin is $ie/\sqrt2$ times the mixed product minus its adjoint. Thus its expectation is $e$ times the real part of the integral over $0\le r\le t$ of
$$
 \left(\int e^{ixr}v_D(x)^2g(x)\,dx\right)
 \omega_0\big(\tau^{t-r}\{d^\dagger,d(r)\}\big).
$$
The bracket is integrable in $r$ by two integrations by parts at fixed positive temperature. For each fixed lag, averaging in $t$ gives the invariant expectation along the same subsequence; dominated convergence and Fourier inversion give $e\pi\int v_D^2 g\,d\mu$ per spin, proving (2).

## 2. A positive self-energy measure with controlled low-energy mass

Set $Y=(2n_{\bar\sigma}-1)d_\sigma$ and suppress $\sigma$. In the Hilbert space above it has norm one and is orthogonal to $d$ and the same-spin lead annihilators, by the CAR and half filling. Let $P$ project onto the closed span of $d$ and those lead annihilators and $Q=1-P$. The equations of motion give
$$
 H_1 d=c_L(v_D)+c_R(v_D)+uY .
$$
Lead vectors map by multiplication by energy and coupling to $d$. In particular removing the bounded off-diagonal operator $u(|Y\rangle\langle d|+|d\rangle\langle Y|)$ leaves $P$ reducing: its restriction on the natural multiplication domain there is already self-adjoint (the conjugate one-particle space in annihilator notation). Equivalently its resolvent maps $P$ onto the corresponding domain for both signs of the imaginary part. Write $H_Q$ for the remaining restriction to $Q$, $\nu$ for its probability spectral measure at $Y$. Schur complementation gives, for $\Im z>0$,
$$
 G_D(z)=\int\frac{d\mu(x)}{z-x}
 =\left[z-\frac{\Gamma D}{z+iD}-u^2\int\frac{d\nu(x)}{z-x}\right]^{-1}.       \tag{3}
$$
The lead term is the integral of $2v_D^2/(z-x)$. The crucial further estimate is
$$
 \nu([-L,L])\ge 1/2.                                      \tag{4}
$$
Merely knowing its total mass would not suffice when removing the cutoff.

Compare full dot operators with isolated atomic evolution, denoted by a subscript `at`, in operator norm. For $0\le t\le1/b$ put $E(t)=\max_\sigma\|d_\sigma(t)-d_{\sigma,\mathrm{at}}(t)\|$. Eliminating each lead in the integrated dot equation yields
$$
 E(t)\le \sqrt{2\Gamma t}+\Gamma t+5u\int_0^t E(s)\,ds.
$$
Indeed the integrated free source has squared CAR norm $\int 2v_D^2|\int_0^t e^{-ixs}ds|^2dx\le2\Gamma t$ by Plancherel. The retarded kernel is $\Gamma D e^{-Dr}$ for positive lag, with integral at most $\Gamma$. The nonlinear difference of the two $Y$ operators is at most $5E$ by expanding the number operator difference. Gronwall gives $E(t)\le5\sqrt{\Gamma t}$, uniformly in $D$. In Hilbert norm the errors on $d,Y$ are therefore at most $8\sqrt{\Gamma t},36\sqrt{\Gamma t}$ respectively.

Write $Z(t)=e^{-itH_Q}Y$. Bounded-perturbation Duhamel gives
$$
 Z(t)=W(t)Y+iu\int_0^t W(t-s)d\,(Y,Z(s))\,ds .
$$
The atomic counterpart has left side $Y$ and scalar factor one: the isolated generator interchanges $d,Y$ with coefficient $u$. Subtracting, using $ut\le1/8$ and Gronwall again, gives
$$
 \|Z(t)-Y\|_{\varphi}\le (36+8ut)e^{ut}\sqrt{\Gamma t}\le50\sqrt{\Gamma t}.
$$
Average half its squared norm from zero to $1/b$. Then
$$
 \int [1-\operatorname{sinc}(x/b)]\,d\nu(x)\le625\Gamma/b.
$$
Here $\operatorname{sinc}(r)=\sin(r)/r$, continuously extended. The bracket is at least $\min(r^2,1)/10$ at $r=x/b$, by Taylor through degree five for $|r|\le2$ and the trivial bound beyond. Since $L\le b$, the mass outside $[-L,L]$ is at most $6250\Gamma b/L^2<1/2$, proving (4).

## 3. Passing to the two outer current limits

At fixed $T$ take subsequences in $D$ for vague convergence of both probability measures to subprobabilities. Cauchy kernels vanish at infinity so (3) passes to the limit, with lead term $-i\Gamma$. In (2), $g\Gamma_D\to g\Gamma$ uniformly by decay. Then take subsequences as $T\downarrow0$ in the same way. Compact-set upper semicontinuity preserves (4) at each step. For clarity, at both wide-band stages we have
$$
 G(z)=\frac1{P(z)+i\Gamma},\qquad P(z)=z-u^2\int\frac{d\nu(t)}{z-t},\qquad
 \Im P(z)\ge\Im z .
$$
In particular $|G|\le1/\Gamma$, so the corresponding $\mu$ has density $-\Im G(x+i0)/\pi\le1/(\pi\Gamma)$ by Poisson inversion. This uniform density bound allows replacing $g$ by the window indicator in the second limit (the $L^1$ error tends to zero), and the endpoints have zero limiting mass. Thus, with $H(z)=i+\Gamma G(z)$ and $w(x)=\Im H(x+i0)$,
$$
 B_*(a)=\int_{-a}^a w(x)\,dx,\qquad |H|^2\le\Im H\le1 .
$$
The disk inequality follows by substitution since $H=iP/(P+i\Gamma)$. For $y>0$, (4) implies
$$
 \frac{\Im H(iy)}y\ge \frac{A(y)}{\Gamma+yA(y)},\qquad
 A(y)=1+\frac{u^2}{2(L^2+y^2)}.                            \tag{5}
$$
Indeed $\Im P(iy)\ge yA(y)$ and the real part of $P$ can only increase $\Im H$ at fixed imaginary part.

## 4. From imaginary frequency to a real bias window

This step must be uniform in the spectral measures, which can vary with bias. Write $M=B_*(a)$. The bounded Herglotz function $H$ has representing measure $w(t)dt/\pi$ and no linear term. Taking a first moment eliminates the real additive constant:
$$
 \int_{-a}^a x\,\Re H(x+i0)\,dx
 =\frac1\pi\int_{\mathbb R} w(t)
 \left[t\log\left|\frac{t+a}{t-a}\right|-2a\right]dt .
$$
For example, first use $x+i\epsilon$ and integrate in $x$. The logarithm becomes half the log of the ratio of squared distances plus $\epsilon^2$ in numerator and denominator, with an additional term bounded by $\pi\epsilon$ on compact sets. Endpoint logarithms are locally integrably dominated; on $|t|>2a$ subtract the constant kernel at $x=0$ to obtain a uniform $O(a^3/t^2)$ tail.

The bracket is at least $-2a$ inside and at least $2a^3/(3t^2)$ outside by the log series. Cauchy-Schwarz and the disk inequality bound the left side above by $\sqrt{2a^3M/3}$. Using the Poisson formula for $\Im H(iy)/y$ and (5) therefore gives
$$
 \sqrt{\frac{M}{2a^3/3}}\ \ge\
 \frac{A(y)}{\Gamma+yA(y)}-\frac{M}{\pi y^2}-\frac{3M}{\pi a^2}.
$$
This already forbids $M=0$ for every positive bias. Along any small-bias sequence with bounded $M/a^3$, take $y=\sqrt{a\Gamma}$; both error terms vanish. Sequences with unbounded ratio can be handled by taking a subsequence realizing the liminf if finite. This proves (1) with the order of limits unchanged for any existing ordinary limits.
