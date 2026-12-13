# Response formula and certification

## Physical response

Put C0=0, C1=u1, C2=u2, C3=u3 in angular turns. The conducting region is
a<r<1. Solve Laplace's equation with unit current injected at C_i and removed
at C_j, and zero normal current elsewhere, including the inner boundary.
The additive potential constant cancels from any measured voltage.

The outer-boundary Fourier kernel for this Neumann problem is

    S_a(theta) = sum_{m>=1} [(1+a^(2m))/(1-a^(2m))] cos(m theta)/m.

It follows by separation of variables: the m-th radial harmonic satisfying
zero inner normal derivative is proportional to r^m+a^(2m) r^(-m).
Normalizing the outer normal flux supplies the factor 1/(1-a^(2m)).
The potential due to a current source at s and sink at k is

    V(theta)/(I Rs/pi) = S_a(theta-s)-S_a(theta-k).

This is equivalent to equation (6) of Ausserlechner (2022). Its termwise use at
distinct contacts is justified by splitting the disk Fourier logarithm from the
absolutely convergent a-dependent correction:

    S_a(theta) = -log(2 sin(|theta|/2))
                +2 sum_{m>=1} a^(2m) cos(m theta)/[m(1-a^(2m))].

The first term is interpreted periodically away from theta=0. Expanding the
logarithm in the positive product in task.md gives

    S_a(2*pi*t) = -log G(a,t) + C(a),

where C(a) is independent of t. Indeed,

    1-2 a^(2n) cos(theta)/(1+a^(4n))
      = (1-2 a^(2n) cos(theta)+a^(4n))/(1+a^(4n)),

and log(1-2z cos(theta)+z²)=-2 sum_{m>=1}z^m cos(m theta)/m.
The sums can be interchanged for 0<a<1 because of absolute convergence.
This is also equation (6) of Szymański et al. (2013), with cylinder height
parameter h=-2 log a and theta=2*pi*t. That paper uses successive gap labels
different from the contact coordinates used here; equations below fix signs
without relying on an OCR transcription of those labels.

Since G(a,t)=G(a,1-t), evaluating the two potential differences gives

    pi R_01,23/Rs = log[G(a,u2)G(a,u3-u1)/(G(a,u3)G(a,u2-u1))],
    pi R_12,30/Rs = log[G(a,u2)G(a,u3-u1)/(G(a,u1)G(a,u3-u2))].

Exponentiating their negatives proves the response formula in task.md. Thus
the checker evaluates the coherent electrical response, not a fitted surrogate.

## Infinite-product tail

Let q=a². The n-th product factor is 1+v_n(t), with

    |v_n(t)| <= 2q^n/(1+q^(2n)) <= 2q^n.

Every factor is strictly positive. After keeping N factors, set
B=2q^(N+1)/(1-q). If B<1, every omitted product lies in

    [1-B, 1/(1-B)].

For the lower bound use product(1-b_n)>=1-sum(b_n), and for the upper bound
expand product(1+b_n) and bound each elementary symmetric sum by B^k.
These inequalities hold for finite tails; absolute convergence gives the
infinite-tail bounds. They are uniform in contact angle. Products therefore
converge to nonzero positive values for all valid inputs.

The implementation multiplies the first N interval factors and then multiplies
by this tail interval. The same tail interval is used separately for each
factor; correlation is discarded, so the final enclosure can be wider but
cannot become unsound. Increasing precision tightens roundoff bounds and the
selected tail target. No numerical convergence observation is used as a tail
certificate.

## Rounding and elementary functions

Every interval endpoint is an integer multiple of 2^-p. Addition and subtraction
are exact on this grid; multiplication and division round their lower endpoint
down and upper endpoint up using integer floor/ceiling. Rational input conversion
is likewise directed. No binary64 operation contributes to an acceptance result.

Pi is enclosed by Machin's identity and alternating rational arctangent sums:
pi=16 atan(1/5)-4 atan(1/239). The first omitted term encloses each remainder.
Sine/cosine use Taylor polynomials and an absolute Lagrange bound on their
remainders. Cosine is reflected into [0,pi]; sine's argument is in [0,pi].
All polynomial arithmetic and remainder bounds use the directed intervals.

An accepted counterexample requires a lower bound strictly above zero. No epsilon
or solver residual is interpreted as a positive difference. Budget exhaustion is
reported as inconclusive.

## Lean route

Challenge.lean uses a real infinite product with the same factors and the same
response. The quantified domain ensures the positive convergent physical branch.
No PDE axiom, numerical approximation or conjectured lemma is imported. The
analytic connection to the conduction problem is the derivation above, reviewed
separately from the kernel proof of the explicit mathematical statement.

The accepted theorem's dependency audit allows only Lean/Mathlib's conventional
foundational axioms propext, Classical.choice, Quot.sound. The checker compiles
an owned wrapper with the frozen target type and uses leanchecker on Challenge,
Solution and Audit. The infrastructure self-test proves only reflexivity of
the defined response; it is not a solution of the monotonicity problem.
