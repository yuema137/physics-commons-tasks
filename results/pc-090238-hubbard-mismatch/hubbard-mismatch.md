# Cubic Hubbard sign loss at arbitrarily low temperatures in a strong-coupling region

**Partial answer to [PC-90238](https://github.com/OpenRSI-Foundation/physics-commons/issues/2382).** Put \(t=4096\). For every fixed \(\beta>0\) assume
\[
 U\ge\max\{16t,256\beta t^2\}.
 \tag{1}
\]
Then the absolute and signed log masses per site have thermodynamic limits for \(|h|\le .001\). In the continuous Gaussian model of the question,
\[
 0<\lim_{h\to0}\lim_{L\to\infty,\ L\ {\rm even}}
 \ell_L(h)/|h|^3=\lim_{L\to\infty,\ L\ {\rm even}}c_L<\infty,
 \quad c_L=\lim_{h\to0}\ell_L(h)/|h|^3 .
\]
The expansion is uniform in volume at each such fixed pair. This is not a result at arbitrary \(U\) for a given temperature, or a zero-temperature limit at fixed \(U\).

**Comparison and dependencies.** [Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/2527) proved high-temperature positivity bounds. [Wang](https://github.com/OpenRSI-Foundation/physics-commons/issues/2604) proved the full cubic conclusion for \(\beta\le .007\) or \(\beta\le .04,\ \beta U\le .30\). We use Wang's [fixed manuscript](https://github.com/wjw12/openrsi-cubic-bulk/tree/391b6902f8d9fd499791b9df0b5a9eb203ee2751/submission), cited by file and equation label below. The extension allows unbounded \(\beta\), including a wedge with \(\beta\) proportional to \(U\). The new input is a volume-independent estimate for **time-integrated** connected terms. Bounding paths separately in Gaussian norm before integrating times would discard the mismatch penalty and would not yield this regime.

## An unsigned majorant

Use Wang's `walks.tex` notation: shifts \(u,v\) are linear endpoint ramps bounded sitewise by \(a=.001\); \(z=2(1+e^{\beta U/2})\). On an induced set of \(s\) sites define \(B_t\) by summing the closed single-trace occupation histories with zero ramp, replacing each allowed fermionic hopping matrix element by \(+t\). Keep the real Brownian exponent with centered occupations \(n_i-1/2\). This is a positive majorant after weighting every hop by \(t\); at nonzero ramp multiply the bound by \(e^{as/2}\). Fixed site-ramp derivatives cost no more since each inserts an averaged centered occupation.

In two copies let \(D_i\) project onto unequal bits at \(i\), and \(A_e^{(b)}\) swap unequal bits in copy \(b\) on edge \(e\), annihilating equal bits. Integrating the **square** of the whole sum gives
\[
 \mathbb E B_t^2=e^{\beta Us/2}
 {\rm Tr}\exp\left\{\beta\left[t\sum_{e,b} A_e^{(b)}
                   -\tfrac U2\sum_i D_i\right]\right\}.
 \tag{2}
\]
Indeed the summed Gaussian coefficient at a site is \(0\) on mismatch and \(\pm1\) otherwise. Interleaving the two time simplices gives the exponential by the ordered expansion, with nonnegative weights. This is a finite bit-space identity, not a replacement of the physical trace by a bosonic model.

For each edge \(ij\) charge \(U(D_i+D_j)/8\), affordable at degree at most four. The hopping sum on that edge has norm at most \(2t\) and each nonzero hop toggles both mismatch bits. The one-mismatch sector has net upper bound \(2t-U/8\le0\). In the zero/two sector the quadratic form on components of norms \(x,y\) is at most \(4txy-Uy^2/4\le16t^2 x^2/U\). Thus the bracket in (2) is at most \(32st^2/U\). Bounding the trace by dimension \(4^s\) times the largest exponential yields
\[
 e^{as/2}\|B_t\|_2\le
 z^{s/2}\big(\sqrt2\,e^{a/2+16\beta t^2/U}\big)^s
 \le z^{s/2} b^s,\qquad b=1.6 .
 \tag{3}
\]

## Deletion and the copy exchanges

For \(p\) traces group one connected union component by its **vertex set** \(C\), \(s=|C|\ge2\). Every participating trace is closed on \(C\), including idle sites. Total hops are at least \(s\) by even degrees and connectivity. After taking unsigned values the grouped sum is bounded pointwise by
\[
 t^{-s}e^{pas/2}\prod_{\nu=1}^p B_t(f^{(\nu)}|_C).
 \tag{4}
\]
Indeed the right side extends the positive weighted sum to all histories on the induced graph. The fields may coincide. Disjoint components factor as in Wang, by ordering the fermion modes by component and summing interleavings. There are at most \(16^{s-1}\) connected sets of size \(s\) through a fixed root: a depth-first traversal of a spanning tree takes \(2(s-1)\) steps with at most four choices each.

For \(J=Z=\mathbb E F_u F_v,\ M=\mathbb E|F_u F_v|\), or
\(N_A=\mathbb E_{\bar A}\|F_u\|_{2,A}\|F_v\|_{2,A}\), a two-trace component costs at most \(t^{-s}z^s b^{2s}\), by (3) and Cauchy–Schwarz on the common exterior after taking the two interior norms. For signed integration retain the signed mass on the untouched complement. The singleton contribution is at least \(zJ_{G-i}\) by the one-site formulas of `walks.tex`. Induction on graph size and the reverse triangle inequality give \(J_G\ge .95z J_{G-i}\): the total error relative to \(zJ_{G-i}\) is at most
\[
 \sum_{s\ge2}16^{s-1}(b^2/t)^s .95^{1-s}<.001 .
\]
The same estimate and the bounded singleton give \(J_G\le C z J_{G-i}\). In particular deleting separating rows and columns costs at most a constant per deleted site in log mass. Tiling by open squares of side \(k\) with one-site gaps costs \(O(L^2/k+kL)\); multiplicativity gives the two pressure limits by first sending \(L\) and then \(k\) to infinity. Exposing the components of a fixed list of derivative sites costs only one additional deletion per exposure. This proves Wang's `delete` and `der`, including the mixed norms and hence the log comparisons along ramp segments.

For clarity, the following are the costs **including all deletions** on each marked vertex set in the bridge inclusion–exclusion of `walks.tex`:

* `wedge`: two traces, bounded by \((b^2/(.95t))^s\) in the mixed norm.
* `background`, `both`: two independent pairs, bounded by \((b^4/(.95^2 t))^s\) by Cauchy–Schwarz within each pair. Integrating out some retained arguments can only decrease the absolute bound.
* `four`: the functional is \(\mathcal Q(H)=\mathbb E_x\sqrt{\mathbb E_{y,y'}|H|}\). In (4) pair the two factors using \(y\) and the two using \(y'\). For a product \(H(x,y)J(x,y')\), this functional is at most \(\sqrt{\|H\|_1\|J\|_1}\). Thus the cost is \((b^2/(.95\sqrt t))^s\), **not** a fourth Gaussian moment. The deletion cost is for one pair after taking the square root.

These costs apply per expanded term of the differences, with at most four terms overall. Multiplying the worst base by 16 gives less than .68. The bridge exchanges are made on the original histories before majorization: without a bridge swap the labels meeting the first set, as in Wang. With bridges mark a nonempty family by inclusion–exclusion, leaving the complement unrestricted; the marked sets then factor from that complement. In `four` the unmarked pair masses after Cauchy–Schwarz differ from the reference shifts by \(O(h|D|)\) in total per pair, covered by `der`. In `background` and `both` keep signed integrals on fully integrated unmarked pairs. Thus no extensive ratio of absolute to signed masses is introduced. Summing families costs at most \(\exp(C |D_0| .68^R)-1\) for first set \(D_0\) and separation \(R\). This is \(O(h^{20})\) at Wang's \(R=\lceil2000\log(1/h)\rceil\) for polynomial-size first sets. These estimates replace all temperature-dependent bridge counts, and give `mixed` by the same clearing and restoration of shifts.

## Local barrier and conclusion

One further use of high temperature in `positive.tex` requires care. On the prescribed plaquette and collar \(S\), keep the same normalization removing the collar centering. Uniformly on the prescribed paths and compact slice interval, each trace's local field weight is bounded by
\[
 C_0 e^{C_0 m_S}e^{-M\tau/\beta},
\]
where \(m_S\) counts hops touching \(S\), \(\tau\) is the integrated total collar occupation and \(M\) the barrier height. This follows by summing increments over the constant-bit intervals; \(C_0\) is independent of \(M\). Fixed derivatives have the same type of bound.

For an exposed set of \(s\) sites, drop the last factor temporarily, replace local fields by zero, and increase the weighted hopping on bonds meeting \(S\) from \(t\) to \(t e^{C_0}\). The proof of (2) now charges mismatch only on the exterior, with prefactor \(e^{\beta U |C\setminus S|/2}\). Apply the bond inequality only to exterior bonds; the at most \(4|S|\) other bonds cost at most \(2t e^{C_0}\) each in operator norm. The dimension factor for the local bits is bounded by \(4^{|S|}\). Thus (3) holds with \(z^{|C\setminus S|/2}b^s\) times a fixed constant independent of \(M\), even for the pointwise supremum majorant over the prescribed paths.

Expose components meeting \(S\) as in `positive.tex`, at most \(|S|\) exposures. For one trace take exterior \(L^2\), for two take exterior \(L^1\) by Cauchy–Schwarz. After deletion of exposed exterior sites the nonsingleton costs are bounded by a fixed constant times \((b^p/(t\,.95^{p/2}))^s\), \(p=1,2\); singleton costs are bounded separately. This is summable even with the rooted set count and the linear factor for the derivative sum. On bounded sets the unweighted high-hop tail tends uniformly to zero by retaining \(t^{-m}\) for total order \(m\) in place of \(t^{-s}\). At bounded order, every visit occupying the collar is suppressed almost everywhere by \(e^{-M\tau/\beta}\). The empty collar leaves the isolated plaquette times the exterior trace, and cannot connect an interior derivative to an exterior one after the two-copy cancellation. This proves `barrier` and `barrier2` with the same volume uniformity as in Wang.

To specify precisely the remaining reliance on that proof: `crossing.tex` uses `der` and Gaussian slicing for the finite-region cubic expansion; `erasure.tex` uses `der`, `wedge`, `mixed`, `background` for the one-site loss change; `separation.tex` uses these estimates and `both`, `four` for separated additivity. With the replacements above their arguments apply unchanged, with constants depending on the fixed pair. The common partition at offsets \(h,h/2\) in `assembly.tex` gives a summable dyadic error \(O((1+\log(1/h))^{-3})\) in the normalized difference, hence uniform approximation by \(c_L\). The pressure limits then give convergence of \(c_L\) and the iterated limit. Finally the isolated exchange zero and disjoint derivative-dominance sets in `positive.tex` use the two barrier estimates and bounded deletion cost on \(S\), yielding \(\inf_L c_L>0\) for large even tori. The local event probability need not be uniform in \(\beta,U\). No claim is made in the intervening coupling region.
