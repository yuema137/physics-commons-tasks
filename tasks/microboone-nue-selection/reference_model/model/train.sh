#!/bin/sh
# Repeats one training. Start it in the directory of the package:   EXTRA=HITCLASSES sh MODEL/train.sh INPUTS OUT SEED
# EXTRA: folder with the true class of every hit of the training and validation events, made from the public files by hit_classes.py (one .npz per file).
# Set CACHE to a directory outside the submission to keep the compact arrays (about 130 GB) and features for the next training. One GPU, about 25 GB of memory.
set -e
HERE=$(cd "$(dirname "$0")" && pwd); PY=${PYTHON:-python}; [ -d "$EXTRA" ] || { echo "set EXTRA to the folder made by hit_classes.py" >&2; exit 1; }
if [ -z "$CACHE" ]; then CACHE=$(mktemp -d); trap 'rm -rf "$CACHE"' EXIT; fi
export PACKAGE=$PWD PKG=$PWD PYTHONPATH=$PWD PYTHONDONTWRITEBYTECODE=1; L=$1/labels.csv; W=$CACHE/net_$3; mkdir -p "$2"
for s in val train; do "$PY" "$HERE/pack.py" "$1" $s "$CACHE/pack" "$EXTRA"; done
"$PY" "$HERE/make_features.py" "$1" "$CACHE/features" "${WORKERS:-8}"
"$PY" "$HERE/train_net.py" --data "$CACHE/pack" --labels "$L" --out "$W" --seed "$3" --frac 0.75 --epochs 8 --val-every 1 --score-at 0,3
"$PY" "$HERE/predict.py" "$CACHE/pack" "$L" "$W/model.pt" "$W/part2.csv" part2
"$PY" "$HERE/stage2.py" "$3" "$CACHE/features" "$L" "$W" "$2"
cp "$W/model.pt" "$2/net_$3.pt"; [ "$HERE" = "$(cd "$2" && pwd)" ] || cp "$HERE"/*.py "$HERE/train.sh" "$HERE/requirements.txt" "$2"
