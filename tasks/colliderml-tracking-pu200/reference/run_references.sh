#!/usr/bin/env bash
# Run the two public methods of arXiv:2612.25133 on the events of an input directory, merge them, and score all three.
#
#   Run on 1,000 test events on 2026-12-27 (one A100; task.md section 10). There the image ran through ACORN_BOX; the branches for
#   Apptainer and Docker, and the full test set, have not been run. The restart after a crash was tested with stand-ins.
#
#   NOT ONLY ALLOWED INPUTS. The public code reads the hits in file order: by sensor, then by simulated time. The task forbids hit order
#   and time as input. This script reproduces the published numbers; it is not a valid way to make a submission. GraphMF-kNN is
#   lower without this order (task.md section 10). reference/joined/ runs both methods on the input files of the task.
#
# Needs: Linux x86_64, an NVIDIA GPU with CUDA 12, gcc 13, CVMFS (ROOT, Boost, TBB), uv, git, and Apptainer or Docker.
# See docs/graph_building.md of the public code for these requirements.
#
# Trial with 8 validation events; they all lie in file 900 (about 1.5 GB of download):
#   python download.py full --shards 900 --trim
#   python make_inputs.py --data data --split validation --max-events 8 --out inputs-val8
#   export CUDACXX=/usr/local/cuda-12.9/bin/nvcc CXX=g++-13 CC=gcc-13
#   INPUTS=inputs-val8 DATA=data bash reference/run_references.sh
#
# Full test set, in the same WORK (download.py and make_inputs.py first, README.md section 4):
#   INPUTS=inputs-test DATA=data bash reference/run_references.sh
#
# Two stages. "prepare" needs the internet, CVMFS and nvcc, but no GPU and neither INPUTS nor DATA: a login node. "run" needs the GPU and
# CVMFS, and no internet. WORK must be at the same path on both machines. With Docker instead of Apptainer, the image is kept by the
# Docker of the machine, so prepare on the GPU machine itself.
#   bash reference/run_references.sh prepare
#   INPUTS=inputs-val8 DATA=data bash reference/run_references.sh run
# Without an argument, both stages follow each other. "run" can be split: "gpu" ends after the last GPU step, and "cpu" does the rest (track building
# of the GNN, fit, merge, scores), for example on a cheaper machine.
#
# Restart: run the same command again. Finished steps are skipped; an unfinished step starts again from nothing, except the graphs, which
# continue after the last complete event. Everything that belongs to one input set is in WORK/run-<name of INPUTS>; delete that
# directory to start over. Clones, models and the container image stay in WORK.
#
# Disk for the full test set, estimates: 240 GB trimmed test and validation data (DATA), 48 GB input files (test and validation), up to 240 GB
# for graphs, scores and fits, 20 GB for clones, models and the container image. Plan 800 GB.
#
# Variables:
#   INPUTS    directory made by make_inputs.py; all its events are run
#   DATA      directory made by download.py. The public code reads the same files; nothing is downloaded a second time
#   WORK      working directory, default work
#   CUDACXX   nvcc of CUDA 12; CXX, CC: gcc 13. Used by the public scripts/build_pymmg.sh. Defaults: nvcc, g++, gcc from PATH
#   PYTHON    Python 3.12 with requirements.txt and reference/requirements-fit.txt, default python3
#   THREADS   CPU threads of the track fit, default all. The fit takes about 22 s per event and thread: for the 9,998 test events
#             about 61 hours per method on one thread
#   FIT_JOBS  processes of the track fit, default 1. A trimmed test file has about 10 events, and one process uses at most one thread
#             per event of a file. On 128 cores, 52 processes took 7 minutes per method for 1,000 events
#   WORKERS   processes of the GNN track building, default 32
#   ACORN_BOX program that runs its arguments in the Acorn image, for machines without Apptainer and Docker. It must show WORK
#             at the same path and give access to the GPU. It must exist before "prepare"
#   SANDBOX   command put in front of the programs that open downloaded checkpoints and maps, for example a bubblewrap script
#   SIGNED_BY your name. Without it statement.json keeps the example text, and check.py refuses a scored (full test) run
set -euo pipefail
STAGE="${1:-all}"
case "$STAGE" in prepare|run|gpu|cpu|all) ;; *) echo "usage: run_references.sh [prepare|run|gpu|cpu|all]" >&2; exit 2;; esac
read -r -a BOX <<< "${SANDBOX:-}"
HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
if [ "$STAGE" != prepare ]; then
    INPUTS="$(cd -- "${INPUTS:?directory made by make_inputs.py}" && pwd)"
    DATA="$(cd -- "${DATA:?directory made by download.py}" && pwd)"
    [ -d "$DATA/data/ttbar_pu200_tracker_hits" ] || { echo "DATA=$DATA holds no data/ttbar_pu200_tracker_hits; run download.py" >&2; exit 2; }
    [ -f "$INPUTS/event_map.json" ] || { echo "INPUTS=$INPUTS holds no event_map.json; run make_inputs.py" >&2; exit 2; }
