#!/bin/sh
# sh simulate.sh CORE_DIR INPUT.hex OUTPUT.out LOG [II] [verilator|iverilog]     bit-exact simulation of the RTL with an open-source tool
# All .v and .sv files of CORE_DIR are read, as in build.tcl; .mem and .dat files are copied next to the simulation.
set -e
abs() { echo "$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; }
here=$(cd "$(dirname "$0")" && pwd)
core=$(cd "$1" && pwd); in=$(abs "$2"); out=$(abs "$3"); log=$(abs "$4")
ii=${5:-1}
tool=${6:-verilator}
work=$(mktemp -d)
cd "$work"
files=$(find "$core" -maxdepth 1 \( -name '*.v' -o -name '*.sv' \) | LC_ALL=C sort)
find "$core" -maxdepth 1 \( -name '*.mem' -o -name '*.dat' \) -exec cp {} . \;
if [ "$tool" = verilator ]; then
    verilator --binary --timing -O3 -Wno-fatal -Wno-lint --top-module tb -GII="$ii" --Mdir obj -o sim "$here/tb.v" "$here/l1_top.v" $files > build.log 2>&1 || { cat build.log; exit 1; }
    obj/sim "+in=$in" "+out=$out" > "$log"
else
    iverilog -g2012 -s tb -P tb.II="$ii" -o sim "$here/tb.v" "$here/l1_top.v" $files
    vvp -n sim "+in=$in" "+out=$out" > "$log"
fi
cd /
rm -rf "$work"
grep RESULT "$log"
