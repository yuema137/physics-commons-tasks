# Sparse recurrence for an eclipsed lattice and a smooth family with vanishing natural entropy

English translation. Line references are to [the controlling Chinese text](original-zh.txt). See [sources](SOURCES.md) for the cited results.

## 0. Collision conventions and statements (L2–21)

Work outside finitely many disjoint positively curved C³ scatterers on a flat two-torus, with specular reflection. Finite horizon means every trajectory eventually has a transverse collision. Use arclength and the outgoing angle φ from the outward normal. A tangency counts once and does not change the direction. Let s₀(n,φ₀) be the maximum fraction with |φ|>φ₀ among **all** blocks of n consecutive collisions, including singular orbits. Let ρ be its infimum over n≥1 and 0<φ₀<π/2. Write N(n) for the number of connected open cells after deleting tangencies at times 0 through n. By Baladi–Demers (BD), Definition 2.1 and Theorem 2.3, h* = lim log N(n)/n. Logs are natural, per collision, not per unit flow time. The question is whether h* > ρ log 2 for every table; strictness is equivalent to having an actual witnessing block length and cutoff.

**Theorem 1.** On the square torus of side 90, take disks with lifted centers exactly Λ = ℤ(10,0)+ℤ(5,9) and common radius 9/2<R<5. For each R there exists a cutoff φ₀ depending on R with

    h* ≥ log(4181)/18 > (2/3) log 2 ≥ s₀(3,φ₀) log 2.

At R=47/10 alone we additionally prove h* ≥ log 2. Neither a common cutoff nor exclusion of the words not used in the construction is asserted.

**Theorem 2.** For the same noncircular C∞ family throughout §5, 0<ε<1/10, the horizon has a common upper bound and

    1/2 ≤ ρ < 1,       h* ≥ log 2 > ρ log 2,       h_SRB = O(ε^(1/3)).

Thus h_SRB < ρ log 2 < h* for sufficiently small ε. Take collision entropy limits on each fixed table before sending ε to zero. The lower frequency bound does not establish threshold crossing. The limiting polygons are not admissible tables.

## 1. From finite words to open cells (L23–31)

Construct n+1 boundary points in the lift with the prescribed obstacle labels. Require each open leg to avoid all closed bodies, directions toward neighbors to have strictly positive outward normal component at both ends, and reflection at interior vertices. Start along the first leg and reflect at the last point; no subsequent hit is required. Removing small endpoint neighborhoods leaves compact segments at positive distance from the closed obstacles by local finiteness. Near the endpoints smooth defining functions and strict transversality preserve departure and first arrival under small perturbations. Hit times vary continuously by the implicit function theorem, and reflection is continuous. Finitely many restrictions of the initial neighborhood give a nonempty open set realizing the word. On each open cell every iterate through n is continuous, so the discrete obstacle component at each time is constant. The three labels are distinct on the corresponding torus. Choosing one cell per word is therefore injective; lifts are not counted separately. Neither uniform neighborhood size nor branching of any given parent cell is needed.

## 2. The lattice, all lifts and grazing (L33–50)

Since 90e₁=9(10,0) and 90e₂=10(5,9)−5(10,0), the covolume 90 gives 90 disks in the quotient, with precisely the stated lifts. For nonzero (10a+5b,9b), the cases b=0, |b|=1 and |b|≥2 give lengths at least 10, √106 and 18 respectively. The gap is at least 10−2R. Complete a primitive lattice vector v to a basis by Bézout. Rows parallel to v have spacing 90/|v|≤9. A parallel line is within 4.5<R of a row with infinitely many centers ahead, so the ray enters an open disk. Other directions are forward dense modulo Λ. Strict entry is open in initial point and direction; compactness modulo Λ gives a finite subcover and a uniform flight bound for this table. At R=4.5 the line y=4.5 grazes indefinitely; at R=5 disks touch.

Every two-disk convex hull meets a third disk in its interior: a nonprimitive difference has an intermediate center; for a primitive difference translate a center on the next row along the row until its foot lies on the center segment, at distance ≤9<2R. Whole-disk no-eclipse coding cannot be invoked directly.

Three successive grazings would keep the same velocity v. The centers differ from the contact points by only two possible offsets, ±R times a fixed unit normal. Two same-side hits at a and a+D give Dv∈Λ. Translate a strict disk entry at t and its center together by −floor((t−a)/D)Dv. This gives strict entry in [a,a+D), impossible. Lattice translation suffices, not torus periodicity; extra intermediate tangencies do not matter. If every cutoff allowed three consecutive near-grazings, take cutoffs increasing to π/2 and fix the first center by translation. Both leg lengths are bounded above and away from zero; only finitely many other centers are possible. Pass to fixed centers and convergent points and velocities. Deflections vanish, and avoidance of open disks is closed along each affinely parametrized leg. The resulting same-direction triple tangency is impossible. This gives the required table-specific cutoff.

