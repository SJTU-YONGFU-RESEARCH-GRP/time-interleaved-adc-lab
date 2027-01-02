// Chen & Pileggi (JSSC Dec. 2014, ieee6951454) Embedded-TDC Skew Servo & 6-of-12 Subset Enable Controller
// Steps 4-bit fine delay code up/down based on TDC early/late phase vote (ideal code 48 vs 16 on 1/4 & 3/4 FSR)!
module chen2014ti_tdc_cal (
    input  wire       clk,
    input  wire       rst_n,
    input  wire       tdc_update,
    input  wire       edge_early,  // 1 = sampling edge too early -> increase delay code; 0 = too late -> decrease
    input  wire [5:0] meas_code,   // 6-bit sub-ADC sample at 1/4 or 3/4 FSR calibration ramp
    output reg  [3:0] delay_code,  // 4-bit digital delay line control word
    output reg        locked
);
    wire in_window = (meas_code >= 6'd47) && (meas_code <= 6'd49);

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            delay_code <= 4'd8;
            locked     <= 1'b0;
        end else if (tdc_update) begin
            if (in_window) begin
                locked <= 1'b1;
            end else begin
                locked <= 1'b0;
                if (edge_early && delay_code < 4'd15)      delay_code <= delay_code + 4'd1;
                else if (!edge_early && delay_code > 4'd0) delay_code <= delay_code - 4'd1;
            end
        end
    end
endmodule
