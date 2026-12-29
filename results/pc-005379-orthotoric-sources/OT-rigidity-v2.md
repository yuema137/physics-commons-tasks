# Which orthotoric ends survive? A necessity theorem, including leading logs

Use LNO = [2311.06124](https://arxiv.org/abs/2311.06124), radius one. This companion proves substantially more than existence of an example. On an orthotoric end with two smooth axes, \(x\to+\infty\), \(y\) in a bounded interval, \(F/x^3\to f>0,\ -2\mu_x^i/x^2\to f\), there are only the following possibilities:

* the polynomial class described below (including degree drops);
* the double-root logarithmic class (6) below.

Here magnetic numerators absorb the constant \(N\) in LNO (122). The angular function \(G\) and angular magnetic numerators are smooth up to the two simple axis zeros. The end is timelike and the torus metric positive. No radial analyticity or asymptotic series is presupposed. For a regular rectangular completion with \(x\ge r>\max y\) and a simple timelike bolt at \(r\), the logarithmic solutions necessarily have the form of the example with the continuous angular ratio extension below. We do **not** infer from this end theorem that every soliton globally has such a chart.

## Algebraic diagonal, without continuing through an ergosurface

Set \(t=x-y,\ a_i=-2\mu_x^i,\ b_i=-2\mu_y^i\); use the Ricci gauge \(\sum a_i=F',\ \sum b_i=G'\) by (14),(129). In this appendix \(t\) denotes a difference, not time. With \(\theta_i\) the coefficient of LNO \(I^{(1)}\),
\[
 \Phi_i=(a_i'+b_i')/(4t),\quad
 \theta_i=(a_i+b_i)/(2t^2)-(a_i'-b_i')/(4t).
\]
Put \(\Delta u=((Fu_x)_x+(Gu_y)_y)/t,\ R=-4\sum\Phi_i,\)
\[
 \lambda=\Delta R/2+4\sum_{i\ne j}(\theta_i\theta_j-\Phi_i\Phi_j),\quad
 S=12\sum\Phi_i\sum\theta_i-24\sum\Phi_i\theta_i .
\]
By (32)–(34),(88)–(89) the equations needed are
\[
 \Delta(\Phi_j-\Phi_i)+2[(\Phi_j-\Phi_i)\Phi_k-(\theta_j-\theta_i)\theta_k]=0,\qquad
 \partial_x[F(\partial_x(\lambda-S)-2S/t)]
 +\partial_y[G(\partial_y(\lambda+S)-2S/t)]=0. \tag{1}
\]
The second follows by writing \(Z=\sqrt{FG}\lambda_3\): \(Z_x=-G[(\lambda+S)_y-2S/t],\ Z_y=F[(\lambda-S)_x-2S/t]\). The integration constant is fixed by smooth axes: a nonzero added constant would give a \(1/G\) pole in the angular derivative of the time potential. These are also the equations of the concurrent [public proof, §1](https://github.com/QingyunQian/OpenProblemHunter/blob/b3e744784c5619d21db20c8b01f29bc97d527229/problems/gravitation/PC-005379-5d-stu-separable-toric-solitons/proof.md).

Clear (1) by \(4t^4,t^6\) respectively **after differentiating**. Both expressions are finite sums of products of one-variable smooth functions. An identity on the rectangle is zero in the ordinary real tensor product: choose a linearly independent basis for the finitely many first factors and fix the second variable. Localize the two smooth function rings at nonzero polynomials in their own coordinates, obtaining reduced differential algebras \(A,B\) over \(K=\mathbb R(z)\); localization is injective since polynomials vanish on no open interval. Map the identities into \(A\otimes_K B\), identifying both coordinates with \(z\). This is a formal specialization, not evaluation on the physical diagonal. The total derivative \(D\) on the tensor product is the sum of the two derivations, well-defined by Leibniz.

Suppressing tensor units, write \(U=F+G,\ p_i=a_i+b_i,\ P=\sum p_i=DU\). The two specialized identities are
\[
 U D(p_j-p_i)=(p_j-p_i)p_k,\qquad U[P^2-\sum p_i^2-U DP]=0 . \tag{2}
\]
Indeed the order-four pole of \(\lambda\) has coefficient \(P^2-\sum p_i^2-U DP\); \(S\) has pole order at most three. The second cleared expression gives 20 times the indicated product.

The tensor ring is reduced: over a perfect field every reduced finite-type algebra is geometrically reduced, and one passes to directed unions of finitely generated subalgebras (tensoring over a field preserves injections). Each minimal prime is differential: localization there is a field, the localization kernel is that prime and derivations extend to localizations. In the fraction field of each such quotient, \(U=0\) forces all \(p_i=0\) by (2) and \(\sum p_i=0\). Otherwise \(r_i=p_i/U\) satisfy \(Dr_i=-r_i^2\): the differences of \(Dr_i+r_i^2\) vanish by the first equation and their sum by the second. Consequently
\[
 U=k\prod_{i\in I}(z-q_i),\quad p_i=U/(z-q_i)\ (i\in I),\qquad p_i=0\ (i\notin I), \tag{3}
\]
with differential constants. This gives \(D^4U=D^3p_i=0\) in every quotient, hence in the reduced tensor ring. By a vector-space basis including 1 on each side, the two embedded factors intersect exactly in \(K\). Therefore \(F^{(4)}\) and \(-G^{(4)}\) are restrictions of one rational function, as are \(a_i'''\) and \(-b_i'''\).

Partial fractions now give rational functions plus polynomials times single logarithms, with opposite nonpolynomial parts on the two sides. They admit complex continuation away from finitely many points. Identifying the continued arguments in (2) is now legitimate as well. On winding only the first argument independently about each point, the increments \(Q,Q_i\) (suppress \(2\pi i\)) are logarithm coefficients. The identities are polynomial in the winding numbers, hence valid for arbitrary complex multiples of these increments. The vectors \((U,p_i)\) and all increments span a linear space of tuples satisfying (2) by homogeneity. Every nonzero tuple in it has form (3), now over \(\mathbb C\).

## The singularities that are possible

Here are details excluding hidden rational tails and controlling the logarithms. Orders below are at a finite complex point \(z_0\), with \(w=x-z_0\) and the other variable held generic. For \(u=a_j-a_i,v=a_k,\ W=b_j-b_i,V=b_k\), the first cleared equation is
\[
\begin{split}
0={}&t^2[(Fu'')'+(GW'')'+V'u'+v'W']\\
 &+t[-2Fu''+2GW''+(u'+W')(G'-F')\\
 &\hspace{30mm}+(v+V)(u'-W')+(u+W)(v'-V')]\\
 &+2(F+G)(u'+W')-2(u+W)(v+V). \tag{4}
\end{split}
\]

* Suppose \(F\) has pole order \(m>0\). The largest pole order \(n\) of the \(a_i\) is at least \(m+1\). For \(n>m+2\) the dominant term is \(t(uv)'\), forcing the leading vector \(d_i\) to satisfy \((d_j-d_i)d_k=0\) and \(\sum d_i=0\), impossible. At \(n=m+2\) the same term and \(t^2(Fu'')'\) have independent powers of \(z_0-y\), also impossible. At \(n=m+1\) the latter term alone forces equal leading coefficients. Then the leading part of \(\lambda-S\) is
\[
 t^{-2}[-(FF''')'/2+(F'')^2/4].
\]
For \(F\sim a w^d,\ d=-m\), its coefficient after removing \(a^2w^{2d-4}t^{-2}\) is \(-d(d-1)(3d-4)(d-3)/4\), nonzero. The two radial derivatives with intervening \(F\) dominate (1), impossible.
* At a logarithmic point the multiplicity \(j\) of \(Q\) at that point cannot be zero. In that case \(F\sim a\log w\), \(\sum a_i=F'\) has a simple pole. Equation (4) forces the leading simple poles equal: a higher pole would be ruled out as above (at \(n=2\) the \(t^2\) term carries an extra log). Then the radial term in (1) has a nonzero \(w^{-6}\log^2 w\) coefficient from \(F^2F^{(6)}\), all other terms have fewer logs at this order.
* If \(j=1\), subtract (4) before and after adding a multiple of \(Q,Q_i\), taking the linear coefficient. For a pole of order \(n>0\) in a difference the unique most singular term is \(t^2(Qu'')'\) of order \(w^{-n-2}\). Thus no magnetic pole, since the sum has none. Exactly one \(Q_i\) is nonzero at the root by (3). For a difference with nonzero log, \((Fu'')'\) in (4) then has an uncancelled \(w^{-3}\) term if \(F(z_0)\ne0\), or \(w^{-2}\log w\) otherwise.

Thus every logarithm has a double or triple root at its own point. The net log polynomial at infinity has degree at most two by the end falloff. If all increments are proportional there is only one point (a cubic cannot have two different double roots), and the increment must be quadratic. Otherwise the following pencil argument applies. Two independent tuples give independent \(U_0,U_1\), since \(U=0\) forces the zero tuple. In the pencil \(U_0+\lambda U_1\), each root over \(\mathbb C(\lambda)\) is rational in \(\lambda\) by (3) (its labeled quotient is \(z-U/p_i\)). After removing the gcd, a nonconstant root inverts the rational map \(-U_0/U_1\). Degrees multiply under composition, so the residual pencil has degree one. At least two different double roots at their own points require a cubic member, and the common quadratic must vanish at both points. All further increments share these factors: one may choose a generic pencil member with three distinct roots and compare with each further member, or note that (3) with generic independent coefficients gives three rational roots of the universal linear polynomial in those coefficients, which can have only one moving linear factor (two nonconstant factors cannot divide a primitive polynomial linear in the coefficients). The fixed quadratic has distinct roots. The labels of fixed factors are constant on a generic pencil by (3). The same reasoning applies to the original diagonal tuple in their span or adjoined to it. In the single double-root case the fixed quadratic of a pencil with a cubic member must equal the quadratic increment; if the original tuple has degree at most two, comparison of the labels with the increment in (3) also suffices as detailed below.

At either of the resulting double-root points, the linear shift of (4) again excludes poles of differences: \((Qu'')'\) has order \(w^{-n-1}\), while each \(Q_i=O(w)\). At any other point one can choose a shift nonzero there, excluding poles by the same argument. Since \(F'\) has none, all magnetic functions are pole free. The two vanishing linear factors at the point give two magnetic logarithms with simple zeros and the third has at least a double zero. Thus a difference has a nonzero \(w\log w\) term. In (4) this forces \(F(z_0)=0\) by the \(w^{-2}\) term. The identical argument on the second side forces \(G(z_0)=0\). All these arguments concern continued functions; values at double roots are independent of the branch of the corresponding logarithm.

If there are no logs, \(F,G\) are polynomials. The magnetic rational functions need not yet be assumed polynomial. At infinity (4) divided by \(x^2\) gives \((G W'')'=0\) by inserting \(F=f x^3+O(x^2),\ a_i=f x^2+O(x)\) with rational lower terms. Axis regularity gives \(W''=0\); hence all \(b_i\) are quadratic by the Ricci gauge and all \(a_i\) quadratic by the rational-derivative result. Gauge away affine angular differences. Then \(U=F+G,\ p_i=a_i+b_i\) as polynomials in a common argument give precisely (3), or \(U=p_i=0\). This proves necessity, not only substitution of the cubic family. In particular, if \(G\) itself is cubic, **no** radial logs are possible, because the nonpolynomial parts are opposite.

## Split and repeated roots

With two points, translate to \(\pm a\), \(a\ne0\), and write \(R(z)=z^2-a^2\). Because both sides vanish at both roots, the falloff and cancellation of the cubic log at infinity give
\[
 F=R(x)J(x),\quad G=R(y)K(y),\qquad J''=C/R(x),\quad K''=-C/R(y),\quad C\ne0 .
\]
Indeed \(J\) is affine plus opposite multiples of \((x-a)\log(x-a),(x+a)\log(x+a)\). By the labels in (3), the three magnetic numerators are
\[
 (R J', (x-a)J,(x+a)J),\qquad (R K',(y-a)K,(y+a)K). \tag{5}
\]
To verify the gauge statement, these have the required log coefficients and radial quadratic terms, so the remaining radial differences are affine. The diagonal tuple has the same fixed factors and labels, so the changes on the opposite side are their negatives, exactly constant angular gauge shifts. A nonreal conjugate pair is impossible: its two different log factors would have to exchange fixed field labels under conjugation, whereas each real magnetic function separately has conjugate coefficients. Equivalently the last two \(1/(f_{\rm susy}X^i)\) below would not both be real.

Put \(m=J',n=K',P=xy-a^2\). The three warp factors \(h_i=1/(f_{\rm susy}X^i)\) are \((J+K,(x+a)m+(y+a)n,(x-a)m+(y-a)n)/(4t)\). In \(\omega=(A\sigma_x+B\sigma_y)/(8t)\) the coefficients are
\[
 A=J(R(x)m+Pn)/t,\qquad B=K(R(y)n+Pm)/t .
\]
Direct differentiation gives (34), with \(Z=6FG[t^{-3}(m+n)-Ct^{-2}P/(R(x)R(y))]\); see `ot_class_check.py` and `ot_jets.py`. The two smooth axes kill any extra constant angular one-form, since \(K\) vanishes there and the rods are independent. A root \(R(y)=0\) cannot be an axis by the logarithmic singularity. But
\[
 64(\prod h_i-|\omega|_B^2)=-a^2[J n^2/R(x)+K m^2/R(y)]/t\le0 ,
\]
since \(F,G>0\). This contradicts a positive spatial torus (strictly negative on an open set). Here \(B\) in the norm denotes the base metric.

With one point, translate it to zero. Write
\[
 F=x^2(fx+L)-g x,\quad G=y^2(hy+N)+g y,\quad
 L=E+C\log|x|,\quad N=D-C\log|y| . \tag{6}
\]
For precision, first allow the last coefficient of \(G\) to be \(k\) instead of \(g\) in (6) **on an end**, with equality proved below for a regular bolt. The increment has \(Q=x^2,\ (Q_i)=(0,x,x)\) up to scale. Gauge the first angular polynomial to \(hy^2\); the angular quadratic coefficients are common because the logarithmic coefficients have degree at most one and (3) fixes the top degree. Allow first radial polynomial \(fx^2+a x+d\), second radial \((F'-fx^2)/2+p x+q\), second angular \((G'-hy^2)/2+u y\); determine third by the sums. In (4) the \(\log x\) coefficients divided by \(2C\) for differences 2–1 and 3–2 are
\[
 (a+u+p)xy+d(x+y),\qquad -(a+2u+2p)xy .
\]
Hence \(a=d=p+u=0\). The remaining constant term gives \(4q^2=(k-g)^2\); the \(xy\) terms give \((f+h)q=(f+h)(k-g)=0\). If \(f+h=0\), these do not alone suffice; the next paragraph treats this exception explicitly.

Absorb the residual \(p=-u\) by constant gauge. For \(k=g\), put \(m=f+h\). Direct differentiation of (34) gives
\[
 Z=6mFG/t^3,\qquad A=mF/t-hx(fx+L),\quad B=mG/t+fy(hy+N)+mg/2 .
\]
For \(k\ne g\) one has \(h=-f\); take \(Z=0,\ A=fx(fx+L)-f(g-k)/2,\ B=fy(-fy+N)\). This follows by substitution for either sign of \(q\); the terms odd in \(q\) cancel by the exchange of fields two and three. In either case an arbitrary constant angular form adds \(a x+b,-a y-b\) respectively to \(A,B\). Two distinct axes force \(a=0\) since \(B\) takes the same value at both. Smoothness at the third rod requires \(A(r)+B(y_{\rm axis})=0\), which is \(-mg/2=0\) in the first case and \(f(g-k)/2=0\) in the second. The latter is impossible. If \(g=k=0\), direct substitution gives \(64\prod h_i=(A^2/F+B^2/G)/t\), so the spatial torus degenerates throughout. Thus \(h=-f,\ g=k\ne0\). Rescale the timelike Killing normalization so \(f=4\), and write \(g=4\gamma,\ C=4c\). After the constant angular correction one obtains precisely the metric of the accompanying example, including \(H-|\omega|^2=-\gamma/(xy)\).

## Global rod conditions in the logarithmic class

Neither radial nor angular interval can contain zero by regularity of the log. In particular \(r>0\). Normalize the angular interval by common positive scaling of \(x,y\) and inverse angular scales preserving the base (the functions scale cubically). Put \(b>1,\ l=\log b/(b-1)\), \(T=b+1-2bl>0\) by strict convexity of \(1/u\) on \([1,b]\) and its trapezoid bound; \((b+1)l>2\) by strict Jensen. For positive angular interval \([1,b]\), one needs \(\gamma<0\); the two zeros give \(\gamma=-b(1+cl)\). The positive angular slopes divided by four are \(d_1=-1-c-\gamma,\ d_2=b^2+bc+\gamma\). The equal corner determinants give \((r-1)d_2=(r-b)d_1\), so \(d_2-d_1=(b-1)^2+cT<0\). This contradicts \(c>-1/l\), since \((b-1)^2 l-T=(b^2+1)l-(b+1)>0\).

On \([-b,-1]\), the physical branch, \(\gamma=b(cl-1)>0\). The slopes divided by four are \(d_1=1-c+\gamma,\ d_2=-(b^2-bc+\gamma),\ d_0=r^2+cr+\gamma\). The primitive rods, in that order, are \((1,1)/(2d_1),(b,1)/(2d_2),(-r,1)/(2d_0)\). The determinant condition and index are
\[
 (r+1)d_2=(r+b)d_1,\qquad
 p={(b-1)d_0\over (r+b)d_1}=2+{(b-1)^2\over cT-(b-1)^2}.
\]
In particular \(d_2>d_1\) implies \(p>2\). Conversely for every integer \(p\ge3\) choose
\[
 c={(p-1)(b-1)^2\over(p-2)T},\quad
 r={bc((b+1)l-2)\over cT-(b-1)^2},\quad
 D/4=\gamma-1,\qquad E/4=\gamma/r-r-c\log r .
\]
Here \(D,E\) refer to (6). The inequalities above give \(\gamma>0,\ r>0\); \(d_1=c(bl-1)-(b-1)>0\) using \((b-1)(bl-1)-T=b((b+1)l-2)>0\), so \(d_2>0\). The derivative of \(G(-u)/(4u^2)\) has numerator \(u^2-cu+\gamma\), positive at 1 and negative at \(b\), hence exactly one simple zero in the interval. The flux is \(b^2/d_2-1/d_1+pr^2/d_0=p-2\). For even \(p\ge4\) the global spin, causal, and finite-energy proofs in the accompanying manuscript and stress appendix now apply without change. This is not a claim of a bijection after all possible changes of Killing spinor. It is a classification of the allowed function forms and rod parameters under the stated chart assumptions. The counterexample to the general exhaustion assertion needs only \(b=2,p=4\).
