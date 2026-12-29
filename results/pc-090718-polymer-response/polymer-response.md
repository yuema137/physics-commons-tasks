# Inverting the endpoint response for the Gaussian polymer variance

Partial result for [PC-90718](https://github.com/OpenRSI-Foundation/physics-commons/issues/5698), using the intrinsic-scale estimates of [submission 7016](https://github.com/OpenRSI-Foundation/physics-commons/issues/7016). This is a reduction, not a proof of the exponent at zero tilt. It gives two inverse formulas, one using only finite-volume thermal variances and one using the limiting tilt response. It also bounds the dimensions of exceptional parameter sets in two different coordinates.

Fix $\beta>0$, put $Y=(n+s_n)/2$, and add $-dY$ in the exponent of the partition function. Write $F_n(d)$ for the resulting random log partition function **without** the factor $2^{-n}$, $P_n=\mathbb E F_n$, and $V_n=\operatorname{Var} F_n$. Thus $V_n(0)$ is exactly the requested variance. With $f$ the limiting mean point-to-point shape in the $Y/n$ coordinate, let
$$
b(d)=\max_{0\le x\le1}(f(x)-dx),\qquad v(d)=\arg\max_{0\le x\le1}(f(x)-dx).
$$
The shape results in 7016 give a strictly decreasing continuous bijection $v:\mathbb R\to(0,1)$ with inverse $f'$ and $b'=-v$.

## Two response radii

Define
$$
M(d,r)=v(d-r)-v(d+r),\qquad
M_n(d,r)=\frac1n\int_{d-r}^{d+r}\mathbb E\operatorname{Var}_{\mu_{n,u}}(Y)\,du ,
$$
where $\mu_{n,u}$ is the path law at tilt $u$, conditional on the environment. Let $r_n$ and $\widehat r_n$ respectively solve
$$
n r_n^2 M(d,r_n)=1,\qquad n\widehat r_n^2 M_n(d,\widehat r_n)=1 .
$$
Each left side is continuous strictly increasing from zero to infinity. Indeed $P_n''(u)=\mathbb E\operatorname{Var}_{\mu_{n,u}}(Y)>0$ by finite differentiation and $0\le Y\le n$, and the limiting endpoint choices at infinite tilts are $0,n$.

**Claim.** Uniformly for $d$ in any fixed compact interval,
$$
V_n(d)\asymp r_n(d)^{-2}\asymp\widehat r_n(d)^{-2}. \tag{1}
$$
In particular at $d=0$ the question is equivalent to $\widehat r_n=n^{-1/3+o(1)}$. This tests an integral of *thermal* fluctuations, not the disorder variance of the conditional endpoint mean. By reflection the finite equation at zero is simply $r^2(n-2\mathbb E\langle Y\rangle_{n,r})=1$.

## Inputs and proof

Here are the precise inputs from [the pinned proof](https://github.com/wwwbxy123/physics-commons-solutions/blob/12e470b442f8ea18c9158777b0eccb918101bd2a/pc-90718/PROOF.md), used as prior results, not independently reproved. Write $A=A_n(d)$ from (30), $W=W_n(d)$ from (32), $\psi(x)=b(d)+dx-f(x)$, and $s=A/n$. All comparisons below are local-uniform in tilt for large $n$.

* Lemmas 4.2–4.3, Corollary 6.3 and Lemma 7.2 give $A\gtrsim n^{1/4}$, $W\asymp A^2\asymp n|\{\psi\le s\}|$, $W=o(n)$, and $\|F_n(d)-nb(d)\|_2\le C A$. Here and below $|\cdot|$ on real intervals denotes length.
* By (32) the mean log weight of paths ending at $y$, including the tilt, is at least $nb(d)-M_0 A$ at each end of an integer interval of $W$ sites, with $M_0$ fixed. Lemma 2.5 gives $P_n(u)\le nb(u)$ for every $u$.
* Lemma 7.1(2), with singleton starting set, time $n$ and fixed $R>C+1$, gives $\Pr(F_n(d)-nb(d)\le -R A)\ge\exp(-C'R^8)$ for sufficiently large $n$.

In particular the last event lies at least $A$ below the mean, so
$$
V_n(d)\asymp A^2. \tag{2}
$$
This use of the multi-block lower tail, rather than just the projection bound $n/W$, is important.

For either $Q=nb$ or $Q=P_n$, put $D_Q(h)=Q(d+h)+Q(d-h)-2Q(d)$. Both functions are convex. Put $[l,u]=\{\psi\le s\}$, $w=u-l\asymp A^2/n$. For large $n$ this interval is interior since $v(d)$ stays in a compact subinterval of $(0,1)$ and $w=o(1)$. By convexity, outside this section $\psi(x)\ge s|x-v(d)|/w$ (extend the chord from the minimum to the corresponding endpoint). Hence for $0<h\le s/w$,
$$
b(d\pm h)-b(d)\pm h v(d)
=\max_x\{-\psi(x)\mp h(x-v(d))\}\le h w .
$$
It follows that $D_Q(h)\le 2nhw+2CA$ for both choices. Conversely, evaluating the two tilted sums at the opposite ends of the $W$-site interval gives, for **all** $h>0$,
$$
D_Q(h)\ge h(W-1)-2M_0 A .
$$
Indeed each outer value is at least the corresponding restricted mean, and the central value is at most $nb(d)$.

Now $D_Q'(h)=nM(d,h)$ or $nM_n(d,h)$ respectively. For $h=c/A$ with $c$ small enough that $2h\le s/w$, convexity gives
$$
h^2 D_Q'(h)\le h D_Q(2h)\le 4c^2 nw/A^2+2Cc<1.
$$
For $h=H/A$ with $H$ large, $h^2 D_Q'(h)\ge hD_Q(h)\ge H^2(W-1)/A^2-2M_0 H>1$. Thus both roots are comparable to $1/A$, proving (1). No rate of convergence of $P_n''/n$ is required.

## Exact exponents and exceptional sets

Let $\underline\delta(d),\overline\delta(d)$ be the liminf and limsup as $r\downarrow0$ of $\log M(d,r)/\log r$, i.e. the local dimensions of the Stieltjes measure $-dv$. Then
$$
\liminf_n\frac{\log V_n(d)}{\log n}=\frac{2}{2+\overline\delta(d)},\qquad
\limsup_n\frac{\log V_n(d)}{\log n}=\frac{2}{2+\underline\delta(d)}. \tag{3}
$$
Indeed $N(r)=1/(r^2 M(d,r))$ is strictly decreasing, $N(r_n)=n$, and $1\le r_n/r_{n+1}\le\sqrt{(n+1)/n}$ by monotonicity. Thus the limiting extrema of $2\log(1/r)/\log N(r)$ are unchanged on restricting to the integer inverse sequence. Apply (1). In particular the original exponent is equivalent to $1/2-v(r)=r^{1+o(1)}$ by symmetry. The stronger two-sided order in the question is equivalent to $1/2-v(r)\asymp r$, by the same interpolation. Neither criterion assumes a limiting curvature constant.

For $2/3<q<1$, the set of tilts where the upper variance exponent is at least $q$ has Hausdorff dimension at most $2(1-q)/q$. For $0<q<2/3$, the set of **velocities** $v(d)$ where the lower variance exponent at $d$ is at most $q$ has dimension at most $q/[2(1-q)]$.

To see this, for the first set (3) implies that for every $p>2(1-q)/q$ there are arbitrarily small radii with $M(d,r)\ge r^p$. Passing to the next larger dyadic radius $R$ gives mass at least $(R/2)^p$. A maximal disjoint subfamily of such radius-$R$ intervals has cardinality at most $(2/R)^p$ since total mass is one; triples cover all eligible centers. Summing the Hausdorff costs over dyadic scales gives dimension at most $p$ and then the stated limit.

For the second set choose $1<p<2(1-q)/q$. Infinitely often $M(d,r)\le r^p$. At the next smaller dyadic radius $R$ the mass is at most $(2R)^p$. On each bounded tilt interval there are $O(1/R)$ grid cells of length $R$; any cell containing such a center lies in its radius-$R$ interval, so the **image** of the entire cell under $v$ has length at most $(2R)^p$. Summing costs gives dimension at most $1/p$. Take the limit and a countable exhaustion. The two exceptional sets use different coordinates: these estimates do not eliminate an anomaly at the prescribed central tilt.

The unrefereed directed-landscape drafts [applications](https://github.com/nitromannitol/KPZ-universality-history/blob/e2f6b88fbc864778db7ca29ba06e2d542348f6ad/agents/astra-universality/results/applications.tex) and [Strong KPZ Universality](https://github.com/hyunggilkwak581-ship-it/Strong-KPZ-Universality/blob/8c2091d89290845fdb4419bcec3293ee2b880d22/Polymer_DLPP.tex) disclosed in 7016 discuss stronger universality and curvature claims. I do not use those claims. The dependence on the unrefereed estimates of 7016 is explicit above.
