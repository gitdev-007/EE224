`timescale 1ns / 1ps

// Testbench for CNN Inference on Systolic Array Hardware (Part C-ii)
// Feeds quantized weights from CNN Conv1 kernel and MNIST image patches.
// Verifies hardware accumulator outputs against golden software matrix multiplication.

module tb_cnn_inference;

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

    // Input matrices:
    // A: 4 image patches (3x3 = 9 pixels each)
    // B: 4 Conv1 filters (3x3 = 9 weights each)
    reg signed [W-1:0] mat_A [0:3][0:8];
    reg signed [W-1:0] mat_B [0:8][0:3];
    reg signed [A-1:0] mat_C_expected [0:3][0:3];
    reg signed [A-1:0] mat_C_hw [0:3][0:3];

    integer i, j, k, t;
    integer errors;

    initial begin
        clk = 0;
        reset = 1;
        errors = 0;

        a_in_0 = 0; a_in_1 = 0; a_in_2 = 0; a_in_3 = 0;
        b_in_0 = 0; b_in_1 = 0; b_in_2 = 0; b_in_3 = 0;

        // MNIST image patches (4 patches x 9 values)
        mat_A[0][0] = 0; mat_A[0][1] = 8; mat_A[0][2] = 33; mat_A[0][3] = 0; mat_A[0][4] = 0; mat_A[0][5] = 0; mat_A[0][6] = 0; mat_A[0][7] = 0; mat_A[0][8] = 0;
        mat_A[1][0] = 8; mat_A[1][1] = 33; mat_A[1][2] = 7; mat_A[1][3] = 0; mat_A[1][4] = 0; mat_A[1][5] = 0; mat_A[1][6] = 0; mat_A[1][7] = 0; mat_A[1][8] = 0;
        mat_A[2][0] = 0; mat_A[2][1] = 0; mat_A[2][2] = 0; mat_A[2][3] = 0; mat_A[2][4] = 0; mat_A[2][5] = 0; mat_A[2][6] = 0; mat_A[2][7] = 0; mat_A[2][8] = 0;
        mat_A[3][0] = 0; mat_A[3][1] = 0; mat_A[3][2] = 0; mat_A[3][3] = 0; mat_A[3][4] = 0; mat_A[3][5] = 0; mat_A[3][6] = 0; mat_A[3][7] = 0; mat_A[3][8] = 0;

        // Quantized Conv1 filter weights (9 rows x 4 filters)
        mat_B[0][0] =  30; mat_B[0][1] =  44; mat_B[0][2] =  -76; mat_B[0][3] =  2;
        mat_B[1][0] =   5; mat_B[1][1] =  54; mat_B[1][2] =  -65; mat_B[1][3] = 72;
        mat_B[2][0] = -118; mat_B[2][1] =  -5; mat_B[2][2] = -117; mat_B[2][3] = 33;
        mat_B[3][0] =  65; mat_B[3][1] =  81; mat_B[3][2] = -119; mat_B[3][3] =  2;
        mat_B[4][0] =  70; mat_B[4][1] =  36; mat_B[4][2] =  -63; mat_B[4][3] = 71;
        mat_B[5][0] = -56; mat_B[5][1] = -60; mat_B[5][2] =  -11; mat_B[5][3] = 58;
        mat_B[6][0] =  68; mat_B[6][1] =  64; mat_B[6][2] =   29; mat_B[6][3] = 37;
        mat_B[7][0] =  70; mat_B[7][1] =  -7; mat_B[7][2] =   56; mat_B[7][3] = 26;
        mat_B[8][0] = 119; mat_B[8][1] = -91; mat_B[8][2] =  127; mat_B[8][3] = 22;

        // Golden matrix multiplication C = A x B
        for (i = 0; i < 4; i = i + 1) begin
            for (j = 0; j < 4; j = j + 1) begin
                mat_C_expected[i][j] = 0;
                for (k = 0; k < 9; k = k + 1) begin
                    mat_C_expected[i][j] = mat_C_expected[i][j] + (mat_A[i][k] * mat_B[k][j]);
                end
            end
        end

        // Reset for 1 clock cycle (10 ns)
        #10;
        reset = 0;

        // Stream skewed inputs (K = 9 values per row/column)
        for (t = 0; t < 18; t = t + 1) begin
            a_in_0 = (t >= 0 && t < 9)  ? mat_A[0][t]     : 0;
            a_in_1 = (t >= 1 && t < 10) ? mat_A[1][t - 1] : 0;
            a_in_2 = (t >= 2 && t < 11) ? mat_A[2][t - 2] : 0;
            a_in_3 = (t >= 3 && t < 12) ? mat_A[3][t - 3] : 0;

            b_in_0 = (t >= 0 && t < 9)  ? mat_B[t][0]     : 0;
            b_in_1 = (t >= 1 && t < 10) ? mat_B[t - 1][1] : 0;
            b_in_2 = (t >= 2 && t < 11) ? mat_B[t - 2][2] : 0;
            b_in_3 = (t >= 3 && t < 12) ? mat_B[t - 3][3] : 0;

            #10;
        end

        // Capture hardware outputs
        mat_C_hw[0][0] = c_out_00; mat_C_hw[0][1] = c_out_01; mat_C_hw[0][2] = c_out_02; mat_C_hw[0][3] = c_out_03;
        mat_C_hw[1][0] = c_out_10; mat_C_hw[1][1] = c_out_11; mat_C_hw[1][2] = c_out_12; mat_C_hw[1][3] = c_out_13;
        mat_C_hw[2][0] = c_out_20; mat_C_hw[2][1] = c_out_21; mat_C_hw[2][2] = c_out_22; mat_C_hw[2][3] = c_out_23;
        mat_C_hw[3][0] = c_out_30; mat_C_hw[3][1] = c_out_31; mat_C_hw[3][2] = c_out_32; mat_C_hw[3][3] = c_out_33;

        // Verify simulated outputs against expected results
        for (i = 0; i < 4; i = i + 1) begin
            for (j = 0; j < 4; j = j + 1) begin
                if (mat_C_hw[i][j] !== mat_C_expected[i][j]) begin
                    $display("Mismatch at [%0d][%0d]: HW=%0d, Expected=%0d",
                             i, j, mat_C_hw[i][j], mat_C_expected[i][j]);
                    errors = errors + 1;
                end
            end
        end

        // Print final status
        if (errors == 0) begin
            $display("Test PASSED: Hardware output matches golden model exactly!");
            $display("Matrix dimensions: (4x9) x (9x4) = 4x4");
            $display("Clock cycles: 15 cycles (3 + 3 + 9 = 15)");
        end else begin
            $display("Test FAILED with %0d errors.", errors);
        end

        #10;
        $finish;
    end

endmodule
