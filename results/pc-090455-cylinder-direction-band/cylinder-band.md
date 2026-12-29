# Flattening tangent lines with nearly coplanar directions

**Partial result for [PC-90455](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90455).**
Use the [problem's normalization](https://github.com/OpenRSI-Foundation/physics-commons/issues/3599):
the lines are $p_i+\mathbb R v_i$, with perpendicular unit vectors $p_i,v_i$.
Write $d$ for the minimum line distance. The physical cylinder radius is
$d/(2-d)$ at contact. Insertion at the eight-ring radius requires
$d\ge 2\sin(22.5^\circ)$.

**Theorem.** For nine lines, if some unit vector $z$ satisfies
$|v_i\cdot z|\le 3/100$ for all $i$, then $d<0.7653$.
In particular every successful insertion must escape **every** such band.
For exactly coplanar directions the sharp maximum is $2\sin(20^\circ)$,
and equality requires the parallel regular nine-ring.

The band is on directions, not on points of contact. It allows arbitrary
azimuths, including nine distinct directions spaced by $20^\circ$ modulo
$180^\circ$. The [five-axis obstruction](https://github.com/OpenRSI-Foundation/physics-commons/issues/4030)
requires five directions within inclination sine $0.000005$ of one axis
(or six within $0.0045$); neither concentration is required here.
The [global bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/4093)
$R_9<0.647$ does not reach the eight-ring radius. We cross that threshold
only in the indicated class, not for unrestricted directions. Thus
[Matić, Radoičić and Spomer, Conjecture 13.1](https://arxiv.org/abs/2610.13972v2)
remains open.

## Coordinates and a consistent choice of signs

Take $z$ vertical. Write $v_i=c_i u_i+s_i z$, where $u_i$ is horizontal
unit, $s_i=\sin\beta_i$, $c_i=\cos\beta_i>0$, $|\beta_i|<90^\circ$.
In the normal plane use the orthonormal frame
$$
m_i=z\times u_i,\qquad b_i=c_i z-s_i u_i,\qquad
p_i=x_i m_i+y_i b_i.
$$
Reversing the direction reverses $m_i,x_i$ but preserves $b_i,y_i$.
Thus the latitude $\lambda_i=\arcsin y_i$ in $[-90^\circ,90^\circ]$
is intrinsic even before choosing signs. Our flattened points will be
$q_i=(x_i,y_i)$ on one unit circle.

Assume $d\ge0.7653$ and put $h=0.03$. Let $\alpha$ be the acute or
right projective angle between $u_i,u_j$. For $\alpha>0$ take a unit
common normal $n$ to the two lines. Its horizontal component $w$ satisfies
$$
|w\cdot u_k|\le h/\sqrt{1-h^2}\quad(k=i,j),\qquad
|w|\le h/(\sqrt{1-h^2}\sin(\alpha/2)).
$$
Indeed the sum of squares of the two projections is at least
$(1-\cos\alpha)|w|^2$ by diagonalizing along the bisectors.
If $|\lambda_i-\lambda_j|\le A$, projection of the feet gives
$$
0.7653\le |n\cdot(p_i-p_j)|
\le 2\sin(A/2)+0.00046+0.06004/\sin(\alpha/2).
$$
Here $|c_i y_i-c_j y_j|\le |y_i-y_j|+|c_i-c_j|$,
$1-\sqrt{1-h^2}<0.00046$, and the horizontal foot difference has
length at most two. Consequently
$$
A=37^\circ\ \Longrightarrow\ \alpha<55^\circ,\qquad
A=3^\circ\ \Longrightarrow\ \alpha<10^\circ .
$$
These conclusions also hold for $\alpha=0$.

Order by increasing latitude, breaking ties arbitrarily. Orient successive
horizontal vectors to make consecutive angles at most $90^\circ$.
For **every** interval of latitude span at most $37^\circ$ the oriented
endpoint angle is less than $55^\circ$: induct on the number of steps.
The first part and last step give an angle below $110^\circ$ by the triangle
inequality, ruling out the alternative above $125^\circ$.

For span at most $40^\circ$ the endpoint angle is at most $110^\circ$.
Indeed, if a sample splits the interval into two spans at most $37^\circ$,
this follows immediately. Otherwise all samples in it lie within
$3^\circ$ of one endpoint or the other. Across the single intervening
step use $90^\circ$, and on either side use less than $10^\circ$
(the preceding induction excludes the supplementary angle).

## Transfer to the circle

For such a pair let $\delta$ be the signed oriented azimuth difference,
$|\delta|\le110^\circ$. For nonparallel lines let $N=v_i\times v_j$.
The two coordinate vectors
$a_k=(N\cdot m_k,N\cdot b_k)/|N|$, $k=i,j$, are unit.
Their angular separation $\eta$ satisfies
$$
\tan(\eta/2)
=\left|\frac{s_i c_j+c_i s_j}{c_i+c_j}\tan(\delta/2)\right|
\le h\tan(55^\circ)<\tan(2.5^\circ).
$$
Indeed the first coordinates before division by $|N|$ are
$s_i c_j\cos\delta-c_i s_j$ and $s_i c_j-c_i s_j\cos\delta$;
the second are $c_j\sin\delta,c_i\sin\delta$. Divide the first-coordinate
difference by the second-coordinate sum and take absolute values
(the half-angle identity for two unit vectors). At $\delta=0$ the
vectors agree directly. The coefficient is bounded by $h$ by the
weighted triangle inequality.

Two of the nine $q_i$ have circular separation at most $40^\circ$.
Their latitude difference is no larger, since latitude on the circle is
$90^\circ$ minus angular distance to its north pole. For nonparallel
lines rotate $a_j$ onto $a_i$ by a planar rotation $U$ through $\eta$
in the appropriate sense. Then
$$
d\le |a_i\cdot q_i-a_j\cdot q_j|
\le |q_i-Uq_j|\le 2\sin((40^\circ+\eta)/2).
$$
For the numerical contradiction use the stronger
$\tan(\eta/2)<0.04285$, so the last expression is at most
$2(\sin20^\circ+0.04285\cos20^\circ)<0.7653$.
For parallel lines the oriented horizontal angle cannot be $180^\circ$,
so the frames coincide and their distance is just the chord, also too small.

For reproducibility, the projection right sides at $(A,\alpha)=(37,55)$
and $(3,10)$ in degrees are below $0.76510$ and $0.74170$.
All decimal comparisons follow with $3.1415926<\pi<3.1415927$,
using the alternating sine and cosine series through indices 5 and 6
(starting at 0) as lower and upper bounds on $[0,1]$ radians,
and monotonicity for endpoint substitution.

## Exact planar-direction optimum

When $s_i=0$ orient each parallel class consistently. Within each class
distances equal flattened chords; between classes they equal vertical
differences, no larger than those chords. Thus $d\le2\sin20^\circ$,
attained by the parallel regular ring. Equality forces a regular nonagon
on the flattened circle. Every adjacent chord joining different classes
must be vertical. No two edges of a regular nonagon are parallel, whereas
a cyclic sequence using more than one class has at least two transitions.
This proves uniqueness up to rigid motion and relabeling.
