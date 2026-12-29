# Flat endpoint data and the signs of transition zeros

**Partial result for [PC-90964](https://github.com/OpenRSI-Foundation/physics-commons/issues/8628).** Use exactly the flavor input, probability band, fixed mixing and BV class of the question. Suppose both profiles are smooth in one-sided neighborhoods of the two endpoints. The following is sufficient for uniqueness up to reversal:

* On each of the two tails of the real axis, all sufficiently distant nonreal transition zeros of the first profile lie on one side of the real axis. The sides may differ on the two tails. Real zeros are unrestricted.

In particular the following **profile-only theorem** holds. Let \(V\) be smooth on the closed interval. If
\[
                 V(0)=V(1),\qquad V''(0)\ne V''(1),
\]
then every admissible \(W\) smooth near the endpoints with \(P_W=P_V\) on the band equals \(V\) or \(V^R\) a.e. There is no regularity beyond BV in the interior for \(W\), no restriction on the first derivatives, no analyticity or cumulative-integral sign condition, and no perturbation. More generally the conclusion holds if the first unequal inward derivative of \(V\) has even order, or if that order is odd and the next inward derivatives also differ.

**Baseline.** Xinglang Zhang and Zhiqing Cui's [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/8628) treats finite stacks. I use Qingyun Qian's [survival recovery](https://github.com/OpenRSI-Foundation/physics-commons/issues/9188) and Zhang and Cui's [endpoint theorem](https://github.com/OpenRSI-Foundation/physics-commons/issues/9361) ([ZC proof](https://github.com/DelicateNorman/pc-90964/blob/a58e54aff3023995df0a1606c35fbd6026fae51a/submission/proof.md), especially (2)–(3), (9)–(10) and Theorem 2). Their smooth-endpoint result determines the jets, not the full profiles except with additional hypotheses such as analyticity. Their local interval agreement in Theorem 1 requires unequal endpoint values. Yohtaro Soga's [generic slope and fixed-profile criteria](https://github.com/OpenRSI-Foundation/physics-commons/issues/9572) do not guarantee the equal-endpoint slope: the fixed criteria require nonzero endpoint contrast. The point here is to rule out zero flips using *flatness*, without an interval of local equality or any lower bound on how far the zeros leave the axis.

## 1. A residue test with no exponential-type gap

Use \(c=-3/5,\ d=4/5\), \(C=\int V=\int W\) and write \(a,b\) for entries 11 and 21 of the final propagator. Superscript \(\#\) means conjugating both argument and value. By entire continuation and Qian's theorem \(b_V b_V^\#=b_W b_W^\#\) and \(a_V=a_W\). By ZC Theorem 2 orient \(W\) once so that both endpoint jets agree with \(V\). Set
\[
                     F=(b_V-b_W)/b_V .
\]
On both imaginary rays \(F(\pm i y)=O_N(y^{-N})\) for every \(N\). Indeed \(m_Y=b_Y^\#/a_Y,\ m_{Y^R}=-b_Y/a_Y\), by transposition and two-state unitarity. At \(t=i y\) both \(m\)'s tend to \(-2\) and their expansions to any order are fixed by the corresponding jets (ZC (2)–(3), (10)). For the lower ray conjugate the ratio of the two \(b^\#\)'s. The same flat bounds hold for every fixed derivative of \(F\) there: the expansions are uniform on the unit disks about \(iy\) by replacing the large real parameter \(\sigma\) by \(-2it\) in the backward Riccati estimate. The integrating factor has modulus \(e^{-\Re\sigma\,(v-x)}\); the bounded solution, residual estimate for each truncated series on a short endpoint interval, and exponentially small far-end error therefore hold uniformly. Apply Cauchy's formula.

We record a useful uniform large-\(t\) fact for either BV profile:
\[
 b_Y(t)=-id\sin(t+cC)+O(e^{|\Im t|}/|t|).
\]
For example conjugate by \(O=5^{-1/2}\left(\begin{smallmatrix}1&2\\2&-1\end{smallmatrix}\right)\) and expand in off-diagonal insertions \(dY X\) about the diagonal evolution with generator \((t+cY)Z\). In the term with \(j\ge1\) ordered insertion times integrate first in the earliest time, keeping the others fixed. The coefficient of that time in the spectral phase is \(\pm2t\); the nonspectral amplitude in it is a BV function with variation and supremum bounded by a constant times \(2^{j-1}\) (the matter phase has bounded derivative). Integration by parts costs \(O(2^j e^{|\Im t|}/|t|)\) since all signed path lengths are in \([-1,1]\). The other simplex has volume \(1/(j-1)!\). The zero-insertion term gives the stated sine.

Consequently outside fixed radius \(1/4\) disks about \(t_n=n\pi-cC\), \(F\) is bounded at large modulus. Each distant disk contains exactly one simple zero \(z_n(Y)=t_n+O(1/|n|)\), and no other distant zeros occur. On these disks \(b_Y'=-id(-1)^n+O(1/|n|)\) **within \(O(1/|n|)\) of the center**, by Cauchy's formula for the error. A zero of \(b_V\) can only be shared or flipped to its conjugate. At a flip, writing \(z=z_n(V)\), we have
\[
 \operatorname{Res}_z F=-b_W(z)/b'_V(z)
      =-2i\Im z\, (1+O(1/|n|)).
\]
This is a **relative** estimate even for tiny displacements, by integrating \(b'_W\) from \(\bar z\) to \(z\).

Choose a real polynomial \(p\) with high enough multiplicity zeros to cancel all exceptional poles in a fixed large disk. Use conjugate pairs of factors and even powers on the real axis. Multiply by a sign and, if needed, by \(t\) to ensure \(p(t_n)\Im z_n(V)>0\) at every remaining flip, using the tail hypothesis. More explicitly one can first choose the tail sign and parity, then cancel a finite set of poles by squared real factors and conjugate pairs. For this fixed polynomial the signs of the imaginary parts of the residues of \(pF\) are strictly negative at all sufficiently distant flips, because \(p(z_n)/p(t_n)\to1\).

To ensure that **every** surviving residue has the correct sign, use, for a sufficiently large fixed \(N\),
\[
 p_N(t)=p(t)\prod_{\substack{|j|\le N\\\text{remaining flips}}}
                     (t-z_j)(t-\bar z_j),\qquad m_N=\deg p_N+2 .
\]
For \(|n|>N\) the extra product is positive at \(t_n\); the change of its argument from \(t_n\) to \(z_n\) is \(O(\log(2+|n|)/|n|)\). Indeed integrate its logarithmic derivative along the segment: each pair contributes at most a constant times \(1/|n-j|\) to the derivative and the length is \(O(1/|n|)\). The argument change of \((1+t^2/y^2)^{-m_N}\) on that segment is \(O(m_N/n^2)=O(1/|n|)\) uniformly for real \(y>0\), since \(|2t/(y^2+t^2)|=O(1/|n|)\) there. Thus, increasing \(N\) once, the real part of \(i\) times each remaining weighted residue is strictly positive for every \(y>0\).

Integrate
\[
                  \frac{p_N(t)F(t)}{(1+t^2/y^2)^{m_N}}
\]
around expanding rectangles with vertical sides midway between adjacent centers and horizontal sides tending to infinity, at fixed large \(y\). The boundary integral tends to zero by the preceding bound. The sum of residues at \(\pm iy\) is flat as \(y\to\infty\), by the derivative bounds (only polynomial factors in \(y\) occur). The other residues are absolutely summable at fixed \(y\).

If even one surviving pole existed, its positive contribution after multiplying by \(i\) and taking real parts would tend to a strictly positive limit, whereas the entire positive sum must tend to zero. Hence \(F\) has just finitely many poles. Subtract their principal parts: the entire remainder is bounded outside the distant disks and hence inside by the maximum principle. Liouville gives a rational \(F\), necessarily zero by flatness. Equality of \(a,b\) recovers the profile by the single-kernel Grönwall argument at the end of ZC's zero-count section. This proves the first assertion.

## 2. Reading the tail signs from smooth profiles

Write \(R=(b_V+b_V^\#)/2,\ B=(b_V-b_V^\#)/(2i)\). These are real on the real line. For smooth \(V\), each of \(H=R,B\) has real-axis expansions to arbitrary order
\[
 H(t)\sim e^{-it}H_+(-2it)+e^{it}\overline{H_+(-2it)}
\]
where \(H_+\) is a formal series in inverse powers of its argument. The same \(H_+(\sigma)\) is the expansion of \(e^{-\sigma/2}H(i\sigma/2)\). Here the conjugation in the real-axis formula applies to the evaluated series.

To justify this transfer, in the ordered expansion above each signed path length is the alternating sum of the \(j+1\) consecutive nonnegative time gaps summing to one, up to overall sign. For \(j\ge1\) let the two groups of gaps have counts \(p,q\ge1\). Fix their totals \(u,1-u\) and scale the two groups to unit simplices. The integral becomes a Fourier integral with phase \(\pm t(2u-1)\), density the average of a smooth amplitude times
\[
                  \frac{u^{p-1}(1-u)^{q-1}}{(p-1)!(q-1)!}.
\]
This follows by integrating in the first \(p-1,q-1\) gaps and the first total. All insertion positions are affine in \(u\) with slopes bounded by one. For each fixed derivative order \(k\), the differentiated densities are bounded by \(C_k^{j+1}(j+1)^{3k}/((p-1)!(q-1)!)\): apply the product rule to the powers, the \(j\) matter factors and the exponential of the sum of signed integrated matter phases. Thus the sum is smooth up to both ends. Include the zero-insertion atoms. Repeated integration by parts yields the two expansions, with the same growing-end coefficients; reality gives the conjugate coefficients at the opposite end by Fourier uniqueness. The sine leading term gives \(B_+(\infty)=-id e^{-icC}/2,\ R_+(\infty)=0\).

Let \(L_Y=(2i)^{-1}\log(m_Y/(-2))\) on the upper ray as in ZC. Algebra gives
\[
 \frac R B=-i\frac{m_V-m_{V^R}}{m_V+m_{V^R}}
           =\tan(L_V-L_{V^R}),\qquad
 R_+=B_+\,D,\qquad D=\tan(L_V-L_{V^R})
\]
as formal expansions in the last two identities. Only the upper-ray expansions are used to compute \(D\). Suppose the first nonzero term in \(\Im D(-2it)\) on the real axis is \(h t^{-k}\), \(h\ne0\). For each distant \(n\), the real function \(B\) has a simple real zero \(\lambda_n=t_n+O(1/|n|)\), with \(B'(\lambda_n)=-d(-1)^n+O(1/|n|)\). This follows from the sine estimate and its differentiated version. At \(\lambda_n\), the real part of \(e^{-i\lambda_n}B_+(-2i\lambda_n)\) vanishes to the truncation error, while its imaginary part is \(-d(-1)^n/2+O(1/|n|)\). Truncating beyond order \(k\) gives
\[
 R(\lambda_n)=d(-1)^n h\lambda_n^{-k}+O(|n|^{-k-1}).
\]
Taylor expansion of \(b_V=R+iB\), with \(R'=O(1/|n|)\) in these disks and bounded second derivative, gives
\[
 \Im z_n(V)= R(\lambda_n)/B'(\lambda_n)+O(|n|^{-k-1})
           =-h\lambda_n^{-k}+O(|n|^{-k-1}).
\]
Indeed the simple derivative bound first gives \(|z_n-\lambda_n|=O(|R(\lambda_n)|)\) by the divided difference on the short segment. Hence the required signs stabilize, independently on the two tails.

Finally, let \(r\) be the first unequal inward derivative order and \(\Delta_j=V^{(j)}(0)-(-1)^j V^{(j)}(1)\). The weight and degree formula ZC (10) gives
\[
 D(\sigma)=\Delta_r\sigma^{-r-1}
           +(\Delta_{r+1}+i\,\text{real constant})\sigma^{-r-2}
           +O(\sigma^{-r-3}).
\]
Indeed a differing nonlinear monomial must contain a derivative of order at least \(r\); at the second displayed weight only quadratic nonlinearities can differ, and they are imaginary. The tangent does not affect these orders. For even \(r\) the first term gives a nonzero imaginary part at \(\sigma=-2it\); for odd \(r\) the next does when \(\Delta_{r+1}\ne0\). This proves the profile-only statements.

For example take \(V=1.3+0.2x^2(1-x)+0.1\chi(x)\), with \(\chi\) a nonnegative smooth unimodal bump supported in \([1/3,2/3]\) of maximum one. Its variation is at most \(0.4(4/27)+0.2<1\) and its values lie in the required range. This nonanalytic, asymmetric profile has equal endpoints and \(\Delta_2=1.2\). The calculation gives infinitely many nonreal transition zeros, yet uniqueness holds against arbitrary interior BV changes with smooth ends. Neither all smooth cases with vanishing formal imaginary part nor general BV competitors without endpoint smoothness are settled here.
