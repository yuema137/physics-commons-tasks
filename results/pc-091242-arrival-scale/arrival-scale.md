# A distribution-free uniqueness region for the asymmetric ballistic annihilation fixed point

Partial result for [PC-91242](https://github.com/OpenRSI-Foundation/physics-commons/issues/11094), the fixed-point question following Theorem 1 of [Junge and Lyu](https://arxiv.org/abs/1811.08378). Keep their three velocities $+1,0,-v$ with probabilities $R=\lambda(1-p),p,L=(1-\lambda)(1-p)$. Use the independent half-line races in the question, with the conditional race probability recomputed at each $p$.

**Theorem.** For **every atomless gap law on $(0,\infty)$**, the fixed point is unique if either
$$
 \begin{array}{ll}
 v\ge1,&1-\lambda\le1/200,\\
 0<v<1,&1-\lambda\le v^2/20000,
 \end{array}
$$
or if the reflected parameters $(1-\lambda,1/v)$ satisfy one of these conditions. No upper or lower support bound, density, or finite moment is required.

The proof uses the race decompositions of [Zhang and Cui, Sections 3–10](https://github.com/DelicateNorman/asymmetric-annihilation-threshold/blob/63cf68602d8530ce6c0ae00ffc8ffe2bf4c1e8e2/proof.md) and the secant and moment method of [the earlier submission, Theorem 1](https://github.com/DavetheSlayer/physics-commons-solutions/blob/6444be8bc84db43e5708ec0b30a0df5c2634df1f/pc-91242/proof.md). Unlike the Gamma argument there, we do not separate an arrival index from its own distance. The new inputs are a uniform finite-arrival index tail and a fractional moment in a scale adapted to the gap distribution.

## 1. Reduction and a small arrival probability

Write $I,J$ for the first right and left arrivals' indices respectively, infinite for no arrival; $X,Y$ are their respective travel distances on finite arrivals. Put $g(z)=\mathbb E[z^I;I<\infty]$, $f(z)=\mathbb E[z^J;J<\infty]$, $r=g(1),l=f(1)$. Let $E$ mean both arrivals occur and $X<Y/v$, $H(z)=\mathbb E[z^{I+J};E]$, and $K(z)=g(z)f(z)-H(z)$. Dependence on $p$ is suppressed, not frozen.

We recall the inputs used below. There is at least one root. For $\lambda\ge199/200$ all roots lie in
$$
 \mathcal I=[(2\lambda-1)/(2\lambda),\lambda/(1+\lambda)],
$$
by the range of the larger branch of the fixed-point formula. Throughout this interval $p(1+l)(1+r)\le1$, and
$$
 f=z[f^2+(L+pH)(1-f^2)],\qquad
 g=z[g^2+(R+pK)(1-g^2)] . \tag{1}
$$
Here $L+pH(1)=l/(1+l)$ when $l<1$, and $R+pK(1)\ge r/(1+r)$. Since $p\ge99/199$ and $r\ge R\ge199/400$, the product bound gives $l<0.35$. Thus
$$
 l\left(\frac1{1+l}-\frac12\right)\le L\le\frac{100}{199}(1-\lambda)\le1/398.
$$
First substituting $l\le0.35$ in the bracket gives $l<0.012$, then substituting this gives $l<0.0052$ and $l\le1.1(1-\lambda)$.

At any root we therefore have $r=1$ and $2p(1+l)=1$ by the proposal's root characterization. Consequently $pH(1)=\lambda-(1+\lambda)p$. It suffices to show uniformly on $\mathcal I$ that
$$
                   H'(1)=\mathbb E[I+J;E]\le1.9 . \tag{2}
$$
Indeed truncate to $I+J\le N$. Each velocity word probability times $p$ is a nonnegative constant times $p^{k+1}(1-p)^{I+J-k}$, where $k$ counts stationary particles. The gap event is independent of $p$ for the given word by finite shielding. Its negative derivative is bounded above by $p(I+J)/(1-p)$ times the word probability. Integrating and passing to the limit yields $p_1H(1;p_1)-p_2H(1;p_2)\le1.9(p_2-p_1)$ for $p_1<p_2$ in $\mathcal I$, inconsistent with two roots.

## 2. A tail bound that excludes missing arrivals

Set $a=r-g(z), b=l-f(z), \delta=1-z$, for $0<z<1$. The increments of $H,K$ from $z$ to one are nonnegative and each at most $la+b$. Subtracting (1) from its endpoint value gives
$$
 b\le\delta l+2lb+\tfrac12(la+b),\qquad
 b\le3l\delta+2la .
$$
For $Q=R+pK(1)\ge r/(1+r)$, the other subtraction gives
$$
 [1-(1-Q)(r+g)]a\le\delta r+\tfrac12(la+b)(1-g^2).
$$
The bracket is at least $(1-g)/(1+r)$, so $a^2\le 2\delta+2(la+b)a$ since $a\le1-g$. Hence $(1-6l)a^2\le(2+6l)\delta$, giving $a\le1.5\sqrt\delta$. At $z=e^{-1/n}$ this implies
$$
                    \Pr(n\le I<\infty)\le2.5/\sqrt n . \tag{3}
$$
No bound on the probability of a missing arrival is needed.

## 3. An intrinsic distance scale

For a fresh gap $D$ put
$$
 U(t)=1/\mathbb E\min(D/t,1),\qquad \beta=5/8 .
$$
This is continuous, nondecreasing from one to infinity, and $U(t)/t$ is nonincreasing, so $U$ is subadditive. Since $U(t)\le1/\Pr(D\ge t)$, atomlessness and the probability integral transform give $\mathbb E U(D)^\beta\le1/(1-\beta)=8/3$.

For $t>0$, if $n\le I<\infty$ and $X\le t$, the first $n$ gaps sum to at most $t$. Exponential Markov and $1-e^{-x}\ge0.63\min(x,1)$ give probability at most $\exp(1-0.63n/U(t))$. Taking the geometric interpolation with (3), of weights $1/4$ and $3/4$ respectively, and summing over $n\ge1$ gives
$$
 \mathbb E[I; I<\infty,X\le t]
 \le 2.5^{3/4}e^{1/4}\Gamma(5/8)(4/0.63)^{5/8} U(t)^\beta
 <13 U(t)^\beta . \tag{4}
$$
Use the integral from zero of the decreasing summand and $\Gamma(5/8)\le\pi^{3/8}$ by log convexity. This bound is unconditional on the left half; conditioning on the independent right half now gives, with $c=\max(1,1/v)$,
$$
 \mathbb E[I;E]\le13c^\beta M,\qquad M=\mathbb E[U(Y)^\beta;J<\infty].
$$

## 4. Closing the distance estimate

Use $V(t)=\min(U(t)^\beta,B)$ with arbitrary cutoff $B\ge1$, and $M_B=\mathbb E[V(Y);J<\infty]$. This function is subadditive. We claim
$$
 M_B\le(8/3)l+2(p+R)l M_B+p\mathbb E[V(X+Y);E]. \tag{5}
$$
Indeed the first gap contributes at most $(8/3)l$, since the event of first exit from the positive half-line does not use its distance to the empty boundary. The remaining distance is zero if the first particle goes left. A stationary first particle requires two successive independent left exit blocks, contributing at most $2pl M_B$. A right mover meeting a left mover requires a head-on pair followed by an independent left exit block. Deleting the right mover makes its partner the first left arrival at the deleted site, so the pair distance law including its mass is dominated by $R$ times the left first-arrival distance law. This gives at most $2Rl M_B$. Finally if the right mover hits a stationary particle, the two inward first attacks at that site form the race $E$, with distances adding to the remaining distance. This is the $pH$ decomposition of Zhang and Cui §§5–6, keeping actual lengths: the gaps on the two sides of the blocker are disjoint, and summing over the two indices counts each first exit once. This proves (5).

When $v\ge1$, $V(X+Y)\le2^\beta V(Y)$ on $E$. Since $p\le1/2$, $p+R\le1$, (5) yields
$$
 M_B\le\frac{(8/3)l}{1-2l-2^{\beta-1}}<13l .
$$
For $v<1$ we also need a tail at a single scale. For $A>1$, choose $t$ with $U(t)=A$ and $n=\lceil A^{2/3}\rceil$. By (3) and Markov applied to the sum of the first $n$ truncated gaps $\min(D_i/t,1)$,
$$
 \Pr(I<\infty,U(X)>A)\le 2.5/\sqrt n+n/A\le 5 A^{-1/3}.
$$
Set $A=(20c^\beta)^3$. On the race $V(X)\le c^\beta V(Y)$, and for $U(X)\le A$ we can instead use $A^\beta$. By independence of the halves,
$$
 \mathbb E[V(X+Y);E]\le M_B+A^\beta l+\tfrac14 M_B.
$$
Here $A^\beta=20^{15/8}c^{75/64}<300c^{75/64}$. Therefore (5) gives $M_B\le 450 c^{75/64}l$. Both estimates pass to $M$ by monotone convergence.

## 5. The race moment

For $0<z<1$, $H'(z)\le \mathbb E[I;E]+f'(z)$. Differentiating (1) gives the earlier submission's estimate
$$
 f'(z)\le\frac{l(1+l)}{z(1-l)}+(1+l)^2 p H'(z),
$$
since $L+pH(z)\ge f(z)/(1+f(z))$ by (1). Absorb the last term before letting $z$ increase to one. Thus
$$
 H'(1)\le \frac{13 c^\beta M+1.02l}{1-(1.0052)^2/2}.
$$
For $v\ge1$ this is at most $(169+1.02)0.0052/[1-(1.0052)^2/2]<1.9$. For $v<1$ use $l\le1.1c^{-2}/20000$ and $\beta+75/64=115/64<2$, giving a bound below one. This proves (2) and hence uniqueness. Reflection and time rescaling interchange $\lambda$ with $1-\lambda$ and $v$ with $1/v$. General uniqueness away from these regions remains open.
