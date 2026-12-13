# Undergraduate statement and public-CLI trial review

Scope: independent follow-up review of `broadband-acoustic-lens` and
`binary-disc-radius`. This reviews audience clarity, preservation of the
mathematical problem, and actual submission execution. It does not repeat
the acoustic numerical-core audit in REPORT.md or the separate disc audit.

## Findings

No mathematical condition was lost in either rewrite. Both now explain the
physical question and adjustable design before introducing the representation,
give a concrete example, and distinguish geometry, performance and computing
budgets. Neither requires a proof of global optimality. Both explicitly state
that their trial successes are known examples, not new discoveries.

The acoustic statement explains mean complex pressure before squaring,
normalizes against the same receiver without the plate, and asks for the
minimum over the whole frequency band. Fixed apparatus, exact Fresnel formula,
alternating nested polygons, area normalization, disk containment and resource
outcomes are retained. I requested one clarification: the surrounding plane,
including the region outside the allowed opening disk, remains opaque. The
builder added it in English and Chinese; the final wording agrees with the
integral model and prevents interpreting the apparatus as an isolated finite
disk with a bypass path.

The disc statement explains repetition across cell boundaries, allows arbitrary
parallelograms and both freely chosen motif counts, defines fractional positions
and Gram data, and gives the exact strict density comparison. It distinguishes
the actual published family endpoint from the rounded 0.6456 number. Legal
packing, density success and improvement of the reference remain separate
outputs. The example density and its effective one-large/one-small cell count
agree with the model. Rational representation and computing budgets are explicit.

## What was actually exercised

Both trial runners construct JSON submissions themselves and invoke the public
`verifier/check.py DIRECTORY` with subprocesses. They do not import checker
functions or call unit-test mocks. They retain inputs, stdout, stderr, expected
verdicts, actual verdicts and runtimes.

Fresh independent inputs were executed through both public CLIs using
`undergraduate_cli_replays.py`; raw execution evidence is in
`undergraduate-cli-results.json` and `undergraduate-cli.log`:

| Independent case | Actual result |
| --- | --- |
| Acoustic square | exit 0, legal; continuous-band gain [0.6610236490138717, 0.6653834771938714] |
| Acoustic crossed contour | exit 1, rejected for self-intersection |
| Disc square example, r=0.4 | exit 0, legal and strictly above hexagonal density; not a reference improvement |
| Disc wrapped collision | exit 1, periodic interiors overlap; the listed centers alone are far enough apart |

I additionally replayed the acoustic builder's 128-vertex, nonconcentric
two-contour submission through the public CLI. The result exactly reproduced
gain [0.18350868603251036, 0.18836505750093335], with continuous-band
certification and comparison `worse`; see `trial-free-contours-replay.json`.
This exercises the full numerical evaluation and reference-comparison path,
not just input validation.

I also replayed the disc builder's two published-family submissions and the
dilute control through the public CLI; raw output is in
`disc-published-cli-replays.json`. At r=0.6457072159 the family is legal and
passes the strict density test, without improving the endpoint. At r=0.645708
it is legal but fails the density target. The dilute control is also legal
but below target. Thus the example suite exercises actual near-endpoint
positive and negative performance decisions, beyond elementary legality.

The acoustic builder's recorded three trials all match their predictions:
free contours accepted, self-crossing rejected, and 1 MiB+1-byte input returned
exit 2 with valid:null. The last resource path was independently exercised in
the preceding interface audit, not repeated here. The disc builder's recorded
five trials likewise match their predictions. The trial labels alone are not
used as execution evidence: the results and raw subprocess outputs were read.

## Bounds of this follow-up

These trials are executable example answers and interface checks. No trial
produces a new acoustic design beating the reference, or a disc packing beating
the published radius endpoint. Neither suite establishes optimality. This
follow-up did not stress CPU/address-space exhaustion, rerun Docker, or repeat
the unchanged exact-geometry/numerical-core audits. The acoustic continuous-band
certificate is exercised by real inputs, while its mathematical validity was
examined in the earlier independent quadrature and derivative-bound review.

## Reviewed SHA-256

| Package | File | SHA-256 |
| --- | --- | --- |
| acoustic | task.md | 52c064cd3af40cc13eaaa93f135beb9b3b748da35ca93bfe0fc4b26a2df44ed9 |
| acoustic | REVIEW.zh.md | aee57b3e69f69bc416ab51732ea153414a1a3363639b2e84cfe3aa471fb299f2 |
| acoustic | verifier/check.py | d174687d3eddb88535aab09bbf3db778704e392ccfd6a52d23faedbc71e08506 |
| acoustic | trials/run_trials.py | 33a17efe03c5b8e273c5d5b03f7876a9c9b522b2cbf3613c54c4b4dfaa0f98d7 |
| discs | task.md | 276fd61ce46bd456c1aec56abd4febd03ae7af11c1adf47a079be1e111f9f631 |
| discs | REVIEW.zh.md | 3f5d8771a12ef035c64118037d4cf08261ca44002cca579e0d0db10f669dcca4 |
| discs | verifier/check.py | 502ba01b446f8b6fa5d3ecffdd9d9a4d48540a712df1eb689e64d310c1a6b48c |
| discs | trials/run_trials.py | 3df140a0589f065c4b23f2dd463ceee8b39b0af98abd2a3d57ad9a7ac2ab56e0 |