## 3. Arc windows throughout the open radius interval (L52–106)

Take A=(0,0), B=(10,0), H=(5,9). Use any finite word with adjacent labels distinct and no XYXY. An interior visit is a return if its neighbors coincide, a turn otherwise. Returns cannot be consecutive. Scale lengths by R. The short edge AB and long edges AH,BH have center distances ℓ=10/R and √106/R with lower bounds L=2 and 2.05912 respectively. Write [p]=2 arctan p. The base and apex angles are α=[9/(√106+5)] and β=[5/9]. Set

    U=[.185], V=[.174], W=[.165], S=α−V, M=α−U, J=β−W<M.

Measure the radius angle inward from the ray to the neighboring center. Base turns use [U,S] from the short edge, equivalently [V,M] from the long edge; apex turns use [W,J] from either edge. Fix the endpoints inside the respective turn windows. A return has upper endpoint S on short edges and M on long ones. For the lower endpoint take the opposite turn's (or endpoint's) minimum angle P: U on short edges, V opposite a base on long edges, W opposite the apex. Initially take

    a_P(ℓ)=atan(sin P/(ℓ−cos P)).

Finally subtract a common small δ>0 from its tangent before taking atan. Finite decimals here and below are exact rationals.

### 3.1 Visibility (L65–77)

Use the edge as horizontal axis and the inward direction as vertical. For end angles a,b the chord deviation is

    D(a,b)=atan((sin b−sin a)/(ℓ−cos a−cos b)).

The denominator is positive. The reverse chord dotted with the outward radius at arrival gives ℓ cos b−1−cos(a+b); interchange angles at departure. This is also the numerator of ∂D/∂b over squared chord length. First set δ=0. Since ℓ cos P>1, a_P increases with P; a_U<U and a_V≤atan(.303)<W. The angle bounds are thus a_U to S or a_W to M. The margin increases with a. At the smallest a it is strictly concave in b:

    (ℓ−cos a) cos b + sin a sin b − 1.

At b=a it equals cos a(ℓ−2 cos a)>0. At ℓ=L bound a below by [.163] or [.141], and bound S,M above using 9/15.29563 for the upper bound on tan(α/2). The lower angles lie below a_P(L); the same concavity on the enlarged interval gives right-end margins >.0004 and >.018 respectively (`visibility`). As ℓ increases,

    tan a_P(L)−tan a_P(ℓ)=sin P(ℓ−L)/((L−cos P)(ℓ−cos P))≤.36(ℓ−L).

Both atan and cos are 1-Lipschitz, while ℓ cos b grows at rate >.36 up to the true upper endpoint. Strict positivity persists. Thus D strictly increases in b, and the endpoint tangent planes rule out self-obstruction.

### 3.2 One-sided variations (L79–91)

At a turn's lower endpoint P the other edge angle is γ−P for vertex angle γ. Neighbor directions from the first edge are D(P,b) and γ−D(γ−P,b′). Both deviations from the radius lie strictly between −π/2 and π/2. By sum-to-product their sine sum has the sign of their sum. The increasing-angle length derivative is minus the radius times the sine sum. It suffices that

    γ−2P > −D(P,b)+D(γ−P,b′).

Since b≥a_P(ℓ), the first term is ≤D(a_P(ℓ),P)=a_P(ℓ)≤a_P(L), by tangent substitution. For a base turn the other term is ≤0; at the apex it is ≤D(J,upper bound on M;L) by monotonicity and growth of the denominator with ℓ for nonnegative numerator. Using a lower bound on α and tangent addition, `turning` verifies for all three cases that the difference **of tangents**, not angles, exceeds .008. The sum denominator is positive and both angles are in the first quadrant. Swap edges at the upper turn endpoint.

At an upper return endpoint both D values are nonpositive and decreasing the angle decreases length. All strict bounds above have positive slack on the finitely many closed window types for a fixed table. Choose δ small enough to preserve them and keep lower angles positive. At a lowered return endpoint a,

    sin(a+P)−ℓ sin a = cos a(ℓ−cos P)δ ≥ cos a δ > 0,

equivalently D(a,P)>a. Both neighbors have angle ≥P, so increasing the angle decreases length. The choice of δ depends on the table, not word length.

### 3.3 Clearance and counting (L93–106)

All endpoints lie in the triangle by their angles and minimum altitude 90/√106>5. On AB, y≤5 sin[.38]<4, avoiding H. On AH the A endpoint has angle at least U from AB, so 10−x+y/2≥10−5(cos U−sin U/2)>6. At H the angle from HA is ≤M<[.37]; positive rightward deviation from downward vertical is at most [.37]−β/2, whose sine is (9 sin[.37]−5 cos[.37])/√106<1/4. Thus x≤6.25 and y≥4 there. Throughout the leg 10−x+y/2≥5.75>5√(5/4), avoiding B. Reflect for BH. Other centers on rows y=0 and y=9 have horizontal separations at least 10 and 5 respectively; other rows have vertical separation ≥9, all greater than R.

