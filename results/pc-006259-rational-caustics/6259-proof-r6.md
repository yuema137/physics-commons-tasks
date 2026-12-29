# PC-6259 R6 — finite-order reserves in the limiting construction

This amendment replaces the neighborhood prescription in R4 §6 (line 131) and R5 §4. All other statements use the original R4 and R5 versions. The order of the reserve need **not** be four and is not assumed bounded as labels are added.

Use the one-point parameter space in R4 and the full compact parameter circle in R5. Write \(p_m\) for the maximum of the joint sup norms of all derivatives of total order at most \(m\), using the fixed normal displacement and the periodic parts of phase lifts. These increasing seminorms give the smooth topology. Denote the table after step \(i\) by \(u_i\), and the lift of label \(j\le i\) there by \(\Phi_{j,i}\). Lifts are continued on the same branch in the local charts. Every fixed finite collection of such seminorms of the change from the preceding step can be made simultaneously arbitrarily small by passing sufficiently far out along the new tail (R4 §§4–5 and R5 §§2–3).

First, choose an order \(m_0\ge4\) and radius \(\epsilon_0>0\) such that the closed \(p_{m_0}\)-ball about the starting displacement \(u_0\), relative to smooth functions, lies in the open auxiliary chart, with (1), the cutoff strip and geometric bounds retained. In R4 also retain the nonzero odd support coefficient. This is possible because an open neighborhood contains a finite intersection of strict seminorm inequalities; take the largest order and less than the smallest radius. In R5 use the small family of §1 there, in the relative space at \(t=0\), and retain the arc constraints by the fixed cutoff, not by an openness assertion.

At the installation of index \(j\), write \(\eta_j>0\) for the profile tolerance in R4 §2. For the current table and phase the defect

\[
 D_j(u,\Phi)=\sup_{t,\sigma}\left|
 \log\partial_\sigma\Phi(t,\cdot)^{-1}(\sigma)
 -L_{d_j}(u)(t,\sigma)\right|
\]

is \(<\eta_j/2\). Indeed, the new lifts converge to the auxiliary lift of the preceding table while the tables converge to that preceding table, and the auxiliary solution operator is continuous. Both inverses here are orientation preserving. In the compact-parameter case the auxiliary map is continuous into \(C(K,C^\infty(\mathbb T_t\times\mathbb T_x))\) by R5 §2, and taking the fiber inverse and the logarithm of its positive spatial derivative is continuous in the joint smooth topology. Evaluation at \(d_j\) and the displayed supremum are continuous. Thus \(D_j<\eta_j\) defines a smooth-topology open condition. This uses no \(C^4\)-continuity of the auxiliary solver.

Intersect that open set with the conditions that the spatial derivative of the lift, chord-angle derivative, support value, support plus its second derivative and the gap from the table all exceed half their respective positive minima at installation. These are open by the compact domains and continuous dependence of the chord and envelope formulas on the table and lift. The comparison with future centers uses the uniform margins of R4 §2 for the **current** auxiliary profiles and recomputed constants, not continuity of an infinite intersection of open sets. Choose \(m_j\ge4,\epsilon_j>0\) so the closed ball for the maximum of the table and lift \(p_{m_j}\) seminorms about \((u_j,\Phi_{j,j})\) stays in this finite intersection, by the same finite-seminorm argument. We do not require a common order across \(j\).

At step \(i\ge1\), impose \(p_{i+4}<2^{-i}\) on every increment of the table and each old lift, and impose for every \(0\le j<i\)

\[
 \max\bigl\{p_{m_j}(u_i-u_{i-1}),
 p_{m_j}(\Phi_{j,i}-\Phi_{j,i-1})\bigr\}
 <2^{j-i-2}\epsilon_j ,
\]

omitting the lift for \(j=0\). These are finite requirements even if a previous \(m_j\) is much larger than \(i+4\). The current step's inverse and Schur conditions also involve only a fixed finite list and finitely many low norms; choose the new denominator after all these requirements are fixed. Only then select the new reserve. For each fixed \(j\), summing the last bound over \(i>j\) costs at most \(\epsilon_j/4\), and the \(i+4\) bounds give smooth convergence. Every partial table and the limit therefore retain the corresponding reserves. All estimates in R5 are simultaneous in \(t\); there is one denominator per installation for the whole family. Passing to the limit in the reflection equations at each fixed rational label completes both limiting arguments.
