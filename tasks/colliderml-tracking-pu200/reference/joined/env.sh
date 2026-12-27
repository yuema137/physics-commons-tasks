#!/usr/bin/env bash
# Environment of joined.py: the locked public environment (torch 2.9.1, PyMMG) plus what Acorn needs, with Acorn's CUDA extension.
#   WORK=work bash reference/joined/env.sh           after "run_references.sh prepare", with the internet
# CUDA_HOME: CUDA 12 toolkit. CXX, CC: gcc 13. TORCH_CUDA_ARCH_LIST: your card, 8.0 for A100, 9.0 for H100.
# CPATH: add the directory of cusparse.h if your CUDA toolkit keeps it elsewhere.
set -euo pipefail
WORK="$(cd -- "${WORK:-work}" && pwd)"
: "${CUDA_HOME:?CUDA 12 toolkit}" "${TORCH_CUDA_ARCH_LIST:?8.0 for A100, 9.0 for H100}"
export CUDA_HOME TORCH_CUDA_ARCH_LIST CC="${CC:-gcc}" CXX="${CXX:-g++}" ACORN_BUILD_CUDA_EXT=1
cd "$WORK"
[ -f taf.installed ] || { echo "first: bash reference/run_references.sh prepare" >&2; exit 2; }
rm -rf joined acorn-joined
uv venv -q --python 3.12 joined
uv pip freeze --python taf/.venv/bin/python | grep -vE '^-e|pymodulemapgraph|ml.tracking|tracking.core' > joined.lock
cp -r taf/.venv/lib/python3.12/site-packages/. joined/lib/python3.12/site-packages/
pin() { grep "^$1==" joined.lock; }
uv pip install --python joined/bin/python torch_geometric==2.8.1 class-resolver==0.8.2 numba==0.68.1 networkx==3.6.1 uproot==5.7.6 seaborn tqdm "$(pin numpy)" "$(pin torch)" \
    --index https://download.pytorch.org/whl/cu128 --index-strategy unsafe-best-match
uv pip install --python joined/bin/python --no-deps --find-links https://data.pyg.org/whl/torch-2.9.0+cu128.html torch_scatter==2.1.2+pt29cu128 torch_sparse==0.6.18+pt29cu128 torch_cluster==1.6.3+pt29cu128
uv pip install --python joined/bin/python setuptools ninja
cp -r acorn-tracks acorn-joined
cd acorn-joined
export PATH="$WORK/joined/bin:$PATH"
../joined/bin/python setup.py build_ext --inplace
ls acorn/cuda_ext/*.so
