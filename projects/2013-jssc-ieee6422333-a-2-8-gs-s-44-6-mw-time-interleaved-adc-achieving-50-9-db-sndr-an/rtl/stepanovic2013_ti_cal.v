// Stepanovic & Nikolic (JSSC 2013, ieee6422333) Multiplier-Free Shift-Add LMS Linearity, Offset & Sign-Sign Timing Calibrator
// Exact power-of-two shift updates (Fig. 4 & Fig. 9): zero hardware multipliers!
module stepanovic2013_ti_cal (
    input  wire               clk,
    input  wire               rst_n,
    input  wire               cal_en,
    input  wire [6:0]         raw_bits,    // 7-cycle sub-radix-1.85 bits (raw_bits[6] = MSB, 6 effective bits)
    input  wire signed [15:0] ref_q8,      // Reference SAR0 Q8.8 output
    input  wire               deriv_pos,   // sgn(D) from SAR0 - SARt (1 = positive)
    input  wire               deriv_valid, // |D| > dead-zone delta (Eq. 6)
    output reg  signed [15:0] w0_q8,
    output reg  signed [15:0] w1_q8,
    output reg  signed [15:0] w2_q8,
    output reg  signed [15:0] w3_q8,
    output reg  signed [15:0] w4_q8,
    output reg  signed [15:0] w5_q8,
    output reg  signed [15:0] w6_q8,
    output reg  signed [15:0] vos_q8,
    output reg  [4:0]         dt_code,     // 5-bit MOS-cap delay cell tuning code (0..31)
    output wire signed [15:0] dout_q8,
    output wire [5:0]         code_out
);
    wire signed [15:0] s0 = raw_bits[6] ? w0_q8 : 16'sd0;
    wire signed [15:0] s1 = raw_bits[5] ? w1_q8 : 16'sd0;
    wire signed [15:0] s2 = raw_bits[4] ? w2_q8 : 16'sd0;
    wire signed [15:0] s3 = raw_bits[3] ? w3_q8 : 16'sd0;
    wire signed [15:0] s4 = raw_bits[2] ? w4_q8 : 16'sd0;
    wire signed [15:0] s5 = raw_bits[1] ? w5_q8 : 16'sd0;
    wire signed [15:0] s6 = raw_bits[0] ? w6_q8 : 16'sd0;

    assign dout_q8 = s0 + s1 + s2 + s3 + s4 + s5 + s6 + vos_q8;

    wire signed [15:0] rounded = dout_q8 + 16'sd128;
    assign code_out = (rounded <= 16'sd0) ? 6'd0 :
                      (rounded[15:8] >= 8'd63) ? 6'd63 : rounded[13:8];

    // Multiplier-free LMS error & power-of-two shifts (Eqs. 3-5)
    wire signed [16:0] err_q8 = $signed({ref_q8[15], ref_q8}) - $signed({dout_q8[15], dout_q8});
    wire signed [15:0] step_w = (err_q8 >= 0) ? ((err_q8 + 17'sd16) >>> 5) : ((err_q8 - 17'sd16) >>> 5);
    wire signed [15:0] step_o = (err_q8 >= 0) ? ((err_q8 + 17'sd16) >>> 5) : ((err_q8 - 17'sd16) >>> 5);
    // Sign-sign timing skew update (Fig. 9): sgn(e) * sgn(D)
    wire err_pos = (err_q8 >= 17'sd0);
    wire inc_dt = (err_pos == deriv_pos);

    reg [7:0] dt_acc;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            // Nominal 7-cycle sub-radix-1.85 weights in Q8.8 (sum = 63.0 * 256 = 16128)
            w0_q8 <= 16'sd7512;
            w1_q8 <= 16'sd4060;
            w2_q8 <= 16'sd2195;
            w3_q8 <= 16'sd1186;
            w4_q8 <= 16'sd641;
            w5_q8 <= 16'sd347;
            w6_q8 <= 16'sd187;
            vos_q8 <= 16'sd0;
            dt_acc <= 8'd128; // midscale code = 16
            dt_code <= 5'd16;
        end else if (cal_en) begin
            if (raw_bits[6]) w0_q8 <= w0_q8 + step_w;
            if (raw_bits[5]) w1_q8 <= w1_q8 + step_w;
            if (raw_bits[4]) w2_q8 <= w2_q8 + step_w;
            if (raw_bits[3]) w3_q8 <= w3_q8 + step_w;
            if (raw_bits[2]) w4_q8 <= w4_q8 + step_w;
            if (raw_bits[1]) w5_q8 <= w5_q8 + step_w;
            if (raw_bits[0]) w6_q8 <= w6_q8 + step_w;
            vos_q8 <= vos_q8 + step_o;
            if (deriv_valid) begin
                if (inc_dt && dt_acc < 8'd255) dt_acc <= dt_acc + 8'd1;
                else if (!inc_dt && dt_acc > 8'd0) dt_acc <= dt_acc - 8'd1;
                dt_code <= dt_acc[7:3];
            end
        end
    end
endmodule
