# Trace-biased latitude bands for the weakest PTA polarization

PC-91012, v1, partial result. I obtain
$$
\limsup_{N\to\infty}N\Delta_N\le 2.227 .
$$
The construction works for all sufficiently large integers, not just a subsequence. It does not establish convergence or evaluate the sharp constant.

I use Zhang and Cui's [problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/9038) and [pinned analysis](https://github.com/DelicateNorman/pta-polarization-design/blob/65dcf39a23553ec7eb06e941509db288877ad14b/proof.tex), especially the two-node rule, ring Fourier identity and limit estimates in sections 6-12. Their limsup bound is 3.8. [PR 12182](https://github.com/OpenRSI-Foundation/physics-commons/pull/12182) concerns the opposite endpoint (its PC-91012 submission text also reports a radial test above 0.825125). The changes here are a nonquadratic band schedule, a deliberate quadrupolar bias of order $1/N$ in the design density, and enclosing each longitude error in a **displaced** disk to retain cancellation with the signed height error.

## Design and trace

Write $P_2(t)=(3t^2-1)/2$, and let $t$ be source height. As in the proposal, define $Z=\sum_j F_j^2$ and $T=\sum_j(1+p_j\cdot s)^2/4-N/3$. Twice the scaled local loss is $|Z|-T$. Use the probability measure
$$
d\mu_N=(1+27P_2(z)/N)\,dz\,d\phi/(4\pi)
$$
in pulsar height and longitude. Its continuum $Z$ is zero: in source-centered polar coordinates the response square is a fourth azimuthal mode times a radial factor, while the density has azimuthal degree at most two. Its trace excess after multiplying by $N$ is $0.9P_2(t)$, since the degree-two coefficient of $(1+x)^2/4$ is $1/6$ and the normalized spherical inner product of zonal quadrupoles is $P_2(t)/5$.

