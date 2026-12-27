# Sources for l1-fpga-trigger (read 2026-12-23 to 2026-12-25)

## Data
| Fact | Where |
|---|---|
| Title, date, CC0, file sizes, creator "CMS Collaboration" | https://zenodo.org/api/records/21787779 (metadata and `files`) |
| SHA-256 | `sha256sums.txt` of the record |
| Runs 396102 and 398183; event counts per part and sample; splits, seed 42; units; saturation codes; `jetRawEt` zero in data; 178/158/145 trigger algorithms; `haa-4b-ma15` overlay; CMS Collaboration Board approval of 15 May 2026; producer commit `16dcaac` | `README.md` of the record. Sums over the 20 signals (7,806,945 valid, 5,205,986 test) computed by us from its table; their total 13,012,931 equals the total stated there |
| Bit widths, field meanings, LHC slot count | https://github.com/bb511/adl1t_datamaker `docs/README.md`; MIT licence from the GitHub API |
| Mirror state (`1ee435fc…`, modified 2026-12-16) | https://huggingface.co/api/datasets/CERN/anomaly_detection_cmsl1t |
| Hackathon baselines, 100,000-event cap, four signals, inputs of `signal_hunters` | https://github.com/tm1307/hackathon_ADatL1: `LEADERBOARD.md`, `config/baseline.yml`, `leaderboard/score.py`, `submissions/signal_hunters/inputs.yml` |

## Papers (arXiv PDF text)
| Fact | Where |
|---|---|
| Deployed AXOL1TL and CICADA: latency, cycles, clock, parameters, resources | 2612.22273 Table 1 |
| About 110 kHz L1 output, about 1 kHz total at medium working points, 740 million unique events | 2612.22273 section 2 and summary |
| Data and simulated zero bias both used as background | 2612.22273 Fig. 3 |
| AXOL1TL inputs, 28-15-8 encoder, score Σ μ² | 2612.22273 sections 4.4.1 to 4.4.3, Eq. (4) |
| Student at 3, 4, 8 bits: routed resources, VU13P part number, 200 MHz target | 2609.15295 section 6.1, Table 6; physics in Tables 5 and 7 |
| Symbolic student: nine cycles, one event per clock, Vitis HLS and Vivado 2025.1, resources | 2611.30896 firmware section, Table 6; physics in Tables 4 and 5 |
| Flow models: routed on xcu250, Vivado 2025.1 | 2508.11594 Tables 1 to 3 |
| CICADA student variants, 6.25 ns cycle, "pre-place-and-route" | 2510.15672 Table 1 |
| (V)AE on VU9P: HLS estimates, latency, II | 2108.03986 Table III (Virtex-7 values in Table IV; physics in Tables I, II) |

## Tools
| Fact | Where |
|---|---|
| hls4ml 1.4.0, da4ml 0.6.0, Alkaid 0.8.2, HGQ2 0.3.0 and licences | PyPI JSON API of each package |
| Front ends, tested tool versions | hls4ml repository `docs/intro/status.rst` |
| Commands and options used in `hardware/build.tcl` | AMD UG835, Vivado Tcl Command Reference, version 2025.1 (docs.amd.com). `-global_retiming` replaces `-retiming`, which is only in the argument list and no longer in the syntax line |
| `write_verilog -mode funcsim`, `check_timing`, `report_exceptions` | AMD UG835 2025.1, pages of these commands; UG906 2025.1, "Check Timing Section" and "Report Exceptions" |
| Simulation of a routed netlist: `xvlog`, `xelab`, `xsim`, library `unisims_ver`, `glbl.v`, reset during the first 100 ns | AMD UG900 2025.1, "Generating a Functional Netlist", "UNISIM Library", "Using Global Reset and 3-State", "Running Functional and Timing Simulation" |
| Alveo parts are in the free Standard edition of 2025.1, which needs no licence; Virtex UltraScale+ (VU13P) appears only in the Enterprise column | AMD UG973 2025.1, page "Supported Devices" (docs.amd.com) |
| From 2026.1 every edition needs a licence; Alveo parts belong to the paid editions and a tier of their own | AMD pages "Licensing FAQ" and "Buy Vivado" (www.amd.com) |
| More than 200 VU13P in the future CMS Level-1 trigger | PoS(EPS-HEP2023)534, https://pos.sissa.it/449/534/pdf |
| Alkaid is the renamed da4ml; bit-exact | hls4ml `docs/advanced/da.rst`; bit-exact RTL also in 2609.15295 section 6 |

