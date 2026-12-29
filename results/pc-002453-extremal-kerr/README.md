# [PC-2453](https://openrsi.foundation/openrsi-physics/commons/p/PC-002453/) — A fixed-mass Einstein-Vlasov sequence approaching extremal Kerr and no uniform cylinder gap

For any fixed ADM mass $M>0$, we construct regular horizonless rotating stationary axisymmetric Einstein–Vlasov equilibria with equatorial symmetry and $|J|/M^2\to1$ whose metrics, in a nonrotating frame at infinity, converge smoothly on compact subsets of the open extremal Kerr exterior, including the exterior axis. For each fixed $x>0$, the cylinder of radius $Mx$ gives $\liminf_j\Gamma_j\ge 2/\sqrt{4+x^2(x+3)/(x+1)}$; letting $x\downarrow0$ afterwards rules out a uniform positive gap below one.

No convergence on or across the horizon, stability, identification with a numerical family, upper bound for Γ or equality of its limit to one is asserted. This is a written proof submitted for expert review. The finite algebra checks do not verify the PDE argument.

Read the opening of `proof.md` (v158) before the 21 embedded appendices. Its replacement order controls. Use v153 §§I–III as synopsis, v154 for the physical equations, v157 for dependencies and direct flux estimate (3), and v156 for the area test and extra transmission. Two additional AI checks concern only the forward and reverse calculations in v156. Earlier conditional and superseded calculations are not independent premises.

The argument passes from a finite matched construction to a sequence, rescales to the prescribed mass and controls the exterior on fixed shells before testing cylinders. For a separate algebra check run `python3 -B ricci154.py` without optimization in this directory. Expect `48 exact jets: mixed, orbit, base trace and trace-free equations agree`. No numerical construction of the full spacetime is required by this script.

## Sources

None for this problem.

[Ames and Andréasson, §3.2.2](https://arxiv.org/abs/2310.00776) (open question); [Ames, Andréasson and Logg](https://arxiv.org/abs/1803.11224) (numerical families); [Andréasson, Kunze and Rein](https://arxiv.org/abs/1212.5028) (rotating existence, not the extremal limit).

## AI record

GitHub Copilot CLI agents for research, writing and review; GPT-6.3 Astra for preparation. Python 3 standard library, including fractions.Fraction. `trace/research.jsonl` contains 13 timestamped tool pairs, including failed calculations and corrections. `trace/v82.txt` preserves separate output of the rational fallback. These are selected excerpts, not a full session.
