# Can identical metronomes sustain more than five stable clusters?

Place identical pendulum clocks on a beam that can slide horizontally. A spring
pulls the beam back toward its resting position, and a damper resists its
motion. Each pendulum receives small pushes from its own drive, so it can keep
swinging despite friction. A swinging pendulum moves the beam; the moving beam
then affects every other pendulum.

Can these clocks settle into a repeating motion with **at least six different
groups**, without simply pairing every clock with an antiphase partner? Here a
group, or cluster, consists of clocks that have exactly the same angle,
angular velocity and drive state at every instant. For example, twelve clocks
with two clocks following each of six different histories would have six
clusters. A single clock can also form a cluster. Different groups may have
different amplitudes, waveforms and time offsets.

You may choose the number of clocks and the shared physical parameters. Find
one motion satisfying the conditions below and prove that nearby motions
approach it, or prove that no such motion is possible for any allowed choice.
No experimental measurements are required.

The motivation is the one-, three- and five-cluster motions and the even-N
antiphase-pair family studied by Czolczynski et al., *Physica A* 388 (2009),
5013–5023, [doi:10.1016/j.physa.2009.08.033](https://doi.org/10.1016/j.physa.2009.08.033).
We retain the full nonlinear mechanical equations and the memory-dependent
escapement. The harmonic approximation used to discuss cluster patterns is
not an assumption of this question.

## Mechanical model

For i=0,...,N−1, let x denote beam displacement and phi_i pendulum angle:

\[
 m\ell^2\ddot\phi_i+c_\phi\dot\phi_i+
 m\ell\ddot x\cos\phi_i+mg\ell\sin\phi_i=M_i,
\]
\[
 (M+Nm)\ddot x+\sum_i m\ell
 (\ddot\phi_i\cos\phi_i-\dot\phi_i^2\sin\phi_i)
 +c_x\dot x+k_x x=0.
\]

Choose any finite N≥2 and shared positive values of pendulum mass m, beam mass
M, length ell, gravity g, damping coefficients c_phi and c_x, spring stiffness
k_x and drive torque M_N. Choose an escapement angle 0<gamma<pi. All pendulums
have exactly these same parameters. These are the published model's physical
parameters, allowed to vary rather than fixed to one illustrative experiment.
Choose these values once for the whole motion; they remain fixed when testing
stability. There is no prescribed N, small-angle approximation or experimental dataset.

The drive is called an escapement. It alternates between waiting and pushing.
For an ordinary swing, the sequence is: wait on the negative side; start a
positive push when the pendulum crosses zero upward; stop that push at +gamma;
wait on the positive side; start a negative push when it crosses zero downward;
stop that push at −gamma. The drive must remember which part of this sequence
it has reached. Its four states are:

| Mode | Torque M_i | Allowed angular region | Next outward event |
|---|---:|---|---|
| wait positive | 0 | phi_i <= 0 | phi_i crosses 0 upward: push positive |
| push positive | +M_N | 0 <= phi_i <= gamma | phi_i crosses gamma upward: wait negative |
| wait negative | 0 | phi_i >= 0 | phi_i crosses 0 downward: push negative |
| push negative | -M_N | -gamma <= phi_i <= 0 | phi_i crosses -gamma downward: wait positive |

If a positive push turns back and crosses zero downward before reaching gamma,
the drive returns to waiting on the negative side. The negative case follows
the reflected rule. Positions and velocities do not jump when the drive
changes state, and several clocks may switch at the same instant.

A switch must cross its threshold with nonzero angular velocity. The periodic
motion must also avoid touching the boundary of its current drive state's
allowed angular region with zero velocity. For example, a positive push cannot
just reach +gamma at rest. The same numerical angle need not be a boundary
while the drive is in a different state. If the initial instant is itself a
switch, use the drive state just after it. For example, at an upward zero
crossing the positive push has already begun. The mathematical description
also requires switches not to accumulate infinitely within finite time, so the
motion remains defined for every later time.

The exact real-valued equations, admissible regions and reset rules are in
`lean/Definitions.lean`; `verifier/model.py` evaluates the Figure 9 parameter instance for numerical
exploration. The general physical-parameter equations are in the `General`
namespace of the Lean file. The memory state is important: torque
cannot in general be determined from the sign of velocity alone.

## Required periodic motion

After some time T>0, the beam position and velocity, all pendulum angles and
velocities, and all drive states must return to their initial values and keep
repeating. T must be the shortest positive time with this property. Each
pendulum must pass both +gamma and −gamma during a period and stay strictly
between −pi and +pi. This means every clock operates and swings back and forth
instead of resting or making full rotations.

Count clusters by comparing complete histories at the same times. There must
be at least six. Merely calling two identical histories different groups does
not create another cluster. No equal spacing of phases or common waveform is
required.

There is one excluded family. Suppose all clocks can be divided into pairs,
with each clock following its partner exactly half a period later, including
its angle, velocity and drive state. Such a fully paired motion does not count,
even if it contains many distinct histories. The partners must have different
histories. This removes the already studied complete antiphase-pair family;
a motion with some antiphase pairs and other clocks is not excluded just for
containing those pairs.

The repeating motion must attract nearby motions in the full system, including
perturbations that break synchronization inside a cluster. More precisely,
perturb the mechanical state slightly at any point of the repeating motion,
keeping the drive states at that point of the reference motion. Allow only
perturbations whose angles and velocities are compatible with those states.
There must be a complete motion from each such starting state. Every such
motion must approach the original repeating orbit exponentially: its distance
to the orbit must be bounded by C exp(−lambda t) times the initial displacement,
for fixed C≥1 and lambda>0 throughout a sufficiently small neighborhood.

Distance here compares the beam and pendulum positions and velocities. A
perturbed clock may run slightly ahead or behind, so it may approach any phase
of the same repeating motion. We do not require it to match the original
clock's position at the same wall-clock time. At a switching instant, a drive
state is compatible only if the velocity points into that state's allowed
angular region. `Metronome.General.Attracting` gives these exact conditions.

## Submission and checking

Submit exactly these two files:

```text
claim.json
Solution.lean
```

For an existence proof, `claim.json` is

```json
{"claim_kind":"existence"}
```

and `Solution.lean` proves

```lean
import Definitions
namespace Candidate
theorem solution : Metronome.NewClusterMotion := by
  -- Your proof.
end Candidate
```

For a nonexistence proof use `{"claim_kind":"nonexistence"}` and the theorem
type `¬ Metronome.NewClusterMotion`. These are separate checking paths:
the law of excluded middle alone is not an answer.

Run `python3 verifier/check.py SUBMISSION_DIRECTORY`. The checker builds the
fixed definitions and submitted proof in a fresh directory, checks the exact
theorem type and transitive axioms, then replays the local declarations with
Lean's kernel replay tool. The permitted foundational axioms are `propext`,
`Classical.choice` and `Quot.sound`. The output reports validity and which
claim was established. There are no score levels.

The proof interface accepts ordinary declarative Lean and pinned Mathlib
imports. Custom elaborators, executable commands, native proof evaluation and
new axioms are outside this interface. The proof file limit is 2 MiB.
Each compiler or replay invocation has a ten-minute limit, and compilation
uses at most two threads and a 4096 MiB Lean memory budget.
Additional Mathlib imports can be preloaded from the same immutable revision
before offline checking; README.md gives the cache preparation commands.

A successful existence proof establishes a motion at submitted choices of N
and physical parameters. A nonexistence proof must rule out the entire admitted
class, for every finite N and every admitted parameter choice. Proving that
one chosen parameter instance lacks a motion does not answer the question.

The numerical examples are controls at the published Figure 9 parameter
instance. They are diagnostics, not certificates or proposed research answers.
`lean/Controls.lean` proves model checks; the old fixed-seven definitions are
retained solely as regression controls and are not the submitted target.
No solution of the research question is supplied.
