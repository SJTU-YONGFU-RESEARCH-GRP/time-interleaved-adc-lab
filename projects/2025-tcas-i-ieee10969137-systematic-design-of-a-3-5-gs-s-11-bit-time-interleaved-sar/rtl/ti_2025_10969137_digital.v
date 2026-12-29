// Synthesizable 2-Way TI-ADC Mux & Offset-Deskew Block for ti_2025_10969137
`timescale 1ns/1ps
module ti_2025_10969137_digital(
    input wire clk, input wire rst_n, input wire sel,
    input wire [7:0] ch0_in, input wire [7:0] ch1_in,
    input wire [7:0] off1_trim, output reg [7:0] dout
);
    wire [7:0] ch1_corr = ch1_in - off1_trim;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) dout <= 8'd0; else dout <= sel ? ch1_corr : ch0_in;
    end
endmodule
