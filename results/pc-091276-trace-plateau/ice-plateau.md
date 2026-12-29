# The absolute trace plateau and the missing winding mode in spin ice

Partial result for [PC-91276](https://github.com/OpenRSI-Foundation/physics-commons/issues/11173). We use the primitive diamond tori, all sectors and equal weights of the question. Write $V=L^3$, $C_L(x)=\mathbb E[s(x)\cdot s(0)]=4\mathbb E[P(x)\cdot P(0)]$, $f_L=\operatorname{tr}K_L$, and $r=r_L$. The second equality uses the tetrahedral Gram matrix and the zero spin sum at a cell. All spatial sums below use counting measure.

**Theorem.** There is an absolute constant $c$ such that for every $L\ge3$ and $D\ge1$,
$$
 \sum_{r(x)>D}\left|C_L(x)-\frac{3\chi_L-2a_L}{V}\right|
 \le c\sum_y r(y)^2 |f_L(y)|
                  \min\{1,r(y)^2/D^2\}. \tag{1}
$$
This finite-size estimate needs no decay hypothesis. Consequently the proposed uniform second-moment tail (A), even just its scalar trace version, forces the left side to vanish uniformly as $D\to\infty$. Indeed $|f_L|\le2\|K_L\|_{\rm F}$; split at fixed radius, use bounded local entries, then send the radius to infinity.

In particular **under (A)**,
$$
 \lim_{D\to\infty}\sup_{L\ge3}
 \sum_{r(x)>D}\left|C_L(x)-a_L/V\right|
       =3\limsup_{L\to\infty}|\chi_L-a_L|. \tag{2}
$$
Thus the matching of the two responses is equivalent to absolute tightness of the trace after subtracting the predicted plateau, not to absolute tightness of the uncorrected trace. This is a zero-mode test involving spin pairs, not a derivation of the zero mode from $K_L$ alone. No third moment, bounded susceptibility or uniqueness of a thermodynamic state is assumed.

### Input and proof

We use the exact trace stencil and tetrahedral symmetry in [Zhang and Cui, fixed analysis, equations (1)–(2)](https://github.com/DelicateNorman/spin-ice-circulation/blob/c185208ed878a4ad7b316b7ad231f4953b62d446/proof.md). With transform $\widehat g(k)=\sum_x g(x)e^{-ik\cdot x}$,
$$
 \widehat f_L=\Delta\widehat C_L,\qquad
 \Delta(k)=\sum_{a\ne b}(1-e^{ik\cdot(d_a-d_b)})
          =16|k|^2+O(|k|^4),\qquad \widehat C_L(0)=3\chi_L .
$$
The last identity is from the definition, not division by $\Delta$. The symbol is positive off zero on the reciprocal torus since $d_1,d_2,d_3$ form a basis. In particular $\sum f_L=0$. The scalar $f_L$ is even by stationarity and invariant under the tetrahedral group by the bond permutations. Together these symmetries include all signed coordinate permutations, denoted by $\mathcal G$.

For each nonzero cell $y$ choose any shortest lift $v\in\Lambda$, $b=|v|=r(y)$. On the continuous reciprocal torus set
$$
 m_v(k)=\frac{|\mathcal G|^{-1}\sum_{R\in\mathcal G}
                     \cos(k\cdot Rv)-1}{\Delta(k)},\qquad
 m_v(0)=-b^2/96.
$$
Indeed the averaged second tensor is $b^2 I/3$, so this is a continuous extension. Write $h_v$ for its infinite-lattice Fourier coefficients in the inverse-transform convention. We claim
$$
 \sum_{|x|>D}|h_v(x)|\le c b^2\min\{1,b^2/D^2\},
 \qquad \sum_x|h_v(x)|\le c b^2. \tag{3}
$$

Here are details of the uniform estimate. Use a smooth dyadic partition at zero with annulus scale $s=2^{-j}$ up to a fixed small radius, plus a smooth outer piece treated as scale one. On a scale $s$, a symbol with derivatives through order eight bounded by $A s^{-|\alpha|}$ has coefficient bound $c A s^3(1+s|x|)^{-8}$ by integration by parts along a largest coordinate (use lattice coordinates on the outer piece). Its absolute tail is at most $c A(1+sD)^{-5}$ by lattice counting. Fixed changes of units only change constants.

For $s b\le1$, subtract $m_v(0)$ before applying the annular cutoff. The resulting amplitude is $A=c b^4 s^2$: after multiplication by $\Delta$, the constant and quadratic terms cancel, odd terms vanish, and the fourth-order Taylor remainder has derivatives bounded by $c_\alpha b^4 s^{4-|\alpha|}$ through order eight. For orders above four use $b s\le1$ and $b\ge1$. Division costs $s^{-2}$ with the corresponding powers for derivatives, since $\Delta$ has an elliptic quadratic zero. Restore the subtracted constant times the sum of the low cutoffs as one smooth bump at scale comparable to $1/b$, of amplitude $O(b^2)$. The sum of low cutoffs is taken to equal one at zero. If the fixed outer cutoff truncates this range the scales are still comparable up to fixed constants.

For $s b>1$, first take the coefficients of the cutoff divided by $\Delta$, of amplitude $O(s^{-2})$, and then translate by the finitely many $\pm Rv$ or zero. This avoids differentiating the oscillatory numerator. The same argument handles the outer piece. Total absolute mass is bounded by
$$
 c\left[b^2+\sum_{s\le1/b} b^4s^2+\sum_{s>1/b}s^{-2}\right]=O(b^2).
$$
For $D>2b$ the translates cost at most half the distance. The high pieces and bump contribute $O(b^2(b/D)^5)$, while the low pieces contribute at most $c b^4\sum_s s^2(1+sD)^{-5}=O(b^4/D^2)$. For smaller $D$ use the mass bound. This proves (3).

Periodize $h_v$ modulo $L\Lambda$ to get $h_v^{(L)}$. Absolute convergence permits sampling the symbol on the grid, and (3) still bounds the shortest-distance tail since every lift of a distant cell is distant. By symmetry, the vanishing sum of $f_L$ and the grid character property, the transform of
$$
 B_L(x)=\sum_{y\ne0} f_L(y)h_{v(y)}^{(L)}(x)
$$
is $\widehat C_L(k)$ at every nonzero grid point. This works even at shortest-lift ties since $R$ preserves $L\Lambda$. At zero it is exactly $-\sum_y r(y)^2 f_L(y)/96=2a_L$. Hence
$$
 C_L(x)= B_L(x)+(3\chi_L-2a_L)/V .
$$
Triangle inequality and (3) prove (1). For (2), the reverse triangle inequality bounds the difference between the tail on its left before taking suprema and $3|\chi_L-a_L|\#\{r>D\}/V$ by the tail in (1). For fixed $D$ this fraction tends to one as $L\to\infty$; for fixed $L$ it eventually vanishes. These observations give the claimed limsup, including infinity.

### Consequences and limitations

Under (A), for every sequence $D_L\to\infty$ with $D_L=o(L)$ the average over $r>D_L$ of $V C_L$ differs from $3\chi_L-2a_L$ by $o(1)$ in mean absolute deviation. In fact the same holds on any subset of those cells of positive limiting lower volume fraction. Thus one may test $\chi_L-a_L\to0$ on a single macroscopic shell by comparing its signed mean of $VC_L$ with $a_L$. If the conjecture holds with value $\chi>0$, the uncorrected absolute trace tail tends in the iterated supremum sense to $\chi$, not zero.

Also under (A), if the local spin laws converge and $\chi_L=o(V)$, then $a_L$ converges and the limiting trace is absolutely summable with sum $2\lim a_L$: use local convergence and the weighted tail for $a_L$, then use (1) and $\sum B_L=2a_L$ to pass to the limit. This is a trace statement, not absolute summability of the spin tensor. Neither (A) for the actual ensemble nor the vanishing of the defect in (2) nor a positive finite common limit is proved here.