Set $d=3/20$, $B=\lfloor N/4\rfloor$,
$$
J=\lfloor\sqrt{B/[7(1-d)]}\rfloor-1,\quad
c_J=B/[(1-d)J^2],\quad b_j=\lfloor c_Jj^2(1-dj^2/J^2)\rfloor,\quad m_j=b_j-b_{j-1}.
$$
Build $J$ bands from each pole, each with two rings of $m=m_j,m'=m_j$ points, adding $N-4B$ to $m'$ only in the final northern band. Assign consecutive bands measure $(m+m')/N$ under $\mu_N$, so the ends meet. For fixed $j$, eventually $b_j=7j^2$: the subtraction of one in $J$ ensures $c_J-7$ is positive of order $1/J$, larger than the fixed-index correction. Also $m_j\ge7j$ uniformly for large $N$, since $m_j\ge7(2j-1)(1-2d)-1$ suffices for $j\ge3$.

Measure fractional height $v$ across each band from its poleward edge. With $\bar v,\sigma$ the mean and standard deviation under the conditional height measure, use nodes
$$
\bar v-\sigma\sqrt{m'/m},\quad \bar v+\sigma\sqrt{m/m'}.
$$
These converge uniformly to $a=(1-1/\sqrt3)/2$, $b=1-a$, since the normalized density is uniformly $1+O(1/N)$ and the exceptional count ratio tends to one. Thus the nodes are interior and distinct. Use equally spaced longitudes on each ring. The node weights proportional to counts integrate quadratics exactly, and the longitude sums integrate modes through degree two. Consequently $T=0.9P_2(t)$ **exactly** for this equal-weight array.

## A shifted disk for each ring

Use the same meridional frame for all summands. For ring height $z\le t$ put $x=\operatorname{arctanh}t-\operatorname{arctanh}z$, $s=mx$, $q=e^{-s}$, $Q=q e^{-im\phi}$ for source longitude $\phi$. If $z>t$, replace $z,t,\phi$ by $-z,-t,-\phi$ (a rotation reversing both tangent axes). For $x>0$ the error from the ring's longitude mean is, by section 7 of the pinned analysis,
$$
E=4m\sinh^2 x\,\frac{1-z^2}{1-t^2}
\frac Q{1-Q}\left(\frac m{1-Q}-\coth x-2t\right).
$$
Here and below $t$ in a single-ring expression is the transformed height. Put
$$
H(s)=\sinh(s)/s,\quad U=x\coth x+2tx,\quad
A=\frac{1-z^2}{1-t^2}\left[\frac{H(x)}{H(s)}\right]^2,\qquad
v=\frac{Q/q-q}{1-Q}.
$$
Then $|v|=1$. Substitution of $1/(1-Q)=(1+qv)/(1-q^2)$ gives
$$
E=A[1-2UH(s)e^{-s}+2(\cosh s-UH(s))v+v^2].
$$
Use the real center $C=A(1-2UH(s)e^{-s})$ and radius $L=A(1+2|\cosh s-UH(s)|)$. This enclosure is uniform in longitude, including the exact latitude $x=0$ by continuous extension of the disk: there $E=0$ off coincidences by cancellation of the ring Laurent factors, and the disk has center $-1$ and radius 1. At a source pole all rings give zero by fourth-mode cancellation.

## Signed height error

Take heights relative to the source band's reference pole (reflection preserves the fourth power). Write $n$ for the band index from that pole, $h$ for its height width and $\xi$ for source fraction. The two branches of the ring mean are quadratic in $z$ and their difference, lower-height branch minus upper-height branch, is
$$
4(z-t)/(1-t^2)-12t(z-t)^2/(1-t^2)^2
$$
by sections 7-8 of the pinned analysis. Here $t$ is relative to the reference pole, not reflected ring by ring. Thus only the source band has a height residual. With $D_i$ the two-node average minus conditional integral of $(\xi-v)_+^i$, the signed error is
$$
H_0=-\frac{4(m+m')h}{1-t^2}\left[D_1-\frac{3th}{1-t^2}D_2\right].
$$
The minus sign comes from extending the lower-height polynomial and correcting on $z>t$. We bound $|Z|$ by $|H_0+\sum C|+\sum L$ for retained rings, plus absolute errors for all omitted rings. In the limits below we use
$$
D_i=\tfrac12[(\xi-a)_+^i+(\xi-b)_+^i]-\xi^{i+1}/(i+1)
$$
by uniform convergence of the rules and densities.

## Limit regimes

Pass to a subsequence of any source sequence on which $\xi,t$ converge and $n$ is fixed or tends to infinity. An offset $k$ counts bands starting at $n$, continuing through the equator if necessary.

**Growing index.** Put $r=\lim(n/J)^2$ after extraction. Then $t=1-r(1-dr)/(1-d)$ in the limit, and
$$
P=\lim\frac{mh}{1-t^2}=\frac{28(1-2dr)^2}{(1-dr)(1+t)}\in[14,17].
$$
Indeed $h\sim4m/N$, $m\sim14n(1-2d(n/J)^2)$ and $1-t_{\rm source}\sim 4c_J n^2(1-d(n/J)^2)/N$ even when $r=0$. The density changes relative pole distances by $O(1/N)$ in relative terms. For the bounds subtract 14 times the denominator from the numerator to get $7r(45r^2-294r+470)/850$; 17 times the denominator minus the numerator is $(600-830r+348r^2-45r^3)/100$, decreasing and positive. Widths and counts at fixed offsets have ratios tending to one, including the exceptional band. The limiting $H_0=-8P D_1$, and each ring at fraction $v=a,b$ has $s=P|k+v-\xi|$, $x=0$, $U=1$, height ratio one. The reversed node order across the equator has no effect. Here $T\ge-0.45$.

**Fixed polar index.** Put $y=1/(2n-1)$, $u=(1-y)^2/4+y\xi$, $Z_0=(n-1)^2+(2n-1)\xi$, $Z_j=(j-1)^2+(2j-1)v$ for $j=n+k$. The change in density tends uniformly to zero, so the limiting
$$
H_0=-28(D_1/u-3yD_2/(2u^2)),\qquad T=0.9.
$$
In band one before the first node take $H_0=0$ in the limit. Indeed for $\xi\to0$ the exact $D_i=-\xi^{i+1}(1+O(1/N))/(i+1)$ there, and $1-t^2=h\xi(1+t)$, so the apparent singularity is removable. For the ring formulas use the **signed** $x=\tfrac12\log(Z_j/Z_0)$, $s=7(2j-1)|x|$, height ratio $e^{2x}$ and $U=x\coth x+2x$, accounting for reflection. When $Z_0=0$ each fixed ring vanishes by the tail bound. For $n\ge12$ use all $0\le y\le1/23$, setting
$$
\tau=1+2ky,\quad H_1=k+(k^2-k)y+\tau v-\xi,\quad
v_0=yH_1/(2u+yH_1).
$$
Then $x=\operatorname{arctanh}v_0$ and $s=7\tau |H_1|(\operatorname{arctanh}v_0/v_0)/(2u+yH_1)$ with removable quotient.

## Uniform tails

I detail the adaptation of sections 9-12 of the pinned analysis because the schedule changed. The original ring formula gives for $s\ge3$
$$
|E|\le 7s^2 e^{-3s/7},
$$
with exponent $5/7$ instead of $3/7$ if $m\ge14$ or the height ratio is at most one. Indeed $|\coth x-1/x|\le1$, and $|1-(1-Q)/s|\le1$ since $|1-Q|^2\le2(1-\Re Q)$. Bound the remaining bracket after factoring out $m/(1-Q)$ by $1+3|1-Q|/m$; after division by $|1-Q|^2$ use $|1-Q|\ge1-e^{-s}$. Now $4(1+3/7)/(1-e^{-3})^2<7$, $H(x)\le e^x$, and the height ratio is at most $e^{2x}$.

For domination map heights from north to south by $v=J\sqrt{1-z}$ or $2J-J\sqrt{1+z}$ respectively. On either side the boundary distances from the relevant pole in this coordinate are
$$
 j\sqrt{(1-d(j/J)^2)/(1-d)}+O(1)
$$
uniformly, by the floor error, bounded relative density perturbation and $O(1)$ count discrepancy at the equator. The smooth leading function has derivative bounded above and bounded strictly away from zero. Thus separation in this coordinate is $D\ge c|k|-O(1)$ for some $c>0$. A ring of index $j$ from its own pole has coordinate distance $p\le2j$ to the nearer end for large $N$ (directly use $b_j\le c_J j^2$ and the density bound). The absolute derivative of $\operatorname{arctanh}z$ in this coordinate is at least the reciprocal distance to the nearer end. Hence $s\ge m\log(1+D/p)\ge7\log(1+D/2)$ as $m\ge7j$. This gives summable domination of order $\log^2(2+|k|)/(1+|k|)^3$; for bounded $s$ use the continuous disk bound. We may therefore pass to the limit in absolute tail sums.

In the limits retain $-3\le k\le3$, except for fixed $n\le11$ where we retain all $1\le j\le n+3$. Write $g(s)=7s^2e^{-5s/7}$. For $k\ge4$ in a fixed polar limit, $s\ge7(k-1)$ by $\sqrt{Z_j}\ge j-1$, $\sqrt{Z_0}\le n$ and $\log(A/B)\ge(A-B)/A$ for $A\ge B$; the same bound with $|k|$ holds on both sides in the growing case. The geometric ratio beyond 21 in steps of 7 is below $1/2$, so allow $8g(21)$. For the closer tail at fixed $n\ge12$, the height ratio is at most one and the first band costs $2g(7\log11)$. For $j\ge2$, $\ell=-k\ge4$, 
$$
s\ge7(2j-1)\log(1+(\ell-1)/j)\ge21\log((\ell+1)/2)
$$
by monotonicity of $j\log(1+c/j)$ and $2j-1\ge3j/2$. With $w=(\ell+1)/2$, $g(s)\le3087(\log w)^2 w^{-15}\le3087(0.14)w^{-13}$ by maximizing $\log w/w$. Sum the initial value and twice the integral from $5/2$ onwards for each of two rings. The combined allowance is below $0.044$.

## Reproduction

Run `python3 -I pta.py` with python-flint (tested with 0.9.0). The checker uses 100-bit Arb balls. Case 0 covers $P\in[14,17]$, cases 1-11 the individual polar limits, case 12 the entire remaining $y$ interval. It bisects closed parameter boxes, splitting $\xi$ first at the two nodes. The functions $\sinh v/v$, $v/\tanh v$, $\operatorname{arctanh}v/v$ increase for nonnegative arguments in their domains by differentiation; endpoint evaluation includes their limits. A ring with $s>30$ may instead be enclosed about zero by the decreasing tail. For band one, $0\le\xi\le0.0001$ forces all eight retained rings to have $s>26$ or vanish, checked separately. No test accepts at a depth limit. The accepted box counts in order are
```
45195 427 166 91 77 74 74 70 70 69 69 68 732
```
The retained bound for $|Z|$ is below $3.96$ in case 0 and $5.31$ in the fixed cases. After subtracting $T$ both yield at most $4.41$ before tails. Taking near-worst directions on any subsequence now gives $\limsup\sup_s(|Z|-T)\le4.454$. Division by two proves the claim.
