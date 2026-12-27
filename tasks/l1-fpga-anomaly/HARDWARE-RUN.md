# Hardware run with Vivado 2025.1

We made this run on 2026-12-27, and both builds passed (`task.md`, section 13). The steps below repeat it. The files of build B are in `example/hardware_seed3/`. The rules are in `SCORING.md`, section 7.
**Do not change any file of the package.** (Comments in `build.tcl` and `l1_top.v` still say that they were not run with Vivado 2025.1. They are older than the run and stay, because the evidence holds the SHA-256 of these files.) The run is made by whoever has Vivado 2025.1. "Return" and "send" in this file mean: attach the files to the issue of the task, also after a failure.

There are two builds.

| Build | Core | Question | Expected answer |
|---|---|---|---|
| A | `example_core.v`: the score is the HT code | Do scripts, reports and parser work together? | `"status": "passed"` |
| B | example network, seed 3 (the declared seed; same form as reference R4, which is seed 2) | Does a network of this form fit the limits? | `passed`: our build gave 13,909 LUT, 5,134 FF, no DSP, no BRAM and a setup slack of +0.544 ns |

## 1. What is needed

- Vivado **2025.1** (2025.1.x is accepted), with its simulator (`xvlog`, `xelab`, `xsim`, part of the installation) and with the device files for Alveo cards. The free **Vivado ML Standard Edition is enough and needs no licence**: "AMD Alveo and
  AMD Kria cards are included as part of the ML Standard Edition", and "a license is no longer required for Vivado ML Standard Edition" (UG973 2025.1, https://docs.amd.com/r/2025.1-English/ug973-vivado-release-notes-install-license/Supported-Devices).
  This holds for 2025.1. From version 2026.1 every edition needs a licence, and Alveo parts need a paid edition or tier (AMD pages "Licensing FAQ" and "Buy Vivado").
- Python 3.9 or newer with numpy and pyarrow (`requirements.txt`); Verilator 5 **and** Icarus Verilog 11 or newer (both are used).
- 25 GB of free disk space for the run. Vivado itself took 73 GB with the device files for Alveo cards only; AMD's single-file installer has 109 GB (117.5 · 10⁹ bytes), and about the same again when unpacked. The Python steps run with 2 GB of memory. Memory for Vivado: our builds had a peak of 7 GB each; AMD names 28 GB as typical and 47 GB as peak for full designs on the equally large XCVU13P.

Set the task folder and an empty work folder, both as absolute paths without blanks. Load Vivado. All commands of this file are for bash.

```
export T=/path/to/task  W=/path/to/work
source /path/to/Vivado/settings64.sh                   # the folder depends on your installation; sets XILINX_VIVADO
cd $W
```

**Check version, device and licence** (some minutes, estimate). The list of devices does not show whether you have a licence, so the third check synthesises one register:

```
L=$(mktemp -d)
echo 'module top(input clk, input d, output reg q); always @(posedge clk) q <= d; endmodule' > $L/top.v
cat > $L/check.tcl <<'E'
puts "DEVICES=[llength [get_parts xcu250-figd2104-2-e]]"
read_verilog top.v
synth_design -top top -part xcu250-figd2104-2-e -mode out_of_context
puts "LICENCE_OK"
E
{ date; uname -a; lscpu; free -g; sha256sum $T/hardware/* $T/check.py
  command -v vivado xvlog xelab xsim; xsim -version; vivado -version
  (cd $L && vivado -mode batch -source check.tcl); echo "exit status: $?"; } 2>&1 | tee vivado-check.txt
grep -x -e 'DEVICES=1' -e 'LICENCE_OK' -e 'exit status: 0' vivado-check.txt
```

The file `vivado-check.txt` must show four paths and `v2025.1`. The last command must print these three lines, each alone:

```
DEVICES=1
LICENCE_OK
exit status: 0
```

Vivado may repeat the commands of the script in its output (`# puts "LICENCE_OK"`). Such a line does not count. If one of the three is missing, see section 5 and do not start a build.

## 2. Commands

First the data and the vectors, in the shell of section 1:

