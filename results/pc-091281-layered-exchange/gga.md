# A layered rank-one counterexample for PBEsol exchange

The answer to [the Hessian question](https://openrsi.foundation/openrsi-physics/commons/p/PC-091281/)
is **no**. We use the PBEsol exchange factor already discussed in
[Xiao Huang's proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/11280).
The external potential is smooth but not subject to any derivative or
amplitude budget. Fast layering lets the orbital variation pay the
harmonic-mean kinetic cost, whereas Hartree sees essentially the mean
density and exchange profits from the dense layers. A tiny fast ripple
puts even the interiors of those layers in the saturation regime.

All terminating decimals in the estimates below are rationals. We
give finite parameters; no limiting spectral assertion is required.

## Exchange and density

Use the question's constants and
\[
 F(s)=1+\kappa-\frac{\kappa}{1+w},\qquad w=\mu s^2/\kappa.
\]
This is smooth in \(s^2\), with the required value and slope in that
variable at zero, and \(1\le F\le1+\kappa\). Indeed
\[
 F'/s=2\mu/(1+w)^2,\qquad F''=2\mu(1-3w)/(1+w)^3 .
\]
Thus \(0\le F'/s\le2\mu,\ |F''|\le2\mu\), and
\(sF'=2\kappa w/(1+w)^2\le\kappa/2\).
For \(s^2|F''|\le\kappa\) use
\(2w|1-3w|\le(1+w)^3\): for \(w\le1/3\) bound the left by
\(2w\), and otherwise the difference is
\(1+w[(w-3/2)^2+11/4]\).

On the unit circle take the step function \(p_0\) equal to \(H=.23\)
on \([0,1/7)\) and \(H/37\) elsewhere. Convolve periodically with
the unit-integral bump proportional to
\(\exp(-1/(1-(t/\tau)^2))\) for \(|t|<\tau=10^{-12}\), zero
outside, and add \(10^{-10}\sin(2\pi t)\). Call the result \(p\).
Set
\[
 r=\int_0^1 p,\quad b=\left(\int_0^1 p^{-1}\right)^{-1},\quad
 L=(2/r)^{1/3},\quad k=2\pi/L,\quad n=10^{30},\quad
 \rho(x)=p(nx/L),
\]
where \(x\) is the first Cartesian coordinate; the other two are
passive. In particular \(\int_{\mathbb T_L^3}\rho=2\). We use
\[
 .006<\rho<.231,\quad .03818<r<.03819,\quad
 .00721<b<.00723,\quad 2.81<k^2<2.83,\quad 3<L<4.       \tag{1}
\]
Indeed \(r=H(1+6/37)/7\), and the unperturbed harmonic mean is
\(7H/223\). Outside the two transition strips of total length
\(4\tau\), the only change is the ripple. Hence the mean reciprocal
changes by at most \(10^{-10}/.006^2+4\tau/.006<.000003\).
The remaining inequalities follow by cubing with \(3.141<\pi<3.142\).
In particular (A1) holds and \(.5<k_F(\rho)<2\).

## Inverse construction and full gap

Take \(M=1\), \(\phi=\sqrt{\rho/2}\), \(\Gamma=|\phi\rangle\langle\phi|\)
and the real external potential
\[
 v=\frac{\Delta\phi}{2\phi}-v_H[\rho]-v_x[\rho].
\]
All terms are smooth: use periodic Poisson inversion for Hartree and
the smooth dependence on squared gradient at positive density for
exchange. The resulting Hamiltonian \(\mathcal H\) kills \(\phi\) and
obeys the ground-state identity
\[
 \langle\phi f,\mathcal H\phi f\rangle
       =\tfrac12\int\phi^2|\nabla f|^2 .
\]
This gives a simple bottom eigenvalue zero. Transverse nonconstant
Fourier sectors have energies at least \(k^2/2\) by separation.

For the longitudinal sector use the increasing coordinate
\[
 z(x)=\int_0^x b/\rho(t)\,dt,\qquad \ell=L/n .
\]
It advances by \(\ell\) per cell. Writing \(f(x)=g(z(x))\) gives
\(\int_0^L\rho|f'|^2dx=b\int_0^L|g'|^2dz\) and
\(\rho\,dx=W(z)\,dz\), with \(W=\rho(x(z))^2/b\) of cell mean \(r\).
For weighted-mean-zero \(g\), put \(G=g-L^{-1}\int_0^L g\).
Then
\[
 \int W|g|^2\le\int W|G|^2
 \le r(k^{-2}+4\ell/k)\int |g'|^2 .
\]
Indeed the primitive of \(W-r\) starting at zero resets at each cell
and is bounded by \(2r\ell\). Integrate by parts and use
\(\|G\|_2\le k^{-1}\|g'\|_2\). Thus the longitudinal gap is at least
\[
 \frac{bk^2}{2r(1+4k\ell)}>.26
\]
by (1). This proves (A2) for the whole three-dimensional operator
and exact Aufbau self-consistency.

## A smooth tangent

Put \(u(x)=\cos(kz(x))\), \(f_1=\phi u/2\) and
\(Q=|f_1\rangle\langle\phi|+|\phi\rangle\langle f_1|\).
The weighted mean of \(u\) vanishes by summing the \(n\) cell phases,
so this is a tangent with \(\delta\rho=\rho u\).
Use brackets for volume averages. Divide the displayed Hessian of
the question by the positive number \(L^3r/2\).

**Orbital term.** The ground-state identity gives
\[
 \frac{\langle\rho |u'|^2\rangle}{2r}
       =\frac{bk^2}{4r}<.135 .                            \tag{2}
\]

**Hartree term.** In normalized Fourier coefficients, \(\rho e^{ikz}\)
has indices \(1\bmod n\) in the first coordinate, by translation
through one cell. The conjugate has indices \(-1\bmod n\).
Thus each fundamental coefficient of \(\rho u\) has modulus at most
\(r/2\), and all other nonzero coefficients have index of absolute
value at least \(n-1\). By Parseval the normalized contribution of
\(2E_H[\rho u]\) is at most
\[
 \frac{8\pi}{rk^2}\left(\frac{r^2}{2}
                  +\frac{.231^2}{(n-1)^2}\right)<.172 .    \tag{3}
\]

**Exchange term.** Extend \(F\) evenly and put
\(s=\rho'/(2k_F\rho)\) with sign in this calculation. The exchange
kernel on \(\rho u\) contributes, after normalization,
\[
 -\frac{2C_x}{r}\left\langle \rho^{4/3}
 \left[\frac49(F-sF')u^2+
 F''\left(\frac{u'}{2k_F}-\frac{s u}{3}\right)^2\right]\right\rangle .
                                                               \tag{4}
\]
Indeed take the second derivative on the affine density path
\(\rho(1+t u)\); the signed argument becomes
\(s(1+tu)^{-1/3}+t(u'/(2k_F))(1+tu)^{-4/3}\).
The orbital term (2) has already accounted for the nonaffine part
of the projector path.

Exclude the transition strips and the set
\(|\cos(2\pi t)|<10^{-8}\) in the unit cell. Their combined fraction
is less than \(2\cdot10^{-8}\) by the arcsine formula. Elsewhere
\(|\rho'|\ge (n/L)2\pi\,10^{-18}\), hence \(|s|>10^6\).
There \(w>10^{11}\), so
\[
 F-sF'>1.803,\qquad s^2|F''|<10^{-9}
\]
by the rational formulas above. Everywhere \(F-sF'\ge1-\kappa/2>0\)
and \(|u'/(2k_F)|\le kb/(.006\cdot1)<3\).
Thus the absolute value of the second term in brackets in (4) is
less than \(10^{-8}\) off the excluded set, and at most
\(18(2\mu)+2\kappa/9<5\) everywhere. Its normalized cost is
less than \(.00001\), since \(2C_x/r<53\) and \(\rho^{4/3}<1\).

On the unexcluded high layer, of fraction greater than
\(1/7-2\cdot10^{-8}\), one has \(\rho>.22999\) and \(k_F>1.89\).
At each fixed cell phase the average of \(u^2\) over the \(n\)
copies is exactly \(1/2\), by the same translation identity.
Using \((4/9)C_x\rho^{4/3}=\rho k_F/(3\pi)\), the magnitude of
the nonpositive first contribution in (4) is at least
\[
 \frac{(1/7-2\cdot10^{-8})\,.22999\cdot1.89\cdot1.803}
      {3\cdot3.142\cdot .03819}>.310 .
\]
Discarding the remaining favorable contribution and adding (2)–(4)
gives
\[
 \frac{\mathcal Q_*(Q)}{L^3r/2}
 <.135+.172+.00001-.310<0 .
\]
The construction uses a smooth finite-frequency-scale density, not a
discontinuous fixed point. It does not require failure of the principal
ellipticity bound.
