# The kinetic front is an upper edge in spectral density

For [PC-90785](https://github.com/OpenRSI-Foundation/physics-commons/issues/5801),
write \(\rho=\tilde n,\ \ell=\log(1/\rho),\ w=w_0^0\), using the
**untruncated** Rayleigh quotient in the question. Let \(\lambda_i\)
be the ordered singular-value rates of the actual equilibrium flow.
I obtain
\[
 \boxed{\displaystyle
 \lim_{\rho\downarrow0}\limsup_{N\to\infty}
 \mathbb E\,\frac1N\sum_{i=1}^{2N}
 \left(\frac{\lambda_i}{\bar\nu_0\ell}-w\right)_+=0 .}              \tag{1}
\]
Thus above \(w+\delta\) both the fraction of directions and their
total normalized rate vanish in mean, for every \(\delta>0\).
In particular the *same* upper coefficient works for every fixed
positive fractional rank, however small. This does not control
exceptional ranks \(o(N)\), in particular rank one, and does not
complete Milestone 1.

The baseline is [Xinyi Bai, PCR-6887](https://github.com/OpenRSI-Foundation/physics-commons/issues/6887),
[fixed proof](https://github.com/wwwbxy123/physics-commons-solutions/blob/ceb2531aa2110b58d86f05365b1a0ba5b9b77c40/pc-90785/PROOF.md),
denoted B below. Its partial-sum estimates give bounds growing as
the fractional rank goes to zero, not a finite upper edge. I use
those estimates on small exceptional subspaces. The other input is
a dynamical implementation of the clock idea of van Zon, van Beijeren
and Dellago and the kinetic operator of van Zon and van Beijeren
(references 1–2 of the question). Only a **finite-time, bounded-mark**
kinetic limit is needed; it is proved below. No long-time independence
or identification of a clock with the true tangent growth is assumed.

## Scales and finite-time clocks

Use units \(a=v_0=1\) as in B, put \(\sigma=2\sqrt\pi\), so
\(\bar\nu_0=\sigma\rho\). Kinetic time \(T\) means physical duration
\(T/\rho\). For the finite-time argument multiply positions by
\(\rho\) too, giving diameter \(\rho\) and torus area \(V=N\rho\).
All finite-time limits below work along any sequence
\(\rho\to0,\ N\rho\to\infty\), sufficient for the iterated limit.

Start all clocks at zero. At each collision replace both clocks by
one plus their maximum, capped at an arbitrary fixed integer \(b\).
For a tagged disk let \(p_j(T,v)\) denote the limiting conditional
probabilities of clock \(j\) given velocity \(v\), with Maxwellian
\(\phi\) of unit component variance. In kinetic units let
\[
 dB_v=\phi(u)\,du\,de\,[(v-u)\cdot e]_+,\qquad
 \nu(v)=\int dB_v,\qquad
 LA(v)=\int[A(v')+A(u')]\,dB_v ,
\]
where primes denote elastic reflection and \(de\) is angle measure.
These are the operators of the question with the common density
factor removed. The equations for \(p\) are
\[
 \partial_T p_j=-\nu p_j+
 \int\sum_{\min(b,1+\max(i,k))=j}p_i(T,v')p_k(T,u')\,dB_v.       \tag{2}
\]
They give probabilities directly: solve successively for
\(\Pr\{\mathrm{clock}<j\mid v\}\), \(1\le j\le b\), with initial
value 1, loss \(\nu\), and gain the product under the integral of
the two corresponding probabilities for \(j-1\), starting with
zero for \(j=0\). The integral formula with survival \(e^{-\nu t}\)
preserves ordering and the interval \([0,1]\); take differences
and the remaining mass at \(b\).

### Justification of (2) for any fixed finite time

Here are details of the collision expansion, since convergence of
the unmarked velocity marginal alone says nothing about the clocks.
Use densities of \(j\) specified labels multiplied by \(V^j\),
as vectors indexed by their marks, with the sum norm on marks.
At all times their sum is the equilibrium density. For \(N\ge
4(j+2)\) it is bounded by
\[
 C^j\exp(-\beta E_j),\qquad E_j=\sum_{i\le j}|v_i|^2               \tag{3}
\]
with absolute \(\beta>0\), including the incoming boundary trace.
Indeed B (4) bounds the position factor and squeezes it to 1 on
admissible configurations for fixed \(j\). Projecting the velocity
sphere onto the first \(j\) velocities gives density
\[
 \frac{N}{N-j}\frac{\Gamma(N-1)}
 {\Gamma(N-1-j)[2\pi(N-1)]^j}
 \left(1-\frac{E_j+|\sum_{i\le j}v_i|^2/(N-j)}{2(N-1)}
 \right)_+^{N-j-2}.
\]
This follows by whitening the coordinate projection (the covariance
matrix per component is \(I-\mathbf1\mathbf1^t/N\)) and integrating
the remaining sphere. It gives (3) and convergence to a product
of Maxwellians. The trace bound follows also by summing incoming
flux over marks before conditioning.

For clarity, the exact integral hierarchy on each time slice has
free term the isolated \(j\)-disk propagation of the starting
density, and integral term the same propagation from an insertion
time to the slice end applied to the following signed source:

* Sum over a parent \(i\le j\); integrate a new velocity \(u\)
  and direction \(e\), placing the child at \(x_i-\rho e\).
  Multiply by \((N-j)\rho/V\) and \(|(v_i-u)\cdot e|\).
* For negative dot product subtract the incoming \(j+1\) density,
  summing out the child. For positive dot product use the incoming
  density at the reflected velocities, push the two marks through
  the clock rule, then sum out the child and add. Forbidden
  placements contribute zero.

Indeed test the marked \(j\)-particle configuration against a
terminal test function propagated backwards by the isolated flow
(evaluate it on the future isolated state). Between external hits
this observable is constant, including at internal hits. At an
external hit take its post-minus-pre value; the incoming tube
Jacobian is \(\rho |(v_i-u)\cdot e|\) as in B (6). Changing the
post term by the elastic involution gives precisely the two sources.
Isolated propagation on densities follows the inverse mechanical
trajectory with unit Jacobian and pushes marks chronologically by
the internal updates. No inverse mark rule is needed. The formula
can be iterated on incoming traces: for a fixed incoming pair,
move backwards a positive free distance from the boundary, apply
the characteristic formula and take the incoming limit. More
explicitly, time on that free segment times the incoming surface
flux is interior volume, so the formula holds on almost every
segment at almost every interior time. Along it the integrated
source has a finite endpoint limit by (3) at the next level and
the velocity integral. This trace agrees with the marked flux:
in the full system the pair is free immediately before almost
every regular hit, and the fraction of flux with an intervening
hit of either label in the last \(\epsilon\) tends to zero by
dominated convergence under the finite equilibrium incoming flux.
Equivalently on the interior side, free candidate hits spoiled
before reaching contact have tube mass \(o(\epsilon)\) for fixed
\(N\): divided by \(\epsilon\), use contact coordinates for the
pair and translate the other centers freely to candidate time.
Velocities are bounded at fixed \(N\); spoilage requires another
pair within \(O_N(\epsilon)\) of contact there, a null limiting
set in these coordinates. This proves the trace identification
also with bounded mark tests. Between internal hits one uses the
same segment argument; at hits the internal pushforward applies.

We give the truncation details to avoid extending a short-time
series beyond its convergence interval. A term with \(n\) insertions
on a slice of length \(\Delta\), or the unexpanded remainder at
insertion \(n\), has absolute mark sum bounded by
\[
 C_1^{j+n} e^{-\beta E_j/2}
                 \frac{\Delta^n(j+n)^n}{n!}.                       \tag{4}
\]
Indeed propagation and all mark maps contract the sum norm. Write
\(m=j+n\) and \(E=E_j+\sum |u_l|^2\) for the energy including
all inserted velocities. At step \(l\) the parent sum of speeds
is at most \(\sqrt{mE}\), and the new velocity contributes at most
\(m|u_l|\). These bounds hold for every prefix of choices, so
one can sum backwards, including the bounded angular factors.
The product is at most
\(m^n(1+\sqrt{E/m})^n\prod_l(1+|u_l|)\).
Absorb the middle factor in \(C^m e^{\beta E/2}\), integrate
the remaining Gaussians in (3), and use the ordered time simplex.
Only fixed truncation levels are used before taking \(N\) large.
For fixed \(j\) the bound decays geometrically in \(n\) for a
common small \(\Delta\), since \((1+j/n)^n\le e^j\).

Partition \([0,T]\) into finitely many such slices. Truncate first
on the last slice, then on the preceding one for each of the
finitely many retained orders, and so on. Each new remainder can
be made arbitrarily small after the previous integrations: (4)
retains a Gaussian, and the fixed later insertions cost only
polynomials in velocities. This is a succession of finite cutoffs,
not a uniform-in-\(j\) infinite expansion. The same estimates apply
to products of \(\phi p\) for the limiting hierarchy with zero
diameter, free streaming and insertion coefficient 1. These products
solve that hierarchy by (2), Maxwellian invariance and the product
rule.

For a fixed retained tree rooted at a single disk, the finite
integrals converge to the latter ones. To see this, lift to the
plane (bounded displacements for fixed integration data, diverging
side length). Run the zero-diameter backward construction with
straight lines between insertions. Almost surely no unintended
meeting occurs. Inductively, at insertion the old positions are
distinct. The new pair separates backwards with nonzero normal
speed. In the loss case the new velocity has a density and the
parent is unchanged. In the gain case the changed parent velocity
varies along \(e\) with the normal component of \(u\), and the
child velocity along \(e^\perp\) with the tangential component.
For any other existing point the directions parallel to its
displacement from the parent can be discarded for either line;
the condition of a relative velocity parallel to that displacement
then has measure zero. Unchanged lines retain the nonmeeting
property until altered. Equal insertion times and grazing have
zero measure. Hence for small positive diameter the same tree
has no internal recollisions or forbidden placements: away from
births use compact separation, and at birth the pair departs
strictly backwards. Velocities and marks then use exactly the
limiting rules. Initial densities converge by (3) and the position
squeeze, and (4)'s integrable majorants give convergence, integrating
also the root velocity. Translation invariance allows the root
position to be fixed. This proves the asserted tagged law for each
fixed \(T,b\).

## A front bound without a front-selection hypothesis

Choose \(s>0\) with \(\Lambda(s)=\Lambda_0^0(s)<1\), and put
\(z=1/\Lambda(s)>1\). Such \(s\) exist: the gain kernel is symmetric
in Maxwellian measure by elastic reversal and exchange of labels.
For \(P(v)=(1+|v|)^4\), \(LP/(\nu P)\) tends at infinity to the
angular average of \(\sin^4\alpha+\cos^4\alpha\) with weight
\((\cos\alpha)_+\) normalized to mass one, strictly below one.
This follows by rotating \(v\) to a fixed axis, dividing by its
speed in the flux and its fourth power in the weight, and Gaussian
domination. On bounded sets \(LP\) is bounded. Thus
\(LP\le q(\nu+s\sigma)P\) for some \(q<1\) and sufficiently large
\(s\); symmetry and \(2ab\le a^2 P(u)/P(v)+b^2 P(v)/P(u)\)
on kernel arguments give \(\Lambda(s)\le q\).

Let \(A=\sum_j z^j p_j\). The update satisfies
\(z^{\min(b,1+\max(i,k))}\le z(z^i+z^k)\).
Consequently (2) gives
\[
 \tfrac12\partial_T\|A\|_{L^2(\phi)}^2
 \le \langle A,(zL-\nu)A\rangle\le s\sigma\|A\|^2 .
\]
All differentiations are integrable at fixed cap since \(\nu\)
grows at most linearly. Initially \(A=1\). For any \(d>w\)
choose \(s\) with \(s/\log z<d\). Take \(k=\lfloor d\sigma T\rfloor\)
and cap \(b=k+1\). The limiting probability of true clock \(>k\)
is at most
\[
                   z^{-k-1}e^{s\sigma T}\le e^{-\gamma T},
 \qquad \gamma=\sigma(d\log z-s)>0.                              \tag{5}
\]

## From rows to infinite-time rates

Use the scaled norm of B Section 7, i.e. coordinates
\((\rho\,\delta q,\delta v)\) in physical units. Denote by \(D\)
the derivative for one block of duration \(T/\rho\), and by
\(F_r\) its log exterior norm of order \(r\). Use \(T\ge1\).
Two consequences of B that we need are
\[
 \limsup_{\rho\downarrow0}\limsup_{N\to\infty}
 \frac{\mathbb E F_{\lceil pN\rceil}}{NT\ell}\le C\sqrt p
 \quad(0<p<1/2),\qquad
 \mathbb E(F_{2N}{\bf1}_E)/(NT\ell)
 \le C\Pr(E)+o(1)                                                 \tag{6}
\]
in the iterated limit, uniformly in events \(E\) for fixed \(T\).
For the first use B (19) with cluster cutoff 3, dividing the block
into equal pieces of kinetic length \(\alpha\) between
\(\alpha_0\sqrt p/2\) and \(\alpha_0\sqrt p\) by rounding up the
number of pieces. Subadditivity and stationarity give the bound
since \(P/\ell\to1\) there for fixed \(p\). For the second, free
motion costs at most \(2NT\), each collision at most
\(\ell+\log(1+\kappa)\) by B (10)–(11). The latter logarithms
have expected sum \(O(NT)\). The collision count divided by \(NT\)
converges in mean to \(\sqrt\pi\) in the iterated limit by B (8)
applied to physical unit intervals, with the leftover bounded by
one more interval. This proves (6).

Mark an output disk bad if its true clock exceeds \(k\), or if
its backward dependency tree of depth at most \(k\) contains a
collision with \(\kappa>\exp(\sqrt\ell)\). Here the tree follows
both input labels at each contact, counting paths even if they
coalesce. A large kick can reach at most \(2^{k+1}\) outputs within
that depth by forward branching. By B (11) the expected number of
large kicks is \(O(NT e^{-\sqrt\ell})\). Thus the expected bad
fraction has iterated upper limit at most \(e^{-\gamma T}\) by
(5) and exchangeability, taking the gas limits at fixed \(T\).

Set the four rows of every bad disk to zero to form \(D_g\).
Each remaining block row has norm at most
\[
                 M=e^T 2^k (1+\rho^{-1}e^{\sqrt\ell})^k .
\]
Indeed the uncapped clock is exactly maximal dependency depth,
each pair block costs at most \(1+\kappa/\rho\), and the free
times along any path sum to the block duration. In particular
\(\|D_g\|_F^2\le4NM^2\). If the number of deleted rows is
\(l\le\lceil pN\rceil\), rank interlacing gives
\(s_{l+i}(D)\le s_i(D_g)\) for ordered singular values. Hence
\[
 \sum_{i\le2N}(\log s_i(D)-\log M)_+
 \le F_{\lceil pN\rceil}+4N .
\]
Here the first \(2N\) log singular values are nonnegative by
symplectic pairing, and \(\log^+ x\le x^2\) for positive \(x\).
On the complementary event use \(F_{2N}\); its event probability
has iterated upper limit at most \(4e^{-\gamma T}/p\).

Finally the sum of positive excesses over any nonnegative threshold
is the maximum over \(0\le r\le2N\) of \(F_r\) minus \(r\) times
the threshold inside the maximum. Thus for concatenated blocks
with additive thresholds it is subadditive. At **fixed** \(N,\rho\)
concatenate arbitrarily many blocks, use stationarity, Fatou and
B Section 3 for the almost sure rates (the fixed change of norm
does not affect them). This bounds the expected normalized rate
excess above \(\log M/(\sigma T\ell)\) by the one-block expected
excess divided by \(N\sigma T\ell\). For fixed \(T\) the threshold
tends to \(k/(\sigma T)\le d\). Therefore the left side of (1)
with \(d\) instead of \(w\), taking upper limits, is bounded by
\[
                       C\sqrt p+C e^{-\gamma T}/p .
\]
Send \(T\) to infinity, then \(p\) to zero, then \(d\downarrow w\)
(the normalized sum is 2-Lipschitz in the threshold). This proves
(1) in the required order of gas limits. The finite-time tagged
estimate never encounters a maximum over all labels; that is also
why this proof cannot discard even a single outlying top exponent.