Minimize the open sum of consecutive distances on the product of closed arcs. By §3.2 no interior index lies at an arc endpoint. Tangential stationarity and strictly positive normal components give specular reflection: tangential components cancel and unit lengths give equal normal components. Sections 3.1, 3.3 and 1 now give distinct cells. Starting with AB, encode returns by 1 and turns by 0; each bit determines the next label. There are 4181 binary strings of length 17 without consecutive ones (initial counts 1,2 and the two-term additive recurrence). Append 0 to each and concatenate k blocks freely. This gives 18k+2 labels and N(18k+1)≥4181^k. Use the BD limit, 4181>2^12 and the cutoff of §2 on the same table. No union with earlier endpoint windows is needed.

## 4. Strengthening only at R=4.7 (L108–130)

For any finite word with adjacent labels distinct, minimize open polygonal length on independent copies of the closed solid disks. At P the sum g of unit directions to neighbors (one at an endpoint) satisfies g·(Z−P)≤0 throughout its disk. Thus g=m(P−O) for center O and 0≤m≤2/R, with m=0 in the interior. Hence P is a convex combination of neighbors weighted by reciprocal leg lengths and O weighted by m. If a linear functional exceeded its maximum over the centers, a maximizing point would have m=0 and both neighbors maximizing. Propagate to an endpoint for a contradiction. All points lie in the triangle.

Write individual occurrences as A:(x,y), B:(b,c), H:(u,w). Lengths are in [.6,√106]. We have y,c≤9R/√106<4.2, x≤4.7, b≥5.3, w≥4.3, u≥5(1−R/√106)>2.71, and 13u+7w≥128(1−R/√106)>69.42, also with reflected coordinates. From H the leftward displacement per unit inward direction is at most 5/√106; the maximal decrease for (13,7) occurs along HA since the negative gradient lies outside the sector on the left. H cannot lie on a segment between base points. Equal neighbor labels exclude m=0 by convexity and disjointness. Only A on BH or its mirror remains.

At B let z be a neighbor height, d the leg length and v≥−5c/3 the other unit vertical component (zero if absent). Then (z−c)/d+v=mc. Adjacency to H forces c>3/40, since otherwise (4.3−.075)/11>(20/47+5/3).075. If A lies on BH and c>3/40, both B and H satisfy 13X+7Y>69.42>R√218, excluding the A disk throughout. If c≤3/40, B has only A neighbors and hence m>0. It is on the circle and b≤5.31. Both ends of BH satisfy X+.61Y≥5.3, forcing y>.95. The vertical component from B toward A is at least .875/√(5.31²+.875²)>.16>(20/47+5/3)c, a contradiction.

Thus m>0 everywhere. At interior points the two unit directions e,f satisfy e·g=f·g=|g|²/2>0, giving transverse reflection; endpoints are normal. AB legs stay below 4.2. Actual BH legs have the projection clearance just proved for c>3/40; reflect for AH. Other lifts are as in §3.3. Section 1 applies to all adjacent-distinct words; fixing the first label gives N(n)≥2^n.

## 5. Three quantities on one noncircular family (L132–187)

On the square torus of side 1000 use local coordinates. Center two large bodies at B=(0,500), C=(500,0) and three small ones at (±20,0),(0,h). Start with regular hexadecagons symmetric about both axes with horizontal and vertical sides. **L134:** 360, 150 and 1 (each small body) are the original polygon inradii; the corresponding disks are conservative inner inclusions for the smoothed bodies, not claimed exact smooth inradii.

Convolve the centered support function f with a nonnegative even smooth probability kernel supported in |θ|<ε and add ε to obtain fε. Set h to the small body's fε(−π/2). Then

    r = fε + fε″ = ε + Σ side length × kernel(θ−side normal angle).

Indeed f″+f vanishes on vertex pieces and derivative jumps equal side lengths. The derivative of fε n+fε′ n′ is r n′, giving smooth positive curvature. **L139:** outside the union of the shifted kernel supports r=ε; somewhere r>ε. Hence r is nonconstant on the whole circle. Each body contains its original incircle and has outer radius at most the polygon inradius times sec(π/16) plus ε, hence <370,154,2 respectively. Unlike large centers are ≥500√2 apart, like nonzero translates ≥1000 apart, small centers ≥480 from large ones and ≥20 from one another. Thus the bodies are disjoint.

