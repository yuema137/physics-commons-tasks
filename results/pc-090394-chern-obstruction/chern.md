# A strict 1/250 obstruction for a single odd-Chern band

**Partial result.** Let $H$ be any finite Hermitian matrix polynomial on the two-torus with frequencies in $\{-1,0,1\}^2$, in a fixed periodic basis. If its simple upper eigenline has odd Chern number, then
$$
E(H)=\sup_{x,y}\|H-P\|>\frac1{250}=0.004,
$$
where $P$ is its top spectral projector. This equals the ordered-eigenvalue error by spectral calculus. No individual lower eigenprojectors are needed. The infimum is thus at least $1/250$; the [original question](https://github.com/OpenRSI-Foundation/physics-commons/issues/3408) remains open between this bound and $(49-20\sqrt6)/2$.

This is a refinement of Huai-Ming Yu and Qingyun Qian's [0.0035 result](https://github.com/OpenRSI-Foundation/physics-commons/issues/3534). We use their [proof, pinned revision, hereafter YQ](https://github.com/hmyuuu/OP/blob/ab3c43e0d453f5f3c39448506868776a531a3608/problems/PC-090394-chern-band-universal-lower-bound/proof.md) as a lemma source, with equation numbers referring to that version. The opposite-pair argument goes back to [Zhang and Cui](https://github.com/DelicateNorman/chern-spectator-orbitals/blob/9e89bf739d983a9e8ed1e061ef833299a873ca69/slices.md). The changes are a positive-operator oscillation bound, a Schur estimate on balanced circles, a coupled signed Bernstein estimate, and projected corner errors. The new scalar certificate is `chern.py`.

## 1. The two slices

Assume $E\le 1/250$, set $F=2H-I$, $d=1/125$, $L=1+d$, $\ell=1-d$. Then $\|F-(2P-I)\|\le d$ and $\|F^2-(1+d^2)I\|\le2d$. A prime denotes a half-turn in a chosen coordinate. The mean $M=(F+F')/2$ is independent of that coordinate. In each direction we use YQ §1:

* A balanced circle contains an orthogonal opposite pair. Otherwise the top line of $P+P'$ descends under a double cover and is isomorphic by projection to the original line, contradicting oddness. At this pair, hence on this circle, the two largest eigenvalues of $M$ belong to $[-d,d]$.
* A second circle has $\lambda_2(M)\le-\ell$. Otherwise the first two eigenspaces together give a plane bundle pulled back from a circle: on the common orthogonal complement of both lines the form is at most $-\ell$. Projection into the direct sum of the two lines is then injective on the plane, impossible since the sum has twice the nonzero original Chern number.

**Oscillation on the second circle.** Write $(F+LI)/2=P+C$, $0\le C\le dI$, and similarly for the opposite point. Choose phases so the two unit top vectors have coordinates $(\sqrt{1-s},\pm\sqrt s)$ in an orthonormal pair $e_+,e_-$, $0\le s\le1/2$. For coincident lines the oscillation is at most $d$ and no pair is needed. The second eigenvalue of the shifted mean is at most $d$, so $s\le d$. Its compression to the pair is $\operatorname{diag}(1-s,s)+B$, $B=(C+C')/2$ compressed. Subtract $dI$; the first pivot is at least $1-2d$ and the Schur complement is nonpositive by interlacing. Since $|B_{+-}|^2\le dB_{--}$,
$$
C_{--},C'_{--}\le 2B_{--}\le\frac{2(d-s)}{1-d/(1-2d)}\le\beta(d-s),\qquad \beta=2.02.
$$
Let $v=2\sqrt{s(1-s)}$, $b_0=\beta(d-s)$. We bound the norm of $(F-F')/2=P-P'+C-C'$. For either sign drop the negative correction. On a unit test vector with component magnitudes $y$ along $e_-$ and $x$ in its orthogonal complement, positivity bounds the remaining correction by $(\sqrt d\,x+\sqrt{b_0}\,y)^2$, and the unperturbed term by $2vxy$. For $v\le0.17$ simply use $v+d$. Otherwise the largest eigenvalue of this scalar quadratic form is at most
$$
v+(d+b_0)/2+\sqrt{db_0}+d^2/(8\cdot0.17),
$$
using $|d-b_0|\le d$ (here $v>0.17$ implies $s>0.007$). Concavity gives $v\le2\sqrt{d(1-d)}-5.5(d-s)$ by the derivative at $d$. Maximizing the resulting quadratic in $\sqrt{d-s}$ costs at most $\beta d/[4(5.5-\beta/2)]$ beyond the constant term. This and the last remainder sum to less than $0.001$. Thus replace YQ (2) throughout by
$$
\tau=\operatorname{hi}(4d(1-d))+d/2+0.001,
$$
where $\operatorname{hi}(x)$ is the upward square root specified below. Derivatives along this circle are bounded by the same number because the oscillation is a first harmonic.

## 2. Balanced-plane compression

Use balanced axes through the origin. As in YQ §§2–3 write $O=F(0)$, $B_i=F(\pi e_i)$, $M_i=(O+B_i)/2$, $X_i=\partial_i F(0)$, $S_i=\partial_i F(\pi e_j)$ for $j=3-i$, $Z=\partial_1\partial_2F(0)$. Let $a,v_i$ be unit top vectors at $O,B_i$, $Q=I-aa^*$, $x_i=X_i a$, $b_i=Qx_i$, $p_i=b_i/\|b_i\|$, $Q_i=Q-p_ip_i^*$. Set $u_i=S_i a$, $w=Za$, $w_0=a^*w$. Use the real scalar product and RMS over the two indices as in YQ. Denote upper bounds for the RMS of $u_i$, $\|Z\|$, $\|w\|$ by $U,V,W$, initially $L$.

First $|a^*v_i|\le2d$ by comparison of $M_i$ with $aa^*+v_iv_i^*-I$. On $D_i=\operatorname{span}(a,v_i)$ the compression of $M_i$ lies between $-\rho I$ and $dI$, where $\rho=d+d^2/(1-2d)$. Indeed the complementary block of $M_i+dI$ is at most $-(1-2d)I$, the off-diagonal block has norm at most $d$, and the Schur complement must have two nonnegative eigenvalues by inertia. Empty complement causes no problem. Moreover the component of $M_i a$ outside $D_i$ is at most $d/2$ since $Oa$ lies in the plane. Hence take
$$
m=\sqrt{\rho^2+d^2/4},\quad \|M_i a\|\le m,\qquad
|a^*v_i|\le\alpha=\rho/(\ell\sqrt{1-4d^2}).
$$
For the last bound test the off-diagonal entry between $a$ and normalized $Qv_i$. Its magnitude is at least $\ell |a^*v_i|\sqrt{1-|a^*v_i|^2}$ by the gap of $B_i$ (expand $a$ along $v_i$ and its orthogonal remainder).

Use $f=2d/\ell$, $A=\ell^2-m^2$, $B=A-f^2$, $b=\sqrt B$. YQ (4) gives the derivative diagonal-block bound $f$ at either endpoint; averaging $\|(M_i\pm X_i)a\|^2$ gives $\|x_i\|^2\ge A$, so $\|b_i\|\ge b$. Improve (5) by
$$
\|Q_i v_i\|\le\delta=\frac{f(1+\alpha)}{\sqrt{A-(f+\alpha L)^2}-\alpha f},
\qquad c=d+2\sqrt{\alpha^2+\delta^2}.
$$
Indeed $\|(I-v_iv_i^*)x_i\|\le f+\alpha L$. Put $a'=a-v_iv_i^*a$. Then $|v_i^* X_i a'|\ge\sqrt{A-(f+\alpha L)^2}-\alpha f$. Since $Q_i X_i a=0$ and $\|Q_i X_i v_i\|\le f$ by the lower block at $a$, $\|Q_i X_i a'\|\le\alpha f$. Its component coming from $(I-v_iv_i^*)X_i a'$ costs at most $f$, proving the estimate. The line distance now gives the claimed replacement for $c$.

## 3. Coupling the side and mixed residuals

Use YQ (3), (6)–(13). In detail, if the second circle parallel to axis $i$ is at transverse coordinate $\eta_i$, put $r_i=\cot(\eta_i/2)$, $R^2=(r_1^2+r_2^2)/2$, $G_i=r_i^2 X_i+S_i+2r_iZ$, $\mathbf g=(G_i a)_i$, $\mathbf x=(x_i)_i$. Then $\|G_i\|\le(1+r_i^2)\tau$. Put
$$
T=\tau\sqrt{1+2R^2+2R^4},\quad
D^2=(2T/L)(LT-(\mathbf x,\mathbf g)_p).
$$
YQ (8)–(10) give $R,D<1/2$ and $\|\mathbf g-(T/L)\mathbf x\|_p\le D$. The preliminary scalar checks are repeated in the script: (8) uses $h_*=2d+mL$ and the unchanged loose second error $f+4dL+5d$; the quadratic excludes $|r_i|\ge3/2$, and $R/(1+R^2)\ge2/5$ on $[1/2,3/2]$ contradicts (9). The bound $D\le2T$ completes the rectangle. These arguments use the new constants only through the inequalities proved above.

Write $\zeta=x_1\cdot x_2$, $h=2d+m(L+U)/2$, $K=1-R^2+T/L$. Keep YQ (11) for $|\zeta|$, but **replace its estimate on $|w_0|$** by
$$
|w_0|\le 4d+dW+\min\left(\bar z,\frac{LD+2mW+2Rh}{K}\right).
$$
To prove this take the odd part in $t$ of
$(F(te_j)a)\cdot(\partial_iF(te_j)a)$. It equals $\sin t(A_i+B_i'\cos t)$ with
$$
A_i=M_j a\cdot w+x_j\cdot(x_i+u_i)/2,\qquad
A_i+B_i'=\lambda_1(O) w_0+\zeta .
$$
Its absolute value is at most $2d$ by (4). At $\pi/4,3\pi/4$ this implies $\sqrt2|A_i|+|B_i'|\le4d$. Write $\bar A$ for the average of $A_i$. Pairing (10) with $(x_j)_i$ and expanding $G_i$ gives
$$
|K\zeta-2\bar A|\le LD+2mW+2Rh
$$
by (6). Substitution into the averaged derivative identity costs $|1-2/K||\bar A|$, absorbed by $\sqrt2|\bar A|$ since $K>5/6$. Finally $|1-\lambda_1(O)||w_0|\le dW$. This removes one $4d$ loss without assuming separate residual extrema can occur together.

## 4. Resolving the two corner errors

Use YQ §§4–5 notation $t,n,k,I_0,P_0,H_0,J,g,q$ and $z_0$ the improved bound above. In particular $q$ bounds the RMS of $Q_jw$, initially by (15), and $g$ bounds the RMS of $\Re(p_j^*w)$. For any valid $q$ define
$$
u_*=\frac{(1+t)g+nq}{k},\qquad
v_*=\sqrt{g^2+u_*^2}+\alpha z_0+\delta W.
$$
The line expansion before YQ (16) bounds the RMS of $\Im(p_j^*w)$ by $u_*$. Decomposing $v_j$ along $a,p_j,\operatorname{ran}Q_j$ thus bounds the RMS of $v_j^*w$ by $v_*$. In (14) the two error terms estimated there by $cW+5dV$ can instead be bounded in sum by
$$
dW+2\delta v_*+dV+
2\alpha\left(\frac{J}{2b}+\delta V+\alpha W\right).
$$
Indeed they come from $Q_j(B_j+I)w$ and $Q_j Z(B_j+I)a$. Write $B_j+I=2v_jv_j^*+\mathcal E$, $\|\mathcal E\|\le d$, and use the same three-component decomposition. Here $\|Q_j Zp_j\|\le J/(2b)$ follows by applying YQ (7) directly to $b_j$: the numerator before division is at most $nL^3+2LH_0\le J$. Substitute this improved sum in (15), keeping the smaller bound three times. Then use (16) and (17) unchanged.

In (18) replace the constant $C_0$ by
$$
\frac{L^2+m^2+2(d+\alpha^2)L+2m(2m+\sqrt{4d+U^2})}{4}.
$$
Indeed $|a^*M_i a|\le d+\alpha^2$ by projector comparison, $\|QM_i a\|\le m$ and $\|QB_j a\|\le2m$. The parallelogram and four-sign average in YQ §6 are unchanged. Thus the necessary inequality is still
$$
\ell^2\le C_0+L^2/2+p+U_2/4+W^2 .
$$

## 5. Exact continuum check

Run `python3 -B -IS -W error chern.py` with Python 3.9 or newer. Fractions are exact. With $S=10^{10}$, `lo(x)` is $\lfloor\sqrt{\lfloor S^2x\rfloor}\rfloor/S$, `hi` adds $1/S$, and `up` rounds nonnegative quantities upward on this grid. The rounded $\tau$ is fixed even in the definitions of $T,D$. Bounds on $m,\alpha,f,\delta,c$ round up, $b$ down.

`box(a,r,s,D)` covers the closed rectangle $[a,r]\times[s,D]$. The endpoint choices follow YQ §7: use the lower $T$ in $K$, the upper $R$ in losses, the lower $R$ in the subtracted part of (9), lower $k,b$ in denominators and lower $I_0$ in (13). All new corner error terms are nonnegative upper bounds. For the signed term $TC$ in (17) the lesser endpoint product is used with the lower $C$. Each of seven passes takes minima with previously valid bounds; no convergence assumption is needed. Negative upper squared sine in (9) or positive lower energy slack excludes a box. Otherwise split both dimensions, failing if unresolved at depth 13.

The run covers area $1/4$ in **1,387** terminal boxes, maximum depth **8**, with energy slack at least $15569/10^{10}$ on energy exclusions. A second partition starting from a $3\times3$ grid, bisecting a longest side and using $S=10^8$, also covered $1/4$ (905 leaves). As a negative control the same scalar formulas at $E=0.0041$, $R=0.09,D=0.06$ leave negative slack. This only tests the relaxation, not existence. The target exclusion is dimension independent and does not decide whether additional orbitals beat the two-orbital benchmark.
