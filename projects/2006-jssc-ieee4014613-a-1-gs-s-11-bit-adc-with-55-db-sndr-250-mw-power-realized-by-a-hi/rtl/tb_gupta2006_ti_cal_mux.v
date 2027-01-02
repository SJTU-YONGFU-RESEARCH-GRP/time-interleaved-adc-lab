`timescale 1ns/1ps
module tb_gupta2006_ti_cal_mux;
    reg clk = 0, rst_n = 0, cal_en = 1;
    reg [2:0] ch_id = 3'd0;
    reg signed [10:0] raw_code = 11'sd0;
    reg signed [7:0] off_corr = 8'sd10;
    reg [10:0] gain_corr = 11'd1024;
    wire signed [10:0] cal_code;

    gupta2006_ti_cal_mux dut(
        .clk(clk),.rst_n(rst_n),.cal_en(cal_en),.ch_id(ch_id),
        .raw_code(raw_code),.off_corr(off_corr),.gain_corr(gain_corr),.cal_code(cal_code)
    );
    always #5 clk = ~clk;

    initial begin
        rst_n = 0; #12; rst_n = 1;
        // raw = 510, off = 10 -> 500, gain = 1024 (1.0x) -> 500!
        raw_code = 11'sd510; off_corr = 8'sd10; gain_corr = 11'd1024; @(posedge clk); #1;
        if (cal_code !== 11'sd500) begin $display("FAIL c1=%0d", cal_code); $finish; end
        // raw = 500, off = 0, gain = 1044 (+1.95%) -> 509!
        raw_code = 11'sd500; off_corr = 8'sd0; gain_corr = 11'd1044; @(posedge clk); #1;
        if (cal_code !== 11'sd509) begin $display("FAIL c2=%0d", cal_code); $finish; end
        $display("PASS gupta2006_ti_cal_mux offset & Q1.10 gain calibration verified");
        $finish;
    end
endmodule
