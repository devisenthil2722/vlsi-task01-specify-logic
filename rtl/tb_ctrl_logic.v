// Optional testbench: loops over all 16 input combinations.
// Run: iverilog -o sim rtl/ctrl_logic.v rtl/tb_ctrl_logic.v && vvp sim
`timescale 1ns/1ps
module tb_ctrl_logic;
    reg clk = 0, reset, enable, input_a, input_b;
    wire out;
    integer i, errors = 0;
    reg expected;
    ctrl_logic dut (.clk(clk), .reset(reset), .enable(enable),
                    .input_a(input_a), .input_b(input_b), .out(out));
    always #5 clk = ~clk;
    initial begin
        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = i[3:0];
            expected = ~reset & enable & input_a & input_b;
            @(posedge clk); #1;   // output registered: check just after the edge
            if (out !== expected) begin
                errors = errors + 1;
                $display("FAIL T%02d: expected %b got %b", i+1, expected, out);
            end else $display("PASS T%02d: out=%b", i+1, out);
        end
        $display("Done. errors = %0d", errors);
        $finish;
    end
endmodule
