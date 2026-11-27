`timescale 1ns / 1ps

// Testbench for 4x4 Systolic Array (Part B-ii)
// Tests 4x8 by 8x4 matrix multiplication C = A * B using the 4x4 array.

module tb_systolic_4x8_8x4;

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

    // Test matrices: A is 4x8, B is 8x4
    reg signed [W-1:0] mat_A [0:3][0:7];
    reg signed [W-1:0] mat_B [0:7][0:3];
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

        // Initialize Matrix A (4x8)
        mat_A[0][0]=1; mat_A[0][1]=2; mat_A[0][2]=1; mat_A[0][3]=3; mat_A[0][4]=2; mat_A[0][5]=1; mat_A[0][6]=0; mat_A[0][7]=2;
        mat_A[1][0]=3; mat_A[1][1]=1; mat_A[1][2]=2; mat_A[1][3]=1; mat_A[1][4]=0; mat_A[1][5]=3; mat_A[1][6]=2; mat_A[1][7]=1;
        mat_A[2][0]=2; mat_A[2][1]=0; mat_A[2][2]=3; mat_A[2][3]=2; mat_A[2][4]=1; mat_A[2][5]=2; mat_A[2][6]=1; mat_A[2][7]=0;
        mat_A[3][0]=1; mat_A[3][1]=3; mat_A[3][2]=0; mat_A[3][3]=2; mat_A[3][4]=3; mat_A[3][5]=1; mat_A[3][6]=2; mat_A[3][7]=4;

        // Initialize Matrix B (8x4)
        mat_B[0][0]=2; mat_B[0][1]=1; mat_B[0][2]=0; mat_B[0][3]=3;
        mat_B[1][0]=1; mat_B[1][1]=2; mat_B[1][2]=3; mat_B[1][3]=1;
        mat_B[2][0]=3; mat_B[2][1]=0; mat_B[2][2]=1; mat_B[2][3]=2;
        mat_B[3][0]=0; mat_B[3][1]=3; mat_B[3][2]=2; mat_B[3][3]=1;
        mat_B[4][0]=2; mat_B[4][1]=1; mat_B[4][2]=0; mat_B[4][3]=2;
        mat_B[5][0]=1; mat_B[5][1]=0; mat_B[5][2]=3; mat_B[5][3]=1;
        mat_B[6][0]=0; mat_B[6][1]=2; mat_B[6][2]=1; mat_B[6][3]=0;
        mat_B[7][0]=3; mat_B[7][1]=1; mat_B[7][2]=2; mat_B[7][3]=3;

        // Compute expected matrix C = A * B (4x4)
        for (i = 0; i < 4; i = i + 1) begin
            for (j = 0; j < 4; j = j + 1) begin
                mat_C_expected[i][j] = 0;
                for (k = 0; k < 8; k = k + 1) begin
                    mat_C_expected[i][j] = mat_C_expected[i][j] + (mat_A[i][k] * mat_B[k][j]);
                end
            end
        end

        // Reset for 1 clock cycle (10 ns)
        #10;
        reset = 0;

        // Feed skewed inputs (K = 8 numbers per row/column)
        for (t = 0; t < 16; t = t + 1) begin
            a_in_0 = (t >= 0 && t < 8)  ? mat_A[0][t]     : 0;
            a_in_1 = (t >= 1 && t < 9)  ? mat_A[1][t - 1] : 0;
            a_in_2 = (t >= 2 && t < 10) ? mat_A[2][t - 2] : 0;
            a_in_3 = (t >= 3 && t < 11) ? mat_A[3][t - 3] : 0;

            b_in_0 = (t >= 0 && t < 8)  ? mat_B[t][0]     : 0;
            b_in_1 = (t >= 1 && t < 9)  ? mat_B[t - 1][1] : 0;
            b_in_2 = (t >= 2 && t < 10) ? mat_B[t - 2][2] : 0;
            b_in_3 = (t >= 3 && t < 11) ? mat_B[t - 3][3] : 0;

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
            $display("Test PASSED: 4x8 by 8x4 matrix multiplication correct!");
            $display("Minimum clock cycles: 14 cycles (3 + 3 + 8 = 14)");
        end else begin
            $display("Test FAILED with %0d errors.", errors);
        end

        #10;
        $finish;
    end

endmodule
