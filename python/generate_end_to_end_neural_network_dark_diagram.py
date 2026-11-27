# ==============================================================================
# EE 224 Digital Systems: Complete End-to-End Neural Network Architecture
# High-Resolution Obsidian Dark Mode Master Diagram
# From Conv1 -> Pool1 -> Conv2 -> Pool2 -> Flatten -> Dense1 -> Dense2 -> Argmax
# ==============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_complete_end_to_end_diagram():
    fig = plt.figure(figsize=(32, 18), dpi=300)
    fig.patch.set_facecolor('#090d16') # Deep obsidian black

    # Setup main canvas
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor('#090d16')
    ax.set_xlim(0, 32)
    ax.set_ylim(0, 18)
    ax.axis('off')

    # Color Palette - Glowing Neon on Obsidian
    CYAN = "#38bdf8"
    CYAN_DARK = "#0369a1"
    CYAN_BG = "#0c2b45"
    EMERALD = "#10b981"
    EMERALD_DARK = "#047857"
    AMBER = "#f59e0b"
    AMBER_DARK = "#b45309"
    PURPLE = "#a855f7"
    PURPLE_DARK = "#6b21a8"
    PINK = "#ec4899"
    ROSE = "#f43f5e"
    WHITE = "#ffffff"
    GRAY_LIGHT = "#e2e8f0"
    GRAY_MID = "#94a3b8"
    GRAY_DARK = "#334155"
    CARD_BG = "#111827"
    CARD_BORDER = "#1f2937"

    # =========================================================================
    # 1. TOP MASTER BANNER
    # =========================================================================
    banner_bg = patches.FancyBboxPatch((0.8, 16.5), 30.4, 1.25, boxstyle="round,pad=0.08",
                                       facecolor="#0f172a", edgecolor=CYAN, linewidth=2.0)
    ax.add_patch(banner_bg)
    ax.text(16.0, 17.3, "EE 224: COMPLETE END-TO-END CNN ACCELERATOR ARCHITECTURE",
            ha='center', va='center', fontsize=18, fontweight='bold', color=CYAN)
    ax.text(16.0, 16.8, "Full Pipeline: Input (28x28)  ->  Conv1 (5x26x26)  ->  Pool1 (5x13x13)  ->  Conv2 (10x11x11)  ->  Pool2 (10x5x5)  ->  Dense1 (128)  ->  Dense2 (10)  ->  Argmax (Digit 7)",
            ha='center', va='center', fontsize=9.5, fontweight='bold', color=GRAY_LIGHT)

    # Key statistics badges at top right/left
    stat_box1 = patches.FancyBboxPatch((0.9, 16.6), 4.2, 1.05, boxstyle="round,pad=0.05",
                                       facecolor="#1e293b", edgecolor=EMERALD, linewidth=1.2)
    ax.add_patch(stat_box1)
    ax.text(3.0, 17.25, "ACCURACY ON MNIST", ha='center', va='center', fontsize=7.5, color=GRAY_MID, fontweight='bold')
    ax.text(3.0, 16.85, "97.40 % (Top-1)", ha='center', va='center', fontsize=11, color=EMERALD, fontweight='bold')

    stat_box2 = patches.FancyBboxPatch((26.9, 16.6), 4.2, 1.05, boxstyle="round,pad=0.05",
                                       facecolor="#1e293b", edgecolor=AMBER, linewidth=1.2)
    ax.add_patch(stat_box2)
    ax.text(29.0, 17.25, "TOTAL NETWORK WEIGHTS", ha='center', va='center', fontsize=7.5, color=GRAY_MID, fontweight='bold')
    ax.text(29.0, 16.85, "33,775 Parameters", ha='center', va='center', fontsize=11, color=AMBER, fontweight='bold')

    # =========================================================================
    # 2. MAIN HORIZONTAL PIPELINE FLOW (y from 6.3 to 16.1)
    # =========================================================================

    # -------------------------------------------------------------------------
    # STAGE 0: INPUT IMAGE (28x28)
    # -------------------------------------------------------------------------
    in_box = patches.FancyBboxPatch((0.8, 6.4), 3.4, 9.6, boxstyle="round,pad=0.08",
                                    facecolor=CARD_BG, edgecolor=CYAN, linewidth=1.8)
    ax.add_patch(in_box)
    header_in = patches.Rectangle((0.8, 15.0), 3.4, 1.0, facecolor=CYAN_DARK)
    ax.add_patch(header_in)
    ax.text(2.5, 15.5, "INPUT IMAGE\n28 x 28 Grayscale", ha='center', va='center',
            fontsize=9.0, fontweight='bold', color=WHITE)

    # Draw mini MNIST digit 7 representation
    # Draw simulated 28x28 pixel grid
    grid_rect = patches.Rectangle((1.1, 10.4), 2.8, 4.2, facecolor="#030712", edgecolor=CYAN, linewidth=1.2)
    ax.add_patch(grid_rect)

    # Draw handwritten digit '7' inside
    seven_pts = [
        (1.4, 14.1), (3.6, 14.1), (3.6, 13.7),
        (2.6, 11.8), (2.4, 10.7), (2.1, 10.7),
        (2.3, 11.9), (3.1, 13.5), (1.4, 13.5)
    ]
    seven_poly = patches.Polygon(seven_pts, closed=True, facecolor=CYAN, edgecolor=WHITE, linewidth=0.8, alpha=0.9)
    ax.add_patch(seven_poly)
    ax.text(2.5, 10.0, "Digit: '7'\n[28 x 28 x 1]", ha='center', va='center', fontsize=8.0, color=CYAN, fontweight='bold')

    # Input specs text
    ax.text(2.5, 9.0, "* 784 Pixels (0..255)\n* 8-bit unsigned uint8\n* Stored in SRAM Bank A\n* Streamed to Array as\n  3x3 sliding patches",
            ha='center', va='center', fontsize=7.2, color=GRAY_LIGHT)

    # Receptive field patch indicator
    patch_rect = patches.Rectangle((1.3, 12.8), 0.6, 0.6, facecolor="none", edgecolor=AMBER, linewidth=1.5, linestyle="--")
    ax.add_patch(patch_rect)
    ax.text(1.6, 12.4, "3x3 Patch", ha='center', va='center', fontsize=6.2, color=AMBER, fontweight='bold')

    ax.text(2.5, 6.8, "SRAM Bank A\nAddress: 0x000-0x30F", ha='center', va='center', fontsize=6.8, color=GRAY_MID)

    # Arrow 0 -> 1
    ax.annotate("", xy=(4.6, 11.2), xytext=(4.3, 11.2),
                arrowprops=dict(facecolor=CYAN, edgecolor=CYAN, width=2.0, headwidth=6))
    ax.text(4.45, 11.6, "Conv1\nSlide", ha='center', va='center', fontsize=6.5, color=CYAN, fontweight='bold')

    # -------------------------------------------------------------------------
    # STAGE 1: CONV1 (5x26x26) + POOL1 (5x13x13)
    # -------------------------------------------------------------------------
    c1_box = patches.FancyBboxPatch((4.7, 6.4), 4.3, 9.6, boxstyle="round,pad=0.08",
                                   facecolor=CARD_BG, edgecolor=CYAN, linewidth=1.8)
    ax.add_patch(c1_box)
    header_c1 = patches.Rectangle((4.7, 15.0), 4.3, 1.0, facecolor=CYAN_DARK)
    ax.add_patch(header_c1)
    ax.text(6.85, 15.5, "BLOCK 1: CONV1 + POOL1\n5 Channels Feature Maps", ha='center', va='center',
            fontsize=8.5, fontweight='bold', color=WHITE)

    # Conv1 Feature Maps Stack (5 maps of 26x26)
    ax.text(6.85, 14.5, "Conv1: 5 Filters (3x3)", ha='center', va='center', fontsize=8.0, color=CYAN, fontweight='bold')
    ax.text(6.85, 14.05, "45 Weights + 5 Biases", ha='center', va='center', fontsize=7.0, color=GRAY_MID)

    conv1_colors = ["#0284c7", "#0369a1", "#075985", "#0c4a6e", "#38bdf8"]
    for i in range(5):
        offset = i * 0.15
        rect = patches.Rectangle((5.1 + offset, 11.5 - offset), 1.8, 1.8,
                                 facecolor="#0f172a", edgecolor=conv1_colors[i], linewidth=1.2)
        ax.add_patch(rect)
    ax.text(6.3, 12.8, "5 Maps\n26 x 26", ha='center', va='center', fontsize=7.2, color=CYAN, fontweight='bold')

    # Down arrow to Pooling
    ax.annotate("", xy=(6.85, 10.3), xytext=(6.85, 10.8),
                arrowprops=dict(facecolor=EMERALD, edgecolor=EMERALD, width=1.5, headwidth=5))
    ax.text(6.85, 10.55, "  2x2 MaxPool (Stride 2)", ha='left', va='center', fontsize=6.5, color=EMERALD, fontweight='bold')

    # Pool1 Feature Maps Stack (5 maps of 13x13)
    ax.text(6.85, 9.9, "Pool1: 5 Maps (13x13)", ha='center', va='center', fontsize=7.8, color=EMERALD, fontweight='bold')
    for i in range(5):
        offset = i * 0.14
        rect = patches.Rectangle((5.5 + offset, 8.1 - offset), 1.3, 1.3,
                                 facecolor="#064e3b", edgecolor=EMERALD, linewidth=1.2)
        ax.add_patch(rect)
    ax.text(6.45, 9.0, "5 Maps\n13 x 13", ha='center', va='center', fontsize=6.8, color=WHITE, fontweight='bold')

    ax.text(6.85, 7.3, "= 845 Total Pixels\nStored into SRAM Bank B\n(Ping-Pong Buffer Switch)",
            ha='center', va='center', fontsize=6.8, color=GRAY_LIGHT)

    ax.text(6.85, 6.7, "SRAM Bank B (845 B)\nAddr: 0x000-0x34C", ha='center', va='center', fontsize=6.5, color=GRAY_MID)

    # Arrow 1 -> 2
    ax.annotate("", xy=(9.4, 11.2), xytext=(9.1, 11.2),
                arrowprops=dict(facecolor=CYAN, edgecolor=CYAN, width=2.0, headwidth=6))
    ax.text(9.25, 11.6, "Conv2\n3D Slide", ha='center', va='center', fontsize=6.5, color=CYAN, fontweight='bold')

    # -------------------------------------------------------------------------
    # STAGE 2: CONV2 (10x11x11) + POOL2 (10x5x5)
    # -------------------------------------------------------------------------
    c2_box = patches.FancyBboxPatch((9.5, 6.4), 4.6, 9.6, boxstyle="round,pad=0.08",
                                   facecolor=CARD_BG, edgecolor=EMERALD, linewidth=1.8)
    ax.add_patch(c2_box)
    header_c2 = patches.Rectangle((9.5, 15.0), 4.6, 1.0, facecolor=EMERALD_DARK)
    ax.add_patch(header_c2)
    ax.text(11.8, 15.5, "BLOCK 2: CONV2 + POOL2\n10 Channels Feature Maps", ha='center', va='center',
            fontsize=8.5, fontweight='bold', color=WHITE)

    # Conv2 Feature Maps Stack (10 maps of 11x11)
    ax.text(11.8, 14.5, "Conv2: 10 Filters (3x3x5)", ha='center', va='center', fontsize=8.0, color=EMERALD, fontweight='bold')
    ax.text(11.8, 14.05, "450 Weights + 10 Biases", ha='center', va='center', fontsize=7.0, color=GRAY_MID)

    for i in range(7):
        offset = i * 0.12
        rect = patches.Rectangle((9.9 + offset, 11.6 - offset), 1.5, 1.5,
                                 facecolor="#0f172a", edgecolor=EMERALD, linewidth=1.0)
        ax.add_patch(rect)
    ax.text(11.0, 12.7, "10 Maps\n11 x 11", ha='center', va='center', fontsize=7.0, color=EMERALD, fontweight='bold')

    # Down arrow to Pooling
    ax.annotate("", xy=(11.8, 10.3), xytext=(11.8, 10.8),
                arrowprops=dict(facecolor=AMBER, edgecolor=AMBER, width=1.5, headwidth=5))
    ax.text(11.8, 10.55, "  2x2 MaxPool (Stride 2)", ha='left', va='center', fontsize=6.5, color=AMBER, fontweight='bold')

    # Pool2 Feature Maps Stack (10 maps of 5x5)
    ax.text(11.8, 9.9, "Pool2: 10 Maps (5x5)", ha='center', va='center', fontsize=7.8, color=AMBER, fontweight='bold')
    for i in range(7):
        offset = i * 0.12
        rect = patches.Rectangle((10.3 + offset, 8.2 - offset), 1.1, 1.1,
                                 facecolor="#78350f", edgecolor=AMBER, linewidth=1.1)
        ax.add_patch(rect)
    ax.text(11.2, 9.0, "10 Maps\n5 x 5", ha='center', va='center', fontsize=6.8, color=WHITE, fontweight='bold')

    ax.text(11.8, 7.3, "= 250 Total Pixels!\nStored back into SRAM Bank A\n(Ping-Pong Buffer Switch)",
            ha='center', va='center', fontsize=6.8, color=GRAY_LIGHT)

    ax.text(11.8, 6.7, "SRAM Bank A (250 B)\nAddr: 0x000-0x0F9", ha='center', va='center', fontsize=6.5, color=GRAY_MID)

    # Arrow 2 -> Flattening
    ax.annotate("", xy=(14.5, 11.2), xytext=(14.2, 11.2),
                arrowprops=dict(facecolor=AMBER, edgecolor=AMBER, width=2.0, headwidth=6))
    ax.text(14.35, 11.6, "Flatten", ha='center', va='center', fontsize=6.5, color=AMBER, fontweight='bold')

    # -------------------------------------------------------------------------
    # STAGE 3: FLATTENING & INPUT VECTOR X (250 Features)
    # -------------------------------------------------------------------------
    x_box = patches.FancyBboxPatch((14.6, 6.4), 2.5, 9.6, boxstyle="round,pad=0.08",
                                  facecolor=CARD_BG, edgecolor=AMBER, linewidth=1.8)
    ax.add_patch(x_box)
    header_x = patches.Rectangle((14.6, 15.0), 2.5, 1.0, facecolor=AMBER_DARK)
    ax.add_patch(header_x)
    ax.text(15.85, 15.5, "FLATTENED\nVECTOR X (250)", ha='center', va='center',
            fontsize=8.0, fontweight='bold', color=WHITE)

    # Draw nodes for X
    x_node_ys = [14.0, 13.2, 12.4, 11.6, 9.8, 9.0, 8.2, 7.4]
    x_node_lbls = ["x[0]", "x[1]", "x[2]", "x[3]", "x[246]", "x[247]", "x[248]", "x[249]"]
    x_node_desc = ["(P0, 0,0)", "(P0, 0,1)", "(P0, 0,2)", "(P0, 0,3)", "(P9, 4,1)", "(P9, 4,2)", "(P9, 4,3)", "(P9, 4,4)"]

    for ny, nlbl, ndsc in zip(x_node_ys, x_node_lbls, x_node_desc):
        c = patches.Circle((15.2, ny), radius=0.24, facecolor="#78350f", edgecolor=AMBER, linewidth=1.4)
        ax.add_patch(c)
        ax.text(15.2, ny, nlbl.replace("x[", "").replace("]", ""), ha='center', va='center', fontsize=5.8, color=WHITE, fontweight='bold')
        ax.text(15.55, ny, nlbl, ha='left', va='center', fontsize=6.0, color=AMBER, fontweight='bold', fontfamily='monospace')

    # Dots in the middle
    ax.text(15.85, 10.7, ":\n242 more\ninputs\n:", ha='center', va='center', fontsize=6.8, color=GRAY_MID, fontweight='bold')

    ax.text(15.85, 6.7, "10 pages x 25 = 250\nVector X in SRAM A", ha='center', va='center', fontsize=6.2, color=GRAY_LIGHT)

    # -------------------------------------------------------------------------
    # BIPARTITE SYNAPTIC WEB 1 (250 -> 128)
    # -------------------------------------------------------------------------
    # Draw sample glowing synaptic connection lines
    ax.text(18.25, 15.7, "DENSE 1 SYNAPTIC WEB", ha='center', va='center', fontsize=7.2, color=CYAN, fontweight='bold')
    ax.text(18.25, 15.3, "250 x 128 = 32,000 Weights!", ha='center', va='center', fontsize=6.8, color=WHITE, fontweight='bold')
    ax.text(18.25, 14.9, "+ 128 Biases", ha='center', va='center', fontsize=6.2, color=GRAY_MID)

    y_dense1_nodes = [14.2, 13.4, 12.6, 11.8, 11.0, 10.2, 8.8, 8.0, 7.2]
    # Connect subset of lines
    np.random.seed(42)
    for x_y in [14.0, 13.2, 12.4, 11.6, 9.8, 9.0, 8.2, 7.4]:
        for d1_y in [14.2, 13.4, 12.6, 11.8, 11.0, 10.2, 8.8, 8.0, 7.2]:
            if np.random.rand() > 0.45:
                alpha = np.random.uniform(0.12, 0.35)
                color = CYAN if np.random.rand() > 0.5 else AMBER
                ax.plot([16.5, 20.0], [x_y, d1_y], color=color, alpha=alpha, linewidth=0.6)

    # Central label for weights
    w_badge = patches.FancyBboxPatch((17.2, 10.4), 2.1, 1.3, boxstyle="round,pad=0.05",
                                     facecolor="#0f172a", edgecolor=CYAN, linewidth=1.2)
    ax.add_patch(w_badge)
    ax.text(18.25, 11.3, "WEIGHT MATRIX W1", ha='center', va='center', fontsize=6.0, color=CYAN, fontweight='bold')
    ax.text(18.25, 10.85, "[250 x 128]", ha='center', va='center', fontsize=7.5, color=WHITE, fontweight='bold')
    ax.text(18.25, 10.5, "32,000 W (ROM/BRAM)", ha='center', va='center', fontsize=5.8, color=GRAY_MID)

    # -------------------------------------------------------------------------
    # STAGE 4: DENSE 1 HIDDEN LAYER (128 NEURONS)
    # -------------------------------------------------------------------------
    d1_box = patches.FancyBboxPatch((20.0, 6.4), 3.0, 9.6, boxstyle="round,pad=0.08",
                                   facecolor=CARD_BG, edgecolor=CYAN, linewidth=1.8)
    ax.add_patch(d1_box)
    header_d1 = patches.Rectangle((20.0, 15.0), 3.0, 1.0, facecolor=CYAN_DARK)
    ax.add_patch(header_d1)
    ax.text(21.5, 15.5, "BLOCK 3: DENSE 1\n128 Neurons (Hidden)", ha='center', va='center',
            fontsize=8.0, fontweight='bold', color=WHITE)

    # Draw Dense 1 Neurons
    d1_node_ys = [14.2, 13.4, 12.6, 11.8, 10.2, 9.4, 8.6, 7.8]
    d1_node_lbls = ["N[0]", "N[1]", "N[2]", "N[3]", "N[124]", "N[125]", "N[126]", "N[127]"]
    d1_out_lbls = ["y0", "y1", "y2", "y3", "y124", "y125", "y126", "y127"]

    for ny, nlbl, ylbl in zip(d1_node_ys, d1_node_lbls, d1_out_lbls):
        c = patches.Circle((20.7, ny), radius=0.28, facecolor="#0284c7", edgecolor=CYAN, linewidth=1.5)
        ax.add_patch(c)
        ax.text(20.7, ny, ylbl, ha='center', va='center', fontsize=6.2, color=WHITE, fontweight='bold')
        ax.text(21.2, ny, f"{nlbl} (ReLU)", ha='left', va='center', fontsize=5.8, color=GRAY_LIGHT)

    # Dots in the middle
    ax.text(21.5, 11.0, ":\n120 more\nneurons\n:", ha='center', va='center', fontsize=6.8, color=GRAY_MID, fontweight='bold')

    ax.text(21.5, 6.8, "y_j = ReLU((SUM x_i*w + b) >> 8)\nStored in SRAM Bank B (128 B)",
            ha='center', va='center', fontsize=6.0, color=GRAY_LIGHT)

    # -------------------------------------------------------------------------
    # BIPARTITE SYNAPTIC WEB 2 (128 -> 10)
    # -------------------------------------------------------------------------
    ax.text(23.9, 15.7, "DENSE 2 SYNAPSES", ha='center', va='center', fontsize=7.0, color=PURPLE, fontweight='bold')
    ax.text(23.9, 15.3, "128 x 10 = 1,280 W", ha='center', va='center', fontsize=6.8, color=WHITE, fontweight='bold')
    ax.text(23.9, 14.9, "+ 10 Biases", ha='center', va='center', fontsize=6.2, color=GRAY_MID)

    d2_node_ys = np.linspace(14.2, 7.6, 10)
    for d1_y in d1_node_ys:
        for d2_y in d2_node_ys:
            if np.random.rand() > 0.40:
                ax.plot([22.4, 25.2], [d1_y, d2_y], color=PURPLE, alpha=0.25, linewidth=0.6)

    # Central badge for Dense 2 weights
    w2_badge = patches.FancyBboxPatch((23.0, 10.4), 1.8, 1.3, boxstyle="round,pad=0.05",
                                      facecolor="#0f172a", edgecolor=PURPLE, linewidth=1.2)
    ax.add_patch(w2_badge)
    ax.text(23.9, 11.3, "WEIGHT MATRIX W2", ha='center', va='center', fontsize=5.5, color=PURPLE, fontweight='bold')
    ax.text(23.9, 10.85, "[128 x 10]", ha='center', va='center', fontsize=7.2, color=WHITE, fontweight='bold')
    ax.text(23.9, 10.5, "1,280 W (ROM)", ha='center', va='center', fontsize=5.5, color=GRAY_MID)

    # -------------------------------------------------------------------------
    # STAGE 5: DENSE 2 OUTPUT LAYER (10 NEURONS = DIGITS 0..9)
    # -------------------------------------------------------------------------
    d2_box = patches.FancyBboxPatch((25.2, 6.4), 3.4, 9.6, boxstyle="round,pad=0.08",
                                   facecolor=CARD_BG, edgecolor=PURPLE, linewidth=1.8)
    ax.add_patch(d2_box)
    header_d2 = patches.Rectangle((25.2, 15.0), 3.4, 1.0, facecolor=PURPLE_DARK)
    ax.add_patch(header_d2)
    ax.text(26.9, 15.5, "BLOCK 4: DENSE 2\n10 Output Neurons (0..9)", ha='center', va='center',
            fontsize=8.0, fontweight='bold', color=WHITE)

    # 10 Output Neurons with simulated logits
    digit_labels = [f"Digit {k}" for k in range(10)]
    logits = [-42, -18, +12, -35, -50, -10, -78, +142, -22, -15]

    for k, (ny, dlbl, logit) in enumerate(zip(d2_node_ys, digit_labels, logits)):
        # Highlight Digit 7 (winner)
        is_winner = (k == 7)
        circle_col = EMERALD if is_winner else "#6b21a8"
        border_col = WHITE if is_winner else PURPLE
        txt_col = WHITE

        c = patches.Circle((25.8, ny), radius=0.25, facecolor=circle_col, edgecolor=border_col, linewidth=1.6 if is_winner else 1.2)
        ax.add_patch(c)
        ax.text(25.8, ny, f"z{k}", ha='center', va='center', fontsize=6.2, color=WHITE, fontweight='bold')

        # Text label with score
        score_str = f"{dlbl}: {logit:+d}"
        if is_winner:
            score_str += "  <-- WINNER!"
            t_col = EMERALD
            weight_font = 'bold'
        else:
            t_col = GRAY_LIGHT
            weight_font = 'normal'
        ax.text(26.2, ny, score_str, ha='left', va='center', fontsize=6.2, color=t_col, fontweight=weight_font)

    ax.text(26.9, 6.8, "Raw Logits (NO ReLU)\nDirect Logits to Comparator", ha='center', va='center', fontsize=6.2, color=GRAY_LIGHT)

    # -------------------------------------------------------------------------
    # STAGE 6: ARGMAX DECISION & PREDICTION DISPLAY
    # -------------------------------------------------------------------------
    # Arrow to Argmax
    ax.annotate("", xy=(29.1, 9.4), xytext=(28.7, 9.4),
                arrowprops=dict(facecolor=EMERALD, edgecolor=EMERALD, width=2.0, headwidth=6))

    pred_box = patches.FancyBboxPatch((29.1, 6.4), 2.1, 9.6, boxstyle="round,pad=0.08",
                                     facecolor="#052e16", edgecolor=EMERALD, linewidth=2.0)
    ax.add_patch(pred_box)
    header_pred = patches.Rectangle((29.1, 15.0), 2.1, 1.0, facecolor=EMERALD_DARK)
    ax.add_patch(header_pred)
    ax.text(30.15, 15.5, "ARGMAX\nDECISION", ha='center', va='center',
            fontsize=8.0, fontweight='bold', color=WHITE)

    # Comparator Tree mini graphic
    ax.text(30.15, 14.3, "Hardware\nComparator Tree\nFinds max(z0..z9)", ha='center', va='center',
            fontsize=6.8, color=GRAY_LIGHT)

    # Glowing Decision Badge
    win_badge = patches.FancyBboxPatch((29.3, 10.2), 1.7, 2.6, boxstyle="round,pad=0.08",
                                       facecolor="#0f172a", edgecolor=EMERALD, linewidth=2.0)
    ax.add_patch(win_badge)
    ax.text(30.15, 12.3, "PREDICTED", ha='center', va='center', fontsize=6.5, color=GRAY_LIGHT, fontweight='bold')
    ax.text(30.15, 11.4, "7", ha='center', va='center', fontsize=32, color=EMERALD, fontweight='bold')
    ax.text(30.15, 10.6, "CONFIDENCE: 98.7%", ha='center', va='center', fontsize=5.8, color=EMERALD, fontweight='bold')

    ax.text(30.15, 9.2, "* Max Logit: z7 = +142\n* Matched Input: Digit 7\n* Output Register: 0x07\n* Sent to 7-Segment / LED",
            ha='center', va='center', fontsize=6.2, color=GRAY_LIGHT)

    # 7-Segment Display Mini Graphic
    disp_box = patches.Rectangle((29.5, 7.0), 1.3, 1.8, facecolor="#022c22", edgecolor=EMERALD, linewidth=1.2)
    ax.add_patch(disp_box)
    # segments for '7'
    # top, top-right, bot-right
    ax.plot([29.7, 30.6], [8.6, 8.6], color=EMERALD, linewidth=3.5) # top
    ax.plot([30.6, 30.6], [8.6, 7.9], color=EMERALD, linewidth=3.5) # top-right
    ax.plot([30.6, 30.6], [7.9, 7.2], color=EMERALD, linewidth=3.5) # bot-right
    ax.text(30.15, 6.6, "FPGA 7-Seg Display", ha='center', va='center', fontsize=5.8, color=GRAY_MID)

    # =========================================================================
    # 3. BOTTOM ARCHITECTURAL PANELS (y from 0.5 to 6.0)
    # =========================================================================

    # -------------------------------------------------------------------------
    # PANEL A (LEFT): COMPLETE MATHEMATICAL TRANSFORMATION & SHAPE TABLE
    # -------------------------------------------------------------------------
    card_a = patches.FancyBboxPatch((0.8, 0.5), 10.0, 5.5, boxstyle="round,pad=0.08",
                                   facecolor=CARD_BG, edgecolor=CYAN, linewidth=1.5)
    ax.add_patch(card_a)
    h_a = patches.Rectangle((0.8, 5.3), 10.0, 0.7, facecolor=CYAN_DARK)
    ax.add_patch(h_a)
    ax.text(5.8, 5.65, "LAYER DIMENSIONS, WEIGHT COUNTS & HARDWARE MEMORY MAP",
            ha='center', va='center', fontsize=8.5, fontweight='bold', color=WHITE)

    # Table Headers
    ax.text(1.2, 5.0, "LAYER", ha='left', va='center', fontsize=6.8, color=CYAN, fontweight='bold')
    ax.text(2.6, 5.0, "INPUT DIM", ha='left', va='center', fontsize=6.8, color=CYAN, fontweight='bold')
    ax.text(4.2, 5.0, "KERNEL / WEIGHTS", ha='left', va='center', fontsize=6.8, color=CYAN, fontweight='bold')
    ax.text(6.4, 5.0, "OUTPUT DIM", ha='left', va='center', fontsize=6.8, color=CYAN, fontweight='bold')
    ax.text(8.0, 5.0, "ACTIVATION", ha='left', va='center', fontsize=6.8, color=CYAN, fontweight='bold')
    ax.text(9.4, 5.0, "SRAM BANK", ha='left', va='center', fontsize=6.8, color=CYAN, fontweight='bold')

    ax.plot([1.0, 10.6], [4.8, 4.8], color=GRAY_DARK, linewidth=1.0)

    # Table Rows
    rows = [
        ("Input", "[28 x 28 x 1]", "Raw Image Pixels", "[28 x 28 x 1]", "None", "Bank A (784 B)"),
        ("Conv1", "[28 x 28 x 1]", "5 x (3 x 3) = 45 W + 5 B", "5 x [26 x 26]", "Shift >> 8 + ReLU", "Internal"),
        ("Pool1", "5 x [26 x 26]", "2x2 Max Pooling, stride 2", "5 x [13 x 13]", "Max Filter", "Bank B (845 B)"),
        ("Conv2", "5 x [13 x 13]", "10 x (3x3x5) = 450 W + 10 B", "10 x [11 x 11]", "Shift >> 8 + ReLU", "Internal"),
        ("Pool2", "10 x [11 x 11]", "2x2 Max Pooling, stride 2", "10 x [5 x 5]", "Max Filter", "Bank A (250 B)"),
        ("Flatten", "10 x [5 x 5]", "Reorganize memory into 1D", "1 x 250 Vector", "Identity", "Bank A (250 B)"),
        ("Dense1", "1 x 250", "[250 x 128] = 32,000 W + 128 B", "1 x 128 Vector", "Shift >> 8 + ReLU", "Bank B (128 B)"),
        ("Dense2", "1 x 128", "[128 x 10] = 1,280 W + 10 B", "1 x 10 Logits", "Shift >> 8 (No ReLU)", "Output Regs"),
        ("Argmax", "1 x 10 Logits", "Comparator Tree (10 -> 1)", "1 Scalar (0..9)", "Winner Takes All", "Output Port")
    ]

    cur_y = 4.5
    for r_lay, r_in, r_w, r_out, r_act, r_ram in rows:
        ax.text(1.2, cur_y, r_lay, ha='left', va='center', fontsize=6.2, color=WHITE, fontweight='bold')
        ax.text(2.6, cur_y, r_in, ha='left', va='center', fontsize=5.8, color=GRAY_LIGHT)
        ax.text(4.2, cur_y, r_w, ha='left', va='center', fontsize=5.8, color=AMBER if "W" in r_w else GRAY_LIGHT)
        ax.text(6.4, cur_y, r_out, ha='left', va='center', fontsize=5.8, color=GRAY_LIGHT)
        ax.text(8.0, cur_y, r_act, ha='left', va='center', fontsize=5.6, color=EMERALD if "ReLU" in r_act else GRAY_LIGHT)
        ax.text(9.4, cur_y, r_ram, ha='left', va='center', fontsize=5.6, color=CYAN)
        cur_y -= 0.38

    ax.plot([1.0, 10.6], [cur_y + 0.15, cur_y + 0.15], color=GRAY_DARK, linewidth=1.0)
    ax.text(1.2, cur_y - 0.05, "TOTAL NETWORK FOOTPRINT:", ha='left', va='center', fontsize=6.2, color=AMBER, fontweight='bold')
    ax.text(4.2, cur_y - 0.05, "32,495 Weights + 143 Biases = 32,638 Params (33,775 B)", ha='left', va='center', fontsize=6.2, color=WHITE, fontweight='bold')

    # -------------------------------------------------------------------------
    # PANEL B (CENTER): 4x4 SYSTOLIC ARRAY HARDWARE REUSE ENGINE
    # -------------------------------------------------------------------------
    card_b = patches.FancyBboxPatch((11.1, 0.5), 9.6, 5.5, boxstyle="round,pad=0.08",
                                   facecolor=CARD_BG, edgecolor=EMERALD, linewidth=1.5)
    ax.add_patch(card_b)
    h_b = patches.Rectangle((11.1, 5.3), 9.6, 0.7, facecolor=EMERALD_DARK)
    ax.add_patch(h_b)
    ax.text(15.9, 5.65, "UNIFIED 4x4 SYSTOLIC ARRAY EXECUTION ENGINE",
            ha='center', va='center', fontsize=8.5, fontweight='bold', color=WHITE)

    # Mini 4x4 grid representation
    grid_start_x = 11.5
    grid_start_y = 4.8
    for r in range(4):
        for c in range(4):
            pe_rect = patches.Rectangle((grid_start_x + c * 0.75, grid_start_y - r * 0.75 - 0.65), 0.65, 0.65,
                                        facecolor="#064e3b", edgecolor=EMERALD, linewidth=1.0)
            ax.add_patch(pe_rect)
            ax.text(grid_start_x + c * 0.75 + 0.32, grid_start_y - r * 0.75 - 0.32,
                    f"PE\n{r},{c}", ha='center', va='center', fontsize=5.0, color=WHITE, fontweight='bold')

    # Arrows entering array
    ax.text(grid_start_x + 1.5, 5.0, "Weights Stream Vertically", ha='center', va='center', fontsize=5.8, color=CYAN, fontweight='bold')
    ax.text(grid_start_x - 0.3, 3.4, "Inputs\nHoriz.", ha='center', va='center', fontsize=5.8, color=AMBER, fontweight='bold')

    # Explanatory text next to 4x4 grid
    text_x = 15.0
    ax.text(text_x, 4.8, "One Hardware Engine Runs All 4 Layers!", ha='left', va='center', fontsize=7.2, color=EMERALD, fontweight='bold')
    ax.text(text_x, 4.35, "1. Conv1 (5 filters of 3x3):", ha='left', va='center', fontsize=6.2, color=WHITE, fontweight='bold')
    ax.text(text_x + 0.2, 4.05, "* Pass 1: Filters 0..3 (4 cols) across 676 patches\n* Pass 2: Filter 4 (1 col) across 676 patches",
            ha='left', va='center', fontsize=5.8, color=GRAY_LIGHT)

    ax.text(text_x, 3.65, "2. Conv2 (10 filters of 3x3x5 = 45 weights):", ha='left', va='center', fontsize=6.2, color=WHITE, fontweight='bold')
    ax.text(text_x + 0.2, 3.35, "* 3 Passes (4 + 4 + 2 filters) across 121 spatial patches\n* Inputs stream 45 cycles/patch through 5 channels",
            ha='left', va='center', fontsize=5.8, color=GRAY_LIGHT)

    ax.text(text_x, 2.95, "3. Dense 1 (128 neurons, 250 inputs):", ha='left', va='center', fontsize=6.2, color=WHITE, fontweight='bold')
    ax.text(text_x + 0.2, 2.65, "* Tiled into 32 Passes of 4 neurons each (4 x 32 = 128)\n* Each pass feeds all 250 inputs down row 0..3\n* Total: 32 x 250 = 8,000 clock cycles",
            ha='left', va='center', fontsize=5.8, color=GRAY_LIGHT)

    ax.text(text_x, 2.25, "4. Dense 2 (10 neurons, 128 inputs):", ha='left', va='center', fontsize=6.2, color=WHITE, fontweight='bold')
    ax.text(text_x + 0.2, 1.95, "* Tiled into 3 Passes (4 + 4 + 2 neurons = 10 total)\n* Each pass feeds 128 inputs from SRAM Bank B\n* Total: 3 x 128 = 384 clock cycles",
            ha='left', va='center', fontsize=5.8, color=GRAY_LIGHT)

    ax.text(15.9, 1.0, "Total Chip Latency: ~104,800 Clocks (~1.05 ms @ 100 MHz) | Zero Extra Multipliers Needed!",
            ha='center', va='center', fontsize=6.5, color=AMBER, fontweight='bold')

    # -------------------------------------------------------------------------
    # PANEL C (RIGHT): NEURON ANATOMY (CONVOLUTION PE vs DENSE NEURON)
    # -------------------------------------------------------------------------
    card_c = patches.FancyBboxPatch((21.0, 0.5), 10.2, 5.5, boxstyle="round,pad=0.08",
                                   facecolor=CARD_BG, edgecolor=AMBER, linewidth=1.5)
    ax.add_patch(card_c)
    h_c = patches.Rectangle((21.0, 5.3), 10.2, 0.7, facecolor=AMBER_DARK)
    ax.add_patch(h_c)
    ax.text(26.1, 5.65, "CONCEPTUAL INSIGHT: WHAT IS A NEURON IN CNN vs DENSE?",
            ha='center', va='center', fontsize=8.5, fontweight='bold', color=WHITE)

    # Comparison Columns
    ax.text(23.4, 4.95, "CONVOLUTION NEURON (PE)", ha='center', va='center', fontsize=7.2, color=CYAN, fontweight='bold')
    ax.text(28.8, 4.95, "DENSE NEURON (FULLY CONNECTED)", ha='center', va='center', fontsize=7.2, color=AMBER, fontweight='bold')

    ax.plot([26.1, 26.1], [0.8, 4.8], color=GRAY_DARK, linewidth=1.0, linestyle="--")

    # Conv PE Details
    ax.text(23.4, 4.5, "Receptive Field: Local 3x3 Patch", ha='center', va='center', fontsize=6.2, color=WHITE, fontweight='bold')
    ax.text(23.4, 4.15, "Inputs per Output: 9 (or 45 for 5 chan)", ha='center', va='center', fontsize=6.0, color=GRAY_LIGHT)
    ax.text(23.4, 3.80, "Weights: Shared across whole image!", ha='center', va='center', fontsize=6.0, color=CYAN, fontweight='bold')
    ax.text(23.4, 3.45, "Output: 2D Spatial Map (26x26 / 11x11)", ha='center', va='center', fontsize=6.0, color=GRAY_LIGHT)
    ax.text(23.4, 3.10, "Role: Feature extraction\n(edges, curves, corners)", ha='center', va='center', fontsize=6.0, color=GRAY_MID)

    # Dense Neuron Details
    ax.text(28.8, 4.5, "Receptive Field: Global (All 250 Features)", ha='center', va='center', fontsize=6.2, color=WHITE, fontweight='bold')
    ax.text(28.8, 4.15, "Inputs per Output: 250 (Dense1) / 128 (Dense2)", ha='center', va='center', fontsize=6.0, color=GRAY_LIGHT)
    ax.text(28.8, 3.80, "Weights: Dedicated, unique per connection!", ha='center', va='center', fontsize=6.0, color=AMBER, fontweight='bold')
    ax.text(28.8, 3.45, "Output: 1D Scalar feature / class score", ha='center', va='center', fontsize=6.0, color=GRAY_LIGHT)
    ax.text(28.8, 3.10, "Role: High-level classification\n(combines parts to recognize '7')", ha='center', va='center', fontsize=6.0, color=GRAY_MID)

    # Unified Mathematical Formula at bottom of Card C
    formula_box = patches.FancyBboxPatch((21.4, 0.8), 9.4, 1.8, boxstyle="round,pad=0.06",
                                         facecolor="#1e293b", edgecolor=WHITE, linewidth=1.2)
    ax.add_patch(formula_box)
    ax.text(26.1, 2.2, "UNIVERSAL NEURON MATHEMATICAL FORMULA (BOTH LAYERS)",
            ha='center', va='center', fontsize=6.8, color=EMERALD, fontweight='bold')
    ax.text(26.1, 1.65, r"Output = \mathrm{ReLU} \left( \left( \sum_{i=0}^{N-1} x_i \cdot w_i + b \right) \gg 8 \right)",
            ha='center', va='center', fontsize=9.0, color=WHITE, fontweight='bold')
    ax.text(26.1, 1.15, "1. MAC Accumulator (PEs)  ->  2. Bias Adder  ->  3. Arithmetic Shift >> 8  ->  4. ReLU Threshold (Max(0, v))",
            ha='center', va='center', fontsize=5.8, color=GRAY_LIGHT)

    # Save diagram
    output_path = os.path.join(OUTPUT_DIR, "complete_end_to_end_cnn_network_dark_diagram.png")
    plt.savefig(output_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Master diagram successfully generated at: {output_path}")

if __name__ == "__main__":
    generate_complete_end_to_end_diagram()
