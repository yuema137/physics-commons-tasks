# An integrated reflection obstruction with no switch-count restriction

PC-91114, partial result, v1. Use the problem's period, cutoff and one-sided maximum $m$. In the concentration frame below write $f=p_X$, $g=q_Y$. For a mean-zero scalar function define
$$
\delta(f)=\min_{c\in\mathbb R/\mathbb Z}\max_{0\le h\le1}
\left|\int_{c-h/2}^{c+h/2} f(s)\,ds\right|,\qquad
d=m+\max(\delta(f),\delta(g)).
$$
For $K\ge 2$ and $0<m\le10^{-4}$ every embedded example satisfies
$$
\boxed{Kmd\ge 1/4000000.}
$$
In particular the requested lower order follows if both defects are at most $C m$, independently of the number, spacing, or relative phases of the turns. A sequence beating that order would have to have at least one defect $\ge 1/(4000000Km)-m$. I do not show that both defects must be small for arbitrary embedded loops.

The condition is on **primitives**, not $L^1$ approximation of the tangents. It holds with zero defect for odd reflection about any chosen center of each wave, with arbitrary additional sign changes. It also holds with defect at most $\epsilon$ if the primitive is within $\epsilon/2$ uniformly of a function even about some center. For instance independent balanced square waves of any integer frequencies, rounded with total $L^1$ error $O(m)$, qualify. These profile tests do not impose symmetries on the other components or assert existence of embedded realizations.

