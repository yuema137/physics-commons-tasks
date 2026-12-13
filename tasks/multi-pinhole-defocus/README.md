# Multi-pinhole apertures with higher energy concentration under defocus

A proposed Physics Commons optical-design task, inspired by IYPT 2027
problem 1. Design circular holes in a pupil so that more light from a
defocused point image falls inside a fixed target circle.

You submit the hole centers and radii. The checker scales the arrangement
to 25% total transmission, checks that the holes fit and do not overlap,
and computes its energy concentration. Higher concentration earns a higher
score. The task uses a fixed scalar diffraction model and requires no
experimental dataset.

Proposer: **Yue Ma**, Halıcıoğlu Data Science Institute,
University of California San Diego.

## Task and materials

* [`task.md`](task.md): model, submission format and scoring.
* [`issue.md`](issue.md): draft Physics Commons issue.
* [`docs/verification.md`](docs/verification.md): numerical error bounds.
* [`docs/literature.md`](docs/literature.md): related research and comparison.
* [`docs/design-class.md`](docs/design-class.md): connection to binary pupil shapes.
* [`RED_TEAM.zh.md`](RED_TEAM.zh.md): Chinese red-team summary.
* [`docs/red-team.md`](docs/red-team.md): attack evidence and repairs.
* [`REVIEW.zh.md`](REVIEW.zh.md): Chinese task review.
* [`check_output.txt`](check_output.txt): example outputs.
* [`validation.txt`](validation.txt): test and container results.
* [`log.md`](log.md): preparation history.
* [`trace/README.md`](trace/README.md): preparation trajectory exports.

## Run

```sh
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python verifier/check.py examples/central
.venv/bin/python verifier/check.py examples/four
.venv/bin/python -m unittest discover -s tests -p 'test_*.py' -v
PYTHONPATH=. .venv/bin/python tests/audit_arithmetic.py
```

Or use the pinned Docker environment:

```sh
docker build -t physics-commons-multi-pinhole:proposal .
docker run --rm --network none --read-only \
  --cap-drop ALL --security-opt no-new-privileges --user 65534:65534 \
  --memory 512m --cpus 2 --pids-limit 64 \
  physics-commons-multi-pinhole:proposal examples/central
```

For your own input directory:

```sh
docker run --rm --network none --read-only \
  --cap-drop ALL --security-opt no-new-privileges --user 65534:65534 \
  --memory 512m --cpus 2 --pids-limit 64 \
  -v "$PWD/my-submission:/submission:ro" \
  physics-commons-multi-pinhole:proposal /submission
```

## Reference and publication

The central circular hole scores 62.5799. It is the task's comparison design;
the four-hole example illustrates the format. The parameter instance and
reference level were chosen for this proposal. Related published designs
are discussed in the literature note.

Submitted to Physics Commons: [proposal #862](https://github.com/OpenRSI-Foundation/physics-commons/issues/862).
Collection: https://github.com/yuema137/physics-commons-tasks .
Task directory: `tasks/multi-pinhole-defocus/`.
Run this README’s commands from the task directory.
Original text/documentation uses CC BY 4.0 and
original code uses Apache-2.0; see `LICENSES/` and `NOTICE`.
