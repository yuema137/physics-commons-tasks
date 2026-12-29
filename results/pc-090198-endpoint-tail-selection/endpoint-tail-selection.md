# Uniform local selection in the pure components at the Model II crossover

Consider [PC-90198](https://github.com/OpenRSI-Foundation/physics-commons/issues/2028)
at \(b>0,\ \mu=2b\). Let \(q=e^{-\beta b/2}\), \(v=q^6\).
Use the two limiting tilings \(Q_H,Q_V\) of
[Zhang and Cui, #2671, pinned proof](https://github.com/DelicateNorman/pc-90198/blob/2a497b76af5f98fa0b645ab33a58ca474349256b/submission/proof.md),
hereafter ZC. In \(Q_H\) the bits indicating an incoming dimer from the
left, xor the column and row parities, are constant along each row and
have joint law \(\nu\) down a column (ZC §4); \(Q_V\) interchanges axes.

**Theorem.** At every sufficiently large finite \(\beta\), let \(P\) be
any periodic Gibbs law, with **no bound on its period lattice**. In its
decomposition into extreme Gibbs laws, almost every component \(D\)
has a single orientation \(o(D)\in\{H,V\}\) such that

* uniformly at every site, the probability under \(D\) of coverage in
  that orientation is at least \(1-Ce^{-c\beta}\);
* for each fixed finite edge window \(W\),
  \[
  \sup_z\|D|_{z+W}-Q_{o(D)}|_{z+W}\|_{\rm TV}\le C_W/\sqrt\beta .       \tag{1}
  \]

The constants are independent of \(P,D\) and the periods. Both
orientations occur among extreme Gibbs laws at each such temperature.
In particular, writing \(\alpha=P_{\rm dec}(o=H)\) for the decomposition
mass, (1) holds for \(P\) against \(\alpha Q_H+(1-\alpha)Q_V\).
All low-temperature subsequential limits of periodic Gibbs laws, even
with arbitrarily fast growing periods and arbitrary recentering, are
therefore exactly the mixtures of these two tilings.

ZC §6 gave a period-averaged squared error for the **mean under \(P\)**,
and identified limits for index \(M\) with \(Mv\to0\) and both coordinate
projection indices \(o(\beta)\). A sparse sublattice of anomalous means
or cancellation between different pure components is not excluded by
that estimate. Here neither can hide a fixed local discrepancy. The
orientational input is in the spirit of Heilmann and Lieb and
[He, §§2.3, 4.1](https://arxiv.org/abs/2610.08600); the new step is
to disseminate the *signed row source* and transfer its cost to individual
tail components without any period loss. We do not infer exact equality
of same-orientation components, translation invariance of individual
extremes, or the finite-temperature two-state classification.

## 1. Sparse tests in the decomposition

We give the details since the components need not be periodic.
Use the usual Gibbs extremal decomposition (equivalently condition on
the exterior tail; see Georgii, *Gibbs Measures and Phase Transitions*,
Chapter 7). The matching constraint is local on a finite alphabet;
the specification on legal exteriors is local, with the empty interior
edge assignment always available. The decomposition law is invariant
under the period lattice by covariance and uniqueness of decomposition.
Each extreme component is tail trivial.

Let \(T_N\) be the untilted square torus law with \(N\) sites per side,
along powers of two. Let \(F\) be any bounded real local observable.
Suppose that for any subset \(S\) of translations on a fixed grid
\(h\mathbb Z^2\) in the interior of this square, with supports inside
the square,
\[
 \log T_N\exp\Big(\sum_{z\in S} F_z\Big)\le |S|c_N ,
 \qquad \limsup c_N\le c,                                            \tag{2}
\]
where \(F_z\) denotes translation. Then \(D F\le c\) for almost every
component. The same applies to any translated test with the same bound.

Indeed for each component and any such subset, keeping a fixed margin
of at least two beyond all supports, Jensen and DLR give
\[
 \sum_{z\in S}D F_z\le |S|c_N+O_\beta(N).
\]
To see the boundary cost, condition on all edges except those internal
to the square. An admissible interior matching is a torus matching
with seam edges empty, and its log weight differs up to an exterior
constant by \(O_\beta(N)\) from the torus weight, since only a bounded
boundary strip changes. Conversely delete seam dimers and dimers hitting
vertices already matched to the exterior. This loses only \(O(N)\)
local terms and has at most \(\exp(O(N))\) preimages. Thus the conditional
denominator is bounded below by the torus denominator times the boundary
factor, and the tilted numerator is bounded above by the torus numerator
times such a factor. No source touches this strip.

Restrict translations to \(h\mathbb Z^2\) intersected with the period
lattice, and take exactly those with \(D F_z>c+\epsilon\). This subset
is deterministic for each \(D\), and has size \(O_{\beta,\epsilon}(N)\).
Its expected size is the number of candidate translates times
\(P_{\rm dec}(D F>c+\epsilon)\). At fixed temperature and fixed \(P\)
the candidate count is of order \(N^2\), regardless of the index.
Taking \(N\to\infty\) first proves the assertion. Countably many tests
and translates may be imposed simultaneously.

## 2. Dissemination

For a square tile of dyadic side \(a\) on the torus, a nonnegative
tile test \(f\) can depend on the partners of sites in the tile, including
crossing edges. Place its alternately reflected copies in any subset
of tiles. If there are \(J=(N/a)^2\) tiles and the expectation for
all copies is \(u>0\), the expectation for \(j\) copies is at most
\(u^{j/J}\).

For completeness, across two opposite parallel seams, condition on
the crossing edge occupancies shared under reflection. Split their
rewards equally. Across a horizontal bond the remaining coupling is
\(1+(e^{\beta b}-1)V_{\rm left}V_{\rm right}\), with \(V\) the vertical
coverage indicator, and across vertical bonds use \(H\) in its place.
Expanding gives a sum of products of identical reflected half weights,
so Cauchy--Schwarz bounds the expectation by the geometric mean of
the two reflected doubles. Maximize its ratio to \(u^{j/J}\) over
subsets. A nonempty maximizer exists and either double of a maximizer
still maximizes, since the two counts sum to \(2j\). Starting at a
mark, double a marked interval to fill a row, then double rows to fill
the torus. This proves the bound. Copies on the subgrid of even tile
coordinates are ordinary translations.

First take a bad \(2\times2\) tile, meaning neither all \(H\) nor all
\(V\). As in ZC §7 the shifted weight is
\(q^{4\#U+\operatorname{TV}_x(V)+\operatorname{TV}_y(H)}\), with \(U\)
vacant. Every bad tile costs at least one power of \(q\) internally:
if there is no vacancy a change of label along either axis costs one.
The full tiling partition sum is at least one and there are at most
\(5^{N^2}\) matchings. Thus any \(j\) specified tiles on a common
grid are all bad with probability at most \(\delta^j\),
\(\delta=5^4 q\).

For an event \(E\) requiring \(j\) such tiles to be bad, take a grid
of translates with even spacing larger than the pattern diameter plus
four. For \(t>0\) expand the product of
\(1+(e^t-1)\mathbf1_{E_z}\). Disjointness of the translated tile lists
gives (2) with \(F=t\mathbf1_E\) and
\(c_N=\log(1+(e^t-1)\delta^j)\). Letting \(t\downarrow0\) gives
\(D(E)\le\delta^j\). For arbitrary \(j\) distinct anchors take their
largest common parity class, obtaining \(\delta^{j/4}\).

## 3. One orientation in each component

The following circuit estimate follows ZC §7 but is now under \(D\).
On the anchor lattice put a bit one for a good horizontal tile, zero
otherwise. Draw dual edges at bit changes. Adjacent good tiles overlap,
so each change has a bad endpoint. A given simple dual path or circuit
of length \(l\) is drawn with probability at most
\(2^l\delta^{l/16}\): choose the bad endpoints and use that each covers
at most four edges. Counting paths from each start excludes infinite
components for small \(q\). Degrees are even, and finite components
split into simple circuits. Different bits at two anchors require a
circuit surrounding one of them by crossing parity. Summing over at
most \(C(l+1)^2 4^l\) circuits of length \(l\) around each gives
\[
 D(B_x\ne B_y)\le \epsilon_\beta=Ce^{-c\beta}
 \quad\text{uniformly in }x,y .
\]
Here \(B\) is the horizontal bit. By tail triviality, for fixed \(x\)
the covariance with \(B_y\) tends to zero as \(y\) goes to infinity:
condition \(B_x\) on the exterior of increasing boxes and use reverse
martingale convergence. Take a subsequence with \(D B_y\to p\).
For every \(x\),
\[
 (1-p)D B_x+p(1-D B_x)\le\epsilon_\beta .
\]
If \(p\ge1/2\) all anchors are horizontal with individual probability
at least \(1-2\epsilon_\beta\); otherwise each is vertical with
probability at least \(1-2\epsilon_\beta-\delta\). These mutually
exclusive labels define the orientation. Applying this to an
axis-symmetric translation invariant torus limit, and using uniqueness
of its decomposition and axis symmetry, gives both orientations with
equal decomposition mass.

## 4. A signed source at one anchor

Fix a word \(w\) of length \(k\). Use ZC's observable
\[
 G_{x,y}^w=\prod_{j=0}^{k-1}H(x,y+j)
 \left(\mathbf1_{\{(s_{x,y+j})_{j<k}=w\}}-\nu(w)\right),
\]
where \(s\) is the staggered incoming bit defined above. We use precisely
the following pressure input from ZC §5, (7), at \(a=c=d=1\) in their
notation: for periodic \(|\eta_z|\le1\),
\[
 \limsup_N N^{-2}\log T_N\exp(v\sum_z\eta_z G_z^w)
 \le C_k v(\beta^{-1}+\overline{\eta^2}).                            \tag{3}
\]
Here \(N\) is divisible by the fixed source periods; the thermodynamic
limit is independent of further divisibility by the boundary comparison
of ZC §6 (tile by fixed compatible boxes, discarding a vanishing strip).
Only dyadic periods are used below.

Place the column window in a dyadic square of side \(a\) with
\(k+2\le a<2(k+2)\). Disseminate \(f=\exp(vtG^w)\), \(|t|\le1/4\).
Each reflected observable is again a gated word test, possibly with
the word reversed, complemented, or both. Indeed on the gate reflection
in the horizontal coordinate interchanges incoming and outgoing, and
the staggered parity offset under any grid reflection is constant.
The centering is unchanged: \(Q_H\) is invariant under both coordinate
reflections, since reflecting its translation invariant approximating
laws from ZC §7 gives another limit covered by ZC's common-period theorem
and supported on horizontal tilings. Together with complement symmetry
of \(\nu\) this gives the stated invariance of word probabilities.

Group all copies by the four tile parities. By Hölder with exponent
four and (3) for each group (source \(4t\) on its anchors, zero
elsewhere), the log expectation of the full disseminated product
divided by \(J\) is at most
\[
 C_k v(\beta^{-1}+t^2)+o_N(1)
\]
since \(a\) depends only on \(k\). Section 2 now gives (2) for
\(F=vtG^w\) on the grid of spacing \(2a\), with this limiting cost.
Section 1 and \(t=\pm\beta^{-1/2}\) give, simultaneously at all anchors,
\[
 |D G_z^w|\le C_k/\sqrt\beta .
\]
The axis-swapped tests have the same bound. Constants may be enlarged
for bounded temperature ranges where the estimate for a particular
word length has not yet taken effect.

Finally in a fixed rectangle containing the endpoints of the tested
edges, the probability of any site not covered according to \(o(D)\)
is \(O_W(e^{-c\beta})\). On full horizontal coverage the incoming bits
at the first column determine all internal edges by alternation.
Their staggered word probabilities differ from \(\nu(w)\) by at most
the last bound plus the exceptional probability, including the cost
of removing the gate. Sum over the finitely many words and interchange
axes for vertical orientation. This proves (1). Integration over the
decomposition proves the mixture bound; attainability follows from
ZC §7. None of these estimates forces the local error to vanish at a
fixed finite temperature.