```
{ time ( set -e
  python3 -I $T/conformance/run.py                       # must end with: 0 differences
  python3 -I $T/download.py raw --parts valid test
  python3 -I $T/prepare.py raw data )                    # every line must end with: ok
} 2>&1 | tee -a prepare.txt
{ time python3 -I $T/hardware/vectors.py make raw vec; } 2>&1 | tee -a vectors.txt      # three files of about 2 GB and public.hex (2 MB)
```

Each build is one block. It stops at the first error and writes everything, also the times, to `console.txt`. The line `exit status: 0` at the end means that all commands ran. It does not mean that the limits are met; for this read `verdict.json`.

**Build A**

```
E=$W/subA/seed0/hardware; mkdir -p runA
{ ( set -euo pipefail
  for p in vivado xvlog xelab xsim; do command -v $p > /dev/null || { echo "MISSING: $p. Load settings64.sh of Vivado 2025.1"; exit 1; }; done
  PS4='+ $(date "+%F %T") '; set -x                                     # writes every command with its start time
  python3 -I $T/example/predict.py data subA HT
  mkdir -p $E/core && cp $T/hardware/example_core.v $E/core/
  python3 -I $T/hardware/parse_reports.py --core $E/core                # must print: core: text rules met
  python3 -I $T/hardware/vectors.py draw vec subA/seed0 data $E         # 5,000 events drawn at random; prints and records draw_seed
  sh $T/hardware/simulate.sh $E/core vec/released.hex  $E/released.out  $E/released.log  1
  sh $T/hardware/simulate.sh $E/core vec/canonical.hex $E/canonical.out $E/canonical.log 1
  sh $T/hardware/simulate.sh $E/core vec/shuffled.hex  $E/shuffled.out  $E/shuffled.log  1
  sh $T/hardware/simulate.sh $E/core $E/drawn.hex      $E/icarus.out    $E/icarus.log    1 iverilog
  python3 -I $T/hardware/vectors.py compare vec subA/seed0 $E
  time (cd runA && vivado -mode batch -source $T/hardware/build.tcl -tclargs $E/core $E)
  python3 -I $T/hardware/parse_reports.py $E | tee runA/verdict.json || echo "the verdict is not passed; the block goes on"
  time sh $T/hardware/simulate_netlist.sh $E $E/drawn.hex 1               # simulation of the routed netlist
  python3 -I $T/hardware/vectors.py netlist subA/seed0 $E               # writes netlist.json
); echo "exit status: $?"; } 2>&1 | tee -a runA/console.txt
```

Now read the two reports that are named below. Then:

```
{ python3 -I $T/check.py subA data --rerun all --hardware-rerun $E --report runA/report.json; echo "exit status: $?"; } 2>&1 | tee runA/check.txt
```

**Build B**, only after A has passed

```
E=$W/subB/seed3/hardware; mkdir -p runB
{ ( set -euo pipefail
  for p in vivado xvlog xelab xsim; do command -v $p > /dev/null || { echo "MISSING: $p. Load settings64.sh of Vivado 2025.1"; exit 1; }; done
  PS4='+ $(date "+%F %T") '; set -x                                     # writes every command with its start time
  python3 -I $T/example/predict.py data subB $T/example/model_seed1.json $T/example/model_seed2.json $T/example/model_seed3.json      # must print: declared seed 3
  mkdir -p $E && python3 -I $T/hardware/gen_core.py $T/example/model_seed3.json $E/core
  python3 -I $T/hardware/parse_reports.py --core $E/core                # must print: core: text rules met
  python3 -I $T/hardware/vectors.py draw vec subB/seed3 data $E         # 5,000 events drawn at random; prints and records draw_seed
  sh $T/hardware/simulate.sh $E/core vec/released.hex  $E/released.out  $E/released.log  5
  sh $T/hardware/simulate.sh $E/core vec/canonical.hex $E/canonical.out $E/canonical.log 5
  sh $T/hardware/simulate.sh $E/core vec/shuffled.hex  $E/shuffled.out  $E/shuffled.log  5
  sh $T/hardware/simulate.sh $E/core $E/drawn.hex      $E/icarus.out    $E/icarus.log    5 iverilog
  python3 -I $T/hardware/vectors.py compare vec subB/seed3 $E
  time (cd runB && vivado -mode batch -source $T/hardware/build.tcl -tclargs $E/core $E)
  python3 -I $T/hardware/parse_reports.py $E | tee runB/verdict.json || echo "the verdict is not passed; the block goes on"
  time sh $T/hardware/simulate_netlist.sh $E $E/drawn.hex 5               # simulation of the routed netlist
  python3 -I $T/hardware/vectors.py netlist subB/seed3 $E               # writes netlist.json
); echo "exit status: $?"; } 2>&1 | tee -a runB/console.txt
```

