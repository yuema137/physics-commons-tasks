# Reference replay fixture, not a general design solution

This standard-library fixture exercises the evaluator. It replays the known
cube certificate for material inputs equivalent to epoxy/WC, generates an
exact zero-gap control for identical constituents, and returns no certified
gap on other inputs. The mixed suite must therefore report an unresolved
case. It performs no optimization and does not claim universal coverage.

Use the pinned task container image with tools/evaluate_method.py.
