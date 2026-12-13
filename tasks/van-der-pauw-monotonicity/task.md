# Does enlarging a circular hole always decrease the van der Pauw response?

Take a thin circular conducting sheet and cut a circular hole out of its centre.
The remaining material is an annulus, a flat ring. Four small electrical contacts
sit on its outer edge. As the hole grows, current must travel through a narrower
ring. How does a quantity formed from two edge-voltage measurements change?

The outer radius is our unit of length, so the outer circle has radius 1 and
the hole has radius a, with 0<a<1. The material has the same conductivity sigma
in every direction and at every point, and the same thickness d throughout.
Its sheet resistance is Rs=1/(sigma*d), measured in ohms. No magnetic field is
applied. Treat the contacts as ideal points. Current can enter or leave through
them; no current passes through any other part of the outer edge or hole boundary.

Label the contacts 0,1,2,3 in counter-clockwise order and perform two measurements:

1. Send current I_01 into contact 0 and out of contact 1. Measure the voltage
   V3-V2 between contacts 3 and 2. Set R1=(V3-V2)/I_01.
2. Send current I_12 into contact 1 and out of contact 2. Measure V0-V3.
   Set R2=(V0-V3)/I_12.

Each R is a four-terminal resistance: two contacts carry the imposed current,
and the other two measure the voltage. This label and sign convention makes
both R1 and R2 positive. More generally R_ij,kl=(V_l-V_k)/I_ij, so
R1=R_01,23 and R2=R_12,30. Combine the two measurements into the dimensionless
van der Pauw response

    F(a) = exp(-pi R_01,23/Rs) + exp(-pi R_12,30/Rs).

For a disk without a hole, the classical van der Pauw relation gives F=1.
Now keep the outer circle, contact positions, conductivity and thickness fixed,
and increase only the central hole radius. Is F always nonincreasing? Precisely,
does every placement of four distinct outer-edge contacts satisfy

    0 < a1 < a2 < 1  implies  F(a2) <= F(a1).

Here nonincreasing allows equality. Prove the statement for every allowed
placement and every pair of radii, or refute it with one placement and two
radii for which F(a2)>F(a1). A refutation must use the same contact positions
at both radii.

The question asks whether this electrical response consistently moves in one
direction as a central hole grows. It concerns a fixed material and outer boundary;
it does not require fitting experimental data. The two measured resistances
depend on how current spreads through the whole sheet, so their combined
response needs its own analysis.

This is the monotonicity question posed in Ausserlechner (2022), Figure 9 and
the concluding section. The already-proved upper/lower envelopes of F are
different results.

## Exact response used by both checking routes

To specify an arrangement, rotate the sheet so contact 0 has angle zero.
Write the other positions in turns: a full circle is one turn, and one quarter
turn is 90 degrees. Thus their angles are 2*pi*u1, 2*pi*u2, 2*pi*u3, where
0<u1<u2<u3<1. Equal spacing corresponds to u1=1/4, u2=1/2, u3=3/4;
equal spacing is an example, not a requirement.

The following explicit formula calculates F for any allowed arrangement.
Define, for 0<t<1,

    G(a,t) = sin(pi*t) product_{n=1}^infinity
             [1 - 2*a^(2*n)*cos(2*pi*t)/(1+a^(4*n))].

Then the annular Neumann conduction solution gives

    F(a) = [G(a,u3)*G(a,u2-u1) + G(a,u1)*G(a,u3-u2)]
           / [G(a,u2)*G(a,u3-u1)].

The products converge to positive numbers for the stated domain. The derivation
and its connection to the two trans-resistances are in docs/verification.md.
The shape, material, contact and current conventions above are part of the problem.

## Counterexample submission

Write counterexample.json in your submission directory:

```json
{
  "schema": 1,
  "contacts_turns": ["1/4", "1/2", "3/4"],
  "hole_radii": ["1/4", "1/2"],
  "precision_bits": 256,
  "max_terms": 4096
}
```

For the displayed arrangement, F decreases between these radii, so these data
will be rejected as a counterexample. Supply angles and two radii for which
you believe F increases. Values are exact rational strings: fractions or
finite decimal strings. Contact 0 is fixed at zero; rotations lose no generality.
Both controls in examples/ are expected to return not_a_counterexample.

Run:

```sh
python3 verifier/check.py /path/to/submission
```

The checker calculates both responses, including bounds on rounding and on the
omitted factors of the infinite product. For example, a reported interval
[0.777,0.778] means the exact F lies between those two values. It accepts a
counterexample only when its entire interval for F(a2)-F(a1) is above zero.
It outputs exact rational bounds for both responses and their difference;
there are no performance levels or score bands.

precision_bits may be 96–2048, and max_terms may be 1–20000; omitted values are
256 and 4096. Rational numerator and denominator sizes are at most 4096 bits,
each token at most 1250 characters, and the input file at most 16384 bytes.
These are limits of the certificate interface. An unresolved tail or overlapping
response bounds returns inconclusive; it does not establish monotonicity or
disprove the candidate. All mathematical radii strictly between zero and one
are allowed; demanding cases may require a more capable certificate format.
The rational format and precision/work limits bound computation, not the physical
domain. A strict real counterexample has a rational approximation that remains
strict, since the response is continuous away from colliding contacts and the
two radius endpoints. The universal proof statement includes all real contacts
and radii, without these numerical interface caps.

## Proof submission

Write Solution.lean containing a theorem named submittedProof of type
VanDerPauw.Monotonicity, importing the frozen proof/Challenge.lean. That file
defines the same G by the real infinite product and quantifies over all real
contact angles and all 0<a1<a2<1. It contains no assumed monotonicity lemma.

Use the pinned Lean/Mathlib environment described in README.md, then run:

```sh
python3 verifier/check_proof.py /path/to/submission
```

Lean is a proof assistant: it checks that each inference follows from the
definitions and earlier proved results. The checker checks a theorem with
exactly the question's quantifiers and then independently replays the proof
with leanchecker. Only propext, Classical.choice and Quot.sound are
permitted foundational axioms. A proof with sorry, an additional axiom, or a
different theorem does not pass. The included template is deliberately unfinished.
Helper lemmas and additional imports from the pinned library are allowed;
README.md explains how to prepare their compiled modules before offline checking.

## Try the submission interface

Run `python3 trials/run_trials.py` for three numerical trial submissions, or
add `--with-proofs` in the prepared Lean environment. The trials record each
public command, its expected result, the actual checker output and elapsed time.
Known monotone examples test numerical evaluation and rejection. They do not
test acceptance of a new counterexample. A complete accepted proof or a positive
counterexample would itself solve the research problem; neither is supplied.

## Sources

- U. Ausserlechner, *Simple Proofs of Upper and Lower Envelopes of Van Der Pauw's
  Equation for Hall-Plates with an Insulated Hole and Four Peripheral
  Point-Contacts*, J. Appl. Math. Phys. 10 (2022), 960–999,
  https://doi.org/10.4236/jamp.2022.103066.
- K. Szymański, J. L. Cieśliński and K. Łapiński, *Van der Pauw method on a sample
  with an isolated hole*, Phys. Lett. A 377 (2013), 651–654,
  https://arxiv.org/abs/1301.1625, especially equations (5)–(7).
- H. Miyoshi, D. Crowdy and R. Nelson, *The Prime Function, the Fay Trisecant
  Identity, and the van der Pauw Method*, Comput. Methods Funct. Theory 21
  (2021), 707–736, https://doi.org/10.1007/s40315-021-00409-1.
