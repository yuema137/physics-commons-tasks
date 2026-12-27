#!/usr/bin/env bash
# Run a Python program in the environment made by env.sh:   WORK=work bash reference/joined/run.sh PROGRAM ARGS...
# Relative paths in ARGS are relative to the current directory. JOINED_VENV, JOINED_ACORN: other places, if not below WORK.
set -euo pipefail
PKG="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
WORK="$(cd -- "${WORK:-work}" && pwd)"
export PYMMG_VENV="${JOINED_VENV:-$WORK/joined}"
set +u
# shellcheck disable=SC1091
source "$WORK/taf/scripts/pymmg_env.sh"                          # ROOT, which reads the module map, needs the whole LCG view
set -u
export PYTHONPATH="$PKG/reference/joined:$PKG/reference/joined/stubs:${JOINED_ACORN:-$WORK/acorn-joined}:$PKG"
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-16}" NUMBA_NUM_THREADS="${NUMBA_NUM_THREADS:-16}"
read -r -a BOX <<< "${SANDBOX:-}"
exec ${BOX[@]+"${BOX[@]}"} "$PYMMG_VENV/bin/python" "$@"
