# ==============================================================================
# EE 224 Digital Systems: Conv1 & Conv2 Revealed as Neural Networks
# High-Resolution Obsidian Dark Mode Master Diagram
# Shows exact circular neurons, synaptic weights, receptive fields, and pooling
# ==============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_conv_blocks_neural_network_diagram():
    fig = plt.figure(figsize=(32, 18), dpi=300)
    fig.patch.set_facecolor('#090d16') # Deep obsidian background

    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor('#090d16')
    ax.set_xlim(0, 32)
    ax.set_ylim(0, 18)
    ax.axis('off')

    # Color Palette
    CYAN = "#38bdf8"
    CYAN_DARK = "#0284c7"
    EMERALD = "#10b981"
    EMERALD_DARK = "#059669"
    AMBER = "#f59e0b"
    AMBER_DARK = "#d97706"
    PURPLE = "#a855f7"
    PURPLE_DARK = "#7c3aed"
    ROSE = "#f43f5e"
    WHITE = "#ffffff"
    GRAY_LIGHT = "#e2e8f0"
    GRAY_MID = "#94a3b8"
    GRAY_DARK = "#334155"
    CARD_BG = "#111827"
    CARD_BORDER = "#1e293b"

    # =========================================================================
    # 1. TOP MASTER BANNER
    # =========================================================================
    banner_bg = patches.FancyBboxPatch((0.8, 16.5), 30.4, 1.25, boxstyle="round,pad=0.08",
                                       facecolor="#0f172a", edgecolor=CYAN, linewidth=2.0)
    ax.add_patch(banner_bg)
    ax.text(16.0, 17.3, "BLOCKS 1 & 2 REVEALED AS NEURAL NETWORKS: NEURONS & SYNAPTIC WIRES",
            ha='center', va='center', fontsize=18, fontweight='bold', color=CYAN)
    ax.text(16.0, 16.8, "Every Pixel is a Neuron! Inside Conv1 (3x3 Synapses) -> Pool1 (Max Neurons) -> Conv2 (45 3D Synapses) -> Pool2",
            ha='center', va='center', fontsize=9.5, fontweight='bold', color=GRAY_LIGHT)

    # =========================================================================
    # 2. LEFT SECTION: BLOCK 1 (CONV1 + POOL1) AS A NEURAL NETWORK (x: 0.8 to 15.6)
    # =========================================================================
    b1_card = patches.FancyBboxPatch((0.8, 4.6), 14.8, 11.6, boxstyle="round,pad=0.08",
                                    facecolor=CARD_BG, edgecolor=CYAN, linewidth=1.8)
    ax.add_patch(b1_card)
    h_b1 = patches.Rectangle((0.8, 15.2), 14.8, 1.0, facecolor=CYAN_DARK)
    ax.add_patch(h_b1)
    ax.text(8.2, 15.7, "BLOCK 1: CONV1 NEURON & POOL1 NEURON ANATOMY",
            ha='center', va='center', fontsize=12, fontweight='bold', color=WHITE)

    # Sub-header 1A: 9 Input Neurons (3x3 Receptive Field from 28x28 Image)
    ax.text(2.6, 14.6, "1. INPUT NEURONS (3x3 Patch)", ha='center', va='center',
            fontsize=8.5, fontweight='bold', color=CYAN)
    ax.text(2.6, 14.2, "From 28x28 Input Image (784 Neurons)", ha='center', va='center',
            fontsize=6.8, color=GRAY_MID)

    # Draw 3x3 grid of Input Neurons (Circles!)
    in_node_coords = []
    for r in range(3):
        for c in range(3):
            nx = 1.7 + c * 0.9
            ny = 13.3 - r * 0.9
            in_node_coords.append((nx, ny))
            circle = patches.Circle((nx, ny), radius=0.28, facecolor="#0369a1", edgecolor=CYAN, linewidth=1.5)
            ax.add_patch(circle)
            ax.text(nx, ny, f"x{r}{c}", ha='center', va='center', fontsize=6.8, color=WHITE, fontweight='bold')

    # Draw bounding dashed box for 3x3 receptive field
    rf_rect = patches.Rectangle((1.2, 11.1), 2.8, 2.7, facecolor="none", edgecolor=CYAN, linewidth=1.2, linestyle="--")
    ax.add_patch(rf_rect)
    ax.text(2.6, 10.7, "Local 3x3 Receptive Field\n(9 Spatial Inputs per Neuron)", ha='center', va='center',
            fontsize=6.8, color=GRAY_LIGHT)

    # Arrow label for 9 Synaptic Wires
    ax.text(5.5, 14.6, "2. 9 SYNAPTIC WIRES", ha='center', va='center', fontsize=8.5, fontweight='bold', color=AMBER)
    ax.text(5.5, 14.2, "9 Filter Weights (w0..w8)", ha='center', va='center', fontsize=6.8, color=GRAY_MID)

    # Conv1 Neuron Center
    c1_neuron_x = 7.5
    c1_neuron_y = 12.4

    # Draw 9 glowing synaptic wires connecting 3x3 input neurons to Conv1 Neuron
    wire_colors = ["#38bdf8", "#0284c7", "#34d399", "#10b981", "#fbbf24", "#f59e0b", "#f43f5e", "#ec4899", "#a855f7"]
    for idx, (ix, iy) in enumerate(in_node_coords):
        col = wire_colors[idx]
        ax.plot([ix + 0.28, c1_neuron_x - 1.1], [iy, c1_neuron_y + (idx - 4) * 0.18],
                color=col, linewidth=1.4, alpha=0.85)
        # Small weight label on wires
        if idx in [0, 4, 8]:
            mid_x = (ix + c1_neuron_x - 1.1) / 2
            mid_y = (iy + c1_neuron_y + (idx - 4) * 0.18) / 2
            ax.text(mid_x, mid_y + 0.12, f"w{idx}", ha='center', va='center', fontsize=5.8, color=col, fontweight='bold')

    # Conv1 Neuron Body (Large Circle / Capsule)
    c1_body = patches.Circle((c1_neuron_x, c1_neuron_y), radius=1.1, facecolor="#0c2b45", edgecolor=CYAN, linewidth=2.0)
    ax.add_patch(c1_body)
    ax.text(c1_neuron_x, c1_neuron_y + 0.7, "CONV1 NEURON", ha='center', va='center', fontsize=7.5, color=CYAN, fontweight='bold')
    ax.text(c1_neuron_x, c1_neuron_y + 0.35, "Filter #f", ha='center', va='center', fontsize=6.8, color=WHITE)
    ax.text(c1_neuron_x, c1_neuron_y, r"\Sigma (9 MACs)", ha='center', va='center', fontsize=8.2, color=AMBER, fontweight='bold')
    ax.text(c1_neuron_x, c1_neuron_y - 0.35, "+ Bias  |  >> 8", ha='center', va='center', fontsize=6.5, color=GRAY_LIGHT)
    ax.text(c1_neuron_x, c1_neuron_y - 0.7, "ReLU Act.", ha='center', va='center', fontsize=7.0, color=EMERALD, fontweight='bold')

    # Output feature map neuron circle
    ax.annotate("", xy=(9.4, c1_neuron_y), xytext=(c1_neuron_x + 1.1, c1_neuron_y),
                arrowprops=dict(facecolor=CYAN, edgecolor=CYAN, width=2.0, headwidth=6))
    ax.text(8.9, c1_neuron_y + 0.3, "Output", ha='center', va='center', fontsize=6.2, color=CYAN, fontweight='bold')

    out_c1_node = patches.Circle((9.8, c1_neuron_y), radius=0.35, facecolor="#0369a1", edgecolor=WHITE, linewidth=1.6)
    ax.add_patch(out_c1_node)
    ax.text(9.8, c1_neuron_y, "y[r,c]", ha='center', va='center', fontsize=6.8, color=WHITE, fontweight='bold')
    ax.text(9.8, c1_neuron_y - 0.6, "Conv1 Neuron Output\n(1 of 676 per filter)", ha='center', va='center',
            fontsize=6.2, color=GRAY_LIGHT)

    # Sub-header 1B: Pool1 Neuron (Max Pooling as a specialized neuron!)
    ax.text(12.8, 14.6, "3. POOL1 MAX NEURON", ha='center', va='center', fontsize=8.5, fontweight='bold', color=EMERALD)
    ax.text(12.8, 14.2, "2x2 Non-Overlapping Window", ha='center', va='center', fontsize=6.8, color=GRAY_MID)

    # Draw 4 Conv1 neighbor neurons in 2x2
    pool_in_coords = [
        (11.2, 13.0), (12.0, 13.0),
        (11.2, 12.0), (12.0, 12.0)
    ]
    pool_in_lbls = ["y[0,0]", "y[0,1]", "y[1,0]", "y[1,1]"]
    for (px, py), plbl in zip(pool_in_coords, pool_in_lbls):
        c_p = patches.Circle((px, py), radius=0.25, facecolor="#047857", edgecolor=EMERALD, linewidth=1.4)
        ax.add_patch(c_p)
        ax.text(px, py, plbl.replace("y[", "").replace("]", ""), ha='center', va='center', fontsize=5.8, color=WHITE, fontweight='bold')

    # Pool Neuron (Max Function)
    pool_neuron_x = 13.6
    pool_neuron_y = 12.5
    for px, py in pool_in_coords:
        ax.plot([px + 0.25, pool_neuron_x - 0.65], [py, pool_neuron_y], color=EMERALD, linewidth=1.2, alpha=0.8)

    pool_body = patches.Circle((pool_neuron_x, pool_neuron_y), radius=0.65, facecolor="#064e3b", edgecolor=EMERALD, linewidth=1.8)
    ax.add_patch(pool_body)
    ax.text(pool_neuron_x, pool_neuron_y + 0.22, "MAX", ha='center', va='center', fontsize=8.0, color=WHITE, fontweight='bold')
    ax.text(pool_neuron_x, pool_neuron_y - 0.22, "NEURON", ha='center', va='center', fontsize=6.0, color=EMERALD, fontweight='bold')

    # Output of Pool1
    ax.annotate("", xy=(14.8, pool_neuron_y), xytext=(pool_neuron_x + 0.65, pool_neuron_y),
                arrowprops=dict(facecolor=EMERALD, edgecolor=EMERALD, width=1.8, headwidth=5))
    out_p1_node = patches.Circle((15.1, pool_neuron_y), radius=0.28, facecolor="#059669", edgecolor=WHITE, linewidth=1.5)
    ax.add_patch(out_p1_node)
    ax.text(15.1, pool_neuron_y, "p[0,0]", ha='center', va='center', fontsize=5.8, color=WHITE, fontweight='bold')
    ax.text(15.1, pool_neuron_y - 0.55, "Pool1 Neuron\n(1 of 169)", ha='center', va='center', fontsize=5.8, color=GRAY_LIGHT)

    # Bottom Explanation of Block 1
    info_b1 = patches.FancyBboxPatch((1.1, 4.9), 14.2, 5.0, boxstyle="round,pad=0.06",
                                     facecolor="#0f172a", edgecolor=CYAN, linewidth=1.2)
    ax.add_patch(info_b1)
    ax.text(8.2, 9.5, "UNDERSTANDING CONV1 AS A NEURAL NETWORK", ha='center', va='center',
            fontsize=8.5, fontweight='bold', color=CYAN)

    ax.text(1.4, 8.8, "* TOTAL NEURONS IN CONV1:", ha='left', va='center', fontsize=7.2, color=AMBER, fontweight='bold')
    ax.text(5.5, 8.8, "5 Filters x (26 x 26) = 3,380 Neurons!", ha='left', va='center', fontsize=7.2, color=WHITE, fontweight='bold')

    ax.text(1.4, 8.1, "* WEIGHT SHARING PRINCIPLE:", ha='left', va='center', fontsize=7.2, color=CYAN, fontweight='bold')
    ax.text(5.5, 8.1, "All 676 neurons in Filter 0 share the EXACT SAME 9 weights (w0..w8)!", ha='left', va='center', fontsize=7.0, color=GRAY_LIGHT)
    ax.text(5.5, 7.6, "The neuron simply slides across the image, inspecting 9 pixels at a time.", ha='left', va='center', fontsize=6.8, color=GRAY_MID)

    ax.text(1.4, 6.9, "* TOTAL WEIGHTS IN CONV1:", ha='left', va='center', fontsize=7.2, color=EMERALD, fontweight='bold')
    ax.text(5.5, 6.9, "Only 5 filters x 9 weights = 45 Weights + 5 Biases = 50 Parameters!", ha='left', va='center', fontsize=7.0, color=WHITE, fontweight='bold')

    ax.text(1.4, 6.2, "* TOTAL NEURONS IN POOL1:", ha='left', va='center', fontsize=7.2, color=PURPLE, fontweight='bold')
    ax.text(5.5, 6.2, "5 Channels x (13 x 13) = 845 Neurons! (Stored in SRAM Bank B)", ha='left', va='center', fontsize=7.0, color=WHITE, fontweight='bold')

    ax.text(8.2, 5.4, "Formula:  y[r,c] = ReLU( ( sum_{i=0..8} x[r+di, c+dj] * w[i] + bias ) >> 8 )",
            ha='center', va='center', fontsize=7.8, color=WHITE, fontweight='bold', fontfamily='monospace')

    # =========================================================================
    # 3. RIGHT SECTION: BLOCK 2 (CONV2 + POOL2) AS A 3D NEURAL NETWORK (x: 16.0 to 31.2)
    # =========================================================================
    b2_card = patches.FancyBboxPatch((16.2, 4.6), 15.0, 11.6, boxstyle="round,pad=0.08",
                                    facecolor=CARD_BG, edgecolor=EMERALD, linewidth=1.8)
    ax.add_patch(b2_card)
    h_b2 = patches.Rectangle((16.2, 15.2), 15.0, 1.0, facecolor=EMERALD_DARK)
    ax.add_patch(h_b2)
    ax.text(23.7, 15.7, "BLOCK 2: CONV2 3D NEURON (45 SYNAPSES) & POOL2 NEURON",
            ha='center', va='center', fontsize=12, fontweight='bold', color=WHITE)

    # Sub-header 2A: 45 Input Neurons (3x3 across 5 Channels from Pool1)
    ax.text(18.2, 14.6, "1. 45 INPUT NEURONS (3D Volume)", ha='center', va='center',
            fontsize=8.5, fontweight='bold', color=EMERALD)
    ax.text(18.2, 14.2, "5 Channels x 9 Pixels/Patch = 45 Neurons", ha='center', va='center',
            fontsize=6.8, color=GRAY_MID)

    # Draw stacked 5 channels of 3x3 input circles
    chan_colors = ["#38bdf8", "#0284c7", "#10b981", "#f59e0b", "#a855f7"]
    c2_in_coords = []
    for ch in range(5):
        ch_offset_x = ch * 0.35
        ch_offset_y = -ch * 0.35
        for r in range(3):
            for c in range(3):
                nx = 16.8 + c * 0.45 + ch_offset_x
                ny = 13.5 - r * 0.45 + ch_offset_y
                c2_in_coords.append((nx, ny, ch))
                c_dot = patches.Circle((nx, ny), radius=0.12, facecolor=chan_colors[ch], edgecolor=WHITE, linewidth=0.6, alpha=0.9)
                ax.add_patch(c_dot)

    ax.text(18.2, 10.7, "3x3x5 Receptive Field\n(45 Total Synaptic Inputs)", ha='center', va='center',
            fontsize=6.8, color=GRAY_LIGHT)

    # Sub-header 2B: 45 Synaptic Wires
    ax.text(21.4, 14.6, "2. 45 SYNAPSE WIRES", ha='center', va='center', fontsize=8.5, fontweight='bold', color=AMBER)
    ax.text(21.4, 14.2, "45 3D Weights (w0..w44)", ha='center', va='center', fontsize=6.8, color=GRAY_MID)

    # Conv2 Neuron Body Center
    c2_neuron_x = 23.6
    c2_neuron_y = 12.4

    # Connect sample wires from the 45 inputs to Conv2 Neuron
    np.random.seed(123)
    for idx, (ix, iy, ch) in enumerate(c2_in_coords):
        if idx % 3 == 0: # draw a clean subset of lines to avoid clutter
            ax.plot([ix + 0.12, c2_neuron_x - 1.15], [iy, c2_neuron_y + (ch - 2) * 0.25],
                    color=chan_colors[ch], linewidth=0.9, alpha=0.7)

    # Conv2 Neuron Body (Large Circle / Capsule)
    c2_body = patches.Circle((c2_neuron_x, c2_neuron_y), radius=1.15, facecolor="#064e3b", edgecolor=EMERALD, linewidth=2.0)
    ax.add_patch(c2_body)
    ax.text(c2_neuron_x, c2_neuron_y + 0.72, "CONV2 3D NEURON", ha='center', va='center', fontsize=7.2, color=EMERALD, fontweight='bold')
    ax.text(c2_neuron_x, c2_neuron_y + 0.38, "Filter #k (1 of 10)", ha='center', va='center', fontsize=6.5, color=WHITE)
    ax.text(c2_neuron_x, c2_neuron_y, r"\Sigma (45 MACs)", ha='center', va='center', fontsize=8.0, color=AMBER, fontweight='bold')
    ax.text(c2_neuron_x, c2_neuron_y - 0.35, "+ Bias  |  >> 8", ha='center', va='center', fontsize=6.5, color=GRAY_LIGHT)
    ax.text(c2_neuron_x, c2_neuron_y - 0.72, "ReLU Act.", ha='center', va='center', fontsize=7.0, color=CYAN, fontweight='bold')

    # Output feature map neuron circle
    ax.annotate("", xy=(25.7, c2_neuron_y), xytext=(c2_neuron_x + 1.15, c2_neuron_y),
                arrowprops=dict(facecolor=EMERALD, edgecolor=EMERALD, width=2.0, headwidth=6))
    ax.text(25.1, c2_neuron_y + 0.3, "Output", ha='center', va='center', fontsize=6.2, color=EMERALD, fontweight='bold')

    out_c2_node = patches.Circle((26.1, c2_neuron_y), radius=0.35, facecolor="#047857", edgecolor=WHITE, linewidth=1.6)
    ax.add_patch(out_c2_node)
    ax.text(26.1, c2_neuron_y, "u[r,c]", ha='center', va='center', fontsize=6.8, color=WHITE, fontweight='bold')
    ax.text(26.1, c2_neuron_y - 0.6, "Conv2 Neuron Output\n(1 of 121 per filter)", ha='center', va='center',
            fontsize=6.2, color=GRAY_LIGHT)

    # Sub-header 2C: Pool2 Neuron
    ax.text(28.8, 14.6, "3. POOL2 MAX NEURON", ha='center', va='center', fontsize=8.5, fontweight='bold', color=AMBER)
    ax.text(28.8, 14.2, "2x2 Window -> 5x5 Output", ha='center', va='center', fontsize=6.8, color=GRAY_MID)

    pool2_in_coords = [
        (27.4, 13.0), (28.1, 13.0),
        (27.4, 12.0), (28.1, 12.0)
    ]
    for (px, py) in pool2_in_coords:
        c_p = patches.Circle((px, py), radius=0.22, facecolor="#b45309", edgecolor=AMBER, linewidth=1.3)
        ax.add_patch(c_p)

    pool2_neuron_x = 29.4
    pool2_neuron_y = 12.5
    for px, py in pool2_in_coords:
        ax.plot([px + 0.22, pool2_neuron_x - 0.65], [py, pool2_neuron_y], color=AMBER, linewidth=1.1, alpha=0.8)

    pool2_body = patches.Circle((pool2_neuron_x, pool2_neuron_y), radius=0.65, facecolor="#78350f", edgecolor=AMBER, linewidth=1.8)
    ax.add_patch(pool2_body)
    ax.text(pool2_neuron_x, pool2_neuron_y + 0.22, "MAX", ha='center', va='center', fontsize=8.0, color=WHITE, fontweight='bold')
    ax.text(pool2_neuron_x, pool2_neuron_y - 0.22, "NEURON", ha='center', va='center', fontsize=6.0, color=AMBER, fontweight='bold')

    # Output of Pool2 (The Famous 250 Neurons that feed Dense1!)
    ax.annotate("", xy=(30.6, pool2_neuron_y), xytext=(pool2_neuron_x + 0.65, pool2_neuron_y),
                arrowprops=dict(facecolor=AMBER, edgecolor=AMBER, width=1.8, headwidth=5))
    out_p2_node = patches.Circle((30.9, pool2_neuron_y), radius=0.30, facecolor="#d97706", edgecolor=WHITE, linewidth=1.6)
    ax.add_patch(out_p2_node)
    ax.text(30.9, pool2_neuron_y, "x[i]", ha='center', va='center', fontsize=6.2, color=WHITE, fontweight='bold')
    ax.text(30.9, pool2_neuron_y - 0.6, "1 of 250 Neurons!\n(Feeds Dense1)", ha='center', va='center',
            fontsize=6.0, color=AMBER, fontweight='bold')

    # Bottom Explanation of Block 2
    info_b2 = patches.FancyBboxPatch((16.5, 4.9), 14.4, 5.0, boxstyle="round,pad=0.06",
                                     facecolor="#0f172a", edgecolor=EMERALD, linewidth=1.2)
    ax.add_patch(info_b2)
    ax.text(23.7, 9.5, "UNDERSTANDING CONV2 AS A NEURAL NETWORK", ha='center', va='center',
            fontsize=8.5, fontweight='bold', color=EMERALD)

    ax.text(16.8, 8.8, "* TOTAL NEURONS IN CONV2:", ha='left', va='center', fontsize=7.2, color=AMBER, fontweight='bold')
    ax.text(21.0, 8.8, "10 Filters x (11 x 11) = 1,210 Neurons!", ha='left', va='center', fontsize=7.2, color=WHITE, fontweight='bold')

    ax.text(16.8, 8.1, "* 3D WEIGHT SHARING PRINCIPLE:", ha='left', va='center', fontsize=7.2, color=EMERALD, fontweight='bold')
    ax.text(21.0, 8.1, "Each filter neuron connects to ALL 5 CHANNELS simultaneously (45 weights)!", ha='left', va='center', fontsize=7.0, color=GRAY_LIGHT)
    ax.text(21.0, 7.6, "It accumulates 45 multiplications per spatial position over 45 clock cycles.", ha='left', va='center', fontsize=6.8, color=GRAY_MID)

    ax.text(16.8, 6.9, "* TOTAL WEIGHTS IN CONV2:", ha='left', va='center', fontsize=7.2, color=CYAN, fontweight='bold')
    ax.text(21.0, 6.9, "10 filters x 45 weights = 450 Weights + 10 Biases = 460 Parameters!", ha='left', va='center', fontsize=7.0, color=WHITE, fontweight='bold')

    ax.text(16.8, 6.2, "* TOTAL NEURONS IN POOL2:", ha='left', va='center', fontsize=7.2, color=AMBER, fontweight='bold')
    ax.text(21.0, 6.2, "10 Channels x (5 x 5) = 250 Neurons! (Stored in SRAM Bank A)", ha='left', va='center', fontsize=7.0, color=WHITE, fontweight='bold')

    ax.text(23.7, 5.4, "Formula:  u[r,c] = ReLU( ( sum_{c=0..4} sum_{i=0..8} p[c, r+di, c+dj] * w[c,i] + bias ) >> 8 )",
            ha='center', va='center', fontsize=7.5, color=WHITE, fontweight='bold', fontfamily='monospace')

    # =========================================================================
    # 4. BOTTOM GRAND COMPARISON: WHY WE DRAW CONV AS SHEETS vs DENSE AS SPIDERWEBS
    # =========================================================================
    comp_box = patches.FancyBboxPatch((0.8, 0.5), 30.4, 3.8, boxstyle="round,pad=0.08",
                                      facecolor="#0b1120", edgecolor=PURPLE, linewidth=1.8)
    ax.add_patch(comp_box)
    h_comp = patches.Rectangle((0.8, 3.6), 30.4, 0.7, facecolor=PURPLE_DARK)
    ax.add_patch(h_comp)
    ax.text(16.0, 3.95, "GRAND ARCHITECTURAL COMPARISON: CONV NEURONS vs DENSE NEURONS",
            ha='center', va='center', fontsize=10.0, fontweight='bold', color=WHITE)

    # 3 Comparison Columns
    col1_x = 1.2
    ax.text(col1_x, 3.1, "1. CONV1 NEURONS (Block 1)", ha='left', va='center', fontsize=7.8, color=CYAN, fontweight='bold')
    ax.text(col1_x, 2.65, "* Input Connections: 9 Wires (3x3 local)", ha='left', va='center', fontsize=6.8, color=GRAY_LIGHT)
    ax.text(col1_x, 2.25, "* Weight Storage: 45 Weights (9 per filter)", ha='left', va='center', fontsize=6.8, color=WHITE)
    ax.text(col1_x, 1.85, "* Total Neurons: 3,380 Neurons", ha='left', va='center', fontsize=6.8, color=AMBER, fontweight='bold')
    ax.text(col1_x, 1.45, "* Receptive Field: 3x3 local pixel patch", ha='left', va='center', fontsize=6.8, color=GRAY_MID)
    ax.text(col1_x, 1.05, "* Why drawn as sheets: Preserves 2D image coordinates", ha='left', va='center', fontsize=6.8, color=CYAN)

    col2_x = 11.2
    ax.text(col2_x, 3.1, "2. CONV2 NEURONS (Block 2)", ha='left', va='center', fontsize=7.8, color=EMERALD, fontweight='bold')
    ax.text(col2_x, 2.65, "* Input Connections: 45 Wires (3x3 across 5 channels)", ha='left', va='center', fontsize=6.8, color=GRAY_LIGHT)
    ax.text(col2_x, 2.25, "* Weight Storage: 450 Weights (45 per filter)", ha='left', va='center', fontsize=6.8, color=WHITE)
    ax.text(col2_x, 1.85, "* Total Neurons: 1,210 Neurons", ha='left', va='center', fontsize=6.8, color=AMBER, fontweight='bold')
    ax.text(col2_x, 1.45, "* Receptive Field: 3D channel patch", ha='left', va='center', fontsize=6.8, color=GRAY_MID)
    ax.text(col2_x, 1.05, "* Why drawn as sheets: Preserves 10 channel feature grids", ha='left', va='center', fontsize=6.8, color=EMERALD)

    col3_x = 21.4
    ax.text(col3_x, 3.1, "3. DENSE1 & DENSE2 NEURONS (Blocks 3 & 4)", ha='left', va='center', fontsize=7.8, color=AMBER, fontweight='bold')
    ax.text(col3_x, 2.65, "* Input Connections: 250 Wires (Dense1) / 128 Wires (Dense2)", ha='left', va='center', fontsize=6.8, color=GRAY_LIGHT)
    ax.text(col3_x, 2.25, "* Weight Storage: 32,000 W (Dense1) + 1,280 W (Dense2)", ha='left', va='center', fontsize=6.8, color=WHITE)
    ax.text(col3_x, 1.85, "* Total Neurons: 128 Neurons (D1) + 10 Neurons (D2)", ha='left', va='center', fontsize=6.8, color=AMBER, fontweight='bold')
    ax.text(col3_x, 1.45, "* Receptive Field: Global (Whole digit image)", ha='left', va='center', fontsize=6.8, color=GRAY_MID)
    ax.text(col3_x, 1.05, "* Why drawn as spiderweb: All-to-all non-spatial connectivity", ha='left', va='center', fontsize=6.8, color=AMBER)

    output_path = os.path.join(OUTPUT_DIR, "conv_blocks_1_and_2_as_neural_network.png")
    plt.savefig(output_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Diagram successfully generated at: {output_path}")

if __name__ == "__main__":
    generate_conv_blocks_neural_network_diagram()