fi
WORK="${WORK:-work}"; mkdir -p "$WORK"; WORK="$(cd -- "$WORK" && pwd)"
IMAGE=gitlab-registry.cern.ch/gnn4itkteam/acorn@sha256:981c211254226b5ce6ff9bc7f49d08484a54ac86a975597671a688c6187962ee
PY="${PYTHON:-python3}"
THREADS="${THREADS:-$(getconf _NPROCESSORS_ONLN)}"
KNN=checkpoint.maskformer.pl_eg_pu200_dynknn_ft63k84k
GNN=checkpoint.acorn.9n4w1opj.step2424000
MAP=modulemap.newcuts.selected996-clean
asset() { python scripts/models.py path "$1" | cut -f2; }                     # checks size and SHA-256; does not download

# ---------------------------------------------------------------------------------------------------------------- prepare
get() {   # REPOSITORY TAG NAME. A clone that was interrupted has another name and is made again
    local name="${3:?}"
    [ ! -d "$WORK/$name" ] || return 0
    rm -rf "${WORK:?}/${name:?}.part"
    git clone --depth 1 -b "$2" "https://github.com/OpenDataDetector/$1" "$WORK/$name.part"
    mv "$WORK/$name.part" "$WORK/$name"
}
prepare() {
    get Track-And-Field-Public v1.2.1-paper taf
    get acorn colliderml-paper-gnn acorn-gnn
    get acorn colliderml-paper-track-building acorn-tracks
    cd "$WORK/taf"
    if [ ! -f "$WORK/taf.installed" ]; then
        GIT_LFS_SKIP_SMUDGE=1 uv sync --all-groups --all-packages --all-extras
        bash scripts/build_pymmg.sh
        touch "$WORK/taf.installed"
    fi
    # shellcheck disable=SC1091
    source .venv/bin/activate
    # checkpoints and module map; models.py keeps files with the published checksums only, and skips those it has
    python scripts/models.py fetch "$KNN" --dependencies
    python scripts/models.py fetch "$GNN" "$MAP.doublets" "$MAP.triplets"
    deactivate
    if command -v apptainer >/dev/null; then
        if [ ! -f "$WORK/acorn.sif" ]; then
            apptainer pull --force "$WORK/acorn.part.sif" "docker://$IMAGE"
            mv "$WORK/acorn.part.sif" "$WORK/acorn.sif"
        fi
    elif [ -n "${ACORN_BOX:-}" ]; then
        "$ACORN_BOX" /usr/bin/env true || { echo "ACORN_BOX=$ACORN_BOX cannot run a program in $IMAGE" >&2; exit 2; }
    else
        docker image inspect "$IMAGE" >/dev/null 2>&1 || docker pull "$IMAGE"
    fi
    cd "$HERE"
    "$PY" -c "import numpy, pyarrow, scipy, acts, polars, colliderml" ||
        { echo "PYTHON=$PY lacks requirements.txt or reference/requirements-fit.txt" >&2; exit 2; }
    touch "$WORK/prepared"
    echo "prepared: $WORK"
}
case "$STAGE" in prepare|all) prepare;; esac
if [ "$STAGE" = prepare ]; then exit 0; fi
[ -f "$WORK/prepared" ] || { echo "$WORK is not prepared; first: bash reference/run_references.sh prepare" >&2; exit 2; }

# -------------------------------------------------------------------------------------------------------------------- run
RUN="$WORK/run-$(basename "$INPUTS")"; mkdir -p "$RUN"
if [ -f "$RUN/event_map.json" ]; then                                           # the results must belong to these inputs
    cmp -s "$INPUTS/event_map.json" "$RUN/event_map.json" ||
        { echo "$RUN was made from other inputs of the same name; delete it or rename INPUTS" >&2; exit 2; }
else
    cp "$INPUTS/event_map.json" "$RUN/event_map.json.part"; mv "$RUN/event_map.json.part" "$RUN/event_map.json"
fi
cd "$WORK/taf"
# shellcheck disable=SC1091
source .venv/bin/activate
python - "$RUN/event_map.json" "$RUN/events.json" <<'PYTHON'
import json, sys
ids = sorted(e["event_id"] for e in json.load(open(sys.argv[1]))["events"])
json.dump(ids, open(sys.argv[2], "w"))
PYTHON
N=$(python -c "import json,sys; print(len(json.load(open(sys.argv[1]))))" "$RUN/events.json")

