## Origin

Newly posed from my own research

This is an IYPT-inspired research formulation, motivated by IYPT 2017 problem 16 and the published shared-beam clock model. The exact general question below is newly posed here; it is not attributed to a paper as an explicitly stated open problem.

## Field

Classical mechanics; nonlinear dynamics; synchronization; hybrid dynamical systems.

## Statement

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

### Mechanical model

For i=0,...,N−1, let x denote beam displacement and phi_i pendulum angle:

$$
 m\ell^2\ddot\phi_i+c_\phi\dot\phi_i+
 m\ell\ddot x\cos\phi_i+mg\ell\sin\phi_i=M_i,
$$
$$
 (M+Nm)\ddot x+\sum_i m\ell
 (\ddot\phi_i\cos\phi_i-\dot\phi_i^2\sin\phi_i)
 +c_x\dot x+k_x x=0.
$$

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
[lean/Definitions.lean](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/metronome-clusters/lean/Definitions.lean); [verifier/model.py](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/metronome-clusters/verifier/model.py) evaluates the Figure 9 parameter instance for numerical
exploration. The general physical-parameter equations are in the `General`
namespace of the Lean file. The memory state is important: torque
cannot in general be determined from the sign of velocity alone.

### Required periodic motion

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

### Exact attraction condition

For precision, write the mechanical state as
$y(t)=(x(t),\dot x(t),\phi_0(t),\ldots,\phi_{N-1}(t),\dot\phi_0(t),\ldots,\dot\phi_{N-1}(t))$,
and let $q(t)$ list the drive states. Use the maximum of the absolute values of these mechanical coordinates as the norm. There must be constants $\delta>0$, $C\ge1$ and $\lambda>0$, uniform over reference phases $s\in[0,T)$, such that the following holds. For every initial mechanical state $z$ with $\|z-y(s)\|<\delta$, keep the reference drive states $q(s)$, and require each perturbed angle to be inside that state's allowed region; at an active boundary, its angular velocity must point strictly into the region. At least one complete forward trajectory from these initial data must exist. Every such trajectory $w$ must satisfy

$$
\forall t\ge0,\quad\exists r\in[0,T]:\quad
\|w(t)-y(r)\|\le C e^{-\lambda t}\|z-y(s)\|.
$$

Here $w(t)$ denotes the trajectory's mechanical coordinates. The phase $r$ may vary with time. Trajectories have continuous mechanical coordinates, satisfy the displayed equations on each flight, obey the stated drive resets, and admit a strictly increasing, unbounded flight schedule beginning at time zero. Subdividing a flight without changing its drive state is allowed. The reference motion must use the post-switch state at every event and avoid zero-velocity contact with its active region boundary.

An existence answer chooses one finite population, one shared parameter set and a qualifying motion, and proves all these conditions. A nonexistence answer excludes the entire class, for every allowed finite population and parameter set.


## Best known result

Czolczynski, Perlikowski, Stefanski and Kapitaniak (2009) report fully synchronized motion, three- and five-cluster patterns, and complete antiphase pairing for even populations in the shared-beam system. Their cluster discussion uses a harmonic approximation; those examples and that approximation do not supply a verified global classification of the exact hybrid model over all the parameters allowed here. These are reference results, not discoveries from this proposal.

Willms, Kitanov and Langford (2017) analyze additional mixed modes of two identical coupled pendula using a continuous Van der Pol approximation to the drive. That related result does not answer the present at-least-six-cluster question with the four-state drive. A targeted literature review did not identify a direct answer to this exact formulation; it was not an exhaustive proof of novelty.

## What has been tried

The full coupled mass equations were reduced to explicit accelerations and checked against the original mass system and mechanical energy balance. The drive implementation was checked for its memory of the armed state and its return-through-zero rule. Independent review found and repaired an initial-switch inconsistency; the final definition uses post-switch-compatible initial data and still requires nearby complete solutions to exist.

The package's 14 Python checks pass. Known resting-path and positive-mass-denominator lemmas were compiled and replayed by Lean. Floating-point simulations of the published parameter instance provide in-phase and three-cluster diagnostics, not certificates of a new orbit or its stability. The four actual trial cases comprise three rejected incorrect research submissions and one separately labelled successful known-model control. The trials do not include an accepted complete research solution. No systematic search over all allowed populations and parameters, or full existence/nonexistence proof, is claimed.

## Why it matters

