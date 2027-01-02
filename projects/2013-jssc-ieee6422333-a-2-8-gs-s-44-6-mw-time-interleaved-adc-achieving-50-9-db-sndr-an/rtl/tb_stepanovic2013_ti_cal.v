`timescale 1ns/1ps
module tb_stepanovic2013_ti_cal;
    reg clk = 0, rst_n = 0, cal_en = 0, deriv_pos = 1, deriv_valid = 0;
    reg [6:0] raw_bits = 7'd0;
    reg signed [15:0] ref_q8 = 16'sd0;
    wire signed [15:0] w0,w1,w2,w3,w4,w5,w6,vos,dout_q8;
    wire [4:0] dt_code;
    wire [5:0] code_out;

    stepanovic2013_ti_cal dut(
        .clk(clk),.rst_n(rst_n),.cal_en(cal_en),.raw_bits(raw_bits),.ref_q8(ref_q8),
        .deriv_pos(deriv_pos),.deriv_valid(deriv_valid),
        .w0_q8(w0),.w1_q8(w1),.w2_q8(w2),.w3_q8(w3),.w4_q8(w4),.w5_q8(w5),.w6_q8(w6),.vos_q8(vos),
        .dt_code(dt_code),.dout_q8(dout_q8),.code_out(code_out)
    );
    always #5 clk = ~clk;

    integer i;
    initial begin
        rst_n = 0; #20; rst_n = 1;
        raw_bits = 7'b1111111; #10;
        if (code_out !== 6'd63) begin $display("FAIL full=%0d", code_out); $finish; end
        cal_en = 1; deriv_valid = 1; deriv_pos = 1;
        for (i = 0; i < 64; i = i + 1) begin
            raw_bits = 7'b1000000; ref_q8 = 16'sd8100; @(posedge clk); #1;
        end
        if (dt_code <= 5'd16 || w0 <= 16'sd7700) begin
            $display("FAIL cal w0=%0d dt=%0d", w0, dt_code); $finish;
        end
        $display("PASS stepanovic2013_ti_cal w0=%0d dt_code=%0d", w0, dt_code);
        $finish;
    end
endmodule
