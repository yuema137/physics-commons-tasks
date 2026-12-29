# Quadratic stability of the spherical-room design across a harmonic sign change

Partial solution of [PC-91173](https://github.com/OpenRSI-Foundation/physics-commons/issues/10593). Use probability area, $K(x,y)=e^{s|x-y|}$, and write $\rho_s(a)$ for the largest eigenvalue in the question. Put $C_e={\bf1}_{|x\cdot e|\ge1-q}$ and $s_*=s(C_e)$.

**Theorem.** Whenever $1.84\le s_*\le2.04$, in particular for every $0.035\le q\le0.048$, all measurable admissible coatings satisfy
$$
1-\rho_{s_*}(a)\ \ge\ \frac1{2000}\inf_e\|a-C_e\|_1^2 .
$$
Consequently the two minima agree, only opposite caps minimize, and the decay exponent gap is at least half the displayed right side by kernel comparison. The quadratic power cannot be decreased.

[Zhang and Cui, §§7–9,15](https://github.com/DelicateNorman/spherical-room-coatings/blob/4debcb7a76495c3fbc26691a7cc2d6462510898d/proof.md) treat the transition and a left neighborhood by using negative higher modes. [Qian](https://github.com/OpenRSI-Foundation/physics-commons/issues/11053) proves uniqueness of caps for sufficiently small budgets by shrinking-support localization. Neither result gives this global distance estimate for arbitrary near optimizers. Here no support localization or threshold condition on competitors is needed. In particular the certificate works on both sides of a zero of $L_4$ between 2.014 and 2.015, where dropping all harmonics above degree two ceases to be valid. We do not settle all budgets.

## Spectral bounds

Below $s=s_*$, $c=1-q$, $w=1-c^2$, and $z=|x_3|$ after choosing an axis. We use the harmonic eigenvalues $L_j$ and the Rodrigues identities in §§7–8 of the fixed note above. Odd eigenvalues are negative. We may replace a coating by its antipodal average without decreasing $\rho$: in the quotient $\langle g,Kg\rangle/\int g^2/a$ average the nonnegative maximizing density $g$ as well. The numerator increases weakly by the odd signs and the denominator decreases weakly by convexity (zero over zero means zero). Distance to each binary even cap is unchanged. Thus take $a$ even; simplicity makes its positive eigenfunction even.

Write $A=L_2>0$, $\tau=9(L_4)_+$,
$$
H=L_0+5A+\tau,\qquad E=H-(1+e^{2s})/2,\qquad l=L_0-5A/2-E .
$$
All even $L_j$ for $j\ge6$ are negative. Indeed $L_6$ is checked below. For the note's Rodrigues polynomials $B_j$, $B_8(4.08)>1200$ by the recurrence $B_{j+1}=(2j-1)B_j+u^2B_{j-1}$ starting with $1,1-u$. Since $(e^u B_8)'=-ue^u B_7<0$ for $u>0$, positivity holds up to 4.08, and propagates to higher degrees using odd positivity. The even kernel $k(t)=(e^{s\sqrt{2+2t}}+e^{s\sqrt{2-2t}})/2$ therefore satisfies
$$
L_0+5A P_2(t)-E\le k(t)\le U:=H+E .
$$
For clarity, the **spectral** upper bound $H$ applies to the energy of any probability density, by dropping all negative terms and using $|P_j|\le1$. For pointwise use the upper bound is instead $H+E$: the total absolute negative coefficient mass is $E$ by evaluating at one (apply spherical Poisson smoothing and monotone convergence to the negative part). The lower bound is pointwise. In what follows we use the pointwise upper bound $U=H+E$ for potentials and $H$ for energies.

Normalize the cap density $g_C=C\phi$, $\phi=Kg_C$, by $\int g_C=1$, where $C=C_{e_3}$. Then $l\le\phi\le U$. With $P=c(1+c)/2$, testing the cap by $C/q$ gives
$$
1/H\le q\le 1/l,\qquad
1/q\ge L_0+5AP^2-E .
$$
The first lower bound follows by Cauchy–Schwarz. For an initial upper bound one can always use $q\le1/l$ and then iterate the trial inequality. The cap eigenvalue at fixed $s$ is continuous and strictly increasing with budget by nested supports and positivity, so the endpoint budget brackets below suffice.

## A slope without differentiating the cap eigenfunction

Put $r=\sqrt2$,
$$
b=s((sr-1)e^{sr}+1)/r^3,\qquad h=\tfrac s2((e^{2s}-1)/2-s).
$$
After subtracting $s(\sqrt{2+2t}+\sqrt{2-2t})/2$ from $k$, the derivative divided by $t$ lies between $b$ and $h$ on $0<t<1$. These are the limits at zero and one. To see monotonicity, expand the derivative as a sum of positive multiples of $(1+t)^\alpha-(1-t)^\alpha$, $\alpha=(k'-2)/2$ for exponential orders $k'\ge2$, with weights $s^{k'}2^\alpha/(2(k'-1)!)$. Integer powers have nonnegative odd coefficients. Pair $k'=4m+3$ with $k'+2$: for $\alpha=2m+1/2$ the odd binomial coefficients are positive, and the next exponent can have negative ones only for odd $n\ge2m+3$. The absolute ratio there including weights is at most
$$
\frac{2s^2}{k'(k'+1)}\frac{\alpha+1}{3/2}<1 .
$$
This proves the claim by absolutely convergent expansions inside the interval.

Write $G$ for the kernel after subtracting the chord term. The nonnegative coefficients just proved give
$$
G'(t)/t-b=\sum_{j\ge1} a_j t^{2j}\le (h-b)t^2,\qquad 0<t<1,
$$
since $\sum a_j=h-b$ by monotone convergence at one. With $t=\cos\theta$ on $[0,\pi/2]$, the angular derivative of $G(t)-bt^2/2$ is nonpositive and its magnitude is at most
$$
(h-b)t^3\sqrt{1-t^2}\le (h-b)\frac{3\sqrt3}{16}\le s/2 .
$$
The maximum occurs at $t^2=3/4$; the certificate checks the last comparison as $27(h-b)^2\le64s^2$. The removed chord term has angular derivative $s(\cos(\theta/2)-\sin(\theta/2))/2$ between zero and $s/2$. Thus their sum $k(\cos\theta)-b\cos^2\theta/2$ is $s/2$-Lipschitz, also on the other half by reflection. The cap density is axial with mean $P_2$ at least $1-3w/2$. Averaging the quadratic term and comparing the remainder along meridians gives
$$
\frac{\phi(z)-\phi(c)}{z^2-c^2}\ge
S:= b(1-3w/2)/2-\tfrac s2\frac{\arccos c}{w}.
$$
Indeed the angular secant ratio is largest towards the pole: as a function of $z^2$ the absolute derivative is $1/(2z\sqrt{1-z^2})$, decreasing then increasing, so on the lower side the maximal average is at an endpoint (the full interval average is at most $\pi/(2c^2)$, below $1/\sqrt w$ for $c>.94$). On the upper side the maximum is the full average.

## Controlling all competing densities

Take $\epsilon=10^{-5}$ and assume $\rho=\rho_s(a)\ge1-\epsilon$, since otherwise the assertion follows from $2q<0.12$. Normalize the maximizing density by $\int g=1$, so $\rho g=aKg$, $\rho\le qH$, and $g\ge al/(qH)$. Align the largest eigenvector of $M=\int xx^\top g$ with the third axis, writing its eigenvalue as $1-\delta'$. The degree-two squared norm is $5(3\,{\rm tr}(M^2)-1)/2$ by addition. Comparing $\rho/q\le\langle g,Kg\rangle$ with the cap trial yields
$$
\tfrac32(1-{\rm tr}(M^2))\le
F:=\frac{5A(1-P^2)+\tau+E+2\epsilon/q}{5A}<1/2.
$$
Thus $1-\delta'\ge{\rm tr}(M^2)>1/2$ and $3\delta'(1-\delta')\le F$ by bounding the sum of the smaller squared eigenvalues by $\delta'^2$. Put $\delta=(1-\sqrt{1-4F/3})/2$.
For $D=\int |a-C||z^2-c^2|$, $m=\|a-C\|_1/2$,
$$
2cm^2\le D=\int(a-C)(1-z^2)\le d:=q(\delta H/l-q+q^2/3).
$$
Indeed moving mass $m$ on each side costs least on the adjacent intervals of length $m$ since $z$ is uniform. The upper bound uses the lower bound on $g$.

Set $f=g-g_C=(a-C)\phi+e$, $Z^2=\int e^2/a$. Completing the square gives the exact identity
$$
(\rho-1)\int g^2/a=\int(a-C)\phi^2-Z^2+\langle f,Kf\rangle .
$$
The first term is at most $-2lSD$ by subtracting the constant $\phi(c)^2$. We claim
$$
\langle f,Kf\rangle\le(\sqrt{XD}+\sqrt Y Z)^2,
$$
where
$$
X=U^2\left[A\left(\tfrac{45}4d+\tfrac{15}4(w\sqrt{2/c}+\sqrt d)^2\right)+2\tau/c\right],
\qquad
Y=A\left[\tfrac{45}4(qw^2+d)+\tfrac{15}4(qw^2+2d)\right]+\tau q .
$$
Indeed $f$ has mean zero and zero mixed moments with the third coordinate. Its degree-two norm squared is
$$
\tfrac{45}4\left|\int(z^2-c^2)f\right|^2+
\tfrac{15}4\left|\int(x_1+ix_2)^2 f\right|^2 .
$$
For the coating part the absolute moments are at most $UD$ and $U(2mw+D)$. For $e$ use Cauchy–Schwarz with $\int a(z^2-c^2)^2\le qw^2+D$ and $\int a(1-z^2)^2\le qw^2+2D$, by comparison to the cap and Lipschitz bounds in $z^2$. Positive degree four costs at most $\tau\|f\|_1^2$ with $\|f\|_1\le2mU+\sqrt q Z$. The triangle inequality gives the claim.

The certificate verifies $Y<1$ and $2lS-X/(1-Y)>4$. Maximizing in $Z$ now gives $(1-\rho)\int g^2/a\ge4D$. Since $\int g^2/a\le U/\rho$ and $U<32$, this proves the stated estimate.

For sharpness replace the cap by reflectivity $1/2$ on $|z-c|<\eta$ leaving the rest unchanged. Its distance to every binary coating is at least $\eta$. Testing with density $a\phi$ gives numerator minus denominator $\int(a-C)\phi^2+\langle(a-C)\phi,K(a-C)\phi\rangle=O(\eta^2)$ by local Lipschitz continuity and boundedness, with denominator bounded away from zero.

## Rational certificate

Run `python3 -I -B cap-cert-v2.py` with assertions enabled. Each of 200 closed rate intervals has width $1/1000$. The script encloses the exponential and the note's §8 harmonic series through order 40, with error at most twice the next exponential term by the geometric ratio and $|P_j|\le1$. It rounds bounds outwards to multiples of $10^{-12}$, uses integer square roots and $\arccos c=2\arcsin\sqrt{q/2}\le\sqrt{2q/(1-q/2)}$ (the resulting ratio after division by $w$ decreases for $q<0.06$). All numerical inequalities used above are rational comparisons; printed decimals are diagnostic only.
