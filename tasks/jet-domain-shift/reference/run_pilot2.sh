#!/bin/bash
# Second pilot stage: boosted PFN seeds 2-3 and boosted EFN seed 1 (2 jobs x 2 threads = 4 threads).
cd "$(dirname "$0")/.."
export OMP_NUM_THREADS=2
run() { .venv/bin/python -I reference/train_pilot.py work reference/runs $1 $2 $3 12 && \
        mv reference/runs/$4/predictions.csv.gz reference/runs/$4/predictions_seed$3.csv.gz; }
(run pfn 1 2 pfn_boost_s2; run pfn 1 3 pfn_boost_s3) &
(run efn 1 1 efn_boost_s1) &
wait
