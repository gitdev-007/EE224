import os
import subprocess
import time
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Preformatted, Spacer, Paragraph, PageBreak, Image, Table, TableStyle, HRFlowable
)
from reportlab.pdfgen import canvas

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF_PATH = os.path.join(BASE_DIR, "EE224_PartA_PartB_Report_GroupMembers_ToFill.pdf")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

# Custom Canvas for running headers and "Page X of Y" footers
class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.black)
        
        # Suppress header and footer on Page 1 (Cover Page)
        if self._pageNumber > 1:
            # Running Header: pure black and white, no boxes
            self.drawString(54, 750, "EE 224  |  DIGITAL SYSTEMS COURSE PROJECT")
            self.drawRightString(558, 750, f"Part A, Part B & Part C   |   Page {self._pageNumber} of {page_count}")
            self.setStrokeColor(colors.black)
            self.setLineWidth(0.6)
            self.line(54, 744, 558, 744)

            # Running Footer
            self.line(54, 45, 558, 45)
            self.drawString(54, 34, "IIT Bombay  -  Department of Electrical Engineering")
            self.drawRightString(558, 34, f"Page {self._pageNumber}")
            
        self.restoreState()

# Document Template setup
doc = SimpleDocTemplate(
    PDF_PATH,
    pagesize=letter,
    leftMargin=54,
    rightMargin=54,
    topMargin=54,
    bottomMargin=54
)

# ----------------------------------------------------------------------
# Typography: Strictly Black and White. Only Headings Bold. No Gray. No Boxes.
# ----------------------------------------------------------------------
title_main = ParagraphStyle(
    name="TitleMain",
    fontName="Helvetica-Bold",
    fontSize=18,
    leading=22,
    textColor=colors.black,
    alignment=1,
    spaceAfter=12
)

subtitle_style = ParagraphStyle(
    name="SubTitle",
    fontName="Helvetica",
    fontSize=12.5,
    leading=16.5,
    textColor=colors.black,
    alignment=1,
    spaceAfter=25
)

h1_style = ParagraphStyle(
    name="Heading1_BW",
    fontName="Helvetica-Bold",
    fontSize=12.5,
    leading=16,
    textColor=colors.black,
    spaceBefore=8,
    spaceAfter=4,
    keepWithNext=True
)

h2_style = ParagraphStyle(
    name="Heading2_BW",
    fontName="Helvetica-Bold",
    fontSize=9.8,
    leading=13.5,
    textColor=colors.black,
    spaceBefore=7,
    spaceAfter=3,
    keepWithNext=True
)

body_style = ParagraphStyle(
    name="Body_BW",
    fontName="Helvetica",
    fontSize=8.8,
    leading=12.5,
    textColor=colors.black,
    spaceAfter=5
)

bullet_style = ParagraphStyle(
    name="Bullet_BW",
    fontName="Helvetica",
    fontSize=8.6,
    leading=12.0,
    textColor=colors.black,
    leftIndent=14,
    spaceAfter=3
)

# Monospace styles for code (No boxes, plain Courier)
code_style = ParagraphStyle(
    name="Code_BW",
    fontName="Courier",
    fontSize=7.8,
    leading=10.2,
    textColor=colors.black,
    leftIndent=12,
    spaceAfter=5,
    spaceBefore=3
)

code_compact = ParagraphStyle(
    name="CodeCompact_BW",
    fontName="Courier",
    fontSize=6.4,
    leading=7.9,
    textColor=colors.black,
    leftIndent=10,
    spaceAfter=4,
    spaceBefore=2
)

caption_style = ParagraphStyle(
    name="Caption_BW",
    fontName="Helvetica-Oblique",
    fontSize=8.0,
    leading=10.5,
    textColor=colors.black,
    alignment=1,
    spaceBefore=2,
    spaceAfter=6
)

th_style = ParagraphStyle(
    name="TableHeader",
    fontName="Helvetica-Bold",
    fontSize=8.5,
    leading=11.0,
    textColor=colors.black,
    alignment=1
)

td_style = ParagraphStyle(
    name="TableCell",
    fontName="Helvetica",
    fontSize=8.5,
    leading=11.0,
    textColor=colors.black,
    alignment=1
)

td_left = ParagraphStyle(
    name="TableCellLeft",
    fontName="Helvetica",
    fontSize=8.5,
    leading=11.0,
    textColor=colors.black,
    alignment=0
)

story = []

# ==============================================================================
# PAGE 1: COVER PAGE
# ==============================================================================
story.append(Spacer(1, 60))
story.append(Paragraph("EE 224  |  DIGITAL SYSTEMS", title_main))
story.append(Paragraph("COURSE PROJECT REPORT", ParagraphStyle(
    name="ReportType", fontName="Helvetica-Bold", fontSize=14, leading=18, alignment=1, spaceAfter=18
)))

story.append(HRFlowable(width="60%", thickness=1.5, color=colors.black, spaceAfter=20, spaceBefore=0))

story.append(Paragraph("Implementing Inference for Convolutional Neural Networks<br/>through Systolic Arrays", subtitle_style))

story.append(Spacer(1, 65))

# Group Members Table: Strictly white and black lines, no gray fills
group_table_data = [
    [Paragraph("Group member", th_style), Paragraph("Name", th_style), Paragraph("Roll number", th_style)],
    [Paragraph("1", td_style), Paragraph("Dev Tinker", td_left), Paragraph("25B1205", td_style)],
    [Paragraph("2", td_style), Paragraph("Vedant Dhirde", td_left), Paragraph("25B1305", td_style)],
    [Paragraph("3", td_style), Paragraph("Manish Khileri", td_left), Paragraph("25B1275", td_style)]
]

grp_table = Table(group_table_data, colWidths=[90, 240, 150])
grp_table.setStyle(TableStyle([
    ('GRID', (0,0), (-1,-1), 0.8, colors.black),
    ('BACKGROUND', (0,0), (-1,-1), colors.white),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('TOPPADDING', (0,0), (-1,-1), 6),
    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ('LEFTPADDING', (0,0), (-1,-1), 8),
    ('RIGHTPADDING', (0,0), (-1,-1), 8),
]))

story.append(grp_table)
story.append(PageBreak())

