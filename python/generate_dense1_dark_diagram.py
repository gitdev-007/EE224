# ============================================================================
# EE 224 Digital Systems: Dense1 Architecture Diagram (Dark Mode / High Contrast)
# Shows:
# 1. Input Unrolling: 10 Pages of 5x5 -> 250 Flattened Features
# 2. Bipartite Synaptic Mesh: 250 Inputs -> 32,000 Weights -> 128 Neurons
# 3. Mathematical Formula for Neuron j: MAC -> Bias -> Shift -> ReLU
# 4. 4x4 Systolic Array Tiling: 32 Passes of 4 Neurons each
# Designed with a dark obsidian background (#090d16) and glowing neon accents.
# ============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_dense1_dark_diagram():
    fig = plt.figure(figsize=(26, 20), dpi=300)
    # Deep obsidian background
    fig.patch.set_facecolor('#090d16')

    gs = fig.add_gridspec(3, 1, height_ratios=[1.35, 0.95, 1.15], hspace=0.22)
    ax_top = fig.add_subplot(gs[0])
    ax_mid = fig.add_subplot(gs[1])
    ax_bot = fig.add_subplot(gs[2])

    for ax in [ax_top, ax_mid, ax_bot]:
        ax.set_facecolor('#090d16')
        ax.set_xlim(0, 36)
        ax.axis('off')

    # =========================================================================
    # BAND 1: THE INPUT UNROLLING & FULLY CONNECTED NETWORK GRAPH
    # =========================================================================
    ax_top.set_ylim(0, 13)

    # Top Master Banner
    banner = patches.FancyBboxPatch((0.5, 11.2), 35.0, 1.5, boxstyle="round,pad=0.1",
                                    facecolor="#111827", edgecolor="#38bdf8", linewidth=1.5)
    ax_top.add_patch(banner)
    ax_top.text(18.0, 12.15, "BLOCK 3: DENSE1 (FULLY CONNECTED) NEURAL NETWORK ARCHITECTURE",
                ha='center', va='center', fontsize=16, fontweight='bold', color="#38bdf8")
    ax_top.text(18.0, 11.55, "From 10 Pooled Pages (5x5) -> Flattened to 250 Features -> Connected to 128 Neurons via 32,000 Weights & 128 Biases",
                ha='center', va='center', fontsize=9.5, color="#e2e8f0")

    # Box 1A: 10 Pages of 5x5 Grid (Conv2 Pool2 Outputs)
    pages_box = patches.FancyBboxPatch((0.5, 0.6), 6.5, 10.2, boxstyle="round,pad=0.1",
                                       facecolor="#111827", edgecolor="#0ea5e9", linewidth=1.5)
    ax_top.add_patch(pages_box)
    ax_top.add_patch(patches.Rectangle((0.5, 9.5), 6.5, 1.3, facecolor="#0284c7"))
    ax_top.text(3.75, 10.15, "CONV2 POOL2 OUTPUT\n10 Pages of 5x5", ha='center', va='center',
                fontsize=8.5, fontweight='bold', color="#ffffff")

    # Draw mini representations of the 10 pages stacked
    page_colors = ["#38bdf8", "#0284c7", "#0369a1", "#075985", "#0c4a6e"]
    for p_i in range(5):
        offset = p_i * 0.18
        p_rect = patches.Rectangle((1.5 + offset, 6.2 - offset), 3.2, 2.5,
                                   facecolor="#0f172a", edgecolor=page_colors[p_i], linewidth=1.2)
        ax_top.add_patch(p_rect)
    ax_top.text(3.5, 7.8, "Page 0..4 (5x5)", ha='center', va='center', fontsize=7.0, color="#38bdf8", fontweight='bold')
    ax_top.text(3.5, 7.0, "...\nPage 5..9 (5x5)", ha='center', va='center', fontsize=7.0, color="#94a3b8")

    ax_top.text(3.75, 5.0, "Each page has:\n5 x 5 = 25 pixels", ha='center', va='center', fontsize=7.5, color="#cbd5e1")
    ax_top.text(3.75, 4.0, "Total:\n10 x 25 = 250 pixels", ha='center', va='center', fontsize=8.0, color="#38bdf8", fontweight='bold')
    ax_top.text(3.75, 2.8, "Flattening unrolls them\ninto 1 long list of\n250 numbers (x0..x249)", ha='center', va='center', fontsize=7.2, color="#94a3b8", style='italic')

    # Arrow from Pages to Input Vector
    ax_top.annotate("", xy=(7.9, 5.5), xytext=(7.1, 5.5),
                    arrowprops=dict(facecolor="#38bdf8", edgecolor="#38bdf8", width=2.5, headwidth=7))
    ax_top.text(7.5, 6.0, "Flatten", ha='center', va='center', fontsize=6.8, color="#38bdf8", fontweight='bold')

    # Box 1B: 250 Input Nodes (Vector X)
    nodes_box = patches.FancyBboxPatch((8.0, 0.6), 5.2, 10.2, boxstyle="round,pad=0.1",
                                       facecolor="#111827", edgecolor="#38bdf8", linewidth=1.5)
    ax_top.add_patch(nodes_box)
    ax_top.add_patch(patches.Rectangle((8.0, 9.5), 5.2, 1.3, facecolor="#0369a1"))
    ax_top.text(10.6, 10.15, "INPUT VECTOR X\n250 Features", ha='center', va='center',
                fontsize=8.5, fontweight='bold', color="#ffffff")

    in_y_coords = [8.5, 7.6, 6.7, 5.8, 3.6, 2.7, 1.8]
    in_names = ["x0", "x1", "x2", "x3", "...", "x248", "x249"]
    in_desc = ["(P0, px0)", "(P0, px1)", "(P0, px2)", "(P0, px3)", "", "(P9, px23)", "(P9, px24)"]
    for iy, inam, idsc in zip(in_y_coords, in_names, in_desc):
        if inam == "...":
            ax_top.text(10.6, 4.7, "...\n[244 more inputs]\n...", ha='center', va='center',
                        fontsize=7.5, color="#64748b", fontweight='bold')
        else:
            circle = patches.Circle((9.2, iy), radius=0.35, facecolor="#0284c7", edgecolor="#38bdf8", linewidth=1.5)
            ax_top.add_patch(circle)
            ax_top.text(9.2, iy, inam, ha='center', va='center', fontsize=6.5, color="#ffffff", fontweight='bold')
            ax_top.text(9.8, iy, idsc, ha='left', va='center', fontsize=6.5, color="#94a3b8", fontfamily='monospace')

    # Box 1C: 128 Neurons (Output Vector Y)
    out_box = patches.FancyBboxPatch((29.5, 0.6), 6.0, 10.2, boxstyle="round,pad=0.1",
                                    facecolor="#111827", edgecolor="#f59e0b", linewidth=1.5)
    ax_top.add_patch(out_box)
    ax_top.add_patch(patches.Rectangle((29.5, 9.5), 6.0, 1.3, facecolor="#b45309"))
    ax_top.text(32.5, 10.15, "128 HIDDEN NEURONS\nActivation Vector Y", ha='center', va='center',
                fontsize=8.5, fontweight='bold', color="#ffffff")

    out_y_coords = [8.5, 7.6, 6.7, 5.8, 3.6, 2.7, 1.8]
    out_names = ["N0", "N1", "N2", "N3", "...", "N126", "N127"]
    out_desc = ["(y0)", "(y1)", "(y2)", "(y3)", "", "(y126)", "(y127)"]
    for ny, onam, odsc in zip(out_y_coords, out_names, out_desc):
        if onam == "...":
            ax_top.text(32.5, 4.7, "...\n[122 more neurons]\n...", ha='center', va='center',
                        fontsize=7.5, color="#64748b", fontweight='bold')
        else:
            circle = patches.Circle((34.3, ny), radius=0.35, facecolor="#d97706", edgecolor="#f59e0b", linewidth=1.5)
            ax_top.add_patch(circle)
            ax_top.text(34.3, ny, onam, ha='center', va='center', fontsize=6.5, color="#ffffff", fontweight='bold')
            ax_top.text(33.6, ny, odsc, ha='right', va='center', fontsize=6.5, color="#fbbf24", fontfamily='monospace')

    # Middle Mesh Box: The 32,000 Synaptic Weight Connections
    mesh_box = patches.FancyBboxPatch((13.7, 0.6), 15.3, 10.2, boxstyle="round,pad=0.1",
                                     facecolor="#0f172a", edgecolor="#475569", linewidth=1.2)
    ax_top.add_patch(mesh_box)
    ax_top.add_patch(patches.Rectangle((13.7, 9.5), 15.3, 1.3, facecolor="#334155"))
    ax_top.text(21.35, 10.15, "SYNAPTIC WEIGHT MATRIX: 250 x 128 = 32,000 TRAINED WEIGHTS",
                ha='center', va='center', fontsize=9.0, fontweight='bold', color="#ffffff")

    # Draw faint neon synaptic wires across the bipartite graph
    for iy in [8.5, 7.6, 6.7, 5.8, 2.7, 1.8]:
        for ny in [8.5, 7.6, 6.7, 5.8, 2.7, 1.8]:
            ax_top.plot([14.0, 28.7], [iy, ny], color="#38bdf8", alpha=0.18, linewidth=0.7)

    # Highlight a few distinct connection wires
    ax_top.plot([14.0, 28.7], [8.5, 8.5], color="#38bdf8", alpha=0.9, linewidth=2.2)
    ax_top.text(21.35, 8.75, "w[0, 0] connects Input x0 to Neuron 0", ha='center', va='center', fontsize=7.2, color="#38bdf8", fontweight='bold')

    ax_top.plot([14.0, 28.7], [8.5, 7.6], color="#f43f5e", alpha=0.9, linewidth=2.0)
    ax_top.text(21.35, 7.85, "w[0, 1] connects Input x0 to Neuron 1", ha='center', va='center', fontsize=7.2, color="#f43f5e", fontweight='bold')

    ax_top.plot([14.0, 28.7], [7.6, 8.5], color="#4ade80", alpha=0.9, linewidth=2.0)
    ax_top.text(21.35, 6.95, "w[1, 0] connects Input x1 to Neuron 0", ha='center', va='center', fontsize=7.2, color="#4ade80", fontweight='bold')

    ax_top.plot([14.0, 28.7], [1.8, 1.8], color="#eab308", alpha=0.9, linewidth=2.2)
    ax_top.text(21.35, 2.1, "w[249, 127] connects Input x249 to Neuron 127", ha='center', va='center', fontsize=7.2, color="#fde047", fontweight='bold')

    # Summary Text in Mesh
    ax_top.text(21.35, 4.8, "EVERY SINGLE ONE OF THE 250 INPUTS CONNECTS TO ALL 128 NEURONS!",
                ha='center', va='center', fontsize=8.5, fontweight='bold', color="#ffffff")
    ax_top.text(21.35, 4.0, "• 250 inputs x 128 neurons = 32,000 independent synaptic weights (Sw3 = 157.35, Q8.8)",
                ha='center', va='center', fontsize=7.8, color="#cbd5e1")
    ax_top.text(21.35, 3.2, "• 128 independent neuron bias constants = 32,128 parameters in Dense1",
                ha='center', va='center', fontsize=7.8, color="#94a3b8", style='italic')

    # =========================================================================
    # BAND 2: MATHEMATICAL FORMULA & MATRIX MULTIPLICATION
    # =========================================================================
    ax_mid.set_ylim(0, 10)

    sec2_hdr = patches.FancyBboxPatch((0.5, 8.8), 35.0, 0.7, boxstyle="round,pad=0.08",
                                     facecolor="#111827", edgecolor="#475569")
    ax_mid.add_patch(sec2_hdr)
    ax_mid.text(1.2, 9.15, "PHASE 2: EXACT MATHEMATICS OF DENSE1 (MATRIX MULTIPLICATION & NEURON FORMULA)",
                ha='left', va='center', fontsize=10.5, fontweight='bold', color="#ffffff")
    ax_mid.text(34.8, 9.15, "Y = ReLU( (X * W + b) >> 8 )  |  [1 x 250] * [250 x 128] = [1 x 128]",
                ha='right', va='center', fontsize=8.5, color="#38bdf8")

    # Math Card Left
    m_card = patches.FancyBboxPatch((0.5, 0.5), 17.0, 7.8, boxstyle="round,pad=0.1",
                                   facecolor="#111827", edgecolor="#0ea5e9", linewidth=1.2)
    ax_mid.add_patch(m_card)
    ax_mid.add_patch(patches.Rectangle((0.5, 7.0), 17.0, 1.3, facecolor="#0284c7"))
    ax_mid.text(9.0, 7.65, "MATRIX MULTIPLICATION BREAKDOWN", ha='center', va='center',
                fontsize=9.0, fontweight='bold', color="#ffffff")

    ax_mid.text(1.2, 6.2, "Matrix Equation:  Y = X * W + b", fontsize=8.5, fontweight='bold', color="#38bdf8", fontfamily='monospace')
    ax_mid.text(1.2, 5.2, "• Input Matrix X:  Shape [1 x 250]  (1 image sample, 250 features)", fontsize=7.5, color="#e2e8f0")
    ax_mid.text(1.2, 4.3, "• Weight Matrix W: Shape [250 x 128] (250 rows of inputs, 128 cols of neurons)", fontsize=7.5, color="#4ade80")
    ax_mid.text(1.2, 3.4, "• Bias Vector b:   Shape [1 x 128]  (1 bias offset per neuron)", fontsize=7.5, color="#fbbf24")
    ax_mid.text(1.2, 2.5, "• Output Matrix Y: Shape [1 x 128]  (128 final activated numbers)", fontsize=7.5, color="#c084fc", fontweight='bold')
    ax_mid.text(1.2, 1.4, "Inner dimension (250) cancels out, leaving exactly 128 outputs!", fontsize=7.5, color="#38bdf8", style='italic')

    # Math Card Right
    n_card = patches.FancyBboxPatch((18.5, 0.5), 17.0, 7.8, boxstyle="round,pad=0.1",
                                   facecolor="#111827", edgecolor="#a855f7", linewidth=1.2)
    ax_mid.add_patch(n_card)
    ax_mid.add_patch(patches.Rectangle((18.5, 7.0), 17.0, 1.3, facecolor="#7e22ce"))
    ax_mid.text(27.0, 7.65, "MATHEMATICAL FORMULA FOR NEURON j (j = 0 to 127)", ha='center', va='center',
                fontsize=9.0, fontweight='bold', color="#ffffff")

    ax_mid.text(19.2, 6.0, "1. Multiply-Accumulate (MAC inside PE):", fontsize=7.5, fontweight='bold', color="#ffffff")
    ax_mid.text(19.5, 5.1, "cout_j = sum_{i=0}^{249} ( x_i * w[i, j] )", fontsize=8.0, color="#c084fc", fontweight='bold', fontfamily='monospace')
    ax_mid.text(19.5, 4.3, "   -> Adds 250 multiplication terms together into 32-bit sum", fontsize=7.0, color="#94a3b8")

    ax_mid.text(19.2, 3.4, "2. Bias Addition & Fixed-Point Scaling:", fontsize=7.5, fontweight='bold', color="#ffffff")
    ax_mid.text(19.5, 2.7, "val_j = (cout_j + bias_j) >> 8   (shifts right by 8 bits)", fontsize=7.5, color="#38bdf8", fontfamily='monospace')

    ax_mid.text(19.2, 1.8, "3. ReLU Non-Linear Activation:", fontsize=7.5, fontweight='bold', color="#ffffff")
    ax_mid.text(19.5, 1.1, "y_j = max(0, val_j)   -> 16-bit final activation for Neuron j", fontsize=7.5, color="#4ade80", fontweight='bold', fontfamily='monospace')

    # =========================================================================
    # BAND 3: 4x4 SYSTOLIC ARRAY TILING (32 SEQUENTIAL PASSES)
    # =========================================================================
    ax_bot.set_ylim(0, 11)

    sec3_hdr = patches.FancyBboxPatch((0.5, 9.8), 35.0, 0.7, boxstyle="round,pad=0.08",
                                     facecolor="#111827", edgecolor="#475569")
    ax_bot.add_patch(sec3_hdr)
    ax_bot.text(1.2, 10.15, "PHASE 3: PHYSICAL HARDWARE EXECUTION ON 4x4 SYSTOLIC ARRAY (32 SEQUENTIAL PASSES)",
                ha='left', va='center', fontsize=10.5, fontweight='bold', color="#ffffff")
    ax_bot.text(34.8, 10.15, "128 Neurons / 4 Columns = 32 Passes | Each Pass runs for 250 Clock Cycles of MAC Accumulation",
                ha='right', va='center', fontsize=8.5, color="#38bdf8")

    passes_info = [
        {"pass": "PASS 1 (Cycles 1..250)", "col0": "Neuron 0", "col1": "Neuron 1", "col2": "Neuron 2", "col3": "Neuron 3", "x": 0.5, "b": "#0ea5e9", "hdr": "#0284c7"},
        {"pass": "PASS 2 (Cycles 251..500)", "col0": "Neuron 4", "col1": "Neuron 5", "col2": "Neuron 6", "col3": "Neuron 7", "x": 9.2, "b": "#10b981", "hdr": "#059669"},
        {"pass": "PASS 3 (Cycles 501..750)", "col0": "Neuron 8", "col1": "Neuron 9", "col2": "Neuron 10", "col3": "Neuron 11", "x": 17.9, "b": "#f59e0b", "hdr": "#d97706"},
        {"pass": "PASS 32 (Final Pass)", "col0": "Neuron 124", "col1": "Neuron 125", "col2": "Neuron 126", "col3": "Neuron 127", "x": 26.6, "b": "#a855f7", "hdr": "#7e22ce"}
    ]

    for p in passes_info:
        p_card = patches.FancyBboxPatch((p["x"], 1.0), 8.3, 8.2, boxstyle="round,pad=0.1",
                                       facecolor="#111827", edgecolor=p["b"], linewidth=1.5)
        ax_bot.add_patch(p_card)
        ax_bot.add_patch(patches.Rectangle((p["x"], 7.8), 8.3, 1.4, facecolor=p["hdr"]))
        ax_bot.text(p["x"] + 4.15, 8.5, p["pass"], ha='center', va='center',
                    fontsize=8.5, fontweight='bold', color="#ffffff")

        ax_bot.text(p["x"] + 0.4, 7.1, "Hardware Column Assignments:", fontsize=7.2, fontweight='bold', color="#ffffff")
        ax_bot.text(p["x"] + 0.4, 6.4, f"• Col 0 (b_in_0): {p['col0']}", fontsize=7.0, color="#38bdf8", fontfamily='monospace')
        ax_bot.text(p["x"] + 0.4, 5.7, f"• Col 1 (b_in_1): {p['col1']}", fontsize=7.0, color="#38bdf8", fontfamily='monospace')
        ax_bot.text(p["x"] + 0.4, 5.0, f"• Col 2 (b_in_2): {p['col2']}", fontsize=7.0, color="#38bdf8", fontfamily='monospace')
        ax_bot.text(p["x"] + 0.4, 4.3, f"• Col 3 (b_in_3): {p['col3']}", fontsize=7.0, color="#38bdf8", fontfamily='monospace')

        ax_bot.text(p["x"] + 0.4, 3.2, "Row 0 Input (a_in_0):", fontsize=7.2, fontweight='bold', color="#ffffff")
        ax_bot.text(p["x"] + 0.4, 2.5, "Streams all 250 inputs\nx0, x1, x2, ..., x249", fontsize=6.8, color="#cbd5e1")

        ax_bot.text(p["x"] + 0.4, 1.5, f"Produces 4 outputs:\ncout for {p['col0']}..{p['col3']}", fontsize=6.8, color="#4ade80", fontweight='bold')

    ax_bot.text(26.25, 5.0, "...\n...\n...", ha='center', va='center', fontsize=12, fontweight='bold', color="#64748b")

    ax_bot.text(18.0, 0.35, "SUMMARY: The 4x4 array takes 32 sequential passes to compute all 128 neurons. At 100 MHz, Dense1 completes in just ~80 microseconds!",
                ha='center', va='center', fontsize=8.5, fontweight='bold', color="#38bdf8")

    output_path = os.path.join(OUTPUT_DIR, "dense1_250_to_128_dark_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Successfully generated Dark Dense1 diagram at: {output_path}")

if __name__ == "__main__":
    generate_dense1_dark_diagram()
