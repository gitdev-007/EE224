// 4x4 Systolic Array
// Connects 16 Processing Elements (PEs) in a 4x4 mesh.
// a inputs propagate horizontally across rows (left to right).
// b inputs propagate vertically across columns (top to bottom).

module systolic_array_4x4 (
    clk,
    reset,
    a_in_0, a_in_1, a_in_2, a_in_3,
    b_in_0, b_in_1, b_in_2, b_in_3,
    c_out_00, c_out_01, c_out_02, c_out_03,
    c_out_10, c_out_11, c_out_12, c_out_13,
    c_out_20, c_out_21, c_out_22, c_out_23,
    c_out_30, c_out_31, c_out_32, c_out_33
);
    parameter W = 16;
    parameter A = 32;

    input clk;
    input reset;

    input signed [W-1:0] a_in_0, a_in_1, a_in_2, a_in_3;
    input signed [W-1:0] b_in_0, b_in_1, b_in_2, b_in_3;

    output signed [A-1:0] c_out_00, c_out_01, c_out_02, c_out_03;
    output signed [A-1:0] c_out_10, c_out_11, c_out_12, c_out_13;
    output signed [A-1:0] c_out_20, c_out_21, c_out_22, c_out_23;
    output signed [A-1:0] c_out_30, c_out_31, c_out_32, c_out_33;

    // Internal wires connecting neighboring PEs
    wire signed [W-1:0] a_wire [0:3][0:4];
    wire signed [W-1:0] b_wire [0:4][0:3];
    wire signed [A-1:0] c_wire [0:3][0:3];

    // Connect array boundary inputs
    assign a_wire[0][0] = a_in_0;
    assign a_wire[1][0] = a_in_1;
    assign a_wire[2][0] = a_in_2;
    assign a_wire[3][0] = a_in_3;

    assign b_wire[0][0] = b_in_0;
    assign b_wire[0][1] = b_in_1;
    assign b_wire[0][2] = b_in_2;
    assign b_wire[0][3] = b_in_3;

    // Connect PE outputs to module ports
    assign c_out_00 = c_wire[0][0];
    assign c_out_01 = c_wire[0][1];
    assign c_out_02 = c_wire[0][2];
    assign c_out_03 = c_wire[0][3];

    assign c_out_10 = c_wire[1][0];
    assign c_out_11 = c_wire[1][1];
    assign c_out_12 = c_wire[1][2];
    assign c_out_13 = c_wire[1][3];

    assign c_out_20 = c_wire[2][0];
    assign c_out_21 = c_wire[2][1];
    assign c_out_22 = c_wire[2][2];
    assign c_out_23 = c_wire[2][3];

    assign c_out_30 = c_wire[3][0];
    assign c_out_31 = c_wire[3][1];
    assign c_out_32 = c_wire[3][2];
    assign c_out_33 = c_wire[3][3];

    // Instantiate 16 PEs in a 4x4 grid
    genvar r, c;
    generate
        for (r = 0; r < 4; r = r + 1) begin: ROW
            for (c = 0; c < 4; c = c + 1) begin: COL
                pe pe_inst (
                    .clk(clk),
                    .reset(reset),
                    .ain(a_wire[r][c]),
                    .bin(b_wire[r][c]),
                    .aout(a_wire[r][c+1]),
                    .bout(b_wire[r+1][c]),
                    .cout(c_wire[r][c])
                );
            end
        end
    endgenerate

endmodule


//vlog -work work verilog/pe.v verilog/systolic_array_4x4.v verilog/tb_systolic_4x4.v
//vsim -L work tb_systolic_4x4
//add wave *
//run -all
//wave zoomfull

/// these above 3 commands have been used in the transcript window of the ModelSim_altera for running the simulation Bi
///

//vlog -work work pe.v systolic_array_4x4.v tb_systolic_4x8_8x4.v
//vsim -L work tb_systolic_4x8_8x4
//add wave *
//run -all
//wave zoomfull

/// these above 3 commands have been used in the transcript window of the ModelSim_altera for running the simulation Bii
///

//vlog -work work pe.v systolic_array_4x4.v tb_cnn_inference.v
//vsim -L work tb_cnn_inference
//add wave *
//run -all
//wave zoomfull

/// these above 3 commands have been used in the transcript window of the ModelSim_altera for running the simulation Cii
///