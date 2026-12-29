# Physics Commons tasks

Task packages and proposals by Yue Ma, Halıcıoğlu Data Science Institute,
University of California San Diego.

Each task has its own statement, checker, examples, environment and research
notes under `tasks/`.

| Task | Materials | Physics Commons proposal |
|---|---|---|
| Multi-pinhole apertures with higher energy concentration under defocus | [Task package](tasks/multi-pinhole-defocus/) · [Statement](tasks/multi-pinhole-defocus/task.md) | [#862](https://github.com/OpenRSI-Foundation/physics-commons/issues/862) |

| Static apertures for broadband ultrasound reception | [Package](tasks/broadband-acoustic-lens/) · [Statement](tasks/broadband-acoustic-lens/task.md) | [#890](https://github.com/OpenRSI-Foundation/physics-commons/issues/890) |
| More than five stable clusters in identical driven pendulum clocks | [Package](tasks/metronome-clusters/) · [Statement](tasks/metronome-clusters/task.md) | [#891](https://github.com/OpenRSI-Foundation/physics-commons/issues/891) |
| Largest radius ratio retaining a binary-disc packing advantage | [Package](tasks/binary-disc-radius/) · [Statement](tasks/binary-disc-radius/task.md) | [#892](https://github.com/OpenRSI-Foundation/physics-commons/issues/892) |
| Monotonicity of the van der Pauw response as a circular hole grows | [Package](tasks/van-der-pauw-monotonicity/) · [Statement](tasks/van-der-pauw-monotonicity/task.md) | [#893](https://github.com/OpenRSI-Foundation/physics-commons/issues/893) |

| Passive fluidic-diode shape design on its primary steady branch | [Package](tasks/tesla-valve/) · [Statement](tasks/tesla-valve/task.md) | [#894](https://github.com/OpenRSI-Foundation/physics-commons/issues/894) |

**Data analysis track**

| Task | Materials | Physics Commons proposal |
|---|---|---|
| Lower electronic-recoil leakage in released XENON1T-like simulated events | [Package](tasks/xenon1t-er-nr/) · [Statement](tasks/xenon1t-er-nr/task.md) | [#2820](https://github.com/OpenRSI-Foundation/physics-commons/issues/2820) |
| A narrower Z→μμ peak from per-muon momentum corrections in CMS 2016 open data | [Package](tasks/cms-dimuon-resolution/) · [Statement](tasks/cms-dimuon-resolution/task.md) | [#3276](https://github.com/OpenRSI-Foundation/physics-commons/issues/3276) |
| Level-1 trigger anomaly detection on the ADC2021 benchmark | [Package](tasks/l1-trigger-anomaly/) · [Statement](tasks/l1-trigger-anomaly/task.md) | [#3277](https://github.com/OpenRSI-Foundation/physics-commons/issues/3277) |
| Top quark tagging on the reference dataset | [Package](tasks/top-tagging/) · [Statement](tasks/top-tagging/task.md) | [#3278](https://github.com/OpenRSI-Foundation/physics-commons/issues/3278) |
| Weakly supervised resonance search on the LHC Olympics 2020 R&D dataset | [Package](tasks/lhco-weak-supervision/) · [Statement](tasks/lhco-weak-supervision/task.md) | [#3306](https://github.com/OpenRSI-Foundation/physics-commons/issues/3306) |
| Top tagging under a simulation shift: JetNet labels, JetClass test | [Package](tasks/jet-domain-shift/) · [Statement](tasks/jet-domain-shift/task.md) | [#3393](https://github.com/OpenRSI-Foundation/physics-commons/issues/3393) |
| Interaction position at unseen source positions in a SuperCDMS prototype detector | [Package](tasks/supercdms-position/) · [Statement](tasks/supercdms-position/task.md) | [#3395](https://github.com/OpenRSI-Foundation/physics-commons/issues/3395) |
| B-flavour tagging on the Belle II FlavorClass dataset (version 1.3, with a trained reference) | [Package](tasks/belle2-flavour-tagging/) · [Statement](tasks/belle2-flavour-tagging/task.md) | [#6297](https://github.com/OpenRSI-Foundation/physics-commons/issues/6297) |
| Charged-particle tracks at pileup 200 in ColliderML: more complete, or fast enough for a trigger (version 1.1.3) | [Package](tasks/colliderml-tracking-pu200/) · [Statement](tasks/colliderml-tracking-pu200/task.md) | [#6298](https://github.com/OpenRSI-Foundation/physics-commons/issues/6298) |
| Higgs boson pairs in four b-jets: a better expected limit from CMS Run 2 open data (version 1.3, with systematic uncertainties) | [Package](tasks/cms-hh4b/) · [Statement](tasks/cms-hh4b/task.md) | [#10227](https://github.com/OpenRSI-Foundation/physics-commons/issues/10227) |
| Electron-neutrino selection from MicroBooNE open detector hits (v1.1) | [Package](tasks/microboone-nue-selection/) · [Statement](tasks/microboone-nue-selection/task.md) · [Test report](tasks/microboone-nue-selection/reference/report.json) | [Issue search](https://github.com/OpenRSI-Foundation/physics-commons/issues?q=%22microboone-nue-selection%22) |
| One extra CMS Level-1 trigger algorithm in 50 ns FPGA firmware (version 1.0.1) | [Package](tasks/l1-fpga-anomaly/) · [Statement](tasks/l1-fpga-anomaly/task.md) | [Issue search](https://github.com/OpenRSI-Foundation/physics-commons/issues?q=%22l1-fpga-anomaly%22) |

The Lean proof tasks share the pinned environment in `container/`; build it as
explained in [container/README.md](container/README.md), then follow each task README.

## Run a task

```sh
cd tasks/multi-pinhole-defocus
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python verifier/check.py examples/central
```

Each task README contains its own test and Docker commands. Input formats,
parameters and scoring are defined by that task's `task.md`.

## Versions and licenses

Proposals link to fixed Git commits for reproducibility. Earlier commits
retain the original package layout. This repository was previously named
`physics-commons-multi-pinhole`.

Original documentation is [CC BY 4.0](tasks/multi-pinhole-defocus/LICENSES/CC-BY-4.0.txt)
and original code is [Apache-2.0](tasks/multi-pinhole-defocus/LICENSES/Apache-2.0.txt),
as recorded in each task's notice. Cited publications retain their own rights.


## Ising-network proposals

| Task | Materials | Submission status |
| --- | --- | --- |
| Higher critical temperatures in planar periodic Ising networks | [Task package](tasks/ising-network-construction/) | [#901](https://github.com/OpenRSI-Foundation/physics-commons/issues/901) · awaiting review |
| Proposed universal planar Ising temperature curve | [Task package](tasks/ising-critical-upper-bound/) | [#902](https://github.com/OpenRSI-Foundation/physics-commons/issues/902) · awaiting review; author solution separate |

The construction comparison is frozen to the published 2026 Apollonian-family
baseline. Research answers do not change this task threshold. The author answer
found during preparation is kept separate from these task-only packages.

## Certified elastic-gap design proposals

| Task | Materials | Status |
| --- | --- | --- |
| Material-adaptive complete elastic band gaps | [Task and checker](tasks/phononic-complete-gap/) | [#915](https://github.com/OpenRSI-Foundation/physics-commons/issues/915) · awaiting review |
| Uniform guarantees over continuous material families | [Separate statement and checker](tasks/phononic-complete-gap/proof-task/) | [#916](https://github.com/OpenRSI-Foundation/physics-commons/issues/916) · awaiting review |

The construction task checks each material pair separately. Reusable-method
runs supply coverage evidence; the companion checker proves a guarantee over
every real parameter point of a specified domain. The reference controls are
classical, unoptimized and not claimed as new scientific records.

**Results**

| Result | Materials | Physics Commons |
|---|---|---|
| Sharp bound mean(x²z) ≤ 1944 for the classical Lorenz system | [Certificate and checker](results/lorenz-x2z-sharp-bound/) | [#3462](https://github.com/OpenRSI-Foundation/physics-commons/issues/3462) |
