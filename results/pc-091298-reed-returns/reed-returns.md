# Quadratic pressure bounds with unrestricted outer returns

This is a partial result for [PC-91298](https://github.com/OpenRSI-Foundation/physics-commons/issues/11786).
I use the map, pressure variable \(t\), interval \(I=[a,R]\), and cycle
convention of that question. Write \(c=3,\ s=1/K\), allowing also the
limiting member \(s=0\). Constants below are uniform for
\(0\le s\le 10^{-6}\).

The [Zhang–Cui note](https://github.com/DelicateNorman/clarinet-large-loss/blob/9213d268fcde289ead477f6102be4c88b1e400e5/proof.md)
proves quadratic total width for the primary itinerary: after a turn
near \(c\) and a visit near \(a\), the orbit stays high until it
returns to the turn. Here the intervening itinerary will be arbitrary.
In particular there is no bound on the number of other visits even
to a shrinking \(O(\sqrt t)\) neighborhood. The distinction is between
that scale and a much smaller core of radius proportional to \(t\).

## Result

Fix \(0<\theta\le1\). There is a constant \(A\) such that every
attracting cycle for sufficiently small \(t>0\) visits
\[
                         |y-c|\le At.
\]
List its visits to this core cyclically over one least period and put
\(r_i=|y_i-c|/(At)\). The measure in \(0<t<h\) admitting **any**
such cycle satisfying
\[
                         r_{i+1}\le r_i^\theta
                         \quad\text{for all }i                         \tag{1}
\]
is \(O_\theta(h^2)\). More generally one may replace the right side by
\(M r_i^\theta\) for any fixed \(M\ge1\), with a constant depending
also on \(M\). This covers a single core visit without qualifications
(including a visit exactly at \(c\)) and arbitrary numbers of
comparable-depth visits. No basin is specified. As in the
question the measure is of a union, not a count with multiplicities.

The proof gives a weaker requirement than (1): only one suitably
contracting core passage needs the depth comparison. It does not bound
all cycles whose strongly contracting passages are followed by much
shallower returns.

## 1. A summable inverse tree at the marked map

Work on a shell \(H/2\le t\le H\). Write
\[
 u(y)=\frac2\pi\arcsin\sqrt{(y-a)/(R-a)},\qquad S_t=u f_t u^{-1}.
\]
We use the following inputs from Sections 2, 4–6 of the note:
the two full monotone laps of \(S_0\), piecewise smooth with nonzero
one-sided slopes; the two-step lower bound \(1.17\) for the absolute
derivative (including the branch tests at contact); and the necessity
of a visit within \(C\sqrt t\) of \(c\) for attraction. The expansion
input has a [whole-cell certificate](https://github.com/DelicateNorman/clarinet-large-loss/blob/9213d268fcde289ead477f6102be4c88b1e400e5/expand.py).
The maps are continuous at the two contacts, but slope continuity
there must **not** be used.

For now fix \(s=s_0\). For each backward binary word \(v\) of length
\(n\) and target \(z\in[0,1]\), take its unique marked inverse path
using the closed laps. Let \(b_v(z)\) be the product of reciprocal
absolute angular slopes, taking the larger reciprocal at each contact
independently. At the turning point use the specified lap. Then
\[
 \max_v b_v(z)\le C_0\lambda^{-n},\qquad
 \sup_{n,z}\sum_{|v|=n} b_v(z)<\infty,\qquad
 \lambda=\sqrt{1.17}.                                               \tag{2}
\]
For the first bound one can split at the first contact if necessary:
the two-step certificate tests both choices; the image of either
contact is \(-g_*/2\) in physical coordinates, not a contact.

For the second bound, the ordinary transfer sums of 1 are bounded
in essential supremum. Indeed for an even iterate with minimum slope
\(L>3\), the variation estimate of Section 5 of the note is
\(\operatorname{Var} P^m b\le (3/L)\operatorname{Var} b+C_m\|b\|_1\).
Iteration, including the finitely many remainders, gives the assertion
by the BV supremum bound. Here the constant may depend on \(s_0\).
At **any** target, words with no contact in their source steps have
sum bounded by the same constant by approaching through regular
targets: each fixed lap inverse is continuous up to its endpoints,
including both choices when they coincide. For the other words,
classify by the first contact in forward order and its location
(one of two). The prefix ending there is contact-free in its source
steps, hence has bounded sum. The remaining \(j\ge1\) steps are
forward determined, and cost at most \(C_0\lambda^{-j}\). If that
forward path hits the turn, there are at most two lap choices in
total there, since \(c\mapsto a\mapsto R\mapsto R\).
Summing over \(j\) proves (2). This argument avoids assuming a
consistent side of approach at successive contacts.

Set \(p=1+\theta\). From (2) choose a fixed block length \(m\) so
that uniformly in \(z\)
\[
               \sum_{|v|=m} b_v(z)^p<1/4,\qquad
               \max_{|v|=m} b_v(z)<1/4 .                            \tag{3}
\]
We explain carefully how to carry this estimate to moving parameters.

## 2. Free tails, with moving contacts

Call \(|y-c|\le B\sqrt H\) the turn zone, for a sufficiently large
fixed \(B\). A free tail starts at a point in \([2.5,7]\), stays
outside this zone until its last point, and ends in the zone. Zero
steps are allowed. Every point on it stays at distance at least
\(k B^2 H\) from both endpoints of \(I\), with an absolute \(k>0\)
for small \(H\). Indeed outside the zone \(f_t(y)-a\) has this lower
bound by the exact quadratic minimum and compactness. Near \(a\)
the magnitude of the slope is greater than 2 and near \(R\) the
slope is greater than 2; both endpoints map to \(f_t(a)\le R\).
Away from both endpoints the image is bounded away from \(R\).
Induction from the starting compact interval proves the assertion.

For each tail word \(v\) (record just laps, not contacts) we can
assign a weight \(Q_v>0\), independent of the particular realization
on the shell, so that
\[
 \sum_v Q_v^p\le C,\qquad
 |(f_t^{|v|})'(z_0)|^{-1}\le C Q_v,\qquad
 |\Delta z_0|\le C Q_v|\Delta z_{\rm end}|+
                     C H^{-1/2}|\Delta t| .                         \tag{4}
\]
Here \(z_0,z_{\rm end}\) are **physical** tail endpoints and
\(\Delta\) compares any two realizations of that word at the same
\(s\). Only realized words are summed, over all lengths. No connected
parameter cylinder is presumed.

Here are details of the uniform block argument proving (4). Away
from the endpoint strips just excluded, the variation of \(S_t\)
at a fixed input between two parameters is bounded by
\(C H^{-1/2}|\Delta t|\). In fact the physical parameter derivative
is bounded by 3.5, the output stays at distance \(\gtrsim B^2H\)
from \(R\), and near the minimum the map is independent of \(t\).
This holds across switches by continuity. For two inputs on the
same lap compare first at one parameter, then vary the parameter.
On the input interval between them the reciprocal of the minimum
absolute angular slope bounds the inverse spatial difference quotient,
by monotonicity and subdivision at corners. Thus a single step back
costs this reciprocal times the output difference plus the same
reciprocal times \(C H^{-1/2}|\Delta t|\).

As \(s\to s_0,\ B\to\infty,\ B\sqrt H\to0\), the limsup of these
reciprocals for shrinking input intervals is bounded by the marked
reciprocal at their limit, with the contact convention of (2).
Indeed the closed formula cancels at \(c\); at either endpoint
the marked distance of the image from \(R\) is comparable to the
input's distance from that endpoint. Its relative change due to
detuning is \(O(H/(k B^2 H))\), while physical slopes converge.
Elsewhere this is ordinary one-sided continuity. These comparisons
also give an absolute single-step bound on the reciprocals for
sufficiently large \(B\), by compactness. Interpolating inputs never
enters the excluded endpoint strips.

Build the realized tree backwards from the terminal zone. At a node
with angular target diameter at most \(\delta\), consider each
realized \(m\)-step word leading into it. For this word use as weight
the product of the single-step worst reciprocals over all its
realizations at this node, including the intervening input intervals
on each lap and parameters between the realized ones. The sum of
the \(p\)-powers of the child weights is at most \(1/2\), and each
weight is at most \(1/2\), for small enough \(\delta\), sufficiently
large \(B\), \(s\) near \(s_0\) and sufficiently small \(B\sqrt H\).
Otherwise take a sequence with \(\delta\to0,\ B\to\infty,\
B\sqrt H\to0,\ s\to s_0\). Pass to a common limiting target and
fixed subset of the finitely many words. All paths for each word
converge stepwise to its unique marked inverse path by continuity
and strict lap monotonicity. The preceding limsup bounds contradict
(3). This also works for a single realization and its derivative.

A block takes angular diameter \(D\) to at most
\(D/2+C_m\sqrt H\) by the single-step comparison. Thus all nodes
remain eligible, starting at diameter \(O(B\sqrt H)\). Multiply
weights down the tree; allow a final incomplete block at its remote
end, with bounded cost and at most \(2^m\) choices per remainder
length. The geometric sum over block depths gives the first part
of (4); the additive errors in the difference estimate also sum
geometrically. Angular and physical coordinates are uniformly
equivalent at the two tail ends. This proves (4). Finally cover the
compact \(s\)-range by finitely many of the neighborhoods just
obtained, using a common sufficiently large \(B>C\), then small
enough \(H\). Block lengths may differ between neighborhoods.

## 3. Binding and passage estimates

Write \(x=y-c\) at a visit to the turn zone. Let \(x'\) denote the
offset at its next visit. Two iterates take the point to
\(F_t(x)=f_t^2(c+x)\), near \(R\). Run the high branch for \(n\)
steps until the first value \(z_0<7\), then a free tail to \(c+x'\).
Indeed \(f_t(7)>2.5\) by the bounds in Section 2 of the note
(\(8r(7)+3.5(1.405) >2.53\), correction below .001).
The high inverse \(\psi_t\) extends to \([2.5,10]\) with values
in \([6.9,10]\) since \(f_t(6.9)<2.5\); its derivative is below
\(1/2\) there by the explicit slope formula. Let \(b_t\) be the
high fixed point, \(b_0=R\). We have
\[
 P_t(x):=b_t-F_t(x)=b_t-\psi_t^n(z_0)=:V_{n,t}(z_0).
\]
Uniformly \(P_t(x)\asymp t+x^2\), \(\partial_tP_t(x)\ge3\),
and \(|\partial_xP_t(x)|\asymp |x|\) with the sign of \(x\)
for the derivative. These follow from the closed quadratic turn,
the open next step, and \(\partial_t b_t>0\).
With \(\nu_t=f_t'(b_t)\) one has
\[
 V_{n,t}(z)\asymp\nu_t^{-n},\quad
 |\partial_z V_{n,t}(z)|\asymp\nu_t^{-n},\quad
 \partial_t V_{n,t}(z)=o(1)
\]
uniformly on \([2.5,7]\) as \(n\to\infty\). For the first two,
multiply successive distance and derivative ratios normalized by
\(\nu_t\); their logarithms are \(O(2^{-j})\) after \(j\) inverse
steps by smoothness and contraction. For the third, subtract the
differentiated fixed point equation from the inverse recursion;
the error contracts by \(1/2\) with forcing \(O(2^{-j})\).
Thus \(n=\log(1/H)/\log\nu_0+O_B(1)\), since
\(\nu_t=\nu_0+O(H)\). There are boundedly many choices on the shell,
and \(\nu_t^{-n}\asymp_B H\) throughout it for each such choice.

For a leg (one zone-to-zone passage) record \(n\), the free word,
and the starting side of \(c\), assigning equality to one side.
Absorb fixed constants in a positive weight \(L\) proportional to
\(Q_v\); then \(\sum L^p\le C_B\) over all leg labels. Denote its
absolute physical derivative by \(D_{\rm leg}\). By (4) and the
chain rule,
\[
 D_{\rm leg}\ge |x|/(HL).
\]
For two realizations of the same label,
\[
 \begin{split}
 |\Delta t| &\le C(x_1^2+x_2^2)+HL|\Delta x'|,\\
 \min(|x_1|,|x_2|)|\Delta x| &\le C|\Delta t|+HL|\Delta x'| .       \tag{5}
 \end{split}
\]
Indeed \(|\Delta V|\le o(1)|\Delta t|+O(H)|\Delta z_0|\);
the parameter error from (4) is only \(O(\sqrt H)|\Delta t|\).
Compare \(P\) first in \(t\) and then in \(x\), using the lower
parameter derivative for the first inequality and the same-side
spatial lower bound for the second. Increase \(L\) by a fixed
factor as needed. All these constants precede the choice of \(A\).

## 4. Summing over arbitrarily many intermediate visits

Take \(A\) so large that \(2\sup L/A<1/2\) and
\((2/A)^p\sum L^p<1/2\). For small shells the core is within the
zone. Every attracting cycle enters the zone by the marked expansion
argument cited above. If it never enters the core, each leg expands
by at least \(A/(2L)>1\), impossible.

Between consecutive core visits let the leg weights be
\(L_0,\ldots,L_j\), with all intermediate visits outside the core.
For this entire label put
\[
                         w=L_0\prod_{k=1}^j(2L_k/A).
\]
Then \(\sum w^p\le 2\sum L^p\) over **all** such labels by the
geometric series, even ignoring compatibility. The passage multiplier
is at least \(|x_0|/(Hw)\). Furthermore for any two realizations
of the passage label, with ending offsets \(x_{\rm out}\),
\[
 |\Delta t|\le C'(x_{0,1}^2+x_{0,2}^2)+2Hw|\Delta x_{\rm out}|.    \tag{6}
\]
Indeed at each intermediate visit divide the second inequality of
(5) by the lower bound \(AH/2\). Iterating backwards gives a
parameter error at most \(4C|\Delta t|/(AH)\), plus the ending
difference times the product of the \(2L_k/A\). Insert this in
the first inequality of (5) at the start. Increase \(A\) once
more so \(4C\sup L/A<1/2\) and absorb. In particular no derivative
of a moving partition endpoint is being summed.

By attraction there is at least one core passage with multiplier
below one. For that passage \(|x_0|\le Hw\). If the depth comparison
holds just for that passage, \(|x_{\rm out}|\le C_{A,M}H w^\theta\)
since \(t\ge H/2\). For a fixed label, (6) therefore bounds the
diameter of all parameters so witnessed by
\[
                  C_{A,M} H^2(w^2+w^{1+\theta}).
\]
This is summable because \(p=1+\theta\le2\) and \(w\) is bounded.
Taking the union over labels and summing the dyadic shells below
\(h\) proves the result. The coverings even bound outer measure.

The unresolved case has a specific obstruction in this proof.
Without the depth comparison, the last term in (6) can cost
\(O(H^2 w)\); the inverse-tree estimate for \(p>1\) does not
justify summing first powers. The argument neither excludes such
unbalanced cycles nor asserts that they occupy excessive measure.
