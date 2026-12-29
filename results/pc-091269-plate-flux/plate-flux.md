# Asymmetric flux comparison for a clamped plate under tension

**Partial answer to [PC-91269, proposal 11396](https://github.com/OpenRSI-Foundation/physics-commons/issues/11396).** The proposed inequality holds with coefficient **one** for every positive tension in dimensions two and three, without any sign assumption. In every fixed dimension it also holds for all sufficiently large $\tau R^2$, with a threshold independent of the open set. I do not settle the entire range in dimensions four and above.

I use the signed-data rearrangement theorem in [Freitas and Leylekian (FL), Theorem 2.1](https://arxiv.org/abs/2507.07040v1). Their Remark 5.2 identifies the mismatch of boundary fluxes if both signs are rearranged with the tension shift. The idea is to use that shift **only on the larger side**, and pay for its possible negative energy using the **original** flux on the smaller side. The cost on the larger side improves with tension by a radial Riccati comparison.

The [proposers' analysis](https://github.com/DelicateNorman/clamped-plate-positive-tension/blob/41ec45c19f5e9983eac1a890318266411c4a2550/proof.md) treats small tensions and selected planar parameters via a different calibration. [Submission 12353](https://github.com/OpenRSI-Foundation/physics-commons/issues/12353) gives uniform factors below one in dimensions two and three and a domain-dependent large-tension criterion. The zero-tension two-ball argument goes back to [Ashbaugh and Benguria](https://doi.org/10.1215/S0012-7094-95-07801-6); I include a scalar verification of the zero-tension comparison needed here. No positive first mode on the competing set or high-dimensional zero-tension theorem is used.

## 1. Radial cost of prescribing the flux

Scale to $R=1$ and write $\tau$ for the scaled tension. Write $V=|B_1|$, $\nu=n/2-1$, $j_i$ for the successive positive zeros of $J_\nu$, $l_i=j_i^2$, and $j=j_1$. Let $\Lambda_\tau$ be the first **radial** clamped value on $B_1$. Proving a lower bound by this trial value is sufficient. Put
$$
 \Lambda_\tau=x^2 y^2,\qquad y^2=x^2+\tau,\qquad q=x|_{\tau=0}.
$$
The radial Dirichlet Laplacian on $B_a$ has eigenvalues $l_i/a^2$. For normalized real radial eigenfunctions $\phi_i$ one has
$$
 (\int\phi_i)^2=Va^n\,2n/l_i .
$$
Indeed integrate the eigen-equation and use the Rellich identity $a\int_{\partial B_a}|\partial_n\phi_i|^2=2l_i/a^2$ with constant normal derivative (or integrate the Bessel functions directly).

On radial $H^2\cap H^1_0(B_a)$ let
$$
 Q_\tau(v)=\int[(\Delta v)^2+\tau|\nabla v|^2-\Lambda_\tau v^2],
 \qquad F(v)=\int -\Delta v .
$$
The flux kernel is exactly the radial clamped subspace. In the Dirichlet expansion the energy diagonal is $d_i=(l_i/a^2)^2+\tau l_i/a^2-\Lambda_\tau$ and the flux coefficients are $f_i=(l_i/a^2)\int\phi_i$. We have $j<x<j_2$: the first Dirichlet mode alone is not clamped, and a combination of the first two with both coefficients nonzero is clamped. Compactness gives attainment. Away from the poles define
$$
 S_\tau(a)=V^{-1}\sum_i f_i^2/d_i
 =2n a^n\sum_i\frac{l_i}{(l_i-x^2a^2)(l_i+y^2a^2)} . \tag{1}
$$
At $a=1$ this vanishes: the clamped radial minimizer is stationary on the flux kernel, so its coefficients are proportional to $f_i/d_i$ and have zero flux. Conversely, as a function of the trial eigenvalue between the first two Dirichlet plate poles the sum is strictly increasing, so the root is unique.

For $0<a<1$ the form is strictly positive on the flux kernel by scaling the clamped quotient. If $a<j/x$ it is positive definite; at equality it is nonnegative. If $j/x<a<1$ it has one negative direction. In the latter case $S_\tau(a)<0$: the vector with coefficients $f_i/d_i$ is form-orthogonal to the flux kernel, cannot itself lie in that kernel by strict positivity, and must carry the negative direction. This vector lies in the form domain since $\sum f_i^2/|d_i|$ converges. Splitting off its multiple gives, in either non-pole case,
$$
 Q_\tau(v)\ \ge\ F(v)^2/(V S_\tau(a)). \tag{2}
$$

## 2. Comparison on the negative branch

Write
$$
 X(a)=xa\,J_{\nu+1}(xa)/J_\nu(xa),\qquad
 Y(a)=ya\,I_{\nu+1}(ya)/I_\nu(ya).
$$
By the logarithmic derivatives of the standard Bessel products,
$$
 X=\sum_i\frac{2x^2a^2}{l_i-x^2a^2},\qquad
 Y=\sum_i\frac{2y^2a^2}{l_i+y^2a^2},\qquad
 S_\tau(a)=\frac{n a^{n-2}}{x^2+y^2}(X+Y).
$$
The Bessel equations give $aX'=x^2a^2-(n-2)X+X^2$, $aY'=y^2a^2-(n-2)Y-Y^2$. Therefore
$$
 S_\tau'=n a^{n-1}+(X-Y)S_\tau/a .
$$
In the variable $z=1-a^n$ the function $D_\tau(z)=-S_\tau(a)$ starts at zero and satisfies
$$
 D_\tau'=1+\frac{Y-X}{n a^n}D_\tau . \tag{3}
$$
On $j/x<a<1$, $X+Y<0$ and $Y>0$, hence $D_\tau\ge z$.

Testing with the zero-tension radial minimizer and integrating by parts gives $\Lambda_\tau\le q^4+\tau q^2$ by Cauchy-Schwarz. Thus $x\le q$, while $y\ge q$ since $\Lambda_\tau\ge q^4$. Throughout $j/x<a\le1$ the arguments of both ordinary Bessel ratios for tension $\tau$ and zero are in the same pole interval. By the displayed series $X_\tau\le X_0$ and $Y_\tau\ge Y_0$. Comparison in (3) yields
$$
 -S_\tau(a)\ge -S_0(a),\qquad j/x<a<1. \tag{4}
$$

## 3. Two low-dimensional scalar facts

For $n=2,3$ we use
$$
 q<2^{1/n}j,\qquad -S_0(a)\ge S_0(b)
 \quad(a^n+b^n=1,\ j/q<a<1). \tag{5}
$$
Here is a short reproducible verification. Set $A=(q/j)^4$ and take $A_*=16/5,49/20$ respectively. Then $A<A_*<2^{4/n}$. For details, $2.4<j<2.41$ in dimension two and $j=\pi$ in dimension three. Also $q<3.2,3.928$ respectively. To check these bounds put
$$
 F_d(s)=\sum_{k\ge0}\frac{(s/4)^k}{k!(d/2)_k}.
$$
For $n=2$, $F_2(-2.4^2)> .002$ and $F_2(-2.41^2)<-.002$; $F_4(-r^2)>0$ up to $3.2$ by its decreasing cubic truncation in $r^2$ through index 3, so $F_2(-r^2)$ decreases there. For $n=3$ use $\sin r/r$. At $Q=3.2,3.928$ respectively,
$$
 F_n(-Q^2)F_{n+2}(Q^2)+F_n(Q^2)F_{n+2}(-Q^2)<-.002 .
$$
All numerical series signs here follow by summing through index 20 with error below $10^{-20}$ by the term ratios. Since $F_n(-Q^2)<0$, the last sign says $X(1)+Y(1)>0$ for trial $x=y=Q$ by the Bessel ratios. Thus $q<Q$ by the root characterization. The bounds for $A$ follow using $3.14159<\pi<3.142$.

For $z=b^n$, $S_0(b)$ starts at zero and has derivative $1+(X_0(b)-Y_0(b))S_0(b)/(nb^n)$. By (3) it suffices to show
$$
 \frac{X_0(a)-Y_0(a)}{a^n}+\frac{X_0(b)-Y_0(b)}{b^n}\le0 .
$$
Divide by $4A$. Each radius $r$ contributes
$$
 \sum_i \frac{c_i r^{4-n}}{1-A c_i r^4},\qquad c_i=j^4/j_i^4 .
$$
The tail sum $\sum_{i>1}c_i=j^4/[2n^2(n+2)]-1<.084$ follows by expanding $\log F_n(-s)$ through degree two in the Bessel product. Both tails together are at most $2(.084)/(1-3.2(.084))<.24$.

For the two first terms put $s=b/a\in[0,1]$, $D=(1+s^n)^{4/n}$. The negative of their sum is
$$
 (1+s^n)\left(\frac1{A-D}-\frac{s^{4-n}}{D-As^4}\right) .
$$
Here $D<A$ and $D>As^4$ by the radius conditions. This expression exceeds $.29$ by the following rational check. Replacing $A$ by the upper bound, $D$ by a lower bound and the subtracted numerator and $s^4$ by upper bounds lowers the bracket. The bracket stays positive, permitting the lower prefactor.

```text
for (n,U) in [(2,16/5),(3,49/20)]:
    for i = 0,...,255:
        l=i/256; h=(i+1)/256
        d = largest integer m with m^n <= 10^(6*n)*(1+l^n)^4
        L=d/10^6
        if L>=U: continue
        assert L>U*h^4
        assert (1+l^n)*(1/(U-L)-h^(4-n)/(L-U*h^4)) > 29/100
```

All divisions here are rational and the integer search can use bisection on $[0,4000001]$. This proves (5).

## 4. Using only one shifted rearrangement

Let $u$ be real smooth and compactly supported in the given open set. Consider the two open sign sets, using $u$ and $-u$ respectively so the restrictions $U$ are positive and belong to $H^1_0$ there (truncate at positive levels). Their interior Laplacians are in $L^2$. The integrals $F=\int -\Delta U$ on the two sides agree, since $\int\Delta u=0$ and derivatives through order two vanish almost everywhere on the zero set by locality. They are nonnegative by exhaustion at regular positive levels and the divergence theorem. Energies and squared norms split exactly across the two sets, without claiming the parts are clamped.

For a sign set of volume $Vr^n$, let $v$ solve
$$
 (-\Delta+\sigma)v=[(-\Delta+\sigma)U]^*
$$
with zero Dirichlet values on $B_r$, where the star rearranges the **signed** data in decreasing order. For $\sigma\ge0$, FL Theorem 2.1 gives cumulative domination of $U^*$ by $v$ on concentric balls. Hence $\int v\ge\int U$, $\int v^2\ge\int U^2$, and $\int v\phi_1\ge0$ for the positive decreasing first Dirichlet mode by layer integration. Equimeasurability gives
$$
 F(v)=F-\sigma(\int v-\int U)\le F .
$$
For $\sigma=\tau/2$, equality of the squared shifted-data norms and integration by parts imply $Q_\tau(U)\ge Q_\tau(v)$, with the same notation for the energy on a sign set. For $\sigma=0$ the flux is unchanged and $\int(\Delta v)^2=\int(\Delta U)^2$.

Write $a,b$ for the radii corresponding to the larger and smaller sign sets, $a^n+b^n\le1$. Use $\sigma=\tau/2$ on the larger. If $a\le j/x$ its energy excess is nonnegative. Otherwise, if $F(v)\le0$, add a nonnegative multiple of $\phi_1$ to $v$ to give flux zero. This can only decrease $Q_\tau$ since $d_1<0$ and $\int v\phi_1\ge0$. The result is clamped and has nonnegative excess by radial scaling. This also handles the one-sign case $F=0$, including $a=1$. In the remaining case $0<F(v)\le F$, $a<1$, inequality (2) gives the lower bound
$$
 Q_\tau(U_{\rm large})\ge -F^2/[V(-S_\tau(a))]. \tag{6}
$$

**Dimensions two and three.** If the smaller side is present then $b\le2^{-1/n}$, so its first Dirichlet value is at least $j^2/b^2>q^2$ by Faber-Krahn and (5). Since $\Lambda_\tau\le q^4+\tau q^2$, on this side use $\sigma=0$ to get
$$
 Q_\tau(U_{\rm small})\ge Q_0(U_{\rm small})\ge Q_0(v_{\rm small})
 \ge F^2/[V S_0(b)]\ge0 .
$$
If (6) is needed, put $b_*=(1-a^n)^{1/n}$. Then $b\le b_*<j/q$ by (5) and $a>j/x\ge j/q$. The series (1) at zero tension increases on this positive branch. Thus $S_0(b)\le S_0(b_*)\le -S_0(a)\le -S_\tau(a)$ by (5) and (4). The two costs cancel in the required direction.

**Any dimension at large tension.** It suffices that
$$
 \Lambda_\tau\le \tau\,2^{2/n}j^2 .
$$
Indeed on the smaller side the gradient term then pays for the entire mass term by Faber-Krahn. Cauchy-Schwarz gives the remaining bending energy at least $F^2/(Vb^n)$, enough in (6) because $-S_\tau(a)\ge1-a^n\ge b^n$ by (3). This criterion holds for all sufficiently large tensions depending only on $n$: approximate the first radial Dirichlet mode in $H^1_0(B_1)$ by smooth radial compactly supported functions, fixing one with gradient quotient $g<2^{2/n}j^2$. If its bending quotient is $d$, then $\tau\ge d/(2^{2/n}j^2-g)$ suffices.

In either regime summing gives nonnegative total excess. Density in $H^2_0$ and scaling back prove the stated comparisons for arbitrary open sets of finite positive volume.