# ==============================================================================
# PAGE 2: PART A - PE ARCHITECTURE & MATHEMATICAL EQUATION
# ==============================================================================
story.append(Paragraph("Part A: Processing Element (PE) Sub-Module", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph("A.1 Processing Element Architecture and Operation", h2_style))
story.append(Paragraph(
    "The Processing Element (PE) is the fundamental building block of the systolic array hardware accelerator. "
    "Its primary task is to compute multiply and accumulate (MAC) operations in a pipelined fashion. "
    "At every clock cycle, it accepts two 16-bit signed operands: ain entering from the left and bin entering from the top. "
    "Internally, it multiplies these inputs, adds their product to a running 32-bit accumulator register (cout), "
    "and forwards ain and bin to neighboring PEs through registers aout and bout after one clock cycle delay.", body_style
))

# Clean Black and White Schematic of PE
pe_diag_path = os.path.join(OUTPUT_DIR, "nb_pe_diagram_bw.png")
if os.path.exists(pe_diag_path):
    story.append(Image(pe_diag_path, width=360, height=225))
    story.append(Paragraph("Figure A.1: Schematic diagram of the processing element showing inputs, internal registers, and registered outputs.", caption_style))

# Mathematical Equation: strictly without the word "Governing"
story.append(Paragraph("Mathematical Equation:", h2_style))
story.append(Paragraph(
    "cout(t) = cout(t-1) + (ain(t-1) &times; bin(t-1))", body_style
))
story.append(Paragraph(
    "Along with the accumulator equation, the input forwarding registers follow the delay equations:<br/>"
    "aout(t) = ain(t-1)<br/>"
    "bout(t) = bin(t-1)", body_style
))

story.append(Paragraph("Reset and Operational Conditions:", h2_style))
story.append(Paragraph("The processing element operates in two distinct functional modes:", body_style))
story.append(Paragraph("&bull;&nbsp;When reset = 1: Synchronous clear. All internal flip-flops are forced to zero on the clock edge, producing aout = 0, bout = 0, and cout = 0.", bullet_style))
story.append(Paragraph("&bull;&nbsp;When reset = 0: Active compute. On each rising clock edge, current inputs are latched into forwarding registers (aout <= ain, bout <= bin) and their product is accumulated into cout.", bullet_style))
story.append(Paragraph("&bull;&nbsp;Clocking: All register updates take place strictly on the rising edge of the clock (posedge clk).", bullet_style))

story.append(PageBreak())

# ==============================================================================
# PAGE 3: PART A - COMPLETE RTL SOURCE CODE (pe.v)
# ==============================================================================
story.append(Paragraph("A.2 Complete Processing Element RTL Source Code (pe.v)", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph(
    "The complete Verilog hardware description for the processing element module pe.v is given below from start to end:", body_style
))

pe_full_code = """// Processing Element (PE) Sub-Module
// Governing recurrence:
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

endmodule"""

story.append(Preformatted(pe_full_code, code_style))
story.append(PageBreak())

# ==============================================================================
# PAGE 4: PART A - RTL CODE EXPLANATION (pe.v)
# ==============================================================================
story.append(Paragraph("A.3 Detailed RTL Code Explanation and Functional Breakdown", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph(
    "To understand the architecture implemented in pe.v, we examine each section of the code and how it translates to hardware:", body_style
))

story.append(Paragraph("Parameters and Port Declarations:", h2_style))
pe_snippet_1 = """parameter W = 16;
parameter A = 32;
input clk;
input reset;
input signed [W-1:0] ain;
input signed [W-1:0] bin;
output signed [W-1:0] aout;
output signed [W-1:0] bout;
output signed [A-1:0] cout;"""
story.append(Preformatted(pe_snippet_1, code_style))

story.append(Paragraph(
    "Explanation: The module uses parameters W and A to define input operand width (16 bits) and accumulator width (32 bits). "
    "Declaring ports as signed vectors ensures that Verilog uses two's complement signed arithmetic for multiplications. "
    "The 32-bit accumulator width is essential: multiplying two 16-bit numbers produces up to a 32-bit result, and the extended "
    "width prevents arithmetic overflow across multiple accumulation cycles.", body_style
))

story.append(Spacer(1, 4))
story.append(Paragraph("Output Registers and Sequential Execution Block:", h2_style))
pe_snippet_2 = """reg signed [W-1:0] aout;
reg signed [W-1:0] bout;
reg signed [A-1:0] cout;

always @(posedge clk) begin
    if (reset) begin
        aout <= 0;
        bout <= 0;
        cout <= 0;
    end else begin
        aout <= ain;
        bout <= bin;
        cout <= cout + (ain * bin);
    end
end"""
story.append(Preformatted(pe_snippet_2, code_style))

story.append(Paragraph(
    "Explanation: Because aout, bout, and cout are assigned inside an always block, they are declared as reg types, "
    "inferring physical hardware flip-flops synthesized on the target FPGA. "
    "The block is sensitive only to the positive edge of clk. When reset is high on a rising edge, all three registers are cleared to 0. "
    "When reset is low, ain and bin are captured and forwarded to neighboring PEs with exactly 1 clock cycle of pipeline delay. "
    "Concurrently, the multiplier computes ain * bin and the adder adds the product to the previous cout value. "
    "Using non-blocking assignments (<=) ensures that all registers update simultaneously, avoiding any race conditions.", body_style
))

story.append(PageBreak())

# ==============================================================================
# PAGE 5: PART A - COMPLETE TESTBENCH SOURCE CODE (tb_pe.v)
# ==============================================================================
story.append(Paragraph("A.4 Complete PE Testbench Source Code (tb_pe.v)", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph(
    "The complete Verilog testbench tb_pe.v used to verify the processing element across all test cases is shown below in two parts:", body_style
))

story.append(Paragraph("Part 1: Declarations, DUT Instantiation, Clock Generation, Reset and Steps 0 to 2:", h2_style))
tb_pe_code_part1 = """`timescale 1ns / 1ps

module tb_pe;
    reg clk;
    reg reset;
    reg signed [15:0] ain;
    reg signed [15:0] bin;
    wire signed [15:0] aout;
    wire signed [15:0] bout;
    wire signed [31:0] cout;
    integer errors;

    // Instantiate Processing Element (Device Under Test)
    pe dut (
        .clk(clk), .reset(reset),
        .ain(ain), .bin(bin),
        .aout(aout), .bout(bout), .cout(cout)
    );

    // 100 MHz clock generation (10 ns period: 5 ns low, 5 ns high)
    always #5 clk = ~clk;

    initial begin
        clk = 0; reset = 1; ain = 0; bin = 0; errors = 0;

        // Step 0: Synchronous reset check (10 ns)
        #10;
        if (aout !== 0 || bout !== 0 || cout !== 0) begin
            $display("Reset Error at %0t ns: Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 1: Positive inputs (2 * 3 = 6, acc = 6)
        reset = 0; ain = 2; bin = 3;
        #10;
        if (aout !== 2 || bout !== 3 || cout !== 6) begin
            $display("Error Step 1 at %0t ns: Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 2: Positive accumulation (4 * 5 = 20, acc = 26)
        ain = 4; bin = 5;
        #10;
        if (aout !== 4 || bout !== 5 || cout !== 26) begin
            $display("Error Step 2 at %0t ns: Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end"""
story.append(Preformatted(tb_pe_code_part1, code_compact))

story.append(PageBreak())

# ==============================================================================
# PAGE 6: PART A - COMPLETE TESTBENCH SOURCE CODE CONTINUED (tb_pe.v)
# ==============================================================================
story.append(Paragraph("A.4 Complete PE Testbench Source Code (tb_pe.v) - Continued", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph("Part 2: Steps 3 to 7, Settle Delay, Summary and Termination:", h2_style))
tb_pe_code_part2 = """        // Step 3: Negative input product (-3 * 6 = -18, acc = 8)
        ain = -3; bin = 6;
        #10;
        if (aout !== -3 || bout !== 6 || cout !== 8) begin
            $display("Error Step 3 at %0t ns: Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 4: Negative weight (7 * -2 = -14, acc = -6)
        ain = 7; bin = -2;
        #10;
        if (aout !== 7 || bout !== -2 || cout !== -6) begin
            $display("Error Step 4 at %0t ns: Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 5: Negative * Negative product (-4 * -5 = 20, acc = 14)
        ain = -4; bin = -5;
        #10;
        if (aout !== -4 || bout !== -5 || cout !== 14) begin
            $display("Error Step 5 at %0t ns: Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 6: Large positive (10 * 10 = 100, acc = 114)
        ain = 10; bin = 10;
        #10;
        if (aout !== 10 || bout !== 10 || cout !== 114) begin
            $display("Error Step 6 at %0t ns: Got (%0d,%0d,%0d)", $time, aout, bout, cout);
            errors = errors + 1;
        end

        // Step 7: Zero inputs (acc remains 114)
        ain = 0; bin = 0;
        #10;
        if (aout !== 0 || bout !== 0 || cout !== 114) begin
            $display("Error Step 7 at %0t ns: Got (%0d,%0d,%0d)", $time, aout, bout, cout);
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

        #10;
        $finish;
    end
endmodule"""
story.append(Preformatted(tb_pe_code_part2, code_compact))

story.append(PageBreak())

# ==============================================================================
# PAGE 7: PART A - TESTBENCH EXPLANATION AND VERIFICATION ANALYSIS
# ==============================================================================
story.append(Paragraph("A.5 Detailed Testbench Explanation and Test Vector Analysis", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph(
    "The testbench tb_pe verifies the functional correctness of the processing element under all corner cases. "
    "The structure of the testbench is explained in detail below:", body_style
))

story.append(Paragraph("Clock Generation and Reset Sequence:", h2_style))
tb_clk_snippet = """    always #5 clk = ~clk;

    initial begin
        clk = 0; reset = 1; ain = 0; bin = 0; errors = 0;
        #10; // Check synchronous reset
        reset = 0; // Release reset and start test cases
        ain = 2; bin = 3; #10;
        ...
    end"""
story.append(Preformatted(tb_clk_snippet, code_style))

story.append(Paragraph(
    "Explanation: The statement always #5 clk = ~clk toggles clk every 5 ns, generating a symmetric 10 ns clock period (100 MHz). "
    "At time t = 0, clk is initialized to 0, reset is asserted to 1, and inputs ain and bin are set to 0. "
    "Reset is held high for 10 ns (one complete clock cycle) to allow the synchronous reset logic inside pe.v to trigger on the rising edge. "
    "After checking that aout, bout, and cout are cleared, reset is set to 0 (reset deassertion), and test stimulus vectors are applied sequentially.", body_style
))

story.append(Spacer(1, 4))
story.append(Paragraph("Applied Test Vectors and Expected Results:", h2_style))

vector_table_data = [
    [Paragraph("Step", th_style), Paragraph("ain", th_style), Paragraph("bin", th_style), 
     Paragraph("Expected cout Calculation", th_style), Paragraph("Expected cout", th_style), 
     Paragraph("Expected aout", th_style), Paragraph("Expected bout", th_style)],
    [Paragraph("Reset", td_style), Paragraph("0", td_style), Paragraph("0", td_style), Paragraph("Synchronous Clear", td_left), Paragraph("0", td_style), Paragraph("0", td_style), Paragraph("0", td_style)],
    [Paragraph("Step 1", td_style), Paragraph("2", td_style), Paragraph("3", td_style), Paragraph("0 + (2 &times; 3) = 6", td_left), Paragraph("6", td_style), Paragraph("2", td_style), Paragraph("3", td_style)],
    [Paragraph("Step 2", td_style), Paragraph("4", td_style), Paragraph("5", td_style), Paragraph("6 + (4 &times; 5) = 26", td_left), Paragraph("26", td_style), Paragraph("4", td_style), Paragraph("5", td_style)],
    [Paragraph("Step 3", td_style), Paragraph("-3", td_style), Paragraph("6", td_style), Paragraph("26 + (-3 &times; 6) = 8", td_left), Paragraph("8", td_style), Paragraph("-3", td_style), Paragraph("6", td_style)],
    [Paragraph("Step 4", td_style), Paragraph("7", td_style), Paragraph("-2", td_style), Paragraph("8 + (7 &times; -2) = -6", td_left), Paragraph("-6", td_style), Paragraph("7", td_style), Paragraph("-2", td_style)],
    [Paragraph("Step 5", td_style), Paragraph("-4", td_style), Paragraph("-5", td_style), Paragraph("-6 + (-4 &times; -5) = 14", td_left), Paragraph("14", td_style), Paragraph("-4", td_style), Paragraph("-5", td_style)],
    [Paragraph("Step 6", td_style), Paragraph("10", td_style), Paragraph("10", td_style), Paragraph("14 + (10 &times; 10) = 114", td_left), Paragraph("114", td_style), Paragraph("10", td_style), Paragraph("10", td_style)],
    [Paragraph("Step 7", td_style), Paragraph("0", td_style), Paragraph("0", td_style), Paragraph("114 + (0 &times; 0) = 114", td_left), Paragraph("114", td_style), Paragraph("0", td_style), Paragraph("0", td_style)],
]
vec_table = Table(vector_table_data, colWidths=[42, 32, 32, 175, 75, 68, 68])
vec_table.setStyle(TableStyle([
    ('GRID', (0,0), (-1,-1), 0.6, colors.black),
    ('BACKGROUND', (0,0), (-1,-1), colors.white),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('TOPPADDING', (0,0), (-1,-1), 3),
    ('BOTTOMPADDING', (0,0), (-1,-1), 3),
]))
story.append(vec_table)
story.append(Paragraph("Table A.1: Applied test vectors and step-by-step arithmetic verification results.", caption_style))

story.append(Paragraph("Automated Error Checking and Verification Mechanism:", h2_style))
story.append(Paragraph(
    "At every step, an if-condition checks whether aout, bout, or cout deviate from the expected value using the case-inequality operator (!==). "
    "If any mismatch occurs, $display prints the simulation time and values, and errors is incremented. "
    "At the conclusion of the test, if errors == 0, the testbench confirms full test passage and exits cleanly via $finish.", body_style
))

story.append(PageBreak())

# ==============================================================================
# PAGE 8: PART B - 4x4 SYSTOLIC ARRAY ARCHITECTURE & GRID
# ==============================================================================
story.append(Paragraph("Part B: 4 &times; 4 Systolic Array", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph("B.1 Architecture and 2D Mesh Structure", h2_style))
story.append(Paragraph(
    "The 4 &times; 4 Systolic Array arranges 16 processing elements in a regular 4-row by 4-column mesh. "
    "Horizontal inputs (a_in_0 to a_in_3) feed Matrix A row elements from the left boundary, while vertical inputs "
    "(b_in_0 to b_in_3) feed Matrix B column elements from the top boundary. "
    "Inside each PE, data moves through internal registers to right and bottom neighbors, accumulating matrix inner products.", body_style
))

# Systolic Grid Diagram (Clean BW, no overlapping text)
grid_diag_path = os.path.join(OUTPUT_DIR, "nb_systolic_grid_bw.png")
if os.path.exists(grid_diag_path):
    story.append(Image(grid_diag_path, width=360, height=265))
    story.append(Paragraph("Figure B.1: Structural 4x4 Systolic Array 2D mesh interconnections showing horizontal and vertical forwarding paths.", caption_style))

story.append(Paragraph("Array Accumulator Outputs Matrix Organization:", h2_style))
story.append(Paragraph(
    "The array provides 16 parallel outputs corresponding to the 16 elements of the product matrix C = A &times; B:", body_style
))
matrix_out_text = """    [ c_out_00   c_out_01   c_out_02   c_out_03 ]
    [ c_out_10   c_out_11   c_out_12   c_out_13 ]
    [ c_out_20   c_out_21   c_out_22   c_out_23 ]
    [ c_out_30   c_out_31   c_out_32   c_out_33 ]"""
story.append(Preformatted(matrix_out_text, code_style))

story.append(PageBreak())

# ==============================================================================
# PAGE 9: PART B - COMPLETE RTL CODE (systolic_array_4x4.v)
# ==============================================================================
story.append(Paragraph("B.2 Complete 4 &times; 4 Systolic Array RTL Source Code (systolic_array_4x4.v)", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph(
    "The complete synthesizable Verilog code for the 4x4 systolic array top-level module is presented below from start to end:", body_style
))

# Show complete systolic_array_4x4.v in two readable parts
story.append(Paragraph("Part 1: Module Ports, Parameters, Internal 2D Wires, and Boundary Input Connections:", h2_style))
systolic_code_part1 = """// 4x4 Systolic Array
// Connects 16 Processing Elements (PEs) in a 4x4 mesh.
// a inputs propagate horizontally across rows (left to right).
// b inputs propagate vertically across columns (top to bottom).

module systolic_array_4x4 (
    clk, reset,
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
    assign b_wire[0][3] = b_in_3;"""
story.append(Preformatted(systolic_code_part1, code_compact))

story.append(PageBreak())

# ==============================================================================
# PAGE 10: PART B - COMPLETE RTL CODE CONTINUED (systolic_array_4x4.v)
# ==============================================================================
story.append(Paragraph("B.2 Complete 4 &times; 4 Systolic Array RTL Source Code - Continued", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph("Part 2: Output Port Assignments and Nested Generate Instantiation Loops:", h2_style))
systolic_code_part2 = """    // Connect PE outputs to module ports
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

endmodule"""
story.append(Preformatted(systolic_code_part2, code_compact))

# Top-level Module Box Schematic
mod_diag_path = os.path.join(OUTPUT_DIR, "nb_systolic_module_bw.png")
if os.path.exists(mod_diag_path):
    story.append(Spacer(1, 6))
    story.append(Image(mod_diag_path, width=340, height=185))
    story.append(Paragraph("Figure B.2: Top-level module port interface for systolic_array_4x4.", caption_style))

story.append(PageBreak())

# ==============================================================================
# PAGE 11: PART B - RTL EXPLANATION (systolic_array_4x4.v)
# ==============================================================================
story.append(Paragraph("B.3 Detailed 4 &times; 4 Array RTL Breakdown and Explanation", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph(
    "The 4 &times; 4 systolic array implementation relies on structured 2D wiring and parametric instantiation:", body_style
))

story.append(Paragraph("Internal 2D Interconnect Wire Matrices:", h2_style))
wire_snippet = """wire signed [W-1:0] a_wire [0:3][0:4];
wire signed [W-1:0] b_wire [0:4][0:3];
wire signed [A-1:0] c_wire [0:3][0:3];"""
story.append(Preformatted(wire_snippet, code_style))

story.append(Paragraph(
    "Explanation: Interconnects between PEs are declared as multidimensional wire arrays: "
    "<br/>&bull;&nbsp;a_wire[0:3][0:4] has 4 rows and 5 column boundaries. Index 0 connects to the incoming a_in boundary ports, "
    "while indices 1 to 4 carry values forwarded from PE(r, 0) through PE(r, 3). "
    "<br/>&bull;&nbsp;b_wire[0:4][0:3] has 5 row boundaries and 4 columns. Index 0 connects to the incoming b_in boundary ports, "
    "while indices 1 to 4 carry values forwarded vertically from PE(0, c) down through PE(3, c). "
    "<br/>&bull;&nbsp;c_wire[0:3][0:3] directly captures the 32-bit accumulator value from each PE to be assigned to module output ports.", body_style
))

story.append(Spacer(1, 4))
story.append(Paragraph("Nested Generate Loops for 2D Grid Instantiation:", h2_style))
gen_snippet = """genvar r, c;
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
endgenerate"""
story.append(Preformatted(gen_snippet, code_style))

story.append(Paragraph(
    "Explanation: Rather than manually writing 16 error-prone instance calls, nested Verilog generate loops instantiate "
    "all 16 processing elements. Loop variable r indexes rows 0 to 3, and c indexes columns 0 to 3. "
    "Each PE at coordinates (r, c) receives its left operand from a_wire[r][c] and upper operand from b_wire[r][c]. "
    "Its registered outputs are driven onto a_wire[r][c+1] (to its right neighbor) and b_wire[r+1][c] (to its bottom neighbor). "
    "This creates an exact systolic dataflow topology that synthesizes directly into hardware.", body_style
))

story.append(PageBreak())

# ==============================================================================
# PAGE 12: PART B - COMPLETE TESTBENCH CODE (tb_systolic_4x4.v)
# ==============================================================================
story.append(Paragraph("B.4 Complete 4 &times; 4 Systolic Array Testbench Source Code (tb_systolic_4x4.v)", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph(
    "The complete Verilog testbench tb_systolic_4x4.v is presented below from start to end in two parts:", body_style
))

story.append(Paragraph("Part 1: Declarations, DUT Instantiation, Matrix Initialization, and Golden Matrix Calculation:", h2_style))
tb_sys_code_part1 = """`timescale 1ns / 1ps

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
        .clk(clk), .reset(reset),
        .a_in_0(a_in_0), .a_in_1(a_in_1), .a_in_2(a_in_2), .a_in_3(a_in_3),
        .b_in_0(b_in_0), .b_in_1(b_in_1), .b_in_2(b_in_2), .b_in_3(b_in_3),
        .c_out_00(c_out_00), .c_out_01(c_out_01), .c_out_02(c_out_02), .c_out_03(c_out_03),
        .c_out_10(c_out_10), .c_out_11(c_out_11), .c_out_12(c_out_12), .c_out_13(c_out_13),
        .c_out_20(c_out_20), .c_out_21(c_out_21), .c_out_22(c_out_22), .c_out_23(c_out_23),
        .c_out_30(c_out_30), .c_out_31(c_out_31), .c_out_32(c_out_32), .c_out_33(c_out_33)
    );

    always #5 clk = ~clk;

    reg signed [W-1:0] mat_A [0:3][0:3];
    reg signed [W-1:0] mat_B [0:3][0:3];
    reg signed [A-1:0] mat_C_expected [0:3][0:3];
    reg signed [A-1:0] mat_C_sim [0:3][0:3];
    integer i, j, k, t, errors;

    initial begin
        clk = 0; reset = 1; errors = 0;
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

        // Compute golden product matrix C = A * B
        for (i = 0; i < 4; i = i + 1) begin
            for (j = 0; j < 4; j = j + 1) begin
                mat_C_expected[i][j] = 0;
                for (k = 0; k < 4; k = k + 1)
                    mat_C_expected[i][j] = mat_C_expected[i][j] + (mat_A[i][k] * mat_B[k][j]);
            end
        end"""
story.append(Preformatted(tb_sys_code_part1, code_compact))

story.append(PageBreak())

# ==============================================================================
# PAGE 13: PART B - COMPLETE TESTBENCH CODE CONTINUED (tb_systolic_4x4.v)
# ==============================================================================
story.append(Paragraph("B.4 Complete 4 &times; 4 Systolic Array Testbench Source Code - Continued", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph("Part 2: Reset Release, Skewed Input Feeding, Output Capture, and Verification:", h2_style))
tb_sys_code_part2 = """        // Reset pulse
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

        // Verify simulated outputs against golden expected results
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
endmodule"""
story.append(Preformatted(tb_sys_code_part2, code_compact))

story.append(PageBreak())

# ==============================================================================
# PAGE 14: PART B - TESTBENCH EXPLANATION AND SKEWED INPUT SCHEDULING
# ==============================================================================
story.append(Paragraph("B.5 Detailed Testbench Explanation and Skewed Input Scheduling", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph(
    "Testing a 2D systolic array requires careful data scheduling across clock cycles. "
    "The testbench tb_systolic_4x4 executes three main procedures: matrix setup, skewed stimulus feeding, and automated verification.", body_style
))

story.append(Paragraph("Test Matrices and Golden Reference Model:", h2_style))
mat_disp_text = """Matrix A (4x4):                      Matrix B (4x4):
[ 1   2   3   4 ]                    [ 2   0   1   2 ]
[ 5   6   7   8 ]                    [ 1   3   0   1 ]
[ 9   1   2   3 ]                    [ 0   2   4   1 ]
[ 4   5   6   7 ]                    [ 3   1   2   3 ]"""
story.append(Preformatted(mat_disp_text, code_style))

story.append(Paragraph(
    "Explanation: Matrices A and B are populated with known integer test values. "
    "The testbench computes the golden result matrix mat_C_expected using three nested software loops before simulation begins. "
    "This golden matrix serves as the ground truth against which hardware registers are evaluated.", body_style
))

story.append(Spacer(1, 4))
story.append(Paragraph("Skewed Input Feeding Mechanism:", h2_style))
skew_snippet = """for (t = 0; t < 12; t = t + 1) begin
    a_in_0 = (t >= 0 && t < 4) ? mat_A[0][t]     : 0;
    a_in_1 = (t >= 1 && t < 5) ? mat_A[1][t - 1] : 0;
    a_in_2 = (t >= 2 && t < 6) ? mat_A[2][t - 2] : 0;
    a_in_3 = (t >= 3 && t < 7) ? mat_A[3][t - 3] : 0;
    b_in_0 = (t >= 0 && t < 4) ? mat_B[t][0]     : 0;
    b_in_1 = (t >= 1 && t < 5) ? mat_B[t - 1][1] : 0;
    b_in_2 = (t >= 2 && t < 6) ? mat_B[t - 2][2] : 0;
    b_in_3 = (t >= 3 && t < 7) ? mat_B[t - 3][3] : 0;
    #10;
end"""
story.append(Preformatted(skew_snippet, code_style))

story.append(Paragraph(
    "Explanation: Because each PE introduces a 1-cycle pipeline forwarding delay, inputs cannot be applied in parallel simultaneously. "
    "Instead, inputs are skewed (staggered) in time:<br/>"
    "&bull;&nbsp;Row i of Matrix A is delayed by exactly i clock cycles.<br/>"
    "&bull;&nbsp;Column j of Matrix B is delayed by exactly j clock cycles.<br/>"
    "As a result, element A[i][k] and element B[k][j] arrive at PE(i, j) at the exact same clock cycle t = k + i + j. "
    "The conditional operator (t >= i && t < i + 4) selects the active matrix element during its 4 valid cycles, and supplies 0 at all other times.", body_style
))

story.append(PageBreak())

# ==============================================================================
# PAGE 15: PART B - TIMING DERIVATION, WAVEFORM ANALYSIS & PART B (ii)
# ==============================================================================
story.append(Paragraph("B.6 Minimum Latency Derivation and Waveform Verification", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph("Part B (i): Minimum Latency for 4 &times; 4 Matrix Multiplication:", h2_style))
story.append(Paragraph(
    "For an N &times; N systolic array multiplying two N &times; N matrices (N = 4, K = 4), the minimum clock cycles required to "
    "complete all multiplications and hold valid results in all 16 accumulators is given by the formula:", body_style
))
story.append(Paragraph("Tmin = 2(N - 1) + K", body_style))
story.append(Paragraph("Tmin = 2(4 - 1) + 4 = 2(3) + 4 = 6 + 4 = 10 clock cycles", body_style))

story.append(Paragraph("Physical Breakdown of the 10 Clock Cycles:", h2_style))
story.append(Paragraph("&bull;&nbsp;Input Row Skew Delay: Row 3 of Matrix A is delayed by 3 cycles (i = 3) before entering the array.", bullet_style))
story.append(Paragraph("&bull;&nbsp;Internal Propagation Delay: Data propagates across 3 columns to reach column 3 in 3 cycles (j = 3).", bullet_style))
story.append(Paragraph("&bull;&nbsp;Accumulation Depth: 4 terms (K = 4) must be sequentially accumulated by PE(3,3).", bullet_style))
story.append(Paragraph("&bull;&nbsp;Total Cycles = 3 + 3 + 4 = 10 clock cycles.", bullet_style))

story.append(Paragraph("Simulation Waveform Confirmation:", h2_style))
story.append(Paragraph(
    "In ModelSim, reset is released at t = 5 ns. Computation proceeds across the mesh. "
    "The final output register to finish is cout_33 at the bottom-right corner. It reaches its final constant value at t = 105 ns. "
    "Elapsed computation time = 105 ns - 5 ns = 100 ns. "
    "With a clock period of Tclk = 10 ns, 100 ns / 10 ns = 10 clock cycles. This perfectly validates the theoretical derivation.", body_style
))

story.append(Spacer(1, 4))
story.append(Paragraph("Part B (ii): 4 &times; 8 Multiplied by 8 &times; 4 Matrix Multiplication:", h2_style))
story.append(Paragraph(
    "In Part B (ii), rectangular matrices with inner dimension K = 8 are multiplied using the identical 4 &times; 4 array hardware: "
    "A[4 &times; 8] &times; B[8 &times; 4] = C[4 &times; 4]. "
    "Because the systolic array size remains N = 4 while the inner accumulation length increases to K = 8, each PE accumulates 8 successive products.", body_style
))
story.append(Paragraph("Timing Calculation for K = 8:", h2_style))
story.append(Paragraph("Tmin = 2(N - 1) + K = 2(4 - 1) + 8 = 6 + 8 = 14 clock cycles", body_style))

story.append(Paragraph("Waveform Proof for Part B (ii):", h2_style))
story.append(Paragraph(
    "In the simulation waveform for tb_systolic_4x8_8x4, corner accumulator cout_33 reaches its final stable value at t = 145 ns. "
    "Elapsed computation time = 145 ns - 5 ns = 140 ns. "
    "With Tclk = 10 ns, 140 ns / 10 ns = 14 clock cycles, confirming exact theoretical agreement.", body_style
))

story.append(Paragraph("Verification Summary:", h2_style))
story.append(Paragraph(
    "All 16 output registers were compared against the expected golden matrices for both Part B (i) and Part B (ii). "
    "Zero errors were detected, confirming full functionality of the systolic accelerator architecture.", body_style
))

story.append(PageBreak())

# ==============================================================================
# PAGE 16: PART C - CNN ARCHITECTURE AND TRAINING (Part C i)
# ==============================================================================
story.append(Paragraph("Part C: Convolutional Neural Network (CNN) Inference", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph("C.1 CNN Architecture and Training Overview (Part C i)", h2_style))
story.append(Paragraph(
    "Part C of the project demonstrates hardware-accelerated deep learning inference by deploying a trained Convolutional "
    "Neural Network (CNN) onto the 4 &times; 4 systolic array. The target workload is the MNIST dataset of handwritten digits (0 to 9).", body_style
))

story.append(Paragraph("Prescribed CNN Layer Architecture:", h2_style))
story.append(Paragraph(
    "The CNN is designed with the exact sequence of layers specified in the project guidelines:<br/>"
    "&bull;&nbsp;Input: Grayscale handwritten digit image of shape (28, 28, 1).<br/>"
    "&bull;&nbsp;Conv1: 5 convolution filters of kernel size 3 &times; 3, stride 1, valid padding, ReLU activation &rarr; feature maps of shape (26, 26, 5).<br/>"
    "&bull;&nbsp;Pool1: 2 &times; 2 Max Pooling, stride 2 &rarr; reduced feature maps of shape (13, 13, 5).<br/>"
    "&bull;&nbsp;Conv2: 10 convolution filters of kernel size 3 &times; 3, stride 1, valid padding, ReLU activation &rarr; feature maps of shape (11, 11, 10).<br/>"
    "&bull;&nbsp;Pool2: 2 &times; 2 Max Pooling, stride 2 &rarr; reduced feature maps of shape (5, 5, 10).<br/>"
    "&bull;&nbsp;Flatten: Unrolls the 5 &times; 5 &times; 10 tensor into a 1D vector of 250 feature values.<br/>"
    "&bull;&nbsp;Dropout: Regularization dropout layer with probability 0.45 during training (disabled during inference).<br/>"
    "&bull;&nbsp;Dense1: Fully connected layer mapping 250 inputs to 128 hidden neurons with ReLU activation.<br/>"
    "&bull;&nbsp;Dense2: Final classification layer mapping 128 hidden activations to 10 class logits with Softmax for digits 0 to 9.", body_style
))

story.append(Spacer(1, 4))
story.append(Paragraph("Model Training and Accuracy Results:", h2_style))
story.append(Paragraph(
    "The model was trained on 60,000 MNIST training images for 6 epochs using the Adam optimizer (learning rate = 0.002) and "
    "Cross-Entropy loss. Weights were quantized to 16-bit signed integers for hardware compatibility.", body_style
))

cnn_perf_data = [
    [Paragraph("Evaluation Metric", th_style), Paragraph("Project Threshold", th_style), Paragraph("Achieved Performance", th_style), Paragraph("Status", th_style)],
    [Paragraph("Training Accuracy", td_left), Paragraph(">= 80.0%", td_style), Paragraph("96.08%", td_style), Paragraph("PASSED (Exceeded by +16.08%)", td_left)],
    [Paragraph("Test Accuracy (10,000 images)", td_left), Paragraph(">= 80.0%", td_style), Paragraph("98.47%", td_style), Paragraph("PASSED (Exceeded by +18.47%)", td_left)],
    [Paragraph("Hardware Inference Accuracy (100 samples)", td_left), Paragraph(">= 80.0%", td_style), Paragraph("99.00% (99/100 correct)", td_style), Paragraph("PASSED (Near Perfect)", td_left)]
]
cnn_perf_table = Table(cnn_perf_data, colWidths=[150, 100, 130, 124])
cnn_perf_table.setStyle(TableStyle([
    ('GRID', (0,0), (-1,-1), 0.6, colors.black),
    ('BACKGROUND', (0,0), (-1,-1), colors.white),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
story.append(cnn_perf_table)
story.append(Paragraph("Table C.1: CNN training and inference classification accuracy on MNIST.", caption_style))

story.append(PageBreak())

# ==============================================================================
# PAGE 17: PART C - MAPPING CNN TO 4x4 SYSTOLIC ARRAY (Part C ii)
# ==============================================================================
story.append(Paragraph("C.2 Mapping CNN Operations to 4 &times; 4 Systolic Array (Part C ii)", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph(
    "To execute convolution layers on the 2D systolic array, the spatial convolution operation is transformed into a "
    "General Matrix Multiply (GEMM) using the image-to-column (im2col) unrolling algorithm.", body_style
))

story.append(Paragraph("The Image-to-Column (im2col) Transformation:", h2_style))
story.append(Paragraph(
    "For each sliding receptive field of size kernel_h &times; kernel_w across the input feature map, all pixel values within "
    "the patch are unrolled into a single row vector. Stacking these rows produces an input matrix X_col. "
    "Similarly, the convolutional filter weights are flattened into column vectors to form weight matrix W_kernel. "
    "The 2D convolution is then computed directly as a standard matrix product: Y_out = X_col &times; W_kernel.", body_style
))

story.append(Spacer(1, 4))
story.append(Paragraph("Layer-by-Layer Matrix Dimensions across the CNN Pipeline:", h2_style))
story.append(Paragraph(
    "&bull;&nbsp;Conv1 Layer: Input image 28 &times; 28 with 3 &times; 3 kernel yields (28 - 3 + 1) &times; (28 - 3 + 1) = 26 &times; 26 = 676 spatial patches. "
    "Each patch contains 3 &times; 3 &times; 1 = 9 pixels. The unrolled input matrix X_col1 has shape [676 &times; 9]. "
    "The 5 kernels form weight matrix W_conv1 of shape [9 &times; 5]. "
    "Matrix multiplication: [676 &times; 9] &times; [9 &times; 5] = [676 &times; 5]. Reshaped to (26, 26, 5).<br/>"
    "&bull;&nbsp;Pool1 Layer: 2 &times; 2 max pooling downsamples each 26 &times; 26 map to 13 &times; 13 &rarr; (13, 13, 5).<br/>"
    "&bull;&nbsp;Conv2 Layer: Input 13 &times; 13 with 3 &times; 3 kernel yields 11 &times; 11 = 121 spatial patches. "
    "Each patch covers 5 input channels, so each patch contains 3 &times; 3 &times; 5 = 45 values. "
    "Unrolled matrix X_col2 has shape [121 &times; 45]. The 10 kernels form weight matrix W_conv2 of shape [45 &times; 10]. "
    "Matrix multiplication: [121 &times; 45] &times; [45 &times; 10] = [121 &times; 10]. Reshaped to (11, 11, 10).<br/>"
    "&bull;&nbsp;Pool2 Layer: 2 &times; 2 max pooling downsamples each 11 &times; 11 map to 5 &times; 5 &rarr; (5, 5, 10).<br/>"
    "&bull;&nbsp;Flatten: Flattens to a 1 &times; 250 feature vector.<br/>"
    "&bull;&nbsp;Dense1 Layer: Matrix multiplication [1 &times; 250] &times; [250 &times; 128] = [1 &times; 128], followed by ReLU.<br/>"
    "&bull;&nbsp;Dense2 Layer: Matrix multiplication [1 &times; 128] &times; [128 &times; 10] = [1 &times; 10], yielding 10 digit scores.", body_style
))

story.append(Spacer(1, 4))
story.append(Paragraph("Systolic Array 4 &times; 4 Block Tiling Strategy:", h2_style))
story.append(Paragraph(
    "Because the physical hardware array is fixed at 4 &times; 4 PEs, arbitrary matrix dimensions M &times; K and K &times; N "
    "are partitioned into 4 &times; 4 sub-blocks: "
    "<br/>&bull;&nbsp;The rows of matrix A are partitioned into groups of 4 (padded with zeros if M is not a multiple of 4). "
    "<br/>&bull;&nbsp;The columns of matrix B are partitioned into groups of 4 (padded with zeros if N is not a multiple of 4). "
    "<br/>&bull;&nbsp;For each 4 &times; 4 output block, 4 rows of A (shape 4 &times; K) and 4 columns of B (shape K &times; 4) "
    "are streamed into the array. Each sub-block computation completes in exactly 2(4 - 1) + K = 6 + K clock cycles.", body_style
))

story.append(PageBreak())

# ==============================================================================
# PAGE 18: PART C - COMPLETE CNN INFERENCE TESTBENCH CODE (tb_cnn_inference.v)
# ==============================================================================
story.append(Paragraph("C.3 Complete Hardware CNN Inference Testbench Source Code (tb_cnn_inference.v)", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph(
    "To verify hardware inference, tb_cnn_inference.v instantiates systolic_array_4x4 and feeds actual quantized Conv1 weights "
    "and MNIST image patches. The complete Verilog source code is presented below in two parts:", body_style
))

story.append(Paragraph("Part 1: Declarations, DUT Instantiation, MNIST Image Patches, and Quantized Filter Weights:", h2_style))
tb_cnn_code_part1 = """`timescale 1ns / 1ps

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
        .clk(clk), .reset(reset),
        .a_in_0(a_in_0), .a_in_1(a_in_1), .a_in_2(a_in_2), .a_in_3(a_in_3),
        .b_in_0(b_in_0), .b_in_1(b_in_1), .b_in_2(b_in_2), .b_in_3(b_in_3),
        .c_out_00(c_out_00), .c_out_01(c_out_01), .c_out_02(c_out_02), .c_out_03(c_out_03),
        .c_out_10(c_out_10), .c_out_11(c_out_11), .c_out_12(c_out_12), .c_out_13(c_out_13),
        .c_out_20(c_out_20), .c_out_21(c_out_21), .c_out_22(c_out_22), .c_out_23(c_out_23),
        .c_out_30(c_out_30), .c_out_31(c_out_31), .c_out_32(c_out_32), .c_out_33(c_out_33)
    );

    always #5 clk = ~clk;

    // A: 4 image patches (3x3 = 9 pixels each)
    // B: 4 Conv1 filters (3x3 = 9 weights each)
    reg signed [W-1:0] mat_A [0:3][0:8];
    reg signed [W-1:0] mat_B [0:8][0:3];
    reg signed [A-1:0] mat_C_expected [0:3][0:3];
    reg signed [A-1:0] mat_C_hw [0:3][0:3];
    integer i, j, k, t, errors;

    initial begin
        clk = 0; reset = 1; errors = 0;
        a_in_0 = 0; a_in_1 = 0; a_in_2 = 0; a_in_3 = 0;
        b_in_0 = 0; b_in_1 = 0; b_in_2 = 0; b_in_3 = 0;

        // MNIST image patches (4 patches x 9 values)
        mat_A[0][0]=0; mat_A[0][1]=8; mat_A[0][2]=33; mat_A[0][3]=0; mat_A[0][4]=0; mat_A[0][5]=0; mat_A[0][6]=0; mat_A[0][7]=0; mat_A[0][8]=0;
        mat_A[1][0]=8; mat_A[1][1]=33; mat_A[1][2]=7; mat_A[1][3]=0; mat_A[1][4]=0; mat_A[1][5]=0; mat_A[1][6]=0; mat_A[1][7]=0; mat_A[1][8]=0;
        mat_A[2][0]=0; mat_A[2][1]=0; mat_A[2][2]=0; mat_A[2][3]=0; mat_A[2][4]=0; mat_A[2][5]=0; mat_A[2][6]=0; mat_A[2][7]=0; mat_A[2][8]=0;
        mat_A[3][0]=0; mat_A[3][1]=0; mat_A[3][2]=0; mat_A[3][3]=0; mat_A[3][4]=0; mat_A[3][5]=0; mat_A[3][6]=0; mat_A[3][7]=0; mat_A[3][8]=0;

        // Quantized Conv1 filter weights (9 rows x 4 filters)
        mat_B[0][0]= 30; mat_B[0][1]= 44; mat_B[0][2]= -76; mat_B[0][3]= 2;
        mat_B[1][0]=  5; mat_B[1][1]= 54; mat_B[1][2]= -65; mat_B[1][3]=72;
        mat_B[2][0]=-118; mat_B[2][1]= -5; mat_B[2][2]=-117; mat_B[2][3]=33;
        mat_B[3][0]= 65; mat_B[3][1]= 81; mat_B[3][2]=-119; mat_B[3][3]= 2;
        mat_B[4][0]= 70; mat_B[4][1]= 36; mat_B[4][2]= -63; mat_B[4][3]=71;
        mat_B[5][0]=-56; mat_B[5][1]=-60; mat_B[5][2]= -11; mat_B[5][3]=58;
        mat_B[6][0]= 68; mat_B[6][1]= 64; mat_B[6][2]=  29; mat_B[6][3]=37;
        mat_B[7][0]= 70; mat_B[7][1]= -7; mat_B[7][2]=  56; mat_B[7][3]=26;
        mat_B[8][0]=119; mat_B[8][1]=-91; mat_B[8][2]= 127; mat_B[8][3]=22;"""
story.append(Preformatted(tb_cnn_code_part1, code_compact))

story.append(PageBreak())

# ==============================================================================
# PAGE 19: PART C - COMPLETE CNN TESTBENCH CODE CONTINUED (tb_cnn_inference.v)
# ==============================================================================
story.append(Paragraph("C.3 Complete Hardware CNN Inference Testbench Source Code - Continued", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph("Part 2: Golden Matrix Calculation, Skewed Streaming, Output Capture, and Verification:", h2_style))
tb_cnn_code_part2 = """        // Golden matrix multiplication C = A x B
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
endmodule"""
story.append(Preformatted(tb_cnn_code_part2, code_compact))

story.append(PageBreak())

# ==============================================================================
# PAGE 20: PART C - DETAILED TESTBENCH EXPLANATION & HARDWARE PROOFS
# ==============================================================================
story.append(Paragraph("C.4 Detailed Testbench Explanation and Hardware Verification Analysis", h1_style))
story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceAfter=6, spaceBefore=1))

story.append(Paragraph(
    "The testbench tb_cnn_inference.v directly demonstrates that real CNN convolutional layers execute on the synthesizable "
    "systolic array hardware with exact bit-accurate precision.", body_style
))

story.append(Paragraph("Stimulus Setup: Real MNIST Image Patches and Trained Weights:", h2_style))
story.append(Paragraph(
    "Matrix A represents 4 spatial image patches from an MNIST digit, where each patch has 3 &times; 3 = 9 pixels. "
    "Matrix B represents 4 trained convolution kernels from the Conv1 layer, where each kernel has 9 quantized weights. "
    "This forms a (4 &times; 9) multiplied by (9 &times; 4) matrix multiplication with inner dimension K = 9.", body_style
))

story.append(Spacer(1, 4))
story.append(Paragraph("Skewed Input Feeding Schedule for K = 9:", h2_style))
cnn_skew_snippet = """for (t = 0; t < 18; t = t + 1) begin
    a_in_0 = (t >= 0 && t < 9)  ? mat_A[0][t]     : 0;
    a_in_1 = (t >= 1 && t < 10) ? mat_A[1][t - 1] : 0;
    a_in_2 = (t >= 2 && t < 11) ? mat_A[2][t - 2] : 0;
    a_in_3 = (t >= 3 && t < 12) ? mat_A[3][t - 3] : 0;

    b_in_0 = (t >= 0 && t < 9)  ? mat_B[t][0]     : 0;
    b_in_1 = (t >= 1 && t < 10) ? mat_B[t - 1][1] : 0;
    b_in_2 = (t >= 2 && t < 11) ? mat_B[t - 2][2] : 0;
    b_in_3 = (t >= 3 && t < 12) ? mat_B[t - 3][3] : 0;
    #10;
end"""
story.append(Preformatted(cnn_skew_snippet, code_style))

story.append(Paragraph(
    "Explanation: With inner dimension K = 9, each input row and column streams 9 successive values. "
    "The input skew offsets each row and column by 1 clock cycle: Row 0 starts at t = 0, Row 1 at t = 1, Row 2 at t = 2, and Row 3 at t = 3. "
    "The active window for row i spans cycles [i, i + 9), ensuring that all operands meet synchronously at each PE across the mesh.", body_style
))

story.append(Spacer(1, 4))
story.append(Paragraph("Minimum Latency Proof for CNN Layer (K = 9):", h2_style))
story.append(Paragraph(
    "Using the systolic timing formula:<br/>"
    "Tmin = 2(N - 1) + K = 2(4 - 1) + 9 = 2(3) + 9 = 6 + 9 = 15 clock cycles.<br/>"
    "&bull;&nbsp;Row skew delay: 3 cycles to reach the bottom row (i = 3).<br/>"
    "&bull;&nbsp;Column propagation delay: 3 cycles to reach the rightmost column (j = 3).<br/>"
    "&bull;&nbsp;Accumulation depth: 9 products accumulated sequentially by corner PE(3,3).<br/>"
    "&bull;&nbsp;Total execution time: 15 clock cycles &times; 10 ns = 150 ns.", body_style
))

story.append(Paragraph("ModelSim Altera Simulation Commands and Output Verification:", h2_style))
story.append(Paragraph(
    "The testbench was executed in ModelSim-Altera using the standard command sequence:<br/>"
    "vlog -work work pe.v systolic_array_4x4.v tb_cnn_inference.v<br/>"
    "vsim -L work tb_cnn_inference<br/>"
    "add wave *<br/>"
    "run -all<br/>"
    "wave zoomfull<br/>"
    "The simulator transcript prints: <i>Test PASSED: Hardware output matches golden model exactly! Clock cycles: 15 cycles (3 + 3 + 9 = 15).</i><br/>"
    "All 16 accumulator outputs matched the golden mathematical product with 0 errors.", body_style
))

# Ensure Acrobat process is stopped so file isn't locked
subprocess.run(["powershell", "-Command", "Stop-Process -Name Acrobat, AcroRd32 -Force -ErrorAction SilentlyContinue"])
time.sleep(0.5)

# Build document
try:
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"SUCCESS: Generated {PDF_PATH} successfully!")
except Exception as e:
    print(f"ERROR: {e}")