## Measured by us (2026-12-23)
- All three SHA-256 values confirmed after download; value hashes of every prepared sample in `reference/data_hashes.json`.
- V equals `L1bit` in every event of `train`, `test` (without `haa-4b-ma15`) and the prepared samples of `valid`.
- Menu acceptance, R0, example network: `make_reference.py`, `check.py`. `ET.Et` and sum of object Et: our script, not in the package.
- Fingerprint AUC and trees trained on one signal: LightGBM 4.7.0, 250 trees, 63 leaves; our script, not in the package. Column comparison: the same.
- Jackknife against bootstrap: our script, not in the package. Overlap of the parts: `split_check.py`.
- Seeds are final decisions with prescale 1 only: adl1t_datamaker `docs/README.md`, section on seeds.

- Simulation: Verilator 5.032 and Icarus of Debian 13; resource estimate: Yosys of Debian 13, `synth_xilinx -family xcup`, whole `l1_top`, LUT1 to LUT6 cells added: seed 1: 15,000 LUT, 4,287 flip-flops, 3,712 CARRY4 and 573 inverters; seed 2: 14,262 LUT, 4,191 flip-flops, 3,481 CARRY4 and 550 inverters; seed 3: 14,504 LUT, 4,222 flip-flops, 3,676 CARRY4 and 630 inverters. First version of the core with one event per clock, seed 2: 38,343 LUT, 4,755 flip-flops, 7,957 CARRY4.
- Routed-netlist step, tried without Vivado: netlist of the core of seed 2 and of `example_core.v` from Yosys 0.52 (`synth_xilinx -family xcup -flatten -noiopad`), UNISIM models of https://github.com/Xilinx/XilinxUnisimLibrary, Icarus 12.0: seed 2, 5,000 events, no difference, 36 minutes; `example_core.v`, 2,000 events, no difference with `+wait=40`, and the first 19 events lost without it.
- Numbers on wrong passes in `SCORING.md`, section 5: simulation of the independent implementer (3,000 trials, 8 settings, true ratios 1.00 and 1.10).

## Real HLS output used to test the text rules and `hardware/clean_rtl.py` (read 2026-12-24; not in the package)

| Repository on GitHub, commit | Licence stated | What it is | Result |
|---|---|---|---|
| lolbraa/HLS4ML_testbench_KV260 `0722131b96b2` | none | hls4ml, Vitis HLS 2023.2 and 2025.2: three outputs, one with strategy `latency` and two with da4ml | met the rules as they are |
| the same | none | hls4ml with AXI master, 53 files | the network and its AXI files are cleaned (one `translate_off` region); with the AXI wrapper as top it stops: floating-point IP core |
| fastmachinelearning/hls4ml-live-demo `6fb53227913b` | none | hls4ml, Vivado HLS | the network meets the rules; with the wrapper it stops: floating-point IP core |
| sergojin/dnn_emtf_NN `cda81bdcb85c` | none | trigger network, Vivado HLS, 63 files, ROMs as `.dat` | met the rules |
| rianbrooksflynn/transformer-synthesis `ce1ea09a3963` | none | attention block, Vitis HLS 2023.2, ROMs | met the rules |
| bsemerdzhiev/HPC `5870fd6488b4` | none | small network, Vitis HLS 2025.2 | met the rules |
| TJSreeharish/Swarn_sorter_window `9fb81dab8851` | MIT | Vitis HLS 2025.2, 62 files | met the rules |
| jiwoonl/Event-Driven-Spiking-Neural-Network-Accelerator-for-FPGA `0cb171b9b4f5` | MIT | Vitis HLS, 5 files | one `translate_off` region removed |
| Xilinx/AlveoLink `e8aabf39c3b3`, suisuisi/FPGA_Library `1e3352519887`, Xilinx/kria-dfx-hw `78a12368898b` | MIT | Vitis HLS | `translate_off` region with an `` `include `` of a deadlock monitor removed |
| byuccl/bfasst `81ac577881e6` | not clear | `conv_layer_hls` of Koios, Vitis HLS | four `` `ifdef `` blocks resolved, an unused file left out |
| da4ml 0.6.0, Alkaid 0.8.2, run by us on a 16-12-4 network with a table | LGPL (the tools) | Verilog of the tools | da4ml: files flattened into one folder; Alkaid: two malformed Verilator comments removed |