Read the two reports, then:

```
{ python3 -I $T/check.py subB data --rerun all --hardware-rerun $E --report runB/report.json; echo "exit status: $?"; } 2>&1 | tee runB/check.txt
```

**Read two reports yourself** in each build, before `check.py`. No program decides on them. An exception report without an exception says `No valid timing exceptions found.` in 2025.1, as in 2022.2.

- `exceptions.rpt` must list no timing exception (false path, multi-cycle path, minimum or maximum delay). `clock.xdc` sets none.
- `check_timing.rpt`: `no_clock`, `unconstrained_internal_endpoints` and `loops` must be 0. The parser reads the same three numbers from `timing.rpt`. Ports without input or output delay are expected: the module is built alone.

**The script `simulate_netlist.sh` ran unchanged with Vivado 2025.1.** If it stops on your machine for a reason that has nothing to do with the circuit, such as an option or a path, you may start the three commands in it by hand with a corrected option; keep the test bench, the netlist, the input file and `+wait=40`, and return
your commands and all messages. Then go on as described next. `+wait=40`: `glbl.v` holds all flip-flops in reset for the first 100 ns, which is 20 clocks; without the wait the first events are lost.

**If only the netlist simulation failed**, repeat it without a new build. The routed netlist and the drawn events are kept. In the shell of section 1, for build A (for B: `X=B E=$W/subB/seed3/hardware N=5`):

```
X=A E=$W/subA/seed0/hardware N=1
{ ( set -e; time sh $T/hardware/simulate_netlist.sh $E $E/drawn.hex $N
  python3 -I $T/hardware/vectors.py netlist $(dirname $E) $E ); echo "exit status: $?"; } 2>&1 | tee -a run$X/console.txt
```

After `exit status: 0`, run the command `check.py` of the build again. If you started the three commands by hand, run only the line `vectors.py netlist`, and send your commands.

The option `--hardware-rerun` says that the evidence comes from your own build and simulation, which is true here. Use it only then.

For somebody else's submission, the evaluator runs `check.py` as `SCORING.md`, section 3.1, says (read-only mounts, `--program-user`), and afterwards `new_events.py` (section 6.1). `simulate.sh` with the core and `drawn.hex` of that program takes the same arguments as above.

The number at the end of the `simulate.sh` lines, 1 in build A and 5 in build B, is the number of clocks per event; 5 is one bunch crossing. The core of B needs at least 3; with 1 its scores are wrong. The line with
` iverilog` runs the 5,000 drawn events in the second simulator. Draw once for each build and do not repeat it for another result. You act here for the submitter and for the evaluator, so one folder serves both. A participant leaves out the line `draw` and uses `vec/public.hex` in the place of `$E/drawn.hex`.

## 3. Run time

| Step | Time | Basis |
|---|---|---|
| Download and preparation | 10 to 60 minutes | estimate, depends on the network |
| Vectors | 8 minutes | our run on a busy laptop |
| Simulation, each form, Verilator | 2 to 4 minutes for A, 4 to 10 minutes for B | our runs on the same laptop |
| Drawn events in Icarus | seconds for A, under 1 minute for B | our run |
| Simulation of the routed netlist | 17 seconds for A, 6 minutes for B | our run with 2025.1, one node of NERSC Perlmutter, 32 threads |
| Vivado, build A | 5 minutes | the same |
| Vivado, build B | 8 minutes | the same |

## 4. Pass criteria

