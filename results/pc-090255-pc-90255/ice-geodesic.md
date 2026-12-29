# A deterministic power bound on the Pauling correction

Use the conventions of [PC-90255](https://github.com/OpenRSI-Foundation/physics-commons/issues/2478).
Write \(d=2k\ge4,\ q=d-1,\ m=kn\). All edge copies and the ends
of a loop are distinguished. Let \(a_j\) count unoriented simple
cycles, including loops and digons, and put \(a_j=0\) for \(j>n\).
Set \(L=\sum_j a_j q^{-j}\) and
\(F=\log(\varepsilon(G)2^m/\binom{d}{k}^n)\), where \(\varepsilon\)
counts balanced orientations, with two choices per loop.

**Theorem.** For every such graph and every integer \(r\ge1\),
\[
 \frac{F}{\log 2}\ \le\
 2k\sum_{j=1}^{2r} j a_j k^{-\lceil j/2\rceil}
       + 3m k^{-r/2}.                                             \tag{1}
\]
In particular, for girth \(g\ge3\),
\[
 F/n\le 3k(\log 2)k^{-\lfloor(g-1)/2\rfloor/2}.
\]
Without any girth, connectivity or expansion hypothesis, for \(x=L/n\)
and \(\alpha=\log k/(4\log q-\log k)\),
\[
                 F/n\le C_d [x\log(e+1/x)]^\alpha .              \tag{2}
\]
Thus \(L=O(n^{1-\delta})\), \(0<\delta<1\), forces a polynomial
saving in the deterministic entropy correction, not just \(o(n)\).

## Why change the pairing law?

Under the product law \(P\) of uniform pairings of the incidences
at each vertex let \(X\) count the circuits of the resulting edge
partition. A circuit may visit a vertex repeatedly. As in
[Srimani, Verstraete and Yang, (2.2)](https://arxiv.org/pdf/2611.29726v1),
\(e^F=E_P 2^X\): there are two directions per circuit and
\((k!)^n\) compatible pairings per balanced orientation.
Consequently the law \(Q=2^X P/e^F\) is obtained by choosing a uniform
balanced orientation and then independently at each vertex a uniform
bijection from incoming to outgoing incidences. Nonnegativity of
\(D(Q\Vert P)=(\log 2)E_Q X-F\) gives
\[
                           F\le(\log 2) E_Q X.
\]
We bound the expected circuit count **for every fixed balanced
orientation** under these independent bijections. Following the
successor of a directed edge at a fresh vertex chooses any specified
outgoing edge with probability \(1/k\). No independence of the
orientations of different edges is used.

## Charging failures of shortest paths

Distances are in the unoriented multigraph, with uniqueness referring
to edge copies. Call a circuit bad if some consecutive segment of at
most \(r\) edges is not a unique shortest path between its endpoints.
Read circuits cyclically, using at most one turn around the circuit.
Take a shortest offending segment \(P_0\) of length \(s\); all proper
subsegments are unique shortest paths. If the endpoints coincide,
the segment itself is a simple cycle (also allowing a loop or digon),
since the edges are distinct and no proper subsegment can repeat a
vertex. Otherwise take another path between its endpoints of length
at most \(s\), chosen shortest and distinct from \(P_0\). An internal
vertex shared with \(P_0\) would split this shortest path into two
shortest paths which, by uniqueness of both proper portions of
\(P_0\), must reproduce \(P_0\). Thus their union is a simple cycle
of length \(j\le2s\).

In either case a directed arc of \(\lceil j/2\rceil\) consecutive
edges of a simple cycle of length \(j\le2r\) occurs on the circuit.
For each such cycle there are at most \(2j\) choices of arc, allowing
both directions. For an arc of length \(b\) the orientation must
agree, and its \(b-1\) prescribed transitions are at distinct
vertices. Its probability is at most \(k^{1-b}\). Each occurring
arc belongs to just one circuit. This proves the first term of (1)
for the expected number of bad circuits.

## Counting the remaining circuits

Start at any fixed directed edge \(e=v_0v_1\), and follow successors.
Write \(\tau\) for the first index \(j\ge1\) at which \(v_j\) repeats
a previous vertex, and \(D_e\) for the length of its circuit.
Always \(\tau\le D_e\); on a good circuit \(\tau>r\).
For \(j>r\) expose the path through \(v_{j-r}\), but not the
successor there. On \(\{\tau=j,\ \mathrm{good}\}\), all vertices
so far are distinct, and the repeated target must be among
\(v_0,\ldots,v_{j-r-1}\): the last \(r\) edges are a unique shortest
path. For each candidate target that path is already determined by
the graph and prefix if it exists. If the path would repeat a vertex
prematurely it cannot qualify. Otherwise its \(r\) transitions,
including the departure from \(v_{j-r}\), are at distinct unexposed
vertices. Thus, without conditioning the bijections on goodness,
\[
           \Pr(\tau=j,\ \mathrm{good})\le j k^{-r}.
\]
With \(t=\lceil k^{r/2}\rceil\) this gives
\[
 E\frac{\mathbf1_{\mathrm{good}}}{D_e}
 \le \sum_{r<j\le t}\frac{\Pr(\tau=j,\ \mathrm{good})}{j}
             +1/t
 \le t k^{-r}+1/t\le 3k^{-r/2}.
\]
Sum over the \(m\) edges: the reciprocal lengths count each good
circuit exactly once. This proves (1).

## Consequences and comparison

For the girth bound choose \(r=\lfloor(g-1)/2\rfloor\). In general,
put \(A=q^2/k,\ B=\sqrt{k}\). Equation (1) gives
\(F/n\le C_d(rx A^r+B^{-r})\). For sufficiently small \(x>0\)
take \(r=\lfloor\log(1/(x\log(1/x)))/\log(AB)\rfloor\).
Then \(rx(AB)^r=O_d(1)\) and \(\log B/\log(AB)=\alpha\).
For the other \(x\) use \(X\le m\). This proves (2).

The [proposal's ring estimate](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/3c437c92dd7162fb2dacd68749a97f899ceed687/ice/ring.md)
gives \(F/\log 2\le q^h L+m/(h+1)\), hence an inverse-logarithmic
density bound at small \(x\). The maximum edge-disjoint cycle
estimate discussed in [Bencs, Borbenyi and Csikvari, Section 4.1](https://arxiv.org/pdf/2409.18012)
gives inverse-girth control. In contrast (1) gives exponential
decay in girth; even girth of order \(\log n\) now yields a power
saving in \(n\). For [fixed or slowly growing random lift bases](https://github.com/OpenRSI-Foundation/physics-commons/issues/2636)
the mean absolute ratio error from two tends to zero for base order
\(b=o(\log n)\); [the later random-lift bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/12248)
reports \(E[(F/L-2)_+]=O_d(1/\sqrt{\log n})\) for \(b^3\le N\)
with \(N\) sheets. Those bounds are sharper in their ensembles;
(1) and (2) apply to each realization and need no lift structure.

This is a partial result. A half-cycle of prescribed transitions
costs much less information than specifying a whole simple cycle;
the weight in (1) is therefore larger than \(q^{-j}\). The power in
(2) is below one, and the size-independent linear comparison of
Conjecture C remains open.
