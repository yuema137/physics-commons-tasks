// Smallest possible l1_core: the score is the released HT code (reference R0 "HT"). Latency 1 edge, II 1.
// HT.Et is column 141 of the input word, bits [1203:1192] (python -I hardware/bit_map.py prints all positions). Simulated with Verilator and Icarus.
`timescale 1ns / 1ps
module l1_core (
    input  wire          clk,
    input  wire          in_valid,
    input  wire [1283:0] x,
    output wire          out_valid,
    output wire [15:0]   score
);
    assign out_valid = in_valid;
    assign score = {4'b0, x[1203:1192]};
endmodule
