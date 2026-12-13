# What unrestricted finite circular holes permit

This note was added during red-team review. It is a scope clarification,
not a computation of the optimum.

## Continuity in aperture area

For equal-area measurable transmitting regions A,B with |A|=|B|=S=pi/4,
write delta=|A symmetric_difference B|. Since the pupil phase has unit
modulus on real pupil coordinates,

    |F_A(q)-F_B(q)| <= delta,
    |F_A(q)|, |F_B(q)| <= S.

For the fixed target disk |q|<=2,

    |E(A)-E(B)|
      <= (pi*4)*(2*S*delta)/(4*pi²*S)
       = 2*delta/pi.

Thus arbitrarily fine aperture changes in area cannot create an uncontrolled
change of the stated objective, even though the number of holes can grow.

## Density of finite disks at exactly the required area

Let B be any measurable subset of the unit pupil with area S. For arbitrarily
small eta>0 choose an open set O inside the open unit pupil, containing B up
to a null set, with S<|O|<S+eta. Lebesgue outer regularity gives the upper
approximation; a small open enlargement can make the first inequality strict
if necessary, since S<pi. Removing the unit-pupil boundary loses no area.

The closed balls contained in O form a Vitali cover of O. The Vitali covering
theorem supplies countably many disjoint balls whose total area is |O|.
Since |O|>S, finitely many of these have total area at least S. Take the
first such finite prefix, and reduce the final disk radius to make the
total area exactly S (omit a zero-area final disk if needed). The resulting
finite disjoint-disk union A is contained in O and has area S. Therefore

    |A outside B| < eta,
    |A symmetric_difference B| < 2*eta.

Combining this with the objective continuity bound shows that the supremum
over the task's **arbitrary finite real-coordinate disk unions** equals the
supremum over **all measurable binary transmitting regions** of area pi/4
in the unit pupil.

This is a measure-approximation argument using real radii. It neither proves
an optimizer exists in the finite-disk class nor computes a best finite arrangement. It also does not allow arbitrary
complex transmission or a phase-correcting mask.

For the standard covering theorem used above, see Mattila, covering and
differentiation, Theorem 2.2 (the almost-everywhere Vitali covering theorem):
https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/0/26656/files/2020/09/Vitali-Covering.pdf
The density/continuity application here is the preparation agent's argument,
not a claim that this source studies the optical problem.

## Consequences for formulation and novelty

Allowing unlimited hole count and arbitrarily small radii makes this a
general binary pupil-shape concentration problem at the level of its
supremum. Many small circular holes can approximate annular or other
extended transmitting regions. Circular holes alone do not establish a new
global-optimality problem distinct from the broader binary-mask literature.

This freedom is retained because it is part of the proposer's agreed
mathematical scope. A manufacturing-oriented problem would need explicit
minimum radius/separation or a maximum count; adding those would create a
different optimization problem. No such restriction is silently introduced.
