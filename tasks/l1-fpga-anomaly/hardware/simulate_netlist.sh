#!/bin/sh
# sh simulate_netlist.sh EVIDENCE_DIR INPUT.hex [II]     simulation of the routed netlist EVIDENCE_DIR/l1_top_funcsim.v with the Vivado simulator
# Needs xvlog, xelab, xsim, the library unisims_ver and glbl.v of the same Vivado installation (source settings64.sh first).
# The options are those of UG900 2025.1. Run with Vivado 2025.1 (task.md, section 13).
set -e
abs() { echo "$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; }
here=$(cd "$(dirname "$0")" && pwd)
dir=$(cd "$1" && pwd); in=$(abs "$2")
ii=${3:-1}
glbl=${XILINX_VIVADO:?run settings64.sh of Vivado first}/data/verilog/src/glbl.v
work=$(mktemp -d)
cd "$work"
xvlog "$here/tb.v" "$dir/l1_top_funcsim.v" "$glbl"
xelab -L unisims_ver -s netlist work.tb work.glbl
xsim netlist -R -testplusarg "in=$in" -testplusarg "out=$dir/netlist.out" -testplusarg "ii=$ii" -testplusarg "wait=40" > "$dir/netlist.log"
cd /
rm -rf "$work"
grep RESULT "$dir/netlist.log"
