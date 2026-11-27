//   aout(t) = ain(t-1)
//   bout(t) = bin(t-1)
//   cout(t) = cout(t-1) + ain(t-1) * bin(t-1)

module pe (clk, reset, ain, bin, aout, bout, cout);

    // Bit-width parameters (16-bit inputs, 32-bit accumulator)
    parameter W = 16;
    parameter A = 32;

    // Clock and synchronous reset
    input clk;
    input reset;

    // 16-bit signed inputs from left (ain) and top (bin)
    input signed [W-1:0] ain;
    input signed [W-1:0] bin;

    // 16-bit signed registered outputs to right (aout) and bottom (bout)
    output signed [W-1:0] aout;
    output signed [W-1:0] bout;

    // 32-bit signed accumulator output
    output signed [A-1:0] cout;

    // Output register declarations
    reg signed [W-1:0] aout;
    reg signed [W-1:0] bout;
    reg signed [A-1:0] cout;

    // Sequential logic triggered on rising clock edge
    always @(posedge clk) begin
        if (reset) begin
            // Synchronous reset: clear all registers to zero
            aout <= 0;
            bout <= 0;
            cout <= 0;
        end else begin
            // Pass inputs to neighbors with 1 clock cycle delay
            aout <= ain;
            bout <= bin;
            // Multiply inputs and accumulate with running total
            cout <= cout + (ain * bin);
        end
    end

endmodule