| Step | A | B |
|---|---|---|
| Each `RESULT` line | events = scores = 6357155, `latency_edges=1 ii=1 latency_errors=0` | the same with `latency_edges=10 ii=5` |
| `RESULT` line of Icarus | events = scores = 5000, the same latency | the same |
| `vectors.py compare` | the four mismatch numbers are 0 | the same |
| End of `vivado.log` | `BUILD FINISHED` | `BUILD FINISHED` |
| `RESULT` line of the netlist | events = scores = 5000, `latency_edges=1 ii=1 latency_errors=0` | the same with `latency_edges=10 ii=5` |
| `vectors.py netlist` | `mismatches` 0 | the same |
| `exceptions.rpt`, `check_timing.rpt` | read by hand: no exception; the three numbers are 0 | the same |
| `parse_reports.py` | `"status": "passed"` | `passed`, or `failed` with only `LUT`, `FF`, `WNS`, `WHS` or `routing not complete` as reasons, or `nets with routing errors is not 0` |
| `check.py`, last line | `"verification": 2`, `"claim": null`, `physics part: no level` (HT alone meets no level) | `physics part: L2`, `score` 0.99507. If the hardware passed: `"verification": 2`, `"milestone": "L2"`. If not: `"verification": 1`, `"milestone": null` |

In A the reports should show about 1,300 flip-flops (the registers of `l1_top`; our build showed 1,298), no DSP and no memory. If the number is far lower, `DONT_TOUCH` did not work: report this.

## 5. If something fails

| What happens | What to do |
|---|---|
| `sha256sum` not found | Use a Linux machine with the GNU core utilities; `build.tcl` records the SHA-256 of the sources |
| `MISSING: vivado` (or `xvlog`, `xelab`, `xsim`) | Load `settings64.sh` of Vivado 2025.1 in this shell. If only the last three are missing, install the simulator of Vivado |
| `DEVICES=0`, or no line `DEVICES` | Install the device files for Alveo cards. Do not use another part or version |
| `LICENCE_OK` or `exit status: 0` is missing | Read the first line with `ERROR` in `vivado-check.txt`. This device and version need no licence; return the file |
| Vivado does not start and names a missing system library, for example `libtinfo.so.5` | Run `sudo $XILINX_VIVADO/scripts/installLibs.sh` (needs administrator rights), then the check of section 1 again. If `XILINX_VIVADO` is empty, the folder `scripts` is next to your `settings64.sh` |
| `prepare.py` prints `MISMATCH` | Delete `raw` and `data`, download again. If it happens again, stop and return the output |
| `simulate.sh` stops while compiling | Return the messages and `verilator --version`. Without Verilator the run cannot be completed |
| `drawn.json exists`, or `remove the old vectors first` | The step was done before. For a new build, rename `subA` and `runA` (or `subB` and `runB`) first and keep both. For new vectors, delete the folder `vec` |
| A mismatch, or another latency than above | Stop. Return the `.log` files and `simulation.json` |
| `parse_reports.py --core` names a broken rule | Return the message; this is an error of the package. (For the output of an HLS tool: `hardware/clean_rtl.py`, then simulate and build again) |
| `simulate_netlist.sh` does not start or finds no library | See the note in section 2, and repeat only this step with the commands there. Without this step `check.py` gives `verification` 1; return everything else |
| `exceptions.rpt` lists an exception, or a number in `check_timing.rpt` is not 0 | Return both reports and say so; the build does not count |
| Vivado stops with an error | Return `vivado.log` and `console.txt`. Do not edit `build.tcl` |
| Build A fails a limit | Return everything and do not start B |
| Build B fails LUT, FF, slack or routing | This differs from our build, which met the limits. R4 stays the physics reference. Do not tune the core or the options. Return everything and stop |
| Vivado runs out of memory | Say how much memory the machine has and return `vivado.log` |

**Reasons in `verdict.json` and `check.txt`.** `parse_reports.py` prints them after `failed:`, and `check.py` repeats them in its message. An asterisk stands for a name or a number.
The parser stops at the first text that it cannot read; later reasons are then missing. "All" means the files of section 6. Never edit a report or a program of the package.
"New build" means: rename the folders `sub*` and `run*`, keep them, and run the whole block again. For your own core, "Stop" means: repair the core, then simulate and build again.