# A step is finished if its marker RUN/done-<step> exists, which is written only after the program ended without an error, and if its output
# still covers all N events. covers DIR FILE: every event of events.json has a non-empty DIR/event<id>FILE.
covers() {
    python - "$RUN/events.json" "$1" "$2" <<'PYTHON'
import json, os, sys
paths = {e: f"{sys.argv[2]}/event{e}{sys.argv[3]}" for e in json.load(open(sys.argv[1]))}
lost = [e for e, p in paths.items() if not os.path.isfile(p) or not os.path.getsize(p)]
if lost:
    sys.exit(f"{sys.argv[2]}: {len(lost)} events have no output, for example {lost[0]}")
PYTHON
}
drop() {   # delete entries of the run directory, given by their name in it; nothing outside RUN can be deleted
    local name
    for name in "$@"; do rm -rf "${RUN:?}/${name:?}"; done
}
finished() { [ -f "$RUN/done-$1" ] && "${@:2}" 2>/dev/null && echo "== $1: finished before, skipped"; }
outdated() {   # the steps that use the output of step $1 must be repeated as well
    local next=""
    case "$1" in
        graphs) next="knn gnn-cc";; knn) next=convert-knn;; gnn-cc) next=gnn;; gnn) next=convert-gnn;;
        convert-*) next="fit-${1#convert-} score-${1#convert-}";; fit-*) next=merge;; merge) next=score-merged;;
    esac
    for next in $next; do drop "done-$next"; outdated "$next"; done
}
begin() { echo "== $1"; drop "done-$1" "${@:2}"; outdated "$1"; }               # deletes what an unfinished step left behind
end() { "${@:2}"; touch "$RUN/done-$1"; }                                       # the check fails: the script stops, no marker

# 1. graphs. The public reader accepts the files of download.py, whole or trimmed, as they are. The builder writes
#    each graph atomically and skips those that exist, so after a crash this step continues
export COLLIDERML_SOURCE_ROOT="$DATA/data"
graphs_ok() { [ -s "$RUN/graphs/manifest.json" ] && covers "$RUN/graphs/testset" .pyg.gz; }
if ! finished graphs graphs_ok; then
    begin graphs graphs/manifest.json
    ( source scripts/pymmg_env.sh
      ${BOX[@]+"${BOX[@]}"} mltr-build-graphs --module-map "$MAP" --events-file "$RUN/events.json" --out "$RUN/graphs" )
    end graphs graphs_ok
fi

# 2. GraphMF-kNN
if ! finished knn covers "$RUN/pred/knn" /predictions.parquet; then
    begin knn pred/knn filter local-knn
    LOCAL=()                                                                    # mltr-infer refuses to run outside Slurm without mltr-local
    [ -n "${SLURM_JOB_ID:-}" ] || LOCAL=(mltr-local --out "$RUN/local-knn" --minutes 100000 --phase infer --)
    F="$RUN/filter"; mkdir -p "$F"
    ln -s "$(realpath "$(asset calibration.hitfilter.pu200_edgeaware_newgraphs.r97)")" "$F/calibration.json"
    ln -s "$(realpath "$(asset checkpoint.hitfilter.pu200_edgeaware_newgraphs.step023000)")" "$F/source_checkpoint.pt"
    ${BOX[@]+"${BOX[@]}"} ${LOCAL[@]+"${LOCAL[@]}"} mltr-infer --checkpoint "$(asset "$KNN")" --manifest "$RUN/graphs/manifest.json" --split test --events "$N" \
        --calibration "$F" --object-threshold 0.2 --mask-threshold 0.5 --out "$RUN/pred/knn"
    end knn covers "$RUN/pred/knn" /predictions.parquet
fi

# 3. GNN, then FastWalkthrough, in the published container
acorn() {   # acorn SOURCE_DIR SCRIPT ARGS...
    local src=$1 script=$2; shift 2
    local env=(/usr/bin/env "PYTHONPATH=$src:$WORK/taf/baselines/acorn:$WORK/taf/packages/tracking_core/src" PYTHONUTF8=1)
    if command -v apptainer >/dev/null; then
        apptainer exec --nv --bind "$WORK" "$WORK/acorn.sif" "${env[@]}" /opt/conda/bin/python "$script" "$@"
    elif [ -n "${ACORN_BOX:-}" ]; then                                          # a program that runs its arguments in the image
        "$ACORN_BOX" "${env[@]}" /opt/conda/bin/python "$script" "$@"
    else                                                                        # as this user, so that the files can be deleted again
        docker run --rm --gpus all --pull never --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$WORK:$WORK" -w "$WORK" "$IMAGE" \
            "${env[@]}" /opt/conda/bin/python "$script" "$@"
    fi
}
if ! finished gnn-cc covers "$RUN/pred/gnn-cc" /edge_scores.pt; then
    begin gnn-cc pred/gnn-cc gnn.ckpt
    cp "$(asset "$GNN")" "$RUN/gnn.ckpt"
    acorn "$WORK/acorn-gnn" "$WORK/taf/baselines/acorn/adapter/infer_graphs.py" --graph-root "$RUN/graphs" \
        --checkpoint "$RUN/gnn.ckpt" --manifest "$RUN/graphs/manifest.json" --split test --events "$N" --out "$RUN/pred/gnn-cc"
    end gnn-cc covers "$RUN/pred/gnn-cc" /edge_scores.pt
