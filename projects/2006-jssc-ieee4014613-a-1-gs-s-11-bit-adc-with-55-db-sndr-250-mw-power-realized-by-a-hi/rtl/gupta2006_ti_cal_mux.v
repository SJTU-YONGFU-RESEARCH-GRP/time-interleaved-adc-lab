// Gupta, Inerfield & Wang (JSSC Dec. 2006, ieee4014613) 8-Channel TI-ADC Digital Offset & Gain Calibration Engine
// Applies per-channel offset subtraction and fixed-point Q1.10 gain scaling across all 8 phase-ordered TI channels!
module gupta2006_ti_cal_mux (
    input  wire               clk,
    input  wire               rst_n,
    input  wire               cal_en,
    input  wire [2:0]         ch_id,
    input  wire signed [10:0] raw_code,     // Signed 11-bit sub-ADC sample (-1024..+1023)
    input  wire signed [7:0]  off_corr,     // Per-channel offset trim
    input  wire [10:0]        gain_corr,    // Q1.10 gain trim (1024 = 1.000x)
    output reg  signed [10:0] cal_code
);
    wire signed [11:0] sub_off = cal_en ? ($signed(raw_code) - $signed({{4{off_corr[7]}}, off_corr})) : $signed({raw_code[10], raw_code});
    wire signed [22:0] prod    = sub_off * $signed({1'b0, (cal_en ? gain_corr : 11'd1024)});
    wire signed [12:0] scaled  = prod >>> 10;
    wire signed [10:0] sat     = (scaled > 13'sd1023) ? 11'sd1023 : ((scaled < -13'sd1024) ? -11'sd1024 : scaled[10:0]);

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            cal_code <= 11'sd0;
        else
            cal_code <= sat;
    end
endmodule
