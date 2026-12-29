#!/bin/sh
# Repeats one training. Start it in the directory of the package:   sh MODEL/train.sh INPUTS OUT SEED
# SEED is any integer from 0 to 2147483647. The evaluator calls it with new seeds, with source code only in MODEL,
# and with inputs that hold training and validation events and labels.csv only.
# Set CACHE to a directory outside the submission to keep the computed features for the next training.
set -e
if [ -z "$CACHE" ]; then CACHE=$(mktemp -d); trap 'rm -rf "$CACHE"' EXIT; fi
PACKAGE=$PWD PYTHONDONTWRITEBYTECODE=1 "${PYTHON:-python}" "$(dirname "$0")/train.py" --inputs "$1" --out "$2" --seed "$3" --cache "$CACHE"
