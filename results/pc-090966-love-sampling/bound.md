# Explicit uniform sampling bounds for two-layer fundamental Love waves

**Partial result.** Under the hypotheses of [the two-layer question](https://github.com/OpenRSI-Foundation/physics-commons/issues/8635), two distinct profiles have at most **492750** distinct coincidence frequencies. Moreover, a nonzero parameter direction at one profile has at most **1788** distinct positive frequencies of zero phase-speed sensitivity. Thus **every** design with 492751 distinct positive frequencies gives an injective map with Lipschitz inverse on each compact subset of the open parameter domain. Every design with 1789 distinct positive frequencies gives a full-column-rank Jacobian everywhere.

These large bounds concern worst-case designs. They do not improve the generic nine-sample statement and do not decide whether six coincidences exist. The proposal's [fixed analysis, §§3, 6, 10–12](https://github.com/DelicateNorman/love-curves/blob/00ace72d9750ac74090a41844a398927298ae1d7/proof.md) proves uniform finiteness without a numerical bound. [Zhang and Cui's later work](https://github.com/OpenRSI-Foundation/physics-commons/issues/9680) gives much sharper results on ordered subfamilies. Here the key point is that the impedance travel times have polynomial differential forms **on their level sets**. A Rolle argument then needs no global trigonometric chart or bound on elastic contrasts.

## 1. Travel times

Put \(r=k^2,\ d=\sqrt{k^2-\omega^2},\ u=1-d^2/r\). For a finite layer of modulus \(m\) set
\[
 P_m=(1-m)r-d^2,\qquad H_m(t)=P_m+t^2/m.
\]
The downward impedance \(t=-mw'/w\) obeys \(t'=H_m(t)\). At the surface it is zero, and at the basement it is \(d\). For one profile \((a,b,h,l)\), write \(x\) for its value at the internal interface. Then
\[
 I_a(0,x)=h,\qquad I_b(x,d)=l,\qquad
 I_m(p,q)=\int_p^q \frac{dt}{H_m(t)}.                     \tag{1}
\]
The open domain is \(0<x<d,\ P_a>0,\ H_b(x)>0\). For a pair use the same \(r,d\), a separate interface variable per profile, and both sets of inequalities. This is exactly the positive-mode description: \(H_b(d)=(1-b)(r+d^2/b)>0\), and the backward lower solution cannot reach a stationary impedance in finite time. The top mode is oscillatory before its first zero since \(u>a\), so the top impedance is positive. Conversely these strictly increasing finite impedance segments reconstruct a positive solution by integrating \(w'/w=-t/m\) and attaching the decaying basement tail. The impedance formulation incorporates flux continuity even at \(u=b\).

For clarity, at fixed \(u\in(a,1)\) use \(x=k y\), and divide impedances by \(k\). Then (1) becomes \(J_a(0,y)=kh,\ J_b(y,\sqrt{1-u})=kl\), with \(J\) using denominator \(u-m+t^2/m\). As \(y\) increases from \(\sqrt{\max(0,b(b-u))}\) to \(\sqrt{1-u}\), the first time strictly increases, the second strictly decreases from a positive value (infinite if \(u\le b\)) to zero. Thus there is one inverse \(k=K(u)\), analytic with a nonsingular two-equation Jacobian in \(k,y\). At fixed \(k\) the top impedance increases strictly with \(u\) and the bottom one decreases strictly by scalar ODE comparison and differentiation, so \(K'<0\). The frequency is strictly increasing with \(k\): the lowest eigenvalue \(\omega^2\) has derivative in \(r\) equal to the weighted average of \(m\) against the normalized squared mode, hence at least \(a\). This follows from the simple positive eigenfunction by differentiating the Rayleigh quotient, as in [the single-crossing analysis, §2](https://github.com/DelicateNorman/pc-90966/blob/80acd25d201f88548cc97a4b90d40b7a7d12f427/submission/proof.md). Consequently distinct common roots correspond to distinct frequencies. For a pair, a simple zero of the difference of inverse curves gives a nonsingular four-equation system by elimination of each interface variable and then \(k\); the coordinate change to \(r,d\) is regular.

We recall why the analytic functions being counted are nontrivial. With \(s=u-a\downarrow0\),
\[
 K(u)=\frac{\pi\sqrt a}{2h\sqrt s}-\frac{a}{h\sqrt{b(b-a)}}+O(s).
\]
Indeed \(K\) diverges, the normalized lower impedance tends exponentially in \(K\) to \(\sqrt{b(b-u)}\), and the top phase is \(\arctan(y/\sqrt{as})\). This identifies \(a,h,b\), then (1) identifies \(l\). For derivatives at fixed \(u\), the \(a,h,b\) columns have nonzero leading terms of orders \(s^{-3/2},s^{-1/2},1\) respectively; the \(l\) column tends to zero but never vanishes. Differentiability of this expansion follows by solving for \(K\sqrt{s}\) in the phase equation, whose lower-layer exponential is smooth and flat in \(\sqrt{s}\) near the positive limiting value (see the fixed analysis cited above). Hence no nonzero directional derivative vanishes identically. Passing to speed at fixed frequency multiplies a row of inverse-curve derivatives by a common smooth nonzero factor, by implicit differentiation of \(\omega=\sqrt u K(u)\).

## 2. Polynomial differential forms

Assign weights \(2,1,1\) to \(r,d,x\), with an additional weight-one variable for the other interface in the pair problem. Differentials have the weights of their variables. Write \([f]_p^q=f(q)-f(p)\). For \(P_m\ne0\), integration of the derivative of \(t/H_m(t)\) gives
\[
 2P_m\,dI_m=2P_m[dt/H_m(t)]_p^q
                  -(I_m+[t/H_m(t)]_p^q)\,dP_m .
\]
Here \(d\) before a function denotes its total differential at fixed modulus. On the level \(I_m=c\), use the polynomial one-form
\[
 W_m= D_m\left(2P_m[dt/H_m(t)]_p^q
                  -(c+[t/H_m(t)]_p^q)\,dP_m\right),           \tag{2}
\]
where \(D_a=H_a(x)\) for the top (the zero endpoint contributes nothing) and \(D_b=H_b(x)H_b(d)\) for the bottom. Thus \(W_m=2P_mD_m\,dI_m\) on that level. The weights of the forms are at most 4 and 6 respectively; their top homogeneous parts are multiples of \(dP_m\). All \(dP_m\) lie in the same two-dimensional span of \(dr,dd\). Each form loses at least one unit of weight when its top part is omitted. The bottom factors \(P_b\) can change sign; they are explicitly charged below.

## 3. A quantitative Rolle argument

Work in dimension \(n=3\) or \(4\), on the open domain from (1) for one or two profiles. Fix the moduli. Consider a list \(f\) of remaining travel-time equations, recorded by their weights 4 or 6 in elimination order **last first**, and arbitrary polynomial equations of weighted degree bounds \(D\), with \(|f|+|D|=n\). Levels of all equations may vary independently. We bound the number of nonsingular isolated solutions. For the polynomial-only case set
\[
 C_n(\varnothing,D)=\tfrac12\prod_{j\in D}j .
\]
Indeed substitute \(r=z^2\); each root has two nonsingular lifts since \(r>0\). Ordinary affine Bézout bounds the isolated complex roots by the product, even when other components exist (or perturb the lifted system generically preserving the chosen simple roots).

If \(f\ne\varnothing\), set \(g=f\) with its last entry deleted, \(b_f=\#\{6\text{ in }f\}\), and
\[
 J=\sum f+\sum D-(n+1)-\max(0,|f|-2).
\]
With \(D+j\) denoting append, the recurrence is
\[
 C_n(f,D)=C_n(g,D+J)+(n-2)C_n(g,D+1)
             +(n/2+b_f)C_n(g,D+2).                           \tag{3}
\]

Here is a justification covering noncompact ends and the turning speeds. Take any finite selection of nonsingular solutions. Cut the domain down to a compact region containing them in its interior by requiring each \(x_i,\ d-x_i\) to exceed a small positive cutoff, and similarly for \((1-\max_i a_i)r-d^2\) and each \(H_{b_i}(x_i)\); impose also an upper cutoff on \(r\). Use closed inequalities and independent cutoffs. These are \(2(n-2)\) linear and \(n\) weight-two faces. Choose the cutoffs generically so all face intersections are regular, by Sard's theorem applied to their defining functions.

By arbitrarily small changes of the equation levels we can preserve the selected roots nearby and make the following intersections transverse. The \(n-1\) retained equations (all except the last travel time) give a compact smooth curve with boundary on single faces, avoiding corners. It meets each lower turning surface \(P_b=0\) transversely away from the boundary. The full roots are simple, interior and off these surfaces. This follows by applying Sard to the maps of retained or full left sides on the open domain, on face strata, and on each turning surface (smooth since \(1-b>0\)); boundary and turning intersections can also be avoided by generic cutoffs. Coincident turning surfaces need only be tested once. These perturbations are for the counting lemma, not changes assumed of the original data. The domain need not be changed with a travel-time level.

Orient each curve component by the ordered gradients of the retained equations. Consecutive zeros of the removed equation have opposite derivative signs along the curve. The determinant of all equation differentials, replacing the travel-time rows by (2), is a polynomial **at the roots**, in the following precise sense: form a polynomial everywhere by using the chosen level constants in (2). At full roots its sign equals the sign of the oriented derivative up to a fixed sign and the product of the signs of the lower \(P_b\)'s. Its weighted degree is at most \(J\): subtract the volume-form weight \(n+1\) from the wedge weight, and at most two top homogeneous travel-time terms can occur by the span observation.

Every consecutive-root gap not containing a lower turning point therefore contains a root of that polynomial even after subtracting a sufficiently small generic constant. Choose a regular value on the retained curve, so these new intersections are nonsingular; if no such gaps exist no determinant count is necessary. For circles include the wrap-around gap (a periodic function with simple zeros has an even count). For intervals charge one extra root per component, bounded by half the boundary count. Each exceptional gap costs at most one intersection with a turning surface, counted by adjoining a polynomial of weight two. The determinant, boundary and turning counts give precisely (3). All systems on the right need bounds only for nonsingular solutions in the original open domain, so the induction can use fresh cutoffs. This argument proves the bound for any finite selection and does not require a prior uniform finiteness theorem.

For the profile pair, (3) gives
\[
 C_4((4,4,6,6),())=492750 .
\]
The successive determinant degrees on the determinant-only path are \(13,21,37,70\). To count distinct contacts without assuming transversality, take disjoint small intervals around any finite selection of zeros of \(\log K_P-\log K_Q\), with nonzero endpoint values. For sufficiently small opposite regular levels, a sign-changing interval contributes at least one solution for each level and a non-sign-changing one at least two for one of the two levels. Thus one level has at least the selected count. Each level is realized by scaling both thicknesses of one profile by the same factor, so the nonsingular bound applies. This includes tangencies and contacts at the lower turning speeds.

## 4. Directional estimate

At fixed \(r,d,p,q\) differentiate the integral in the modulus, writing \(M_m\) for this partial derivative evaluated on \(I_m=c\). Since \(\partial_m H_m=-r-t^2/m^2\),
\[
 M_m=\frac{c}{m}+\frac{r-P_m/m}{2P_m}
                     \big(c+[t/H_m(t)]_p^q\big).
\]
For a direction \((\dot a,\dot b,\dot h,\dot l)\), compatibility of (1) with fixed \(r,d\) is exactly
\[
 H_a(x)(\dot h-M_a\dot a)+H_b(x)(\dot l-M_b\dot b)=0.
\]
Indeed the first term gives the required \(\dot x\) and the second its negative. Multiplying by \(P_a P_b H_b(d)\) clears all variable denominators, giving weight at most 8. Off \(P_b=0\), the scalar compatibility expression along the branch is a nonzero smooth factor times the directional derivative of \(K\), by the nonsingular two-equation Jacobian in Section 1. Therefore simple directional zeros off the turning surface lift to nonsingular solutions of two travel times and one polynomial equation. Formula (3) gives
\[
 C_3((4,6),(8))=1788 .
\]
For nonsimple zeros apply the two-level argument to the directional derivative of \(\log K\). Adding a multiple of \((0,0,h,l)\) to the direction shifts that derivative by a constant since common thickness scaling inversely scales \(K\). Avoid also the one value at \(u=b\) when choosing the regular levels. The claim follows for all directions, including zeros initially at the turning speed.

Finally for any design longer than the pair bound, injectivity and the directional bound give full rank everywhere. If the inverse were not Lipschitz on a compact subset, take pairs with output-distance/input-distance tending to zero. By compactness and injectivity both subsequences converge to the same point, and a limiting unit secant direction would be killed by the Jacobian, impossible.

The accompanying `bounds.py` evaluates only recurrence (3), using exact rational arithmetic. No numerical search data enter these statements.
