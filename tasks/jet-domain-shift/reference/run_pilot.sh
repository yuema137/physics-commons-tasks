#!/bin/bash
# Train the pilot grid (JetNet only), 4 CPU threads, sequential.
cd "$(dirname "$0")/.."
export OMP_NUM_THREADS=4
for cfg in "pfn 0" "pfn 1" "efn 0" "efn 1"; do
  .venv/bin/python -I reference/train_pilot.py work reference/runs $cfg 1 12 train_only
done