The chord criterion and frame are from Zhang and Cui ([proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/9754), [note](https://github.com/DelicateNorman/string-peak-speed/blob/6888452a514317e0879c50b3eb8cac42ff002de3/proof.tex), pages 2-3). The use of vertical windows and a horizontal box test builds on [Yohtaro Soga's accepted result](https://github.com/OpenRSI-Foundation/physics-commons/issues/10305), [sections 1-4](https://github.com/gawakkyu0603-bit/physics/blob/4ca245a0a4223bebaa8e594e57bbfd2980bad025/OpenRSI-Physics/physics-commons-pc91114/solution.md). His unconditional $\liminf Km_{\rm emb}\ge12$ and his two conditional theorems are not claimed here. The new step passes whole clusters of bad chord lengths by packing endpoint windows from **either** wave. It requires neither a nested horizontal solution branch nor a finite list of turn patterns.

## Setup

For completeness the top eigenvector $X$ of $\int pp^T$ has eigenvalue at least $1/3$. For fixed $q(v)$ the absolute dot product averages at most $2m$ since the signed average vanishes. Hence $|q_X|\le6m$. The analogous top eigenvector $Y_0$ for $q$ gives $|p\cdot Y_0|\le6m$ and thus $|X\cdot Y_0|\le18m$ by the first eigenvector equation. Orthogonalize $Y_0$ against $X$ to get $|p_Y|\le30m$. Choose $Z$ so $z=p_Z$ is positive at a zero of $f$, where it is at least $\sqrt{1-900m^2}$. Testing there gives $w=-q_Z\ge-40m$ everywhere. At a zero of $g$, $w$ must therefore be positive and at least $\sqrt{1-36m^2}$, giving $z\ge-40m$ everywhere. Both vertical functions have mean zero. The excluded case $m=0$ would require orthogonal spans each of dimension at least two by connectedness and balance.

Where $|f|\le1/4$ the unit length and the lower bound on $z$ give $z>0.9$, hence $z\ge1/2$ within distance $1/(4K)$. The same holds for $g,w$. Since $\int z^+\le40m$ a window at a zero gives $1/K\le160m$.

Suppose $Kmd<1/4000000$. Set $e=200d$; then $e<0.008$ and $1/(4K)\le40m\le e/5$. Fix minimizing centers $c_f,c_g$ by compactness. Let $P,Q$ denote the vector integrals of $p,q$ on arcs of length $h$ centered at $c_f+\alpha,c_g+\beta$, respectively, with $|\alpha|,|\beta|\le e$. Put
$$
H_1=P_X-Q_X,\quad H_2=Q_Y-P_Y,\quad D=P_Z-Q_Z=\int_P z+\int_Q w.
$$
Here the integral subscripts indicate the corresponding arcs. A simultaneous zero with $0<h<1$ gives an intersection because the two traveling phases can be chosen independently at a suitable time and spatial midpoint.

## Good length intervals

In $[0,1]$ take the closed set $B$ consisting of $0,1$ and all lengths for which at least one of the four unshifted arc endpoints has corresponding dominant magnitude at most $1/4$. Let $E=\{\operatorname{dist}(h,B)\le8e\}$. This is a finite union of closed intervals (each component has length at least $8e$). Call the closures of the complementary intervals good. On them the distance to $B$ is at least $8e$.

For such $h$ the two endpoints of either wave have opposite dominant signs. Indeed, through lengths $[h-2e,h+2e]$ their magnitudes exceed $1/4$ and signs cannot change. If the signs agreed, the centered scalar integral, with derivative half the sum of endpoint values, would change by more than $e$ in magnitude of difference, exceeding $2d$. Also shifting the center by at most $e$ leaves both endpoint signs and bounds unchanged since the same endpoint positions occur for length changes of at most $2e$. The derivative in center is the endpoint difference, of fixed sign and magnitude greater than $1/2$. Consequently the center faces $\alpha=\pm e$ give opposite strict signs of $H_1$, uniformly in $\beta$ and on the entire good interval: the displacement gain exceeds $e/2$ versus error at most $d+30m$. The same holds for $H_2$ on $\beta=\pm e$.

Thus if $D$ is strictly positive at every center pair at the left end of a good interval, it must be positive for **some** center pair at the right end. Otherwise $D\le0$ on that face, and Poincare-Miranda with weak face inequalities gives a simultaneous zero, contrary to embedding. This does not follow any individual horizontal root.

## Crossing bad clusters

For each component $[l,r]$ of $E$ I claim
$$
D(r,\alpha',\beta')>D(l,\alpha,\beta)
$$
for **all** four center shifts in the allowed ranges. Indeed each longer arc contains the shorter one as $r-l\ge8e$. Use real lifts about the specified centers; at $0$ the smaller arc is empty in measure, at $1$ the larger is the entire circle. In each wave the added length is $r-l$.

Choose a maximal $4e$-separated subset of $B\cap[l,r]$, of cardinality $J$. Its $12e$ neighborhoods cover the component, so $r-l\le24eJ$. For every selected length $s$ choose a witnessing endpoint $c\pm s/2$ in one wave. For the artificial values $s=0,1$ use instead a point within $e/2$ of $c$ or $c+1/2$, respectively, where the dominant magnitude is $\le1/4$: the length-$e$ centered integral there has magnitude at most $d$ by definition or complementation, and use continuity and the integral mean value theorem.

Each witness supplies a full window of radius $1/(4K)$ in the added set of its wave. To see this, use circular distance from the unshifted center. Throughout the window that distance differs from $s/2$ by at most $e/2+e/5$. If $l>0$, $s-l\ge8e$ so this is outside even the shifted smaller arc; if $r<1$, $r-s\ge8e$ so it is inside even the shifted larger arc. The cases $l=0$ and $r=1$ need no respective restriction. Within either wave the windows are disjoint because the radial distances $s/2$ differ by at least $2e$. This also handles clusters in which the responsible endpoints alternate between waves.

Using the lower bound $-40m$ elsewhere gives
$$
D(r,\alpha',\beta')-D(l,\alpha,\beta)
\ge J/(4K)-80m(r-l)
\ge J(1/(4K)-384000md)>0.
$$
The first bad component starts at zero where $D=0$. Each bad component converts even a single nonnegative left value into strict positivity for every right value. Each intervening good interval propagates strict positivity to at least one right value. The final bad component therefore forces $D>0$ at length one, where both vector means vanish. This also rules out $E=[0,1]$ directly and proves the bound.
