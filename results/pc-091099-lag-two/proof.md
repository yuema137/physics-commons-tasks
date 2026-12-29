# A lag-two penalty for exchange between independent giant atoms

**Partial result.** For the [high-order decay-zero problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091099/) I obtain
\[
                 0.264847 < U < 0.298251 .
\]
The lower bound is [Y. Soga's](https://github.com/OpenRSI-Foundation/physics-commons/issues/10302). The new upper bound replaces 0.354680. It uses a short Fourier majorant with a negative coefficient at lag two, then forces positive lag-two correlation for concentrated profiles. It neither identifies the maximizers nor assumes the two emitters use the same weights.

## Reduction

I use the limiting reduction and sharp diagonal theorem of [X. Zhang and Z. Cui (ZC), pp. 2–10](https://github.com/DelicateNorman/giant-atom-exchange/blob/49a59c8a16fa0bab612f58e53adee6ebb941c151/proof.tex). Put \(\beta=2\pi/3,\ d\mu=d\theta/(2\pi)\). The two limiting profiles are independent probabilities on the integers whose Fourier series \(P(\theta)=\sum p_j e^{ij\theta}\) and \(Q\) vanish on \(I=[\beta,2\pi-\beta]\). The desired limit is the supremum of the absolute exchange over this class. By the multiplier \(2/(1+e^{i\theta})\) on the complementary band (ZC p. 4; [Soga §1](https://github.com/gawakkyu0603-bit/physics/blob/main/OpenRSI-Physics/physics-commons-pc91099/solution.md)), weighted Cauchy–Schwarz gives
\[
 |J(p,q)|\le\sqrt{D(p)D(q)},\qquad
 D(p)=\int_{-\beta}^{\beta}\sec(\theta/2)|P(\theta)|^2\,d\mu .
\]
Write \(r_n=\sum_j p_jp_{j+n}\), \(s=r_0,\ v=r_1,\ z=r_2\). Thus \(r\) is an even probability and its Fourier series is \(|P|^2\). Put \(A=3\sqrt3/(2\pi)\in(.826,.828)\). ZC give \(s\le(4-2A)/9<.26067\). Each residue class modulo three has mass \(c=1/3\) by \(P(\beta)=0\). For the gap kernel
\[
 K(n)=3\int_I e^{in\theta}d\mu,\qquad
 K(0)=1,\quad K(n)=\begin{cases}
 0&3\mid n,\\ -A/n&n\equiv1\pmod3,\\ A/n&n\equiv2\pmod3
 \end{cases}\quad(n>0)
\]
we have \(K(-n)=K(n)\) and \(K*p=K*r=0\). Also, as in Soga §6,
\[
 v-z\ge 2s/(3A)-1/9 . \tag{1}
\]
Indeed unordered pairs from different classes have total mass \(1/3\); their kernel values at distances one and two are \(-A,A/2\), and otherwise at least \(-A/4\). Apply this to \(\sum_n r_nK(n)=0\).

## A short dual certificate

Let \(h_n=\int_{-\beta}^{\beta}\sec(\theta/2)\cos(n\theta)\,d\mu\).
For every integer \(n\),
\[
 h_n\le .03461+.0662\cos(n\beta)+1.07171\,{\bf1}_{n=0}
       -.1688\,{\bf1}_{|n|=2}
       +\sum_{j=0}^2 w_j\,\frac{K(n-j)+K(n+j)}2,\tag{2}
\]
where \(w=(-2.02906,-2.32699,-.55482)\). These rational coefficients were selected by exploratory linear programming; the verification below is independent of the optimizer. Summing against \(r_n\ge0\) kills the cosine and all three shifted kernel terms. Therefore
\[
                   D(p)\le .03461+1.07171s-.3376z . \tag{3}
\]

Here are reproducible details of (2). For \(n>5000\), integration by parts gives \(|h_n|\le(2+1)/(\pi n)<1/n\), and the shifted terms together have modulus at most \(5/(n-2)\). The periodic part is at least .00151, larger than the two error bounds combined. For \(0\le n\le5000\) use
\[
 h_0=\frac{2}{\pi}\log(2+\sqrt3)
     =\frac4{\pi\sqrt3}\sum_{j\ge0}\frac{3^{-j}}{2j+1},\qquad
 h_n+h_{n-1}=\frac{2\sqrt3}{\pi(2n-1)}
 \begin{cases}1&n\equiv1,\\0&n\equiv2,\\-1&n\equiv0\end{cases}
\]
with residues modulo three, by the cosine addition formula. Run `python3 -B check.py` beside this note. It bounds \(\pi\) by Machin's formula with alternating sums, brackets \(\sqrt3\) by squaring, and bounds the tail from index 40 by \(3/(2\cdot3^{40})\) inside the sum. In units of \(10^{-15}\) the initial error is below one, each recurrence increment and each kernel entry has error below two (floor and enclosure width). Thus the total comparison error including the shifted terms and final floor is below 40000 units. The remaining slack exceeds .00004. Negative lags follow by evenness.

## Concentration forces lag two

For \(s\le.246\), (3) already gives \(D(p)\le.29825066\). Assume henceforth \(s>.246\). Following ZC pp. 9–10, select a largest coefficient in each residue class, ordering these three peaks by decreasing size \(M_i=c-d_i\), so \(0\le d_1\le d_2\le d_3\). Write \(t=d_1+d_2\) and \(H(x)=2x/3-2x^2\). The loss \(c-s\) is the sum over classes of \(c^2\) minus the squared norm of that class. Each contribution is at least
\[
             \max(d_i/3,H(d_i))
\]
by bounding entries by the maximum, or by concentrating all nonpeak mass at one point. This maximum is nondecreasing (use \(H\) up to \(1/6\), then \(x/3\)). In particular
\[
 d_1<.053,\quad d_2<.09,\quad t<.11;
 \qquad s>.258\ \Longrightarrow\ d_2<.073,\ t<.09. \tag{4}
\]
Indeed compare \(3H(.053),2H(.09)\) with \(c-.246\), and \(2H(.073)\) with \(c-.258\). Now \(t<.143<1/6\), and \(H(d_1)+2H(t-d_1)\) is bounded below by \(\min(2H(t),3H(t/2))\) by concavity on \([0,t/2]\). Both endpoint expressions are increasing in this range, giving the stated cutoffs.

**Neighbor estimate.** Suppose peaks of masses \(m,n\) occupy 0 and 1 after translation, and let \(e=2c-m-n\). At the third-class site \(-1\), the identity \(K*p=0\) yields
\[
 p_{-1}\ge A\left(m-n/2-(c-m)/2-(c-n)/5\right).
\]
In fact the other class-zero sites contribute kernels at most \(A/2\); the other class-one sites have positive kernel at most \(A/5\) since the distance-two position in that class is already used. Reflecting gives the companion estimate at 2. Hence
\[
 p_{-1}+p_2\ge A(c-1.2e),\qquad
 z\ge n p_{-1}+m p_2 . \tag{5}
\]
If the first two peaks are neighbors, take \(e=t\). By (4)–(5) a lower bound for \(z\) is \((c-.09)\,.826(c-1.2\cdot.11)\) when \(s\le.258\), and \((c-.073)\,.826(c-1.2\cdot.09)\) otherwise.

**Separated leading peaks.** Suppose instead that the first two peaks are not neighbors. We first show \(t>.087\). On the gap with measure \(3d\mu\), the three Fourier pieces by class add to zero and each has squared norm equal to its class sum of squares. As in ZC's separated-peak argument, the inner product between the first two pieces has kernel at least \(-A/4\) on the peak pair and at least \(-A\) elsewhere. The third squared norm is therefore at least
\[
 (2c-t)^2/2-2A/9+(3A/2)(1/9-t/3).
\]
Its upper bound \(1/9-H(t/2)\) is smaller by a positive amount \(1/9-A/18-(1/3+A/2)t\) if \(t\le.087\), impossible. Since \(H(d_1)+H(d_2)\ge H(t)\) and \(H(.087)+H(.1)>c-.246\), we have \(d_3<.1\).

Some two peaks must now have distance two. Otherwise, if peaks 2 and 3 are neighbors, (5) forces more than \(.826(c-1.2\cdot.19)>.053\) mass at their two exterior sites. Neither site can contain peak 1, since each is at distance two from one of the neighbors. This contradicts \(d_1<.053\). Likewise neighboring peaks 1 and 3 force more than \(.826(c-1.2\cdot.153)>.09\) exterior mass, contradicting \(d_2<.09\). Thus no peaks are neighbors. Each nonpeak site can neighbor at most one peak, since otherwise those peaks are distance two apart. With \(D_0=t+d_3<.21\), we obtain
\[
 v\le D_0/3+\sum_{i<j}d_id_j
 \le D_0/3+D_0^2/3<.0847,
\]
counting peak–nonpeak and nonpeak–nonpeak pairs separately. This contradicts (1), which gives \(v>.0869\). Consequently \(z\ge(c-.1)^2\) in the separated case.

Substitution into (3) now gives the following uniform upper bounds (rounded up). The accompanying rational check evaluates all four cases.

|Case|Upper bound for \(D(p)\)|
|---|---:|
|\(s\le.246\)|.29825066|
|Separated leading peaks, \(s>.246\)|.295593|
|Neighboring leading peaks, \(.246<s\le.258\)|.297450|
|Neighboring leading peaks, \(s>.258\)|.297615|

Thus both factors in the independent-profile Cauchy–Schwarz estimate are at most .29825066, proving the claim.
