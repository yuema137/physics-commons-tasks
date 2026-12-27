// Fixed top module of the task. The submission supplies the module l1_core; this file may not be changed.
// The input and output registers are the two ends of the latency count (SCORING.md section 7).
// Simulated with Verilator and Icarus; never run with Vivado.
`timescale 1ns / 1ps
module l1_top (
    input  wire          clk,
    input  wire          in_valid,
    input  wire [1283:0] x,
    output wire          out_valid,
    output wire [15:0]   score
);
    (* DONT_TOUCH = "true" *) reg [1283:0] x_r = 0;
    (* DONT_TOUCH = "true" *) reg          v_r = 0;
    (* DONT_TOUCH = "true" *) reg [15:0]   score_r = 0;
    (* DONT_TOUCH = "true" *) reg          ov_r = 0;
    wire        cv;
    wire [15:0] cs;
    always @(posedge clk) begin
        v_r <= in_valid;
        if (in_valid) x_r <= x;
        ov_r <= cv;
        if (cv) score_r <= cs;
    end
    l1_core core (.clk(clk), .in_valid(v_r), .x(x_r), .out_valid(cv), .score(cs));
    assign out_valid = ov_r;
    assign score = score_r;
endmodule
