`timescale 1ns / 1ps

module tb_pe;

    // Testbench internal stimulus registers and monitor wires
    reg clk;
    reg reset;
    reg signed [15:0] ain;
    reg signed [15:0] bin;
    wire signed [15:0] aout;
    wire signed [15:0] bout;
    wire signed [31:0] cout;

    integer errors;

    // Instantiate the Processing Element (Device Under Test)
    pe dut (
        .clk(clk),
        .reset(reset),
        .ain(ain),
        .bin(bin),
        .aout(aout),
        .bout(bout),
        .cout(cout)
    );

    // 100 MHz clock generation (period = 10 ns: 5 ns low, 5 ns high)
    always #5 clk = ~clk;

    initial begin
        // Initialize inputs at time t = 0
        clk = 0;
        reset = 1;
        ain = 0;
        bin = 0;
        errors = 0;

        // Step 0: Synchronous reset check (10 ns)
        #10;
        if (aout !== 0 || bout !== 0 || cout !== 0) begin
            $display("Reset Error at %0t ns: Expected (0,0,0), Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 1: Positive inputs (2 * 3 = 6, acc = 6)
        reset = 0;
        ain = 2;  bin = 3;
        #10;
        if (aout !== 2 || bout !== 3 || cout !== 6) begin
            $display("Error Step 1 at %0t ns: Expected (2,3,6), Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 2: Positive accumulation (4 * 5 = 20, acc = 26)
        ain = 4;  bin = 5;
        #10;
        if (aout !== 4 || bout !== 5 || cout !== 26) begin
            $display("Error Step 2 at %0t ns: Expected (4,5,26), Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 3: Negative input product (-3 * 6 = -18, acc = 8)
        ain = -3; bin = 6;
        #10;
        if (aout !== -3 || bout !== 6 || cout !== 8) begin
            $display("Error Step 3 at %0t ns: Expected (-3,6,8), Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 4: Negative weight (7 * -2 = -14, acc = -6)
        ain = 7;  bin = -2;
        #10;
        if (aout !== 7 || bout !== -2 || cout !== -6) begin
            $display("Error Step 4 at %0t ns: Expected (7,-2,-6), Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 5: Negative * Negative product (-4 * -5 = 20, acc = 14)
        ain = -4; bin = -5;
        #10;
        if (aout !== -4 || bout !== -5 || cout !== 14) begin
            $display("Error Step 5 at %0t ns: Expected (-4,-5,14), Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 6: Large positive (10 * 10 = 100, acc = 114)
        ain = 10; bin = 10;
        #10;
        if (aout !== 10 || bout !== 10 || cout !== 114) begin
            $display("Error Step 6 at %0t ns: Expected (10,10,114), Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 7: Zero inputs (acc remains 114)
        ain = 0;  bin = 0;
        #10;
        if (aout !== 0 || bout !== 0 || cout !== 114) begin
            $display("Error Step 7 at %0t ns: Expected (0,0,114), Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Wait 1 cycle for final result to settle
        #10;

        // Final verification summary
        if (errors == 0) begin
            $display("Test PASSED: All PE outputs match expected behavior.");
            $display("Final cout = %0d, aout = %0d, bout = %0d", cout, aout, bout);
        end else begin
            $display("Test FAILED: %0d error(s) detected during test.", errors);
        end

        // End simulation
        #10;
        $finish;
    end

endmodule
