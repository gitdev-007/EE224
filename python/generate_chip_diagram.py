# ============================================================================
# EE 224 Digital Systems - Complete Chip Architecture Diagram Generator
# Integrates Part A (PE), Part B (4x4 Systolic Array), and Part C (CNN Accelerator)
# ============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def draw_complete_chip_architecture():
    fig, ax = plt.subplots(figsize=(18, 12), dpi=300)
    ax.set_xlim(0, 36)
    ax.set_ylim(0, 24)
    ax.axis('off')

    # Background canvas
    fig.patch.set_facecolor('#ffffff')

    # ==================== MAIN CHIP BOUNDARY ====================
    chip_border = patches.FancyBboxPatch((0.5, 0.5), 35.0, 23.0, boxstyle="round,pad=0.3",
                                        facecolor="#fcfdfd", edgecolor="#1e293b", linewidth=3.0)
    ax.add_patch(chip_border)

    # Title Bar
    title_bar = patches.FancyBboxPatch((0.8, 22.0), 34.4, 1.2, boxstyle="square,pad=0.0",
                                       facecolor="#1e3a8a", edgecolor="none")
    ax.add_patch(title_bar)
    ax.text(18.0, 22.6, "EE224 INTEGRATED CNN ACCELERATOR CHIP ARCHITECTURE (PARTS A, B & C)",
            ha='center', va='center', fontsize=16, fontweight='bold', color="#ffffff", family='sans-serif')
    ax.text(18.0, 22.15, "Unified System-on-Chip: Processing Element (Part A) + 4x4 Systolic Array (Part B) + CNN Inference Pipeline (Part C)",
            ha='center', va='center', fontsize=9.5, color="#cbd5e1", family='sans-serif')

    # ==================== SUBSYSTEM 1: HOST & MEMORY INTERFACE (TOP-LEFT) ====================
    # Host Interface Box
    host_box = patches.FancyBboxPatch((1.2, 18.2), 7.8, 3.2, boxstyle="round,pad=0.15",
                                      facecolor="#f1f5f9", edgecolor="#475569", linewidth=1.8)
    ax.add_patch(host_box)
    ax.text(5.1, 20.9, "HOST / SYSTEM INTERFACE", ha='center', va='center',
            fontsize=10.5, fontweight='bold', color="#1e293b")
    
    # Internal blocks in Host Interface
    pcie_box = patches.Rectangle((1.6, 18.6), 3.2, 1.8, facecolor="#e2e8f0", edgecolor="#64748b", linewidth=1.2)
    ax.add_patch(pcie_box)
    ax.text(3.2, 19.5, "AXI4 / PCIe\nBus Interface", ha='center', va='center', fontsize=8.5, fontweight='bold', color="#334155")

    dma_box = patches.Rectangle((5.2, 18.6), 3.4, 1.8, facecolor="#e2e8f0", edgecolor="#64748b", linewidth=1.2)
    ax.add_patch(dma_box)
    ax.text(6.9, 19.5, "Direct Memory\nAccess (DMA)", ha='center', va='center', fontsize=8.5, fontweight='bold', color="#334155")

    # ==================== SUBSYSTEM 2: ON-CHIP SRAM MEMORY SUBSYSTEM (PART C) ====================
    mem_box = patches.FancyBboxPatch((1.2, 8.5), 7.8, 9.2, boxstyle="round,pad=0.2",
                                     facecolor="#eff6ff", edgecolor="#2563eb", linewidth=2.0)
    ax.add_patch(mem_box)
    ax.text(5.1, 17.2, "PART C: ON-CHIP SRAM STORAGE", ha='center', va='center',
            fontsize=10.5, fontweight='bold', color="#1e40af")
    ax.text(5.1, 16.7, "Dual-Port Ping-Pong Buffer Architecture", ha='center', va='center',
            fontsize=7.5, fontstyle='italic', color="#3b82f6")

    # Feature Map SRAM
    fmap_sram = patches.Rectangle((1.6, 13.9), 7.0, 2.4, facecolor="#dbeafe", edgecolor="#3b82f6", linewidth=1.4)
    ax.add_patch(fmap_sram)
    ax.text(5.1, 15.3, "Input & Feature Map SRAM", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#1e3a8a")
    ax.text(5.1, 14.4, "Ping-Pong Bank (28x28 MNIST, Intermediate Maps)\nBank A (Write from Host) | Bank B (Read to im2col)",
            ha='center', va='center', fontsize=7.2, color="#1d4ed8")

    # Weight SRAM
    weight_sram = patches.Rectangle((1.6, 11.1), 7.0, 2.4, facecolor="#e0e7ff", edgecolor="#4f46e5", linewidth=1.4)
    ax.add_patch(weight_sram)
    ax.text(5.1, 12.5, "Quantized Weight SRAM / ROM", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#312e81")
    ax.text(5.1, 11.6, "Conv1 [9x5] | Conv2 [45x10] | Dense1 [250x128] | Dense2 [128x10]\nPrecision: 16-bit Signed Fixed-Point Q8.8",
            ha='center', va='center', fontsize=7.2, color="#4338ca")

    # Bias SRAM / Registers
    bias_sram = patches.Rectangle((1.6, 8.9), 7.0, 1.8, facecolor="#fae8ff", edgecolor="#a855f7", linewidth=1.4)
    ax.add_patch(bias_sram)
    ax.text(5.1, 10.0, "Bias & Scale Factor Registers", ha='center', va='center', fontsize=9, fontweight='bold', color="#701a75")
    ax.text(5.1, 9.3, "Conv1 (5 biases), Conv2 (10 biases), Dense (128 & 10)", ha='center', va='center', fontsize=7.2, color="#86198f")

    # DMA to SRAM Bus Arrow
    ax.annotate("", xy=(5.1, 17.6), xytext=(5.1, 18.6),
                arrowprops=dict(arrowstyle="->", color="#1e40af", lw=2))
    ax.text(5.3, 18.0, "Weight & Image Load", fontsize=7.5, fontweight='bold', color="#1e40af")

    # ==================== SUBSYSTEM 3: CONTROL UNIT & FSM (BOTTOM-LEFT) ====================
    fsm_box = patches.FancyBboxPatch((1.2, 1.0), 7.8, 7.0, boxstyle="round,pad=0.2",
                                     facecolor="#fef2f2", edgecolor="#dc2626", linewidth=2.0)
    ax.add_patch(fsm_box)
    ax.text(5.1, 7.5, "PART C: CENTRAL CONTROLLER & FSM", ha='center', va='center',
            fontsize=10.5, fontweight='bold', color="#991b1b")
    ax.text(5.1, 7.05, "Autonomous Layer Sequencing State Machine", ha='center', va='center',
            fontsize=7.5, fontstyle='italic', color="#b91c1c")

    fsm_states = ["S_IDLE: Await Host Trigger",
                  "S_LOAD: Fetch Weights & Input",
                  "S_CONV1: im2col 676x9 x 9x5 -> Tile 4x4",
                  "S_POOL1: 2x2 Max Pooling -> 13x13x5",
                  "S_CONV2: im2col 121x45 x 45x10 -> Tile 4x4",
                  "S_POOL2: 2x2 Max Pooling -> 5x5x10 (250)",
                  "S_FC1: Dense 1x250 x 250x128 -> ReLU",
                  "S_FC2: Dense 1x128 x 128x10 -> Softmax",
                  "S_DONE: IRQ & Write Result to Host"]
    for idx, state in enumerate(fsm_states):
        y_pos = 6.45 - idx * 0.58
        ax.text(1.6, y_pos, f"• {state}", fontsize=7.5, color="#7f1d1d", fontweight='semibold')

    # FSM Control Bus going out
    ctrl_arrow = patches.FancyArrowPatch((9.0, 4.5), (10.5, 4.5), arrowstyle="->",
                                         mutation_scale=15, color="#dc2626", linewidth=2.5)
    ax.add_patch(ctrl_arrow)
    ax.text(9.75, 4.9, "Global Control Bus\n(Skew EN, Reset, Tiling)", ha='center', va='bottom', fontsize=7.5, fontweight='bold', color="#dc2626")

    # ==================== SUBSYSTEM 4: DATA DISPATCH & SKEWING PIPELINE ====================
    # im2col Engine
    im2col_box = patches.FancyBboxPatch((10.2, 13.7), 4.8, 3.8, boxstyle="round,pad=0.15",
                                        facecolor="#ecfdf5", edgecolor="#059669", linewidth=2.0)
    ax.add_patch(im2col_box)
    ax.text(12.6, 16.9, "PART C: im2col & AGU", ha='center', va='center',
            fontsize=10, fontweight='bold', color="#065f46")
    ax.text(12.6, 16.3, "Address Generation Unit", ha='center', va='center',
            fontsize=7.5, color="#047857", fontstyle='italic')
    ax.text(12.6, 15.1, "Converts 2D sliding\nwindows (3x3) to 1D\nunrolled matrix rows.\nGenerates memory offsets\nfor Conv1, Conv2, Dense.",
            ha='center', va='center', fontsize=7.5, color="#064e3b")

    # Arrow from FMAP SRAM to im2col
    ax.annotate("", xy=(10.2, 15.3), xytext=(8.6, 15.3),
                arrowprops=dict(arrowstyle="->", color="#059669", lw=2))
    ax.text(9.4, 15.6, "Image / Fmap", ha='center', fontsize=7.5, fontweight='bold', color="#059669")

    # Row Skew Unit (for Matrix A)
    row_skew_box = patches.FancyBboxPatch((10.2, 8.5), 4.8, 4.6, boxstyle="round,pad=0.15",
                                          facecolor="#fef3c7", edgecolor="#d97706", linewidth=2.0)
    ax.add_patch(row_skew_box)
    ax.text(12.6, 12.6, "PART B: ROW SKEW UNIT", ha='center', va='center',
            fontsize=9.5, fontweight='bold', color="#92400e")
    ax.text(12.6, 12.05, "Skewing Shift Registers (Z^-r)", ha='center', va='center',
            fontsize=7.5, fontstyle='italic', color="#b45309")

    # 4 delay blocks for rows 0..3
    for r in range(4):
        y_r = 11.2 - r * 0.8
        d_box = patches.Rectangle((10.6, y_r-0.25), 4.0, 0.55, facecolor="#fffbeb", edgecolor="#f59e0b", linewidth=1.2)
        ax.add_patch(d_box)
        delay_txt = "0 delay (direct)" if r == 0 else f"{r} cycle delay (Z^{{-{r}}})"
        ax.text(12.6, y_r, f"Row {r}: a_in[{r}]  -->  {delay_txt}", ha='center', va='center',
                fontsize=7.2, fontweight='bold', color="#78350f")

    # Arrow from im2col to Row Skew
    ax.annotate("", xy=(12.6, 13.1), xytext=(12.6, 13.7),
                arrowprops=dict(arrowstyle="->", color="#d97706", lw=2))
    ax.text(12.9, 13.4, "Matrix A Rows", fontsize=7.2, fontweight='bold', color="#d97706")

    # Column Skew Unit (for Matrix B / Weights) at top of systolic array
    col_skew_box = patches.FancyBboxPatch((16.2, 17.5), 8.8, 3.8, boxstyle="round,pad=0.15",
                                          facecolor="#fef3c7", edgecolor="#d97706", linewidth=2.0)
    ax.add_patch(col_skew_box)
    ax.text(20.6, 20.8, "PART B: COLUMN SKEW UNIT (WEIGHT FEEDING)", ha='center', va='center',
            fontsize=10, fontweight='bold', color="#92400e")
    ax.text(20.6, 20.25, "Delay FIFOs for Columns 0 to 3: b_in[c] delayed by c clock cycles (Z^-c)",
            ha='center', va='center', fontsize=7.5, fontstyle='italic', color="#b45309")

    for c in range(4):
        x_c = 16.7 + c * 2.1
        c_box = patches.Rectangle((x_c, 17.9), 1.8, 1.8, facecolor="#fffbeb", edgecolor="#f59e0b", linewidth=1.2)
        ax.add_patch(c_box)
        delay_txt = "0 delay" if c == 0 else f"{c} cyc\n(Z^{{-{c}}})"
        ax.text(x_c + 0.9, 18.8, f"Col {c}\n{delay_txt}", ha='center', va='center',
                fontsize=7.5, fontweight='bold', color="#78350f")

    # Arrow from Weight SRAM to Column Skew
    ax.annotate("", xy=(16.2, 19.4), xytext=(8.6, 12.5),
                arrowprops=dict(arrowstyle="->", color="#4f46e5", lw=2,
                                connectionstyle="arc,angleA=0,angleB=180,rad=30"))
    ax.text(11.2, 18.5, "Quantized Weights (Matrix B)", ha='center', fontsize=8, fontweight='bold', color="#4f46e5")

    # ==================== SUBSYSTEM 5: PART B 4x4 SYSTOLIC ARRAY PROCESSING CORE ====================
    array_bg = patches.FancyBboxPatch((15.8, 7.8), 9.6, 9.2, boxstyle="round,pad=0.2",
                                      facecolor="#f0f9ff", edgecolor="#0284c7", linewidth=2.5)
    ax.add_patch(array_bg)
    ax.text(20.6, 16.5, "PART B: 4x4 2D SYSTOLIC ARRAY COMPUTATION CORE", ha='center', va='center',
            fontsize=11, fontweight='bold', color="#0369a1")
    ax.text(20.6, 16.0, "16 Homogeneous Multiply-Accumulate Processing Elements (Mesh Topology)",
            ha='center', va='center', fontsize=8, fontstyle='italic', color="#0284c7")

    # Draw 4x4 PEs
    pe_centers = {}
    for r in range(4):
        for c in range(4):
            px = 17.1 + c * 2.1
            py = 14.5 - r * 1.8
            pe_centers[(r, c)] = (px, py)
            
            # Highlight PE(0,0) or PE(3,3)
            box_fc = "#ffedd5" if (r, c) == (0, 0) else ("#fef08a" if (r, c) == (3, 3) else "#e0f2fe")
            box_ec = "#ea580c" if (r, c) == (0, 0) else ("#ca8a04" if (r, c) == (3, 3) else "#0284c7")
            
            pe_rect = patches.FancyBboxPatch((px-0.75, py-0.65), 1.5, 1.3, boxstyle="round,pad=0.08",
                                             facecolor=box_fc, edgecolor=box_ec, linewidth=1.5)
            ax.add_patch(pe_rect)
            ax.text(px, py+0.22, f"PE({r},{c})", ha='center', va='center', fontsize=8.2, fontweight='bold', color="#0f172a")
            ax.text(px, py-0.08, "Part A Unit", ha='center', va='center', fontsize=6.5, color="#334155")
            ax.text(px, py-0.38, f"c_out_{r}{c}", ha='center', va='center', fontsize=6.8, fontweight='bold', color="#0369a1")

    # Connect Vertical (Column) Skew to Top PEs
    for c in range(4):
        x_c = 16.7 + c * 2.1 + 0.9
        px, py = pe_centers[(0, c)]
        ax.annotate("", xy=(px, py+0.65), xytext=(px, 17.9),
                    arrowprops=dict(arrowstyle="->", color="#d97706", lw=1.8))

    # Connect Horizontal (Row) Skew to Left PEs
    for r in range(4):
        y_r = 11.2 - r * 0.8
        px, py = pe_centers[(r, 0)]
        ax.annotate("", xy=(px-0.75, py), xytext=(15.0, y_r),
                    arrowprops=dict(arrowstyle="->", color="#d97706", lw=1.8,
                                    connectionstyle="arc,angleA=0,angleB=180,rad=15"))

    # Horizontal Inter-PE Connections (a_out -> a_in)
    for r in range(4):
        for c in range(3):
            p1_x, p1_y = pe_centers[(r, c)]
            p2_x, p2_y = pe_centers[(r, c+1)]
            ax.annotate("", xy=(p2_x-0.75, p2_y), xytext=(p1_x+0.75, p1_y),
                        arrowprops=dict(arrowstyle="->", color="#2563eb", lw=1.2))

    # Vertical Inter-PE Connections (b_out -> b_in)
    for c in range(4):
        for r in range(3):
            p1_x, p1_y = pe_centers[(r, c)]
            p2_x, p2_y = pe_centers[(r+1, c)]
            ax.annotate("", xy=(p2_x, p2_y+0.65), xytext=(p1_x, p1_y-0.65),
                        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.2))

    # Legend for Part B Grid
    ax.text(20.6, 8.2, "Horizontal: a_out(t)=a_in(t-1) [Blue]  |  Vertical: b_out(t)=b_in(t-1) [Red]  |  Corner PE(3,3) valid @ cycle 2(N-1)+K",
            ha='center', va='center', fontsize=7.2, fontweight='bold', color="#0369a1")

    # ==================== SUBSYSTEM 6: PART A PE MICRO-ARCHITECTURE (BOTTOM-RIGHT) ====================
    pe_detail_box = patches.FancyBboxPatch((10.2, 1.0), 15.2, 6.4, boxstyle="round,pad=0.2",
                                          facecolor="#fefce8", edgecolor="#eab308", linewidth=2.2)
    ax.add_patch(pe_detail_box)
    ax.text(17.8, 6.95, "PART A: PROCESSING ELEMENT (PE) DETAILED MICRO-ARCHITECTURE", ha='center', va='center',
            fontsize=10.5, fontweight='bold', color="#854d0e")
    ax.text(17.8, 6.55, "Synthesizable RTL Block Diagram (Instantiated 16 Times in Part B Array)", ha='center', va='center',
            fontsize=7.5, fontstyle='italic', color="#a16207")

    # Internal PE details:
    # 1. Multiplier
    mult_box = patches.Rectangle((12.2, 4.0), 1.6, 1.6, facecolor="#fed7aa", edgecolor="#ea580c", linewidth=1.5)
    ax.add_patch(mult_box)
    ax.text(13.0, 4.8, "x", ha='center', va='center', fontsize=18, fontweight='bold', color="#c2410c")
    ax.text(13.0, 4.25, "16x16 Mult", ha='center', va='center', fontsize=6.5, color="#9a3412")

    # 2. Adder
    add_box = patches.Rectangle((15.0, 4.0), 1.6, 1.6, facecolor="#fed7aa", edgecolor="#ea580c", linewidth=1.5)
    ax.add_patch(add_box)
    ax.text(15.8, 4.8, "+", ha='center', va='center', fontsize=20, fontweight='bold', color="#c2410c")
    ax.text(15.8, 4.25, "32-bit Add", ha='center', va='center', fontsize=6.5, color="#9a3412")

    # 3. Accumulator Register (cout)
    reg_cout = patches.Rectangle((17.8, 4.2), 1.8, 1.2, facecolor="#bbf7d0", edgecolor="#16a34a", linewidth=1.5)
    ax.add_patch(reg_cout)
    ax.text(18.7, 4.8, "REG c_out", ha='center', va='center', fontsize=8, fontweight='bold', color="#166534")
    ax.text(18.7, 4.4, "32-bit Acc", ha='center', va='center', fontsize=6.5, color="#15803d")

    # 4. Pipeline Register aout
    reg_aout = patches.Rectangle((17.8, 2.2), 1.8, 1.1, facecolor="#bae6fd", edgecolor="#0284c7", linewidth=1.5)
    ax.add_patch(reg_aout)
    ax.text(18.7, 2.75, "REG a_out", ha='center', va='center', fontsize=8, fontweight='bold', color="#0369a1")

    # 5. Pipeline Register bout
    reg_bout = patches.Rectangle((13.0, 2.2), 1.8, 1.1, facecolor="#fecaca", edgecolor="#dc2626", linewidth=1.5)
    ax.add_patch(reg_bout)
    ax.text(13.9, 2.75, "REG b_out", ha='center', va='center', fontsize=8, fontweight='bold', color="#991b1b")

    # Wiring inside PE
    # ain input
    ax.annotate("", xy=(12.2, 5.2), xytext=(10.6, 5.2),
                arrowprops=dict(arrowstyle="->", color="#0284c7", lw=1.8))
    ax.text(10.7, 5.4, "a_in[15:0]", fontsize=7.5, fontweight='bold', color="#0284c7")
    # ain branch to reg_aout
    ax.annotate("", xy=(17.8, 2.75), xytext=(11.5, 5.2),
                arrowprops=dict(arrowstyle="->", color="#0284c7", lw=1.4, connectionstyle="arc,angleA=-90,angleB=180,rad=15"))

    # bin input
    ax.annotate("", xy=(13.0, 5.6), xytext=(13.0, 6.3),
                arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.8))
    ax.text(13.2, 6.1, "b_in[15:0]", fontsize=7.5, fontweight='bold', color="#dc2626")
    # bin branch to reg_bout
    ax.annotate("", xy=(13.9, 3.3), xytext=(13.0, 4.0),
                arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.4))

    # mult to add
    ax.annotate("", xy=(15.0, 4.8), xytext=(13.8, 4.8),
                arrowprops=dict(arrowstyle="->", color="#ea580c", lw=1.8))
    # add to reg_cout
    ax.annotate("", xy=(17.8, 4.8), xytext=(16.6, 4.8),
                arrowprops=dict(arrowstyle="->", color="#16a34a", lw=1.8))

    # feedback cout(t-1) to add
    ax.annotate("", xy=(15.8, 4.0), xytext=(18.7, 4.2),
                arrowprops=dict(arrowstyle="->", color="#15803d", lw=1.5, connectionstyle="arc,angleA=-90,angleB=-90,rad=20"))
    ax.text(17.2, 3.65, "c_out(t-1)", fontsize=6.5, color="#15803d", ha='center')

    # outputs from registers
    ax.annotate("", xy=(21.0, 2.75), xytext=(19.6, 2.75),
                arrowprops=dict(arrowstyle="->", color="#0284c7", lw=1.8))
    ax.text(21.1, 2.75, "a_out[15:0]", va='center', fontsize=7.5, fontweight='bold', color="#0284c7")

    ax.annotate("", xy=(13.9, 1.4), xytext=(13.9, 2.2),
                arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.8))
    ax.text(14.1, 1.6, "b_out[15:0]", va='center', fontsize=7.5, fontweight='bold', color="#dc2626")

    ax.annotate("", xy=(21.0, 4.8), xytext=(19.6, 4.8),
                arrowprops=dict(arrowstyle="->", color="#16a34a", lw=1.8))
    ax.text(21.1, 4.8, "c_out[31:0]", va='center', fontsize=7.5, fontweight='bold', color="#166534")

    # Math Equations in PE Box
    eq_box = patches.Rectangle((20.4, 1.4), 4.6, 4.6, facecolor="#ffffff", edgecolor="#facc15", linewidth=1.2)
    ax.add_patch(eq_box)
    ax.text(22.7, 5.65, "PART A EQUATIONS", ha='center', va='center', fontsize=8, fontweight='bold', color="#854d0e")
    ax.text(22.7, 4.8, "• a_out(t) = a_in(t-1)", ha='center', va='center', fontsize=7.2, fontweight='bold', color="#0369a1")
    ax.text(22.7, 4.1, "• b_out(t) = b_in(t-1)", ha='center', va='center', fontsize=7.2, fontweight='bold', color="#dc2626")
    ax.text(22.7, 3.3, "• c_out(t) = c_out(t-1)\n   + a_in(t-1)·b_in(t-1)", ha='center', va='center', fontsize=7.2, fontweight='bold', color="#166534")
    ax.text(22.7, 2.1, "Registered MAC Unit\nSync Reset (Active High)\n100% Assertion Match", ha='center', va='center',
            fontsize=6.8, color="#475569", fontstyle='italic')

    # Dotted line connecting PE(0,0) in Part B to PE Detailed Micro-Architecture
    ax.annotate("", xy=(10.2, 4.2), xytext=(16.35, 14.5),
                arrowprops=dict(arrowstyle="->", color="#ea580c", lw=1.5, ls="--",
                                connectionstyle="arc,angleA=180,angleB=-135,rad=40"))
    ax.text(12.5, 7.3, "Micro-Architecture of Every PE", fontsize=7.5, fontweight='bold', color="#ea580c")

    # ==================== SUBSYSTEM 7: POST-PROCESSING & ACTIVATION PIPELINE (PART C) ====================
    post_box = patches.FancyBboxPatch((26.0, 7.8), 9.0, 13.5, boxstyle="round,pad=0.2",
                                      facecolor="#faf5ff", edgecolor="#9333ea", linewidth=2.2)
    ax.add_patch(post_box)
    ax.text(30.5, 20.8, "PART C: POST-PROCESSING & CNN ACTIVATION PIPELINE", ha='center', va='center',
            fontsize=10.5, fontweight='bold', color="#581c87")
    ax.text(30.5, 20.3, "Non-Linear Operations & Classification Backend", ha='center', va='center',
            fontsize=7.5, fontstyle='italic', color="#7e22ce")

    # Connect Part B Array Output to Output Collector
    ax.annotate("", xy=(26.6, 17.5), xytext=(25.4, 12.4),
                arrowprops=dict(arrowstyle="->", color="#0284c7", lw=2.2,
                                connectionstyle="arc,angleA=0,angleB=180,rad=30"))
    ax.text(25.7, 15.6, "16-Accumulator\nc_out Matrix [4x4]", ha='center', va='center',
            fontsize=7.5, fontweight='bold', color="#0284c7")

    # 1. Output Accumulator Collector & De-Skew Buffer
    out_buf = patches.Rectangle((26.5, 17.0), 8.0, 1.8, facecolor="#f3e8ff", edgecolor="#a855f7", linewidth=1.4)
    ax.add_patch(out_buf)
    ax.text(30.5, 18.1, "4x4 Tile Collector & De-Skew Buffer", ha='center', va='center', fontsize=9, fontweight='bold', color="#6b21a8")
    ax.text(30.5, 17.4, "Captures valid c_out results at cycle 2(N-1)+K and deskews across rows", ha='center', va='center', fontsize=7.2, color="#7e22ce")

    # 2. Bias Adder & Requantization Engine
    bias_add = patches.Rectangle((26.5, 14.6), 8.0, 1.8, facecolor="#f3e8ff", edgecolor="#a855f7", linewidth=1.4)
    ax.add_patch(bias_add)
    ax.text(30.5, 15.7, "Bias Addition & Fixed-Point Requantization", ha='center', va='center', fontsize=9, fontweight='bold', color="#6b21a8")
    ax.text(30.5, 15.0, "Y = (C_accum + Bias) >> Scale_Factor (Clamping to Q8.8/INT16)", ha='center', va='center', fontsize=7.2, color="#7e22ce")

    # Arrow from Bias SRAM to Bias Adder
    ax.annotate("", xy=(26.5, 15.5), xytext=(8.6, 9.8),
                arrowprops=dict(arrowstyle="->", color="#a855f7", lw=1.6,
                                connectionstyle="arc,angleA=-10,angleB=-160,rad=50"))
    ax.text(17.5, 9.1, "Bias Vector Broadcast", ha='center', fontsize=7.5, fontweight='bold', color="#a855f7")

    # 3. ReLU Non-Linear Activation Unit
    relu_box = patches.Rectangle((26.5, 12.2), 8.0, 1.8, facecolor="#dcfce7", edgecolor="#22c55e", linewidth=1.4)
    ax.add_patch(relu_box)
    ax.text(30.5, 13.3, "Non-Linear Activation Unit (ReLU)", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#15803d")
    ax.text(30.5, 12.6, "f(x) = max(0, x)  |  Zeroes out negative activations", ha='center', va='center', fontsize=7.2, color="#166534")

    # 4. 2x2 Spatial Max Pooling Engine
    pool_box = patches.Rectangle((26.5, 9.8), 8.0, 1.8, facecolor="#cffafe", edgecolor="#06b6d4", linewidth=1.4)
    ax.add_patch(pool_box)
    ax.text(30.5, 10.9, "2x2 Spatial Max Pooling Engine", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#0e7490")
    ax.text(30.5, 10.2, "Downsamples 26x26 -> 13x13 (Pool1) and 11x11 -> 5x5 (Pool2)", ha='center', va='center', fontsize=7.2, color="#155e75")

    # 5. Dense Layer Flatten / Softmax Classifier
    dense_box = patches.Rectangle((26.5, 8.2), 8.0, 1.2, facecolor="#fee2e2", edgecolor="#ef4444", linewidth=1.4)
    ax.add_patch(dense_box)
    ax.text(30.5, 8.9, "Dense Layers / Argmax Classification Engine", ha='center', va='center', fontsize=9, fontweight='bold', color="#991b1b")
    ax.text(30.5, 8.45, "Dense1 (128) -> Dense2 (10) -> Argmax Index (Digit 0 to 9)", ha='center', va='center', fontsize=7.2, color="#b91c1c")

    # Inter-stage arrows in post-processing pipeline
    ax.annotate("", xy=(30.5, 16.4), xytext=(30.5, 17.0),
                arrowprops=dict(arrowstyle="->", color="#9333ea", lw=1.8))
    ax.annotate("", xy=(30.5, 14.0), xytext=(30.5, 14.6),
                arrowprops=dict(arrowstyle="->", color="#9333ea", lw=1.8))
    ax.annotate("", xy=(30.5, 11.6), xytext=(30.5, 12.2),
                arrowprops=dict(arrowstyle="->", color="#22c55e", lw=1.8))
    ax.annotate("", xy=(30.5, 9.4), xytext=(30.5, 9.8),
                arrowprops=dict(arrowstyle="->", color="#06b6d4", lw=1.8))

    # Writeback loop arrow: Output of Pool/ReLU written back to Ping-Pong Feature Map SRAM for next layer
    ax.annotate("", xy=(8.6, 14.5), xytext=(26.5, 10.7),
                arrowprops=dict(arrowstyle="->", color="#0284c7", lw=1.8,
                                connectionstyle="arc,angleA=-160,angleB=20,rad=60"))
    ax.text(17.5, 12.0, "Intermediate Layer Writeback to Ping-Pong SRAM Bank", ha='center', va='center',
            fontsize=7.5, fontweight='bold', color="#0284c7")

    # ==================== SUBSYSTEM 8: FINAL CHIP OUTPUT / INFERENCE RESULT ====================
    result_box = patches.FancyBboxPatch((26.0, 1.0), 9.0, 6.4, boxstyle="round,pad=0.2",
                                        facecolor="#f0fdf4", edgecolor="#16a34a", linewidth=2.2)
    ax.add_patch(result_box)
    ax.text(30.5, 6.95, "SYSTEM INFERENCE PERFORMANCE & RESULTS", ha='center', va='center',
            fontsize=10.5, fontweight='bold', color="#14532d")
    ax.text(30.5, 6.55, "Verified on MNIST Handwritten Digits Dataset", ha='center', va='center',
            fontsize=7.5, fontstyle='italic', color="#166534")

    results_data = [
        ("CNN Training Accuracy (Epoch 6)", "96.08% (Pass: >80%)", "#15803d"),
        ("Test Set Accuracy (10,000 images)", "98.47% (Pass: >80%)", "#15803d"),
        ("Systolic Array CNN Accuracy (100 imgs)", "99.00% (99/100 Correct)", "#166534"),
        ("Operating Clock Frequency (Fmax)", "> 150 MHz on MAX 10 FPGA", "#1e40af"),
        ("Part A Minimum Execution Time", "1 Cycle / MAC (Deterministic)", "#b45309"),
        ("Part B (i) 4x4 Minimum Cycles", "2(4-1) + 4 = 10 Clock Cycles", "#0369a1"),
        ("Part B (ii) 4x8x4 Minimum Cycles", "2(4-1) + 8 = 14 Clock Cycles", "#0369a1"),
    ]
    for idx, (metric, val, color_code) in enumerate(results_data):
        y_pos = 6.05 - idx * 0.68
        ax.text(26.4, y_pos, f"• {metric}:", fontsize=7.2, fontweight='bold', color="#334155")
        ax.text(34.5, y_pos, val, ha='right', fontsize=7.2, fontweight='bold', color=color_code)

    # Classification arrow out to Host
    ax.annotate("", xy=(30.5, 7.8), xytext=(30.5, 7.2),
                arrowprops=dict(arrowstyle="->", color="#16a34a", lw=2.0))
    ax.text(30.8, 7.5, "Classification", fontsize=7.5, fontweight='bold', color="#16a34a")

    plt.tight_layout()
    out_file = os.path.join(OUTPUT_DIR, "complete_chip_architecture.png")
    plt.savefig(out_file, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Generated Complete Chip Architecture Diagram at: {out_file}")

if __name__ == "__main__":
    draw_complete_chip_architecture()