| Reason | Meaning | What to do | What to send |
|---|---|---|---|
| `LUT = * > *`, `FF = * > *` | The circuit is too large | A: stop. B: a valid result | All |
| `LATCH = * > *`, `DSP = * > *`, `BRAM18 = * > *`, `URAM = * > *` | A kind of cell that is limited or forbidden | A and B should use none of them. Stop | All |
| `WNS = * < 0`, `WHS = * < 0`, `WPWS = * < 0` | The circuit is too slow (setup, hold or pulse width) | A: stop. B: a valid result for `WNS` and `WHS`; with `WPWS` something is wrong with the clock | All |
| `routing not complete`, `route_status.rpt: nets with routing errors is not 0` | Vivado could not connect all nets, or found no net | A: stop. B: a valid result | All, and `tail -n 200 run*/vivado.log` |
| `route_status.rpt: * is not 0` with another name | Nets or pins are counted as unrouted, unplaced or partially routed. Our two builds had 0 everywhere | Stop. No new build | `route_status.rpt` and `tail -n 200 run*/vivado.log` |
| `check_timing, * = *` | Registers without a clock, paths without a limit, or a loop of logic. The slack does not cover them | Stop | `timing.rpt`, `check_timing.rpt`, core |
| `clocks.rpt must list exactly one clock of 5.000 ns, found *`, `the Clock Summary of timing.rpt must list the clock of clocks.rpt, found *` | Another clock than that of `clock.xdc`, or the parser misreads the table | Stop | `clocks.rpt`, `timing.rpt` |
| `*: not found`, `*: contradictory lines`, `* is not a number`, `negative value`, `damaged line: *`, `tool version not readable`, `no Design Timing Summary in timing.rpt`, `Design Timing Summary row has * entries, expected 12`, `no clock table in clocks.rpt` | The parser does not know this form of the report, or the file is cut off | See whether `vivado.log` has the line `BUILD FINISHED` and whether the disk is full. If the disk was full: new build. Otherwise this is an error of the package | All reports `*.rpt`, `vivado.log` |
| `* is not from a routed design` | The report shows a state before routing | Stop | The report, `vivado.log` |
| `* is not from Vivado 2025.1` | Another version of Vivado | Load version 2025.1. New build | `vivado-check.txt` |
| `* is not for xcu250-figd2104-2-e`, `timing.rpt: speed grade is not -2`, `built for another part, or no tool version` | Reports of another device, or a changed `build.tcl` | Compare `hardware/` with the pinned version of the package. If it is unchanged, stop | All reports, `build.json` |
| `the reports and build.json come from different tool versions` | Files of two builds are mixed | New build | `build.json`, all reports |
| `* is missing or unreadable` | A step before did not finish | `simulation.json`: run the simulations and `vectors.py compare`. Other files: read the first `ERROR` in `vivado.log`, then new build | `console.txt`, `vivado.log` |
| `* is a hand-written example of this package` | A file from `tests/fixtures` | Remove it. New build | Nothing |
| `build.json: l1_top.v, build.tcl or clock.xdc is not the file of this package` | The build used other files than those in `$T` | Compare `hardware/` with the pinned version of the package, and get it again if needed. New build | `build.json`, the output of `sha256sum $T/hardware/*` |
| `the folder core is missing, empty or holds other files than *` | Only `.v`, `.sv`, `.mem` and `.dat` files may be there, and no folders | Remove the other files. New build | The output of `ls -la $E/core` |
| `build.json and simulation.json must list the SHA-256 of the files in the folder core` | The core changed after the simulation or after the build | New build | `build.json`, `simulation.json` |
| `build.json and simulation.json must be objects`, `simulation.json: * must be an integer`, `simulation.json: scores_sha256 must be a string`, `repeated key`, `* is not JSON`, or a message with `line * column *` or `recursion` | One of the two files is damaged | Run `vectors.py compare` again. If this does not help, new build | Both files |
| `latency * edges`, `initiation interval *` | The core needs more than 10 clock edges, or more than 5 clocks per event; or no score came out | Stop | The `.log` files, `simulation.json`, core |
| `mismatches_* = *`, `latency_errors = *` | The core gives other scores than the model, or its latency changes | Stop | The `.log` files, `simulation.json`, core |
| `simulated * events, expected *`, also `with Icarus` | A simulation ended early, or the vectors are not complete | Look for a full disk. Make the vectors again, then new build | The `.log` files, the output of `ls -l vec` |
| `the simulation was compared with other score files` | The score files changed after `vectors.py compare`, or it got another seed folder | Run `compare` with the right folder. If the scores changed, new build | `simulation.json` |
| `core: *` | The source text breaks a rule: `switches synthesis off or on`, `` directive `* ``, `double backtick`, `system task or function $*`, `$* names no .mem or .dat file`, `reference to *`, `bind`, `module name * is used by the package`, `module * is defined twice`, `no module l1_core` | A and B: an error of the package. Your own core: change the line, or use `clean_rtl.py`; then new build | The message, core |
| `not supplied` | The folder of the evidence does not exist | Correct the path in the command | Nothing |

Only `check.py --hardware-rerun` can give these reasons:

| Reason | Meaning | What to do | What to send |
|---|---|---|---|
| `netlist.json: *`, `netlist.json: integers are missing` | The netlist simulation did not run to its end, or the file is damaged | Repeat only the netlist simulation (section 2) | `console.txt`, `netlist.log` |
| `l1_top_funcsim.v, build.json and netlist.json do not belong together` | The netlist simulation is older than the build | Repeat only the netlist simulation. If the reason stays, new build | `build.json`, `netlist.json` |
| `netlist.json and simulation.json must name the same draw_seed*` | `vectors.py draw` was left out, or `compare` ran before it | Run the Icarus line with `drawn.hex`, `compare` and the netlist simulation. Never draw twice | `drawn.json`, `simulation.json`, `netlist.json` |
| `netlist simulated with * events, expected *` | The netlist simulation ended early | Look for a full disk. Repeat only the netlist simulation | `netlist.log`, `console.txt` |
| `the netlist behaves differently from the RTL: *` | The routed circuit and the RTL differ, or our script is wrong. `x` values in `netlist.out` count as a difference | Stop | `netlist.log`, `netlist.out`, `netlist.json`, `l1_top_funcsim.v` |
| `the netlist was compared with other score files` | `vectors.py netlist` got another seed folder | Run this command again with the right folder | `netlist.json` |
| `built from other source files than the submission`, `latency or initiation interval differs from the submission` | The evaluator built another core, or used another number of clocks per event | Copy the submitted core again, use the same number, new build | Both `build.json` and both `simulation.json` |

## 6. Files to return, for each build

- the folder `seed*/hardware/` with its folder `core/`: `utilization.rpt`, `timing.rpt`, `route_status.rpt`, `clocks.rpt`, `drc.rpt`, `check_timing.rpt`, `exceptions.rpt`, `l1_top_funcsim.v`, `build.json`, `simulation.json`, `drawn.json`, `netlist.json` and the five `.log` files. The other `.out` files are not needed; `routed.dcp` only if it
  is easy to send;
- `runA/` or `runB/`: `vivado.log`, `console.txt` (all commands with their times), `verdict.json`, `report.json`, `check.txt`;
- once: `vivado-check.txt` (version, licence, machine, SHA-256 of the scripts), `prepare.txt` if you made the data here, and `vectors.txt`;
- `netlist.out` too, if the netlist has mismatches.

## 7. What our run settled

- A routed L2 is possible with the example network: 13,909 LUT, 5,134 FF, setup slack +0.544 ns.
- The parser reads the reports of 2025.1 for this out-of-context module.
- `simulate_netlist.sh` works as written, and the routed netlist gives the scores of the RTL for the 5,000 drawn events.
- Without an exception, `exceptions.rpt` says `No valid timing exceptions found.`
- `DONT_TOUCH` keeps the boundary registers: build A has 1,298 flip-flops.
