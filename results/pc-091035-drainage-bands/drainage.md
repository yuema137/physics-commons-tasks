# No atoms at intermediate flow scales in optimal drainage trees

For every exact optimizer in [the square drainage problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091035/),
every \(1\le r\le N\) and \(0\le h\le1/2\),
\[
 \frac r{N^2}\#\{e:r^2\le A_e\le(1+h)r^2\}
       \le C\,u\log(e/u),\qquad u=\sqrt h+1/r.                 \tag{1}
\]
In particular every subsequential intermediate-scale profile of
\(H_T(re^t)\) is locally Hölder of every order below \(1/2\), with locally uniform
subsequential compactness as \(r\to\infty,\ r/N\to0\).
No positive normalized mass can collapse into a vanishing relative
load band. This is not the asserted convergence to a constant.

[Zhang and Cui](https://github.com/DelicateNorman/river-gap/blob/1e4fc432d880ecad4a66e9044949b78b42823a9b/proof.md)
control global logarithmic windows up to bounded additive error,
even for bounded excess per site. [Kuang, Sections 1–3](https://github.com/fykuang02/open-problem/blob/8d1d16e7770af1fa09548c3d7cfb43025fb5b704/problems/PC-91035/README.md)
proves catchment locality and an \(O(N^2/r)\) count on a factor-two
band in exact minimizers. Neither estimate gives decay with band
width. The [512-square construction](https://github.com/OpenRSI-Foundation/physics-commons/pull/12182)
addresses the coefficient upper bound, not threshold regularity.
Our new step is that a segment of comparable flow must gain
rain at least quadratically in its length up to logarithms and
lattice corrections. We first
bound how much of the segment can be shadowed by competing streams,
then use a potential to force nearby sources onto the segment.

## Two consequences of circulation

Distances are lattice graph distances. Write \(T_s\) for the
connected subtree of edges of load at least \(s^2\), including
the outlet. We use Kuang's result that every source reaches \(T_s\)
in at most \(Ds\) steps, \(D=6000\), for \(1\le s\le N\).
In particular all users of an edge of load \(A\) lie within
\(D\sqrt A\) of its tail, since preceding loads are strictly smaller.

As in Kuang, signed feasible flows compete with the optimum: cancel
opposing currents and directed cycles, then independently route each
vertex to a successor in proportion to outgoing flow. Topological
order gives the prescribed mean currents, and concavity gives the
cost comparison. A path of length \(d\) carrying a correction of
size \(a\) thus costs at most \(d\sqrt a\) additionally by
subadditivity, even with overlaps.

For \(v,w\in T_s\), put
\[
 P(v)=\sum_{e:v\leadsto 0}(2\sqrt{A_e})^{-1},\qquad
 b=\sqrt2-(\sqrt3+1)/2>0 .
\]
Alter the tree path between the vertices by \(\pm s^2\), closing
by a shortest lattice path. Either sign keeps all tree-path loads
nonnegative before closure. The tangent bound for the square root,
choosing the sign with negative first variation, gives
\[
               |P(v)-P(w)|\le d(v,w)/s.                       \tag{2}
\]
Indeed the linear change is \(-s^2|P(v)-P(w)|\) and closure
costs at most \(sd(v,w)\). Averaging the two signs instead saves
at least \(bs\) per path edge with load in \([s^2,2s^2]\), and
never loses elsewhere: the centred square-root deficit is decreasing
in the original load. Thus at most \(d(v,w)/b\) such edges occur
on the path. In particular a segment of this band has length
at most endpoint distance divided by \(b\).

## Shadow estimate

Fix a downstream segment \(S=(v_0,\ldots,v_L)\) with loads in
\([r^2,3r^2/2]\), where \(L\le r\). Take central indices
\(L/3\le i\le2L/3\). For \(1\le t\le bL/100\), any vertex
of \(T_r\) within \(2t\) of \(v_i\) is an **interior** vertex of
\(S\). Indeed a tree path leaving via either endpoint violates the
preceding path count. A side branch of \(T_r\) meeting an interior
vertex would raise the outgoing load to at least \(2r^2\).

Let \(K\ge2\) be a constant. Call \(i\) bad at \(t\) if some vertex
outside \(S\) within \(2t\) of \(v_i\) belongs to \(T_{Kt}\).
We claim
\[
 \#\{\text{bad }i\}\le C_0 [L/K+t(1+\log(r/L))].              \tag{3}
\]
with an absolute \(C_0\). There is nothing to count for \(Kt\ge r\).
Otherwise group the competing outgoing loads into
\([s^2,\min(2s^2,r^2))\), \(s=2^{j/2}Kt<r,\ j\ge0\).

For one band, consider all competing tails in the indicated balls.
Order them by ancestry. The upstream-most ones have disjoint user
sets of size at least \(s^2\). All these users lie within
\((2+D\sqrt2)s\) of \(S\). This tube contains at most
\(C(Ls+s^2)\) sites, by covering the path every \(\lceil s\rceil\)
steps. Thus there are at most \(C(1+L/s)\) upstream-most tails.
Each competitor is downstream of one of them, possibly itself.

For comparable competing tails \(x,y\) near \(v_i,v_j\) respectively,
their intervening tree segment has loads in the band by monotonicity
and is disjoint from \(S\) in edges. Circulate \(\pm s^2\) along
this segment, closing via two connectors of total length at most
\(4t\) and the segment of \(S\) between \(v_i,v_j\). Price the
two disjoint tree portions first. The mean change on \(S\) is
nonpositive since \(s\le r\), while the competing portion saves
at least \(bs\) per edge. Hence its length is at most \(4t/b\).
The chord bound on \(S\) gives
\[
                   |i-j|\le (4t+4t/b)/b.
\]
So each upstream-most representative accounts for \(O(t)\) indices,
including all its downstream competitors. Summation for \(s\le L\)
gives \(O(L/K)\); each of the \(O(1+\log(r/L))\) remaining bands
costs \(O(t)\). This proves (3).

## Capture by the interior

Write \(B=1+\log(r/L)\). Choose \(K\) large and then \(\epsilon>0\)
small, both absolute, so for \(t\le\epsilon L/B\) the right side
of (3) is at most \(L/12\), and \(\epsilon<b/100\).
Take a fixed integer \(J\) with \(J/(8K)>2D+2\).
Put \(t_0=\epsilon L/(2^J B)\). If \(t_0<1\), then \(L\le C B\)
already. Otherwise among the central indices one is good at at
least half the scales \(t=2^j t_0,\ 1\le j\le J\), by averaging
(there are at least \(L/4\) central indices). Fix this \(i\).

Set \(a=t_0/[4(D+1)]\); if \(a<1\) again \(L\le C B\).
For every source within distance \(a\) of \(v_i\) we claim its
first contact \(w'\) with \(T_L\) is interior to \(S\).
Indeed suppose otherwise. Its first contact \(w_0\) with \(T_a\)
is within \((D+1)a=t_0/4\) of \(v_i\), and \(w'\) is within
\((D+1)L\). Applying (2) against \(v_i\) at the respective
scales \(a,L\) gives
\[
               P(w_0)-P(w')\le 2D+2.                           \tag{4}
\]

At each good scale \(t\), no vertex of \(T_L\) is within distance
\(2t\) of \(v_i\) outside \(S\) provided \(Kt\le L\), which we
ensure by also taking \(\epsilon<1/K\). Neither endpoint of \(S\)
is in this ball by the chord bound. Thus the path from \(w_0\)
to \(w'\) traverses the annulus of distances \([t,2t)\) from
\(v_i\), with all tails there outside \(S\) and of load below
\((Kt)^2\). At least \(t/2\) steps have tails in that annulus
by integrality and unit step size. The annuli are disjoint. Each
good scale contributes at least \(1/(4K)\) to \(P(w_0)-P(w')\),
contradicting (4). This proves capture.

Since \(S\subset T_L\), this is also the first meeting with \(S\).
Thus none of these sources uses the first edge of \(S\), while
all use its last edge. Even at a corner the clipped ball has at
least \(c_1a^2\) sites, by taking a quadrant towards the longer
available coordinate directions. Hence if the band is
\([r^2,(1+h)r^2]\), then \(hr^2\ge c_1a^2\) unless \(a<1\).
In either case
\[
              L\le C(1+r\sqrt h)(1+\log(r/L)).                \tag{5}
\]

## Counting

The band is a union of downstream chains: two in-band incoming
edges force the outgoing load above the band. First-edge user
sets of distinct maximal chains are disjoint since loads increase
along paths, so there are at most \(N^2/r^2\) chains. Each has
length \(O(r)\) by Kuang's route bound to \(T_{\sqrt{2}r}\)
(or to the outlet using \(T_N\) if necessary). Apply (5) to the
first \(L\) edges with \(L\) the smaller of the chain length and
\(\lfloor r\rfloor\); this loses at most an absolute factor.
If \(L/r\le u\) we are done, since \(u\le1+1/\sqrt2<e\).
Otherwise \(1+\log(r/L)\le\log(e/u)\). This proves (1).

Finally the cumulative count is \(O(N^2/r)\) by summing geometric
bands (or the original global estimate). Changing the log threshold
by \(0<\delta<1/10\) changes the prefactor by \(O(\delta)\) in
the normalized count, and the lost band has \(h=e^{2\delta}-1\).
On any bounded log interval (1) thus gives asymptotic modulus
\(O(\sqrt\delta\log(e/\delta))\) as the base scale tends to
infinity. Diagonal extraction on rational points and finite nets
gives locally uniform convergence along subsequences despite the
finite jumps. This excludes jump profiles, but continuous
oscillations remain compatible with this estimate and the known
logarithmic window bounds.
