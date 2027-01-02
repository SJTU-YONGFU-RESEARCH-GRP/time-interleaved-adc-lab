`timescale 1ns/1ps
module tb_chen2014ti_tdc_cal;
    reg clk = 0, rst_n = 0, tdc_update = 0, edge_early = 1;
    reg [5:0] meas_code = 6'd40;
    wire [3:0] delay_code;
    wire locked;

    chen2014ti_tdc_cal dut(.clk(clk),.rst_n(rst_n),.tdc_update(tdc_update),.edge_early(edge_early),.meas_code(meas_code),.delay_code(delay_code),.locked(locked));
    always #5 clk = ~clk;

    initial begin
        rst_n = 0; #12; rst_n = 1;
        tdc_update = 1; edge_early = 1; meas_code = 6'd40;
        repeat (3) begin @(posedge clk); #1; end // delay_code: 8 -> 11!
        meas_code = 6'd48; @(posedge clk); #1;   // lands inside ideal code 48 window -> locks!
        if (delay_code !== 4'd11 || locked !== 1'b1) begin $display("FAIL d=%0d l=%0d", delay_code, locked); $finish; end
        $display("PASS chen2014ti_tdc_cal embedded-TDC skew servo lock verified");
        $finish;
    end
endmodule
