// Synthesizable 4-Channel TI-ADC Digital Calibration Core (Offset, Gain, Cross-Channel Memory)
// Law, Hurst & Lewis, IEEE JSSC Oct. 2010 (Figs. 3, 5, 9, 14)
`timescale 1ns/1ps
module law2010_ti4_cal_ctrl(
    input  wire               clk,
    input  wire               rst_n,
    input  wire [1:0]         ch_id,
    input  wire signed [11:0] y_raw,
    input  wire signed [11:0] y_pair_prev,  // paired double-sampled channel previous output
    input  wire signed [11:0] off_trim,     // foreground offset trim (LSB)
    input  wire signed [15:0] gain_q14,     // Q2.14 channel gain ratio G1/Gk
    input  wire signed [15:0] mem_q14,      // Q2.14 interchannel memory coefficient m_hat
    output reg  signed [11:0] y_cal
);
    wire signed [27:0] mem_prod = y_pair_prev * mem_q14;
    wire signed [11:0] mem_term = mem_prod >>> 14;
    wire signed [12:0] y_demem  = y_raw - off_trim - mem_term;
    wire signed [28:0] gain_prod = y_demem * gain_q14;
    wire signed [15:0] scaled   = gain_prod >>> 14;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) y_cal <= 12'sd0;
        else if (scaled > 16'sd2047) y_cal <= 12'sd2047;
        else if (scaled < -16'sd2048) y_cal <= -12'sd2048;
        else y_cal <= scaled[11:0];
    end
endmodule
