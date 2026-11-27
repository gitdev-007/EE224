`timescale 1ns / 1ps

// Testbench for 4x4 Systolic Array (Part B-i)
// Tests 4x4 matrix multiplication C = A * B

module tb_systolic_4x4;

    parameter W = 16;
    parameter A = 32;

    reg clk;
    reg reset;

    reg signed [W-1:0] a_in_0, a_in_1, a_in_2, a_in_3;
    reg signed [W-1:0] b_in_0, b_in_1, b_in_2, b_in_3;

    wire signed [A-1:0] c_out_00, c_out_01, c_out_02, c_out_03;
    wire signed [A-1:0] c_out_10, c_out_11, c_out_12, c_out_13;
    wire signed [A-1:0] c_out_20, c_out_21, c_out_22, c_out_23;
    wire signed [A-1:0] c_out_30, c_out_31, c_out_32, c_out_33;

    // Instantiate 4x4 systolic array (Device Under Test)
    systolic_array_4x4 dut (
        .clk(clk),
        .reset(reset),
        .a_in_0(a_in_0), .a_in_1(a_in_1), .a_in_2(a_in_2), .a_in_3(a_in_3),
        .b_in_0(b_in_0), .b_in_1(b_in_1), .b_in_2(b_in_2), .b_in_3(b_in_3),
        .c_out_00(c_out_00), .c_out_01(c_out_01), .c_out_02(c_out_02), .c_out_03(c_out_03),
        .c_out_10(c_out_10), .c_out_11(c_out_11), .c_out_12(c_out_12), .c_out_13(c_out_13),
        .c_out_20(c_out_20), .c_out_21(c_out_21), .c_out_22(c_out_22), .c_out_23(c_out_23),
        .c_out_30(c_out_30), .c_out_31(c_out_31), .c_out_32(c_out_32), .c_out_33(c_out_33)
    );

    // Clock generation: 10 ns period
    always #5 clk = ~clk;

    // Test matrices
    reg signed [W-1:0] mat_A [0:3][0:3];
    reg signed [W-1:0] mat_B [0:3][0:3];
    reg signed [A-1:0] mat_C_expected [0:3][0:3];
    reg signed [A-1:0] mat_C_sim [0:3][0:3];

    integer i, j, k, t;
    integer errors;

    initial begin
        clk = 0;
        reset = 1;
        errors = 0;

        a_in_0 = 0; a_in_1 = 0; a_in_2 = 0; a_in_3 = 0;
        b_in_0 = 0; b_in_1 = 0; b_in_2 = 0; b_in_3 = 0;

        // Initialize Matrix A
        mat_A[0][0] = 1; mat_A[0][1] = 2; mat_A[0][2] = 3; mat_A[0][3] = 4;
        mat_A[1][0] = 5; mat_A[1][1] = 6; mat_A[1][2] = 7; mat_A[1][3] = 8;
        mat_A[2][0] = 9; mat_A[2][1] = 1; mat_A[2][2] = 2; mat_A[2][3] = 3;
        mat_A[3][0] = 4; mat_A[3][1] = 5; mat_A[3][2] = 6; mat_A[3][3] = 7;

        // Initialize Matrix B
        mat_B[0][0] = 2; mat_B[0][1] = 0; mat_B[0][2] = 1; mat_B[0][3] = 2;
        mat_B[1][0] = 1; mat_B[1][1] = 3; mat_B[1][2] = 0; mat_B[1][3] = 1;
        mat_B[2][0] = 0; mat_B[2][1] = 2; mat_B[2][2] = 4; mat_B[2][3] = 1;
        mat_B[3][0] = 3; mat_B[3][1] = 1; mat_B[3][2] = 2; mat_B[3][3] = 3;

        // Compute expected matrix C = A * B
        for (i = 0; i < 4; i = i + 1) begin
            for (j = 0; j < 4; j = j + 1) begin
                mat_C_expected[i][j] = 0;
                for (k = 0; k < 4; k = k + 1) begin
                    mat_C_expected[i][j] = mat_C_expected[i][j] + (mat_A[i][k] * mat_B[k][j]);
                end
            end
        end

        // Reset for 1 clock cycle
        #10;
        reset = 0;

        // Feed skewed inputs into the systolic array
        for (t = 0; t < 12; t = t + 1) begin
            a_in_0 = (t >= 0 && t < 4) ? mat_A[0][t] : 0;
            a_in_1 = (t >= 1 && t < 5) ? mat_A[1][t - 1] : 0;
            a_in_2 = (t >= 2 && t < 6) ? mat_A[2][t - 2] : 0;
            a_in_3 = (t >= 3 && t < 7) ? mat_A[3][t - 3] : 0;

            b_in_0 = (t >= 0 && t < 4) ? mat_B[t][0] : 0;
            b_in_1 = (t >= 1 && t < 5) ? mat_B[t - 1][1] : 0;
            b_in_2 = (t >= 2 && t < 6) ? mat_B[t - 2][2] : 0;
            b_in_3 = (t >= 3 && t < 7) ? mat_B[t - 3][3] : 0;

            #10;
        end

        // Read outputs from systolic array
        mat_C_sim[0][0] = c_out_00; mat_C_sim[0][1] = c_out_01; mat_C_sim[0][2] = c_out_02; mat_C_sim[0][3] = c_out_03;
        mat_C_sim[1][0] = c_out_10; mat_C_sim[1][1] = c_out_11; mat_C_sim[1][2] = c_out_12; mat_C_sim[1][3] = c_out_13;
        mat_C_sim[2][0] = c_out_20; mat_C_sim[2][1] = c_out_21; mat_C_sim[2][2] = c_out_22; mat_C_sim[2][3] = c_out_23;
        mat_C_sim[3][0] = c_out_30; mat_C_sim[3][1] = c_out_31; mat_C_sim[3][2] = c_out_32; mat_C_sim[3][3] = c_out_33;

        // Verify simulated outputs against expected results
        for (i = 0; i < 4; i = i + 1) begin
            for (j = 0; j < 4; j = j + 1) begin
                if (mat_C_sim[i][j] !== mat_C_expected[i][j]) begin
                    $display("Mismatch at [%0d][%0d]: got %0d, expected %0d", 
                             i, j, mat_C_sim[i][j], mat_C_expected[i][j]);
                    errors = errors + 1;
                end
            end
        end

        // Print final status
        if (errors == 0) begin
            $display("Test PASSED: 4x4 matrix multiplication correct!");
            $display("Minimum clock cycles: 10 cycles (3 + 3 + 4 = 10)");
        end else begin
            $display("Test FAILED with %0d errors.", errors);
        end

        #10;
        $finish;
    end

endmodule