- Same circuit, Yosys 0.52: the original as synthesis reads it and the cleaned copy give the same netlist after `proc; flatten; opt_clean` for kria add_sub (276 cells), the spiking network (494), AlveoLink (5,153), canny (6,238) and Koios (7,422). `equiv_induct` proves the first two. With one `+` changed to `-` the proof fails, as it must.
- After the last changes of the program all of these were cleaned again, da4ml and Alkaid with newly made networks: every output file is the same as from the version before. The Yosys comparison above and the simulation below were made with that version.
- Whole path: cleaned da4ml and Alkaid RTL in an `l1_core` wrapper, 3,000 events with `simulate.sh`: no difference to the prediction of the tools, in Verilator and in Icarus.
- Vivado sets the macro `SYNTHESIS`; comments that switch synthesis; system tasks that synthesis ignores: AMD UG901 2025.1, pages on Verilog macros, "TRANSLATE_OFF/TRANSLATE_ON" and "Verilog System Tasks and Functions" (docs.amd.com).

## Published Vivado reports used to check the parser (excerpts in `tests/fixtures/real/`, first line of each file gives the path)
Repositories on GitHub: uw-acme/HLS4ML_VS_MANUAL (2019.1, VU13P), Aaddy-1/hgq-jetformer, munetomo-maruyama/mmRISC-2 (2025.1), Nero7991/llm.vhdl, dawsonjon/FPGA-TX, Jondalar/TRX64U-MultiCore (2024.1, design state after
post-route optimisation), KaidenHsu/DLab (2025.1.1: timing, route status, utilization after placement).
The part `check_timing` was read in the reports of 2025.1, 2025.1.1 and 2025.2 (hgq-jetformer). The report of 2019.1 has no numbers behind the names. No published exception report of 2025.1 without an exception was found; our own is in `example/hardware_seed3/`.

## Measured by us, scripts not in the package
- `tauIso` fractions, correlation between signals, mean pileup of the two runs, nature of the algorithms that are not shared.

- Official build of 2026-12-27: Vivado 2025.1 (build 6140274), `xcu250-figd2104-2-e`, speed file `-2 PRODUCTION 1.28`, no licence file installed, on a CPU node of NERSC Perlmutter. `example_core.v`: 2 LUT, 1,298 FF, setup slack +4.494 ns; example network, seed 3: `task.md`, section 13. SHA-256 of the routed netlists: `b531db266fbffa3a36295664d0ac452dd9747207122f8b4aeb100cb35300a4ab` and `63258544a0873738ed390c208b204c7fe7210bdd877658c75f7a23c72c4f4b52`.
- Trial build of 2026-12-25: Vivado 2022.2 (build 3671981), `xcu250-figd2104-2-e`, speed file `-2 PRODUCTION 1.28`, no licence installed. `example_core.v`: 2 LUT, 1,298 FF, setup slack +4.480 ns; example network, seed 3: `task.md`, section 13. SHA-256 of the routed netlists: `ee217c441d8d977b53d96a9a0666e698b376096b1c4e173b9e1daa856e6fb5dd` and `97d1cfed6fe2c7bd3ff6b9b6bbd11f8f57c5f919467d7b45e9dddbf6fdb1923d`.
- Equal size of the two parts: `get_property` of `LUT_ELEMENTS` (1,728,000), `FLIPFLOPS` (3,456,000), `DSP` (12,288), `BLOCK_RAMS` (2,688), `ULTRA_RAMS` (1,280) and `SLRS` (4) in Vivado 2022.2.

## Our choices
- α values, resource budget, 70 % cut for counted signals, family grouping, 0.9 tolerance, 1 percentage point minimum gain, four of six families (L4: four of five without M), 20 jackknife groups.
- Levels of 10 % and 30 % equivalent luminosity.

## Not verified
- References R1 to R3; a second, independent official build.
- Whether XCU250 and XCVU13P are the same silicon: no statement of AMD found.
- Vivado 2025.1: published timing, route status and placed utilization reports of 2025.1 or 2025.1.1 were read by the parser. Clock reports and routed utilization reports of 2025.1 come from our own builds only.
- Whether other papers report results on this data set: one arXiv search found none.
- How much of a Level-1 gain survives the high-level trigger and the offline selection; overlap with AXOL1TL and CICADA.