fi
if [ "$STAGE" = gpu ]; then echo "GPU steps finished: $RUN"; exit 0; fi
if ! finished gnn covers "$RUN/pred/gnn" /predictions.parquet; then
    begin gnn pred/gnn
    acorn "$WORK/acorn-tracks" "$WORK/taf/baselines/acorn/adapter/rebuild_tracks.py" --manifest "$RUN/graphs/manifest.json" \
        --graph-root "$RUN/graphs" --scores-from "$RUN/pred/gnn-cc" --out "$RUN/pred/gnn" --builder fastwalk \
        --split test --events "$N" --workers "${WORKERS:-32}" --score-cut-cc 0.075 --walk-min 0.2 --walk-add 0.6
    end gnn covers "$RUN/pred/gnn" /predictions.parquet
fi
deactivate

# 4. our format, fit, merge, score. PY needs requirements.txt and reference/requirements-fit.txt (Python 3.12)
cd "$HERE"
rows_cover() {   # every event label of the inputs is in the event_id column of the file
    "$PY" - "$RUN/event_map.json" "$1" <<'PYTHON'
import json, sys
import pyarrow.compute as pc
import pyarrow.parquet as pq
have, f = set(), pq.ParquetFile(sys.argv[2])
for g in range(f.num_row_groups):
    have |= set(pc.unique(f.read_row_group(g, columns=["event_id"])["event_id"]).to_pylist())
lost = {e["label"] for e in json.load(open(sys.argv[1]))["events"]} - have
if lost:
    sys.exit(f"{sys.argv[2]}: {len(lost)} events are missing")
PYTHON
}
for m in knn gnn; do
    if ! finished "convert-$m" rows_cover "$RUN/sub-$m/run0.parquet"; then
        begin "convert-$m" "sub-$m"
        "$PY" reference/describe_reference.py --method "$m" --inputs "$INPUTS" --out "$RUN/sub-$m"
        "$PY" reference/convert_published.py --published "$RUN/pred/$m" --inputs "$INPUTS" --out "$RUN/sub-$m/run0.parquet"
        end "convert-$m" rows_cover "$RUN/sub-$m/run0.parquet"
    fi
done
for m in knn gnn; do
    if ! finished "fit-$m" rows_cover "$RUN/fits-$m.parquet"; then
        begin "fit-$m" "fits-$m.parquet"
        "$PY" reference/fit_parallel.py --jobs "${FIT_JOBS:-1}" --taf "$WORK/taf" --data "$DATA" --inputs "$INPUTS" --no-cleanup --threads "$THREADS" \
            --predictions "$RUN/sub-$m/run0.parquet" --out "$RUN/fits-$m.parquet"
        end "fit-$m" rows_cover "$RUN/fits-$m.parquet"
    fi
done
if ! finished merge rows_cover "$RUN/sub-merged/run0.parquet"; then
    begin merge sub-merged
    "$PY" reference/describe_reference.py --method merged --inputs "$INPUTS" --out "$RUN/sub-merged"
    "$PY" reference/merge.py --inputs "$INPUTS" --a "$RUN/sub-knn/run0.parquet" --fits-a "$RUN/fits-knn.parquet" \
        --b "$RUN/sub-gnn/run0.parquet" --fits-b "$RUN/fits-gnn.parquet" --out "$RUN/sub-merged/run0.parquet"
    end merge rows_cover "$RUN/sub-merged/run0.parquet"
fi
for m in knn gnn merged; do
    if ! finished "score-$m" test -s "$RUN/metrics-$m.json"; then
        begin "score-$m" "metrics-$m.json"
        # written again, because SIGNED_BY may have been missing the first time
        "$PY" reference/describe_reference.py --method "$m" --inputs "$INPUTS" --out "$RUN/sub-$m"
        "$PY" check.py "$RUN/sub-$m" --inputs "$INPUTS" --data "$DATA" --out "$RUN/metrics-$m.json"
        end "score-$m" test -s "$RUN/metrics-$m.json"
    fi
done
echo "finished: $RUN"
