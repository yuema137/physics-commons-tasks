// Test bench: feeds one event every II cycles from +in=FILE (hex words), writes the scores to +out=FILE and measures the latency.
// +ii=N: clocks between two events (default: parameter II).
// +wait=N: clocks before the first event (default 0). A netlist with UNISIM cells is held in reset by glbl.v for 100 ns = 20 clocks.
// Latency = number of clock edges from the one that loads x_r to the one that loads score_r. Run with Verilator and Icarus (simulate.sh).
`timescale 1ns / 1ps
module tb;
    parameter II = 1;
    reg clk = 0;
    always #2.5 clk = ~clk;
    reg          in_valid = 0;
    reg [1283:0] x = 0;
    reg [1283:0] w;
    wire         out_valid;
    wire [15:0]  score;
    l1_top dut (.clk(clk), .in_valid(in_valid), .x(x), .out_valid(out_valid), .score(score));

    reg [8*512-1:0] fin, fout;
    integer fi, fo, r, phase = 0, idle = 0, sent = 0, got = 0, lat = -1, bad = 0, eof = 0, pause = 0, step = II;
    integer cyc = 0;
    integer when_in [0:63];
    initial begin
        if (!$value$plusargs("in=%s", fin) || !$value$plusargs("out=%s", fout)) begin $display("need +in= and +out="); $finish; end
        if (!$value$plusargs("wait=%d", pause)) pause = 0;
        if (!$value$plusargs("ii=%d", step)) step = II;
        fi = $fopen(fin, "r");
        fo = $fopen(fout, "w");
        if (fi == 0 || fo == 0) begin $display("cannot open files"); $finish; end
    end
    // drive on the falling edge, sample on the rising edge
    always @(negedge clk) begin
        in_valid <= 0;
        if (pause > 0) pause = pause - 1;
        else begin
        if (phase == 0 && !eof) begin
            r = $fscanf(fi, "%h", w);
            if (r == 1) begin x <= w; in_valid <= 1; end else eof = 1;
        end
        phase = (phase + 1) % step;
        end
    end
    always @(posedge clk) begin
        cyc = cyc + 1;
        if (in_valid) begin when_in[sent % 64] = cyc; sent = sent + 1; end
        // out_valid is seen here one edge after the edge that loaded score_r
        if (out_valid) begin
            if (got >= sent) bad = bad + 1;
            else if (lat < 0) lat = cyc - 1 - when_in[got % 64];
            else if (lat != cyc - 1 - when_in[got % 64]) bad = bad + 1;
            $fwrite(fo, "%04x\n", score);
            got = got + 1;
            idle = 0;
        end else if (eof) idle = idle + 1;
        if (idle > 100) begin
            $display("RESULT events=%0d scores=%0d latency_edges=%0d ii=%0d latency_errors=%0d", sent, got, lat, step, bad);
            $fclose(fo);
            $finish;
        end
    end
endmodule
