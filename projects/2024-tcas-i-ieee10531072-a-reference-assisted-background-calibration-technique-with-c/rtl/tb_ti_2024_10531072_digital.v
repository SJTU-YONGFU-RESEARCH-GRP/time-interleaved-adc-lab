`timescale 1ns/1ps
module tb_ti_2024_10531072_digital;
    reg clk=0, rst_n=0, sel=0; reg [7:0] c0=0, c1=0, o1=0; wire [7:0] dout; integer errs;
    ti_2024_10531072_digital dut(.clk(clk),.rst_n(rst_n),.sel(sel),.ch0_in(c0),.ch1_in(c1),.off1_trim(o1),.dout(dout));
    always #5 clk = ~clk;
    initial begin
        errs=0; #12 rst_n=1;
        @(negedge clk) begin sel=0; c0=8'd100; c1=8'd103; o1=8'd3; end @(posedge clk); #1; if (dout!==8'd100) errs=errs+1;
        @(negedge clk) begin sel=1; c0=8'd100; c1=8'd103; o1=8'd3; end @(posedge clk); #1; if (dout!==8'd100) errs=errs+1;
        if (errs==0) $display("PASS ti_2024_10531072_digital"); else $display("FAIL ti_2024_10531072_digital"); $finish;
    end
endmodule
