# Monostatic polyhedra task

**Primary target:** a homogeneous convex polyhedron with exactly one
stable and one unstable balance position (a mono-monostatic polyhedron)
with **at most 111 faces**. That strictly beats the verified public
baseline of 112 faces, which comes from unrefereed, AI-generated public
bodies re-verified by the checker. The 56,946-face body from an
AI-assisted, unrefereed preprint is context. The far target, at most 20
faces, is not scored.

**Secondary records:** monostable bodies with F ≤ 13 or V ≤ 23
(Reshetov 2014 has F = 14 and V = 24). An unrefereed preprint, the "Lone
Facet Theorem", claims that F = 14 is the minimum, so the face record
may be unbeatable.

**Report-only:** V for mono-unstable bodies, which is not scored.

* [Task statement](task.md)
* [Exact verification](docs/verification.md)
* [Literature, baselines and open problems](docs/literature.md)
* [Pilot searches by the task builders](docs/pilot-searches.md)
* [Data sources, digests and licence notices](data/SOURCES.md)

Python 3.9 or newer suffices; no third-party packages are needed.

```sh
python3 verifier/check.py examples/public-mikkola112      # the 112-face baseline
python3 verifier/check.py examples/reshetov14
python3 -m unittest discover -s tests -p 'test_*.py' -t .
python3 trials/run_trials.py

# Published bodies, downloaded on demand into cache/:
python3 -I tools/fetch_published.py --all
python3 -I verifier/check.py -v cache/derived/polytope_F56946    # about 10-15 s
python3 trials/run_trials.py --large
```

Or with Docker:

```sh
docker build -t monostatic-polyhedra .
docker run --rm --network none monostatic-polyhedra examples/public-mikkola112
docker run --rm --network none -v "$PWD/submission:/submission:ro" monostatic-polyhedra /submission
# unit tests in a read-only container need a writable /tmp:
docker run --rm --network none --read-only --tmpfs /tmp --entrypoint python monostatic-polyhedra -m unittest discover -s tests -p 'test_*.py' -t .
```

The large upstream files are not shipped. `tools/fetch_published.py`
downloads them, checks the digests listed in `data/SOURCES.md`, and
parses the arrays with a standard-library reader without running any
upstream code. The shipped third-party data are small and attributed:
Reshetov's appendix integers, and the public bodies in `examples/public-*`
under Apache-2.0 or CC BY 4.0 (see `NOTICE`). `SHA256SUMS` lists the
digests of every shipped file.

Licences: original code Apache-2.0, original text and data CC BY 4.0;
see `LICENSES/` and `NOTICE`.
