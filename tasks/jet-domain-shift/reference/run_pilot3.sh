#!/bin/bash
# Third pilot stage: boosted PFN seeds 4 and 5 (2 threads), so that the pilot line has 5 seeds.
cd "$(dirname "$0")/.."
export OMP_NUM_THREADS=2
for s in 4 5; do
  .venv/bin/python -I reference/train_pilot.py work reference/runs pfn 1 $s 12 && \
  mv reference/runs/pfn_boost_s$s/predictions.csv.gz reference/runs/pfn_boost_s$s/predictions_seed$s.csv.gz
done
