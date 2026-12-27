# vivado -mode batch -source build.tcl -tclargs CORE_DIR OUT_DIR
# Out-of-context synthesis, placement and routing of l1_top with the submitted l1_core.
# Checked: Tcl syntax and control flow in tclsh with stub commands, and every command and option against UG835 2025.1. Run with Vivado 2022.2 in a trial (task.md, section 13), not yet with 2025.1.
if {[llength $argv] != 2} { puts "ERROR: two arguments are needed: CORE_DIR OUT_DIR"; exit 1 }
set core [file normalize [lindex $argv 0]]
set out  [file normalize [lindex $argv 1]]
set here [file dirname [file normalize [info script]]]
set part xcu250-figd2104-2-e
if {![regexp {^2025\.1(\.\d+)?$} [version -short]]} { puts "ERROR: Vivado 2025.1 is required, found [version -short]"; exit 1 }
set v   [lsort [glob -nocomplain -directory $core *.v]]
set sv  [lsort [glob -nocomplain -directory $core *.sv]]
if {[llength [concat $v $sv]] == 0} { puts "ERROR: no .v or .sv file in $core"; exit 1 }
foreach f [glob -nocomplain -directory $core *] {
    if {![regexp {^[A-Za-z0-9_.-]+\.(v|sv|mem|dat)$} [file tail $f]] || ![file isfile $f]} { puts "ERROR: $f: only .v, .sv, .mem and .dat files are allowed"; exit 1 }
}
# SHA-256 of the sources, written before the build starts; env -u keeps the libraries of Vivado away from sha256sum
proc sha {f} { return [lindex [exec env -u LD_LIBRARY_PATH sha256sum $f] 0] }
proc table {files} {
    set r {}
    foreach f [lsort $files] { lappend r "\"[file tail $f]\": \"[sha $f]\"" }
    return "{[join $r {, }]}"
}
set package [table [list $here/l1_top.v $here/build.tcl $here/clock.xdc]]
set sources [table [glob -directory $core *]]
file mkdir $out
foreach f [glob -nocomplain -directory $core *.mem *.dat] { file copy -force $f [pwd] }
read_verilog $here/l1_top.v
foreach f $v   { read_verilog $f }
foreach f $sv  { read_verilog -sv $f }
read_xdc $here/clock.xdc
synth_design -top l1_top -part $part -mode out_of_context -flatten_hierarchy rebuilt -global_retiming on
opt_design
place_design
phys_opt_design
route_design
phys_opt_design
report_utilization    -file $out/utilization.rpt
report_timing_summary -file $out/timing.rpt
report_route_status   -file $out/route_status.rpt
report_clocks         -file $out/clocks.rpt
report_drc            -file $out/drc.rpt
check_timing -verbose -file $out/check_timing.rpt
report_exceptions     -file $out/exceptions.rpt
write_verilog -force -mode funcsim $out/l1_top_funcsim.v
write_checkpoint -force $out/routed.dcp
set f [open $out/build.json w]
puts $f "{\"vivado\": \"[version -short]\", \"part\": \"$part\", \"package\": $package, \"core\": $sources, \"netlist\": \"[sha $out/l1_top_funcsim.v]\"}"
close $f
puts "BUILD FINISHED: $out"
