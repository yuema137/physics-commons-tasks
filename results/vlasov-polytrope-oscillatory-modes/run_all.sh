#!/bin/sh
# Reproduce every certificate (settings per k). Run from this directory; about 1 min total.
PY=${PY:-python3}   # needs python-flint 0.9 (pip install python-flint==0.9.0)
export OMP_NUM_THREADS=4
$PY -I prove.py 1/10    trial_k1_10.json    2048  0.002
$PY -I prove.py 1/2     trial_k1_2.json     2048  0.002
$PY -I prove.py 1       trial_k1.json       2048  0.002
$PY -I prove.py 11/10   trial_k11_10.json   2048  0.002
$PY -I prove.py 6/5     trial_k6_5.json     4096  0.001
$PY -I prove.py 61/50   trial_k61_50.json   16384 0.0002
$PY -I prove.py 611/500 trial_k611_500.json 16384 0.0002