For nonaxial rational directions the B row spacing is ≤1000/√2<720. On the axes the two row types alternate at spacing 500<510. Irrational directions are forward dense. The fixed inner disks and §2 compactness give a common flight bound T₀. A normal orbit goes back and forth between the facing horizontal endpoints of the left and right small bodies, touching the middle body's bottom at the origin once each way. Nothing else reaches the segment. Averaging over the four starting phases gives maximal near-grazing fraction ≥1/2 for every block length. Carrand, Proposition 5.4 and Lemma 5.5, give ρ<1 on the same table. We do not presume this orbit is extremal.

### 5.1 All lifts and the cell bound (L148–167)

Use enclosing disks at A=(20,0), B,C of radii 2,370,154. On a disk of radius r a linear form ax+by varies from its center value by at most r√(a²+b²). For x+2y, 2x+y, x−y, 4y−x and 4x−y use norm bounds 9/4, 9/4, 3/2, 17/4 and 17/4. All three disks lie in the convex region

    −370≤x≤654, −154≤y≤870, x+2y>10, 2x+y<1500, x−y<900.

For the last three constraints the respective lower or upper bounds in A,B,C order are (15.5,167.5,153.5), (44.5,1332.5,1346.5), (23,55,731). Separate A on the low side of x+2y=100; B on the high side of 4y−x=300 (B≥427.5, others ≤154.5); C on the high side of 4x−y=1200 (C≥1345.5, others ≤1072.5). Each pair's convex hull avoids the third.

In translation units of 1000 expand the coordinate rectangle by the respective radius. For B only i=0,1 and j=−1,0 remain. The other centers (0,−500),(1000,500),(1000,−500) give respectively x+2y≤−167.5, 2x+y≥1667.5, x−y≥945. For C only i=−1,0 and j=0,1 remain. At (−500,0),(500,1000),(−500,1000) use respectively x+2y≤−153.5, 2x+y≥1653.5, y−x≥1269>1240. Nonzero translates of the small bodies miss the rectangle; the two unused small bodies in this cell have x+2y≤4+2√5<10.

Minimize the open chain over solid bodies as in §4. At each visit the separating normal toward the other two has positive dot product with every neighbor direction, so g≠0. One-sided variation makes g a positive outward normal. The unit-vector identity gives transverse reflection and rules out endpoint self-obstruction. Section 1 yields N(n)≥2^n, hence h*≥log 2.

### 5.2 Natural entropy (L169–187)

Only here restrict to the nonsingular full-measure set. For total perimeter P use dμ=cosφ ds dφ/(2P), flight time τ, curvature κ and K=2κ/cosφ. Flight maps transverse Jacobi data to (J+τJ′,J′). With consistent transverse signs reflection adds 2κ ds=KJ to the directional variation. The outgoing unstable slope B=J′/J satisfies

    B∘T=B/(1+τB)+K∘T,       K≤B≤K+1/τ_min.

Propagate nonnegative slopes from the past. The first image has width ≤1/τ_min; subsequent derivatives are ≤(1+2κ_min τ_min)^(−2), giving a unique limiting line with transverse expansion ≥1+2κ_min τ_min. Normalizing J=1 gives |ds|=1/cosφ and |dφ|≤B+κ/cosφ. The phase-space vector norm lies between 1 and a table-dependent constant divided by cosφ. Its log is integrable, so the logarithmic expansion differs from the usual log unstable Jacobian by an integrable coboundary. BD (2.3) and invariance give h_SRB=E log(1+τB). No family-uniform curvature assumption is made.

Set B′=B∘T, K′=K∘T. For t>0,

    (1+τB)(t²+B′) ≤ (t²+B)(1+τt²)(1+K′/t²).

After multiplication by t² the right minus left is τt⁶+BK′+τt⁴K′. Integrate logs, cancel stationary terms and use log(1+u)≤u and log(1+v²)≤2v for nonnegative arguments. Then

    h_SRB ≤ t²T₀ + 2A/t,     A=E√K=(∫√cosφ dφ)/(√2 P) · ∫√κ ds.

Integrability on each table follows from the cosine density and the bound on B. Taking t=(A/T₀)^(1/3) gives 3T₀^(1/3)A^(2/3). Perimeter equals the original perimeter plus 2πε per body, uniformly bounded above and away from zero. On each body ∫√κ ds=∫√r dθ. The support union has length ≤32ε; Cauchy–Schwarz bounds its contribution by √(32ε P), and the remainder is ≤2π√ε. Thus A=O(√ε), as required.

## 6. Scope (L189–205)

The [source comparison](SOURCES.md) is part of this translation. Neither family settles the arbitrary-table question. No priority, optimality, counterexample or general strict entropy gap is claimed. No forbidden-word result is used. Geometry, compactness, integration and the cited literature remain essential paper arguments; see the [verification boundaries](README.md).
