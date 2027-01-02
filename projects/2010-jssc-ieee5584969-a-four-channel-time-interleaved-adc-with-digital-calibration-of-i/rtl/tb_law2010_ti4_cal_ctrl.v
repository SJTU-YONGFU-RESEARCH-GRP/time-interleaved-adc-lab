`timescale 1ns/1ps
module tb_law2010_ti4_cal_ctrl;
    reg clk=0, rst_n=0; reg [1:0] ch=0;
    reg signed [11:0] yr=0, yp=0, ot=0;
    reg signed [15:0] gq=16'sd16384, mq=16'sd0;
    wire signed [11:0] yc; integer errs;
    law2010_ti4_cal_ctrl dut(.clk(clk),.rst_n(rst_n),.ch_id(ch),.y_raw(yr),.y_pair_prev(yp),.off_trim(ot),.gain_q14(gq),.mem_q14(mq),.y_cal(yc));
    always #5 clk = ~clk;
    initial begin
        errs = 0; #12 rst_n = 1;
        // Unity gain, offset=10, mem=0 -> 510 - 10 = 500
        @(negedge clk) begin ch=2'd1; yr=12'sd510; yp=12'sd0; ot=12'sd10; gq=16'sd16384; mq=16'sd0; end
        @(posedge clk); #1; if (yc !== 12'sd500) errs = errs + 1;
        // Memory coupling cancellation: yr=516, yp=1024, mq=256 (256/16384=1/64 -> 16 LSB), off=0, gain=1.0
        @(negedge clk) begin ch=2'd2; yr=12'sd516; yp=12'sd1024; ot=12'sd0; gq=16'sd16384; mq=16'sd256; end
        @(posedge clk); #1; if (yc !== 12'sd500) errs = errs + 1;
        // Gain scaling: (1000 * 16000) >>> 14 = 976
        @(negedge clk) begin ch=2'd3; yr=12'sd1000; yp=12'sd0; ot=12'sd0; gq=16'sd16000; mq=16'sd0; end
        @(posedge clk); #1; if (yc !== 12'sd976) errs = errs + 1;
        if (errs == 0) $display("PASS law2010_ti4_cal_ctrl: 3/3 cal datapath checks exact");
        else $display("FAIL law2010_ti4_cal_ctrl: errs=%0d yc=%0d", errs, yc);
        $finish;
    end
endmodule
