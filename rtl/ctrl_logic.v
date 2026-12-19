// Optional hardware view of the spec (synchronous, active-high reset, rising edge).
module ctrl_logic (
    input  wire clk,
    input  wire reset,     // synchronous, active-high, highest priority
    input  wire enable,
    input  wire input_a,
    input  wire input_b,
    output reg  out
);
    always @(posedge clk) begin
        if (reset) out <= 1'b0;
        else       out <= enable & input_a & input_b;
    end
endmodule