The question tests whether the familiar one-, three- and five-group picture reflects the full mechanics or the parameter regimes and approximations used to study it. A rigorous example or exclusion would clarify how many distinct stable rhythms identical oscillators can sustain through a common moving support.

## How an answer can be checked

Submit a directory containing `claim.json` and `Solution.lean`. For an existence answer use `{"claim_kind":"existence"}` and prove `Candidate.solution : Metronome.NewClusterMotion`. For a nonexistence answer use `{"claim_kind":"nonexistence"}` and prove `Candidate.solution : ¬ Metronome.NewClusterMotion`. Both import the frozen `Definitions` module.

Run `python3 verifier/check.py SUBMISSION_DIRECTORY` in the prepared environment. The checker compiles the frozen model, submitted proof and an exact-type wrapper; audits transitive axioms; and replays local modules with `leanchecker`. Only the foundational axioms `propext`, `Classical.choice` and `Quot.sound` are permitted. Numerical near-returns, plots, a theorem of an unrelated type, new axioms, and unfinished proofs are not answers.

Lean is pinned to 4.34.0-rc1 and Mathlib to `de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11`. The proof interface permits ordinary declarative Lean and pinned Mathlib imports; it excludes executable commands, custom elaborators and native proof evaluation. The submitted proof file may be at most 2 MiB; each compiler/replay invocation has a ten-minute limit, at most two compiler threads and a 4096 MiB Lean memory budget. Additional imports from the same immutable library can be preloaded before offline checking. These are verification-resource limits, not bounds on the number of clocks or the physical parameter domain. There are no L1/L2/L3 levels.

The supplied trials exercise actual negative submissions and separately verify known model facts. Successful acceptance of a full answer to this research question remains untested because no such proof is supplied. The [task](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/metronome-clusters/task.md), [verification notes](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/metronome-clusters/docs/verification.md), [runtime instructions](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/metronome-clusters/README.md) and [actual trial receipts](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/metronome-clusters/trials/README.md) give the complete reproducible interface.

## Sources

- IYPT 2017, problem 16, “Metronome synchronization”: [IYPT archive](https://archive.iypt.org/problems/). This is the motivation, not the precise newly posed theorem above.
- K. Czolczynski, P. Perlikowski, A. Stefanski and T. Kapitaniak, “Clustering and synchronization of n Huygens’ clocks,” *Physica A* 388 (2009), 5013–5023: [DOI](https://doi.org/10.1016/j.physa.2009.08.033), [author-hosted full text](https://www.perlikowski.kdm.p.lodz.pl/papers/physa2009.pdf). Sections 4–6 supply the model and cluster discussion.
- A. R. Willms, P. M. Kitanov and W. F. Langford, “Huygens’ clocks revisited,” *Royal Society Open Science* 4 (2017), 170777: [DOI](https://doi.org/10.1098/rsos.170777), [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC5627120/). This provides the related smooth-drive, two-pendulum mixed-mode comparison.

## Materials

Pinned task package: [https://github.com/yuema137/physics-commons-tasks/tree/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/metronome-clusters](https://github.com/yuema137/physics-commons-tasks/tree/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/metronome-clusters).

Includes the statement, Lean definitions, verifier, Docker instructions, source comparisons, numerical diagnostics, tests and actual trial files. The exact scientific definition has SHA256 `2cf874750dea426878e1b4445e5d69d9a221268464d80c4a089328eeceda2761`. Original text is CC BY 4.0 and original code is Apache-2.0; cited papers and upstream software retain their own licenses, as recorded in [NOTICE](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/metronome-clusters/NOTICE).

## Tools used

OpenAI Codex with parallel implementation and independent review agents; Python; Lean 4; Mathlib; Docker. AI assistance was used for literature comparison, formulation, implementation, tests, review and readable wording. No AI-generated research solution is claimed.

## AI trajectory

Selected preparation and verification records: [log.md](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/metronome-clusters/log.md), [trials/README.md](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/metronome-clusters/trials/README.md) and [trials/results.json](https://github.com/yuema137/physics-commons-tasks/blob/5ac7f1292ee9a44a344933f6eb9040a84d861a73/tasks/metronome-clusters/trials/results.json). These are selected work records and actual test receipts, not a full private conversation transcript.

## Contributors

Yue Ma | Halıcıoğlu Data Science Institute, University of California San Diego | | yuema137 | proposer

## Confirmation

- [x] The statement is written in my own words (or quotes are marked and attributed), and every source is real.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

## Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.