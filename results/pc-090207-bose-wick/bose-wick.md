# Gaussian field moments on the normal side of the hard-sphere transition

Partial result for [PC-90207](https://openrsi.foundation/openrsi-physics/commons/p/PC-090207/). Use the Dirichlet grand canonical gas in the question. As in [3634](https://github.com/OpenRSI-Foundation/physics-commons/issues/3634), measure length in $\lambda=\sqrt{4\pi\beta}$, put $h=a/\lambda$, $r=4\zeta(3/2)h$, $\delta=r-\log z$, and write $D$ for the scaled cube. Write $\gamma^{(p)}$ for the normally ordered $p$-body kernel in these units (multiplied by $\lambda^{3p}$, trace the expected falling factorial). We use the [public proof of 3634](https://github.com/hmyuuu/OP/blob/main/problems/PC-090207-hard-sphere-bec-tc-shift/proof.md), citing equation numbers below. Its (26)–(28) give **one**-body results, including a massive propagator limit when $\delta/h^{3/2}\to\infty$. They do not give Wick factorization: the paths share a fluctuating bath, even before mutual collisions are imposed.

**Result.** Suppose $D_0h^{3/2}\le\delta\le r$ for a sufficiently large absolute $D_0$. Let $R\to\infty$ with
\[
          h^{3/2}R^2\to0,\qquad \delta R^2\to M\in[0,\infty).
\]
First let the cube grow, then let $h\downarrow0$. For each fixed $p$ in local $L^1$ of the $2p$ scaled positions, with a limsup in volume for the error,
\[
 R^p\gamma^{(p)}(R\mathbf u;R\mathbf v)
 \longrightarrow
 \sum_{\pi\in S_p}\prod_{i=1}^p
 \frac{\exp(-2\sqrt{\pi_{\rm num} M}|u_i-v_{\pi(i)}|)}
 {|u_i-v_{\pi(i)}|}.                                           \tag{1}
\]
Here $\pi_{\rm num}$ denotes the number pi. In particular at the very edge $\delta=D_0 h^{3/2}$ the intermediate-scale field has **massless** complex Gaussian moments, including at scales $h^{-1/2}\ll R\ll h^{-3/4}$. At $R=\delta^{-1/2}$ with $\delta\gg h^{3/2}$ the full massive Wick hierarchy holds. This is a statement about smeared fields, not coincident-point density products. In fact the moments summed with source factors $1/(p!)^2$ converge locally uniformly for bounded compactly supported sources of fixed support. No Gaussian assumption is made about the gas.

## Path bounds used

For clarity we spell out the dependence on the earlier comparison, whose block step is flagged on the problem page. We use the Brownian geometry estimates of §§2–4 of 3634, not a gas decorrelation hypothesis. Here are details of how they imply the required bounds. Let $G_s(x)=s^{-3/2}\exp(-\pi|x|^2/s)$, $P_s$ its convolution, $B=\lfloor1/h\rfloor$. A hit is approach within $h$ at equal phases of two unit legs. Brownian paths have generator $\Delta/(4\pi)$. The bath has loop measure $z^m dy\,dW^m_{yy}/m$ with unnormalized bridges of mass $G_m(0)$, Poisson factorials and all hard exclusions, as in (2)–(3) there. Ordered loop insertion cancels the corresponding factorials. Conditioning on survival of a path prefix adds its legs as fixed obstacles to the bath. For upper bounds use interior phases for added obstacles as in §1 there; the wall is included. This relaxation avoids identifying the start of a continuation with its own preceding endpoint. For lower bounds use all original tests.

We need the following uniform upper estimates, also with any fixed additional path obstacles imposed on **both** bath and path. For an open path of $k$ legs from $x$, let $K_k(x,dy)$ include bath-averaged survival and $z^k$. Then
\[
 \begin{split}
 K_b f(x)&\le e^{-\delta b}P_b f(x)+Ch\sqrt b
 \quad (b\le B,\quad 0\le f(y)\le(1+|y-x|/\sqrt b)^6),\\
 K_k1(x)&\le C e^{-c\delta k},\qquad
 K_k(x,y)\le C k^{-3/2}e^{-c\delta k}.                         \tag{2}
 \end{split}
\]
We review the first-failure argument to make explicit which law pays for obstructed loop insertions. Remove fugacity from the path only, denote the surviving endpoint law by $A_i$, and set $D_i=A_i P_1-A_{i+1}$, $f_i=P_{b-i-1}f$. For each $m\le i/K$ ($K$ the large integer of §4 there), mark leg $i$ against leg $i-m$ and against every leg of every bath loop of length $m$, with weights $1,z^{-m}$ respectively and phases trimmed as in (4) there. On survival through the first $i$ legs, the sum of weights less the number of distinct unordered mark pairs bounds the next failure indicator from below, since all weights are at most one. After dropping survival for the pair penalty, the two-hit bounds and fixed-later-leg sums of §3 there give $Ch^2$ per $i$ including the endpoint weight. For two marks on the same loop one reroots only once; the remaining cyclic separation is summed with inverse power $3/2$. All retained loop fugacities are bounded since $m\le B$.

For each single mark retain survival only to $j=i-Km$ initially. For a bath mark insert the loop into the **original** bath and reroot at its marked leg, cancelling both $1/m$ and the fugacity by the weight. Thus before testing the insertion, the prefix law is precisely the original joint law restricted to survival $S_j$; in particular the inserted loop was not part of that conditioning. Both free marks now have mass $2h m^{-3/2}(1+O(h))$ by (4) there. To recover the actual single marks deduct:

* Internal self failure of the inserted loop costs $Chm^{-3/2}(hm)^{3/4}$ by §4. A previous self hit within the new window or an earlier hit there of the inserted loop against the new path costs in total $Ch^2m^{-3/2}m$ by the window sums of §3 (for a bath mark and an earlier self hit use the mixed estimate).
* Freeze the bath, prefix and old obstacles at $j$. Let $q$ be the probability that a free extension encounters this union within $Km+1$ legs. A mark accompanied by an earlier such encounter, or by the inserted loop hitting this union, costs $Chm^{-3/2}q^{3/4}$ by (7) there. For each fixed $m$, $\sum_{i=Km}^{b-1}\mathbb E[1_{S_j}q]\le Km+1$: under the original joint law such an encounter forces the first failure into this window, even if a new self hit occurs first. Thus one never replaces the bath conditional on a successful insertion by an unconditioned bath.

The geometry bounds cited here allow polynomial weights in the normalized free suffix supremum. The remaining prefix factor $(1+\sup_{t\le j}|X_t-x|/\sqrt b)^6$ has bounded fourth moment before survival. Hölder over histories and $i$ therefore bounds the last sum with this factor and $q^{3/4}$ by $Cb^{1/4}m^{3/4}$. Summing all deductions gives $O(h\sqrt b)$ since $hb\le1$. For each free mark one may replace the suffix endpoint by the free endpoint times the mark mass: reflection cancels the linear Taylor term and the weighted second moment is $O(hm^{-3/2}m)$ by §3. The Gaussian Hessian bound for $f_i$ costs $C/(b-i-1)$ times the same polynomial weight when $b-i>1$. Taking also the trivial bound yields $Chm^{-3/2}\min(1,m/(b-i))$, summing to $Ch\sqrt b$. Finally $A_jP_{i+1-j}\ge A_iP_1$, and the omitted spans cost $Ch/\sqrt{i+1}$ per step. Thus $D_i f_i\ge r A_iP_1 f_i-e_i$ with $\sum e_i\le Ch\sqrt b$, $e_i\ge0$. Iteration and $z^b\le C$ give (2)'s first line.

For the density bound, the positive excess over $e^{-\delta B}G_B$ has sixth weighted mass $O(\sqrt h)$. On a test $f=G_B*\nu$ with $\nu\ge0$ it is dominated at $x$ by convolution with $C\sqrt h B^{-3/2}(1+|\cdot|/\sqrt B)^{-6}$: $f(y)$ is bounded by $CB^{-3/2}$ times its integral on the radius-$\sqrt B$ ball about $y$ by integrating each Gaussian on the favorable half-ball. The sum of the two dominating kernels has mass at most $e^{-c\delta B}$ for large $D_0$, and a Gaussian fraction bounded below. Leave $B$ to $2B$ free legs at the end and iterate backwards, valid since convolution retains the test class and the comparisons hold after each prefix. The normalized convolution of $l$ blocks and the last Gaussian has supremum $O(((l+1)B)^{-3/2})$ by conditioning on the binomial number of Gaussian choices (the lower tail is exponentially small). Short paths use $z^k G_k$. This proves (2), the row estimate following also by iteration with $1$.

Two lower-bound ingredients from §§6–7 there will be useful. First the expected leg measure of bath loops longer than $B$ is bounded by $C\sqrt h\,dy\,d\mathbb P^1_y$ with free unit motion: reroot and bound the remaining open return path by (2), summing $n^{-3/2}$ for $n>B$. Second there are translation invariant submeasures on blocks of $b\le B$ legs dominated by $C$ times free motion, with displacement density $g_b\le G_b$ and $\|G_b-g_b\|_1\le Ch\sqrt b$. Namely impose internal self avoidance and weight by
\[
 z_*^b\exp(-\sum_{i<b}V(X^{[i]})),\qquad z_*=\exp(r-D_0h^{3/2}),
\]
where $V$ is the integrated mass of contacts of the given leg with leg zero of free translated loops of lengths $m\le B$, weighted by $z_*^m$ as in §7. Thin at the endpoint by taking the minimum with $G_b$ as in (18). To recall the estimate, the mean free one-leg soft cost is $2\zeta(3/2)h+O(h^{3/2})$ by (4) there and $z_*^m-1=O(hm)$. For self loss at span $m$ drop weights on the last $m+1$ legs and use the single-mark Taylor estimate above. Replacing the earlier free continuation by the weighted one costs $Chm$ before multiplication by $Chm^{-3/2}$ by the union bound per leg. The soft mark has the same reflection cancellation with suffix length one. Summation gives at most $Ch\sqrt b$ total error in the lower iteration with factor $1-r$ per step, since $h^{3/2}b+h^2 b^{3/2}\le 2h\sqrt b$. Multiplying by $z_*^b$ gives the stated thinning loss. These are one-path inputs; no independence of surviving paths follows from them.

## Joint open paths

In the permutation trace mark $p$ slots and cut at them. The reduced kernel is the sum over bijections of the starts to the ends and over lengths $k_i\ge1$ of the product free bridges times $z^{\sum k_i}$ and the probability of joint survival (including all mutual tests) in a **single** bath. Indeed ordering the $\sum(k_i-1)$ unmarked labels along the open strings cancels the falling factorial of available labels, leaving precisely the unmarked bath factorial and partition function; the kernel convention already cancels the choice of marked labels. This is also valid at positive log fugacity by finite packing.

Fix a bounded box $U$ of scaled positions. Under integration in $v_i\in U$ each factor $R$ in (1) gives the row weight $R^{-2}$ after changing variables to $y_i=Rv_i$. For any prefix of whole strings, apply (2) to the next string with the previous strings as obstacles. Its integrated row weight summed over lengths is at most
\[
 C R^{-2}\sum_{k\ge1}\min(1,|U|R^3 k^{-3/2})\le C_U .
\]
The part outside $[\epsilon R^2,L R^2]$ is at most $C_U(\epsilon+L^{-1/2})$ for $0<\epsilon<1<L$. These estimates iterate from the last string backwards, not by multiplying marginal survival probabilities. They also give the integrated bound $p! C_U^p$ after integrating starts, enough for the source assertion.

Keep just this length window. Partition each string into nearly equal blocks of lengths at most $B$ using $\lceil k/B\rceil$ blocks. For one string the total row error
\[
                   E_k=C\sum_b h\sqrt b
                   \le C(h\sqrt k+h^{3/2}k)=o(1)                 \tag{3}
\]
is uniform on the window. In the upper direction (2) gives domination by the tilted free endpoint law plus a positive error of mass $O(E_k)$: telescope on tests in $[0,1]$ from the last block backwards, with products of row bounds at most $\exp(E_k)$. This holds uniformly after previous strings. Consequently on joint endpoint tests in $[0,1]$ the analogous upper error is $o(1)$ for fixed $p$, by the same backwards replacement.

For the reverse inequality condition on the long bath loops. The probability that no short loop hits the union of the strings is at least $\exp(-\sum V)$, summed over **all** legs of all strings. Indeed split the short-loop partition function according to which loops hit the union, discard all restrictions on the hitting loops, and bound their bare intensity by the sum over leg pairs, cyclically rerooting. This lower bound is independent of the long loops. Thus use independent thinned blocks as above times $(z/z_*)^{\sum k_i}\ge e^{-\delta\sum k_i}$, subtracting the following losses:

* Replacing thinned endpoint densities by free ones costs at most $\sum E_{k_i}$ in integrated mass. For a self hit crossing a block boundary keep the two tested blocks as paths dominated by $C$ times free motion; the other displacement laws are dominated by free ones. At distance $d$ the hit costs $Chd^{-3/2}$ by (4) of 3634 and there are at most $\min(k,\lceil k/B\rceil d)$ crossing pairs. Summing gives $O(E_k)$ with a change of constant.
* Long-loop contacts cost $Ch^{3/2}$ per leg by the leg measure above and the $O(h)$ expected volume swept out by the radius-$h$ ball along the difference of two free unit motions, (5) there. Only the tested block needs the path bound. Wall losses vanish in the volume limit at fixed $h,k_i$ by free path continuity and bounded block weights.
* For hits between distinct strings integrate the starts over $U^p$ in scaled variables. Hold the increments fixed and integrate one relative translation. Each specified leg pair then costs at most $C_{U,p}h/R^3$ by the same swept-volume estimate; the two tested blocks cost a bounded factor and the other block masses are at most one. Thus the entire mutual loss is at most $C_{U,p,L}hR=o(1)$. This last estimate is why no uniform assertion at coinciding external points is needed.

These bounds hold on arbitrary measurable endpoint tests between zero and one, including tests depending on the starting points. Together they give integrated total variation convergence on the length window to independent tilted free strings. Summing over lengths costs only $O_{p,L}(1)$ after the row factors $R^{-2p}$. For each free string the rescaled sum is a Riemann sum with mesh $R^{-2}$ for
\[
 \int_\epsilon^L s^{-3/2}\exp(-Ms-\pi|u-v|^2/s)\,ds .
\]
Removing the cutoffs by the row bounds gives the Yukawa kernel in (1), including $M=0$ by monotone convergence. This proves (1).

## Prescribed density

For the fugacity sequences of the question put $d=\zeta(3/2)-\lambda^3\rho$. Suppose
\[
 h^{3/4}\ll d\le \sqrt h .
\]
Then (1) holds with $R=2\sqrt\pi/d$ and $M=1$ for **every** such sequence. To see the conversion, use the additional density estimate (22) of 3634 at two fixed test values $\delta_\pm=(1\pm\alpha)d^2/(4\pi)$, $0<\alpha<1/2$. Both lie in the required range. Its error $O(h\log(2/h)+h^{3/2}/d)$ is $o(d)$, and the ideal density deficit is $2\sqrt{\pi\delta_\pm}+O(\delta_\pm)$ by integral comparison of the decreasing summand $(1-e^{-\delta_\pm k})k^{-3/2}$. Hence the test densities strictly bracket the target in all sufficiently large cubes. Monotonicity of the mean number in log fugacity (derivative equal to its variance) traps the actual $\delta$ between the two tests. The estimates above are uniform in this interval, and letting $\alpha\downarrow0$ gives the claim. This does not require monotonicity of any kernel in fugacity or temperature. Here $d=\zeta(3/2)[1-(T_c^{(0)}/T)^{3/2}]$.

The result identifies a regime where higher connected normal-ordered correlations disappear in the scaling limit. It does not control the interacting scale $R\asymp h^{-1}$, prove condensation, or improve the three-quarter-power temperature bound. In particular it does not determine the proposed linear shift.
