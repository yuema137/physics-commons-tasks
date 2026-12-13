# Preparation log

Date: 2026-12-13. Status: local, reviewable proposal; not publicly posted.

## Scope agreed with proposer

The proposer selected an IYPT-inspired multi-pinhole design question with
an explicit mathematical endpoint and no dependence on experimental data.
Arbitrary finite hole count remains the research scope. This work prepares
the task and verification materials; it does not optimize apertures or try
to solve the proposed research question.

## Literature and intake

Read Physics Commons join.txt and the current GitHub new-problem form.
Checked related single-pinhole, binary pupil, coded-aperture, and classical
encircled-energy work. See docs/literature.md for opened sources and limits.
Keyword overlap checks of the catalogs found no direct match; the GitHub
issue query for pinhole / encircled energy / pupil mask returned zero
matches. This is not a proof of novelty. The exact parameter instance is
proposal-defined and has no located published record.

## Model and verifier

Fixed pupil radius 1, total hole area pi/4, quadratic phase 8|u|² and target
Fourier radius 2. Defined the Fourier convention explicitly. Used Parseval
to normalize total image-plane energy. Parametrized each disk with radial
Gauss-Legendre and periodic angular quadrature.

Implemented rational input geometry checks and interval evaluation of the
continuous integral. Root brackets use exact rational signs; elementary
operations round outward; trigonometric functions use bounded Taylor
polynomials. Documented analytic quadrature errors. The numerical checker
originally had a 32-hole replay limit; the later benchmark-alignment revision below supersedes that design.

## Failure found and fixed

An initial independent optical reference check failed: the first central-
hole enclosure missed the independent reference by approximately 7e-11.
The cause was shared NumPy storage for the lower and upper endpoints of
mutable field accumulators, causing an update to overwrite one endpoint.
Separated those accumulator arrays and reran the check successfully.

Then replaced a dependency-heavy interval Legendre derivative recurrence
with exact rational midpoint derivatives plus a Markov-inequality variation
bound. This tightened weight intervals and improved refinement accuracy.

## Validation performed

Commands run from the package root:

```sh
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 verifier/check.py examples/central
python3 verifier/check.py examples/four
docker build -t physics-commons-multi-pinhole:proposal .
docker run --rm --network none --read-only --cap-drop ALL \
  --security-opt no-new-privileges --user 65534:65534 \
  --memory 512m --cpus 2 --pids-limit 64 \
  physics-commons-multi-pinhole:proposal examples/central
```

Seven tests passed locally and in the declared Docker environment. They
cover malformed/untrusted input, exact area/containment/overlap, rational
interval arithmetic, high-precision independent decimal trigonometry,
Gauss polynomial moments, an independent rotationally symmetric optical
reference, and overlap of default/refined enclosures.

The central-hole fixture gives approximately 0.156449968110. The four-hole
fixture gives approximately 0.074542877104; it is intentionally just a
geometry fixture, not a better construction. See check_output.txt for exact
printed enclosing endpoints. No literature-record improvement is claimed.

## Attribution and publication status

The proposer supplied the public name Yue Ma and affiliation UCSD HDSI.
The official institute website confirms Halıcıoğlu Data Science Institute:
https://datascience.ucsd.edu/ . Full proposed affiliation is Halıcıoğlu Data
Science Institute, University of California San Diego.

Public target proposed: yuema137/physics-commons-multi-pinhole, a new,
independent repository containing only this package. Read-only lookup
returned 404 at preparation time. GitHub CLI authentication succeeded
outside the network sandbox. No repository or issue has been created.
Credit/terms checkboxes remain unchecked pending review and approval.


## Red team and benchmark alignment (final task version 3)

The proposer requested that the statement and checker match the released
50-task optimization format. Rewrote the task as finding higher-scoring
aperture designs, removed the separate global-optimality proof requirement
and the intermediate 1e-5 completion condition, and removed the 32-hole cap.
The checker now normalizes the full input geometry to 25% transmission,
accepts JSON numbers and numeric strings, and scores 400*E_lower rounded
down to four decimals. Earlier log entries describe the preparation history;
task.md and task.json define the final task.

Fixed scientific-exponent allocation before rational bit-length checks and
structured rejection of deeply nested JSON. Added asymmetric optical,
rotation, area-normalization and >32-hole regression checks. Details are in
docs/red-team.md; current validation output supersedes the earlier results.


## Publication authorization

The proposer approved submitting the single construction-optimization task
on 2026-12-13 after review of its scope, contributor details and public
submission terms. The global-supremum question is not part of this proposal.
Prepared an isolated repository containing this package only.


## Publication outcome and consent boundary

The independent task repository was published at
https://github.com/yuema137/physics-commons-multi-pinhole .
The initial task commit was 15b1b05e610d2673eaeb0663a91dad1c713d5585.
Creating the Physics Commons issue was rejected by automatic approval review:
the submission request did not explicitly confirm the issue's CC BY license,
archiving, follow-up-paper credit and public name/affiliation display terms.
No issue was created. Restored the draft consent boxes to unchecked and
marked contributor consent pending that explicit confirmation.


## Explicit terms confirmation

After the terms were listed separately, the proposer replied "同意并提交"
(agree and submit). CC BY issue licensing, redistribution/archiving under
the package licenses, contribution-based follow-up-paper credit and public
name/affiliation display are now explicitly confirmed.


## Proposal submitted

GitHub integration issue creation returned HTTP 403 (integration permission).
The authenticated GitHub CLI successfully created proposal #862:
https://github.com/OpenRSI-Foundation/physics-commons/issues/862
The posted body was read back and matched the approved body exactly; the
title and pinned materials commit 2a50520 were verified. The API returned an
empty label list despite the CLI label request; the issue title identifies
it as a new problem. The proposal is submitted for review, not yet accepted.


## Collection repository organization

At the proposer's request, the repository was renamed to
physics-commons-tasks and this task moved to tasks/multi-pinhole-defocus/.
Existing commit history is retained. The mathematical statement, checker,
tests, examples and Docker definition are unchanged by this move.
