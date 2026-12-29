# Depth-independent thinning for missed percolation marks

Consider [PC-90611](https://github.com/OpenRSI-Foundation/physics-commons/issues/4692),
equivalently [Flammant, Conjecture 2.2](https://arxiv.org/abs/2609.03492).
Write \(C_b=\{o\leftrightarrow b\}\), \(H=\bigcup_b C_b\), \(h=\Pr(H)>0\).
Assume \(f_b(\omega)=\Pr(A_b\mid\omega)\) is increasing and
\(\Pr(A_b^c)\le\varepsilon\in(0,1)\), allowing arbitrary shared randomness.
Failure means no reached \(b\) has \(A_b\) occurring.

**Theorem.** Build a finite rooted network recursively. At a node take
an arbitrary finite bond network with an entrance and a list of ports.
Attach one child network by its entrance at each port. Child networks
are otherwise disjoint from the parent and one another. Ports may
coincide. Leaves report a boundary vertex at their entrance. Allow
arbitrary depths, different networks at every node, parallel edges
and independent, possibly unequal, bond probabilities. If each node
has at most \(k\) ports, \(k\ge2\), the conditional failure is at most
\[
 \inf_{0<d<1}\big\{d+\varepsilon(d^{1-k}-1)\big\}
 \ \le\ 2\varepsilon^{1/k}.                                      \tag{1}
\]
The bound has **no depth factor**. An arbitrary number of independent
branches from the same vertex can always be grouped by a binary tree
of edgeless nodes with coincident ports. In particular the result holds
if every biconnected block has at most \(k+1\) vertices, regardless of
the number of blocks at a vertex: root the block-cut tree at the origin,
use each block's entry vertex as entrance, and combine all descendants
at each other vertex there. Bridges count as two-vertex blocks.
At a boundary port use a leaf instead of attaching further blocks
there (retain the whole incoming block). This still covers every
hit by considering the first boundary visit. If the origin is in the
boundary, just use a single leaf. Unused branches may be pruned.

More generally, unbounded port counts are allowed. At each internal
node let \(J\) count ports connected to its entrance inside that node
whose child also hits its own boundary. It suffices that everywhere
\[
             \mathbb E[J(J-1)]\le k\,\mathbb E[(J-1)_+] .       \tag{2}
\]
Here \(k\ge2\) can be real. This is an untilted, local branching
condition, using ordinary child hit probabilities, not the marks.
One may even let \(k=o(\log(1/\varepsilon))\) as the graphs vary.

## Proof

For each leaf independently retain its report with a deterministic
probability to be chosen, using auxiliary coins independent of
everything else. Reports are indexed by leaves, even if labels repeat.
Each leaf hit before thinning is an increasing event \(I_i\): all
the requisite within-node connections along its ancestry occur.
These events cover \(H\) and certify the indicated vertices, since
a simple path cannot leave and reenter a piece through its sole
attachment vertex. The argument also works for any such cover of
\(H\) by a tree of increasing tests on disjoint node inputs, with
arbitrary dependence among port tests at a single node.

For \(0\le r<1\) put
\[
                   F(r)=(1-r)^{-(k-1)}-1.
\]
We claim that in any subtree of original hit probability \(h_0\)
the coins can ensure
\[
 \Pr(\text{at least one retained hit})\ge r h_0,\qquad
 \mathbb E[\text{number of retained hits}]\le F(r) h_0 .        \tag{3}
\]
The claim is trivial for \(h_0=0\), and at a leaf use retention
probability \(r\), since \(F(r)\ge r\).

At a nontrivial internal node \(h_0=\Pr(J>0)\). Choose \(s\in[0,1)\)
by
\[
 r=\mathbb E[1-(1-s)^J\mid J>0],\qquad m=\mathbb E[J\mid J>0].
\]
The right side increases continuously from zero to one. Apply (3)
with this common \(s\) to each child. Conditional on the port outcomes
and all original child hit indicators, the successful child networks
still have independent internal configurations and coins, each with
conditional retention success at least \(s\). This uses independence
of disjoint edge sets, **not** independence of the port outcomes or
of any marks. Consequently the first bound of (3) follows. The second
will follow from \(mF(s)\le F(r)\), since summing the child costs
weighted by the corresponding port probabilities costs at most
\(\mathbb E[J]F(s)\).

To check this scalar inequality write \(u=1-s\). For \(m=1\) it is
equality. Otherwise bias the conditional law of \(J\) given \(J>0\)
by \((J-1)/(m-1)\); its mean is at most \(k\) by (2). For \(0<u<1\)
the function
\[
           t\mapsto \frac{1-u^t}{t}
                       =\int_0^{-\log u}e^{-vt}\,dv
\]
is decreasing and convex for \(t>0\). Jensen under the biased law
at \(t=J-1\) yields
\[
 r-s=\mathbb E[u-u^J\mid J>0]
     \ge (m-1)\frac{u-u^k}{k-1}.
\]
Since \(F'(s)(u-u^k)/(k-1)=F(s)\), the tangent inequality for \(F\)
gives \(F(r)\ge mF(s)\), also true for \(s=0\). This proves (3)
without accumulating any loss down the tree.

Use (3) at the root with \(r=1-d\). On \(H\) the probability mass
with no retained hit is at most \(dh\). For each leaf with label \(b\)
and retention probability \(t_i\), Harris's inequality gives
\[
 \Pr(\text{retained hit at }i,\ A_b^c)
 = t_i\mathbb E[\mathbf1_{I_i}(1-f_b(\omega))]
 \le t_i\Pr(I_i)\varepsilon .
\]
The original failure together with a retained hit requires at least
one of these events. Summing costs at most \(\varepsilon F(r)h\).
Divide by \(h\) and use \(d=\varepsilon^{1/k}\) to obtain (1).

## Comparison and scope

[Issue 5228](https://github.com/OpenRSI-Foundation/physics-commons/issues/5228)
gives order \(\varepsilon\log^L(1/\varepsilon)\) for fixed witness
length cap \(L\). Its independent-layer composition (8) adds
\(d_1(\varepsilon/t)+d_2(t)\); iteration over \(L\) layers splits
the error into factors of product \(\varepsilon\), at least one
of which is \(\ge\varepsilon^{1/L}\). Even optimal nonempty layer
bounds are at least their input error by a shared independent coin.
Thus this iteration is not uniform in depth.
[Issue 5479](https://github.com/OpenRSI-Foundation/physics-commons/issues/5479)
gives a separator-size \(l\) bound \(l\sqrt{2\varepsilon}\) for
planar exit regions and a separate
monotone exploration certificate, and
[issue 5871](https://github.com/OpenRSI-Foundation/physics-commons/issues/5871)
gives the sharp \(\varepsilon\log(1/\varepsilon)/(1-\varepsilon)\)
for independent hits at small error and gives envelope and information
criteria with a dependent core. Here no exploration certificate,
small separator into planar pieces, or information bound is needed.

For example take \(n\) branches at the origin, each starting with
its own edge to a fresh root. Below each root use \(n\) generations
of copies of \(K_5\), the four other vertices serving as ports to
the next generation. Append a distinct terminal edge to each final
port, with boundary the new leaves. Take \(p=1/2\). Equation (1)
applies with \(k=4\) for every \(n\). Hits require at least \(n+2\)
edges, and boundary connections in the same branch share its initial
gate. Removing fewer than \(n\) non-origin vertices leaves an intact
nonplanar branch at the origin; using the origin itself as a separator
in the planar-exit criterion still leaves such a branch in its exit
region. The expected hit count grows at least as \(n2^n/4\) by
using just direct edges, so an unthinned first moment is not uniform.

In the canonical core exposure of issue 5871 (all but terminal edges),
even the label information can diverge linearly. The number \(Z\)
of available terminal edges has expectation \(n(4a)^n/2\), where
\(a<1\) is the probability a prescribed other vertex in \(K_5\) is
connected to its entrance. The hit probability \(h\) is bounded below:
the direct-edge offspring law is \(\mathrm{Bin}(4,1/2)\), whose
generating function maps \([0,1/2]\) into itself, and terminal
failure starts at \(1/2\). The first branch alone gives \(h\ge1/4\).
Under the hit-tilted core the selected label is uniform marginally
by symmetry and uniform on the available labels conditionally.
Thus its information is at least
\(\log(n4^n)-\log(\mathbb E Z/h)\ge n\log(1/a)-O(1)\)
by Jensen. Taking \(n\) much larger than \(\log(1/\varepsilon)\)
illustrates the difference from that sufficient condition. Moreover
each available label has core weight \((1-2^{-Z})/Z\), which drops
from \(1/2\) to \(3/8\) on opening a second route. Any increasing
exact majorant for that label must be at least \(15/64\) whenever
available: close all but a single simple core path to its port,
leaving at most four available labels in the final block and none
elsewhere. Thus the exact-majorant cost is at least \(15\mathbb E Z/(64h)\).
This does not rule out approximate envelopes or alternative exposures.

The result does not handle general networks in which descendants
merge again and share unexplored edges. In particular it does not
settle the unrestricted supremum or imply the critical-lattice
consequence of the full conjecture.
