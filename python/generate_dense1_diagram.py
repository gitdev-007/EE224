# ============================================================================
# EE 224 Digital Systems: Dense1 Layer Architecture Diagram
# Shows:
# 1. Fully-Connected Bipartite Graph: 250 Inputs -> 32,000 Weights -> 128 Neurons
# 2. Exact Matrix Multiplication: [1 x 250] * [250 x 128] = [1 x 128]
# 3. Hardware Mapping onto 4x4 Systolic Array: 32 Passes of 4 Neurons each
# ============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_dense1_diagram():
    fig = plt.figure(figsize=(26, 19), dpi=300)
    fig.patch.set_facecolor('#ffffff')

    # Grid layout: 3 main vertical bands
    # Band 1: Title Banner + Fully Connected Neural Network Diagram (250 -> 128)
    # Band 2: Exact Mathematical Matrix Multiplication Breakdown
    # Band 3: 4x4 Systolic Array Tiling (32 Sequential Passes of 4 Columns)
    gs = fig.add_gridspec(3, 1, height_ratios=[1.25, 0.95, 1.15], hspace=0.22)
    ax_top = fig.add_subplot(gs[0])
    ax_mid = fig.add_subplot(gs[1])
    ax_bot = fig.add_subplot(gs[2])

    for ax in [ax_top, ax_mid, ax_bot]:
        ax.set_xlim(0, 36)
        ax.axis('off')

    # =========================================================================
    # BAND 1: THE FULLY CONNECTED NEURAL NETWORK GRAPH (250 -> 32,000 W -> 128)
    # =========================================================================
    ax_top.set_ylim(0, 12)

    # Master Banner
    banner = patches.FancyBboxPatch((0.5, 10.3), 35.0, 1.5, boxstyle="round,pad=0.1",
                                    facecolor="#0f172a", edgecolor="none")
    ax_top.add_patch(banner)
    ax_top.text(18.0, 11.25, "BLOCK 3: DENSE1 (FULLY CONNECTED) NEURAL NETWORK ARCHITECTURE",
                ha='center', va='center', fontsize=16, fontweight='bold', color="#38bdf8")
    ax_top.text(18.0, 10.65, "Connecting 250 Conv2 Pooled Features to 128 Hidden Neurons via 32,000 Trained Synaptic Weights (W3) & 128 Biases (b3)",
                ha='center', va='center', fontsize=9.5, color="#cbd5e1")

    # Left Box: 250 Input Features (from Conv2 Pool2)
    in_box = patches.FancyBboxPatch((0.5, 0.8), 7.8, 9.2, boxstyle="round,pad=0.1",
                                   facecolor="#eff6ff", edgecolor="#2563eb", linewidth=1.5)
    ax_top.add_patch(in_box)
    ax_top.add_patch(patches.Rectangle((0.5, 8.7), 7.8, 1.3, facecolor="#1d4ed8"))
    ax_top.text(4.4, 9.35, "INPUT VECTOR X\n250 Flattened Features", ha='center', va='center',
                fontsize=9.0, fontweight='bold', color="#ffffff")

    ax_top.text(4.4, 8.2, "From 10 Pages of 5x5:\n10 x 25 = 250 Pixels", ha='center', va='center',
                fontsize=7.5, color="#1e40af", fontweight='bold')

    # Draw input nodes (represented vertically)
    input_nodes_y = [7.3, 6.4, 5.5, 4.6, 2.7, 1.8]
    input_labels = ["x0 (Page 0, px 0)", "x1 (Page 0, px 1)", "x2 (Page 0, px 2)", "x3 (Page 0, px 3)", "...", "x249 (Page 9, px 24)"]
    for iy, ilab in zip(input_nodes_y, input_labels):
        if ilab == "...":
            ax_top.text(4.4, iy + 0.45, "...\n[244 more inputs]\n...", ha='center', va='center',
                        fontsize=7.5, color="#64748b", fontweight='bold')
        else:
            circle = patches.Circle((1.5, iy), radius=0.35, facecolor="#3b82f6", edgecolor="#1d4ed8", linewidth=1.5)
            ax_top.add_patch(circle)
            ax_top.text(1.5, iy, "x", ha='center', va='center', fontsize=7.0, color="#ffffff", fontweight='bold')
            ax_top.text(2.2, iy, ilab, ha='left', va='center', fontsize=7.0, color="#0f172a", fontfamily='monospace')

    # Right Box: 128 Hidden Neurons
    out_box = patches.FancyBboxPatch((27.7, 0.8), 7.8, 9.2, boxstyle="round,pad=0.1",
                                    facecolor="#fefce8", edgecolor="#ca8a04", linewidth=1.5)
    ax_top.add_patch(out_box)
    ax_top.add_patch(patches.Rectangle((27.7, 8.7), 7.8, 1.3, facecolor="#a16207"))
    ax_top.text(31.6, 9.35, "128 HIDDEN NEURONS\n(Dense1 Activation Vector Y)", ha='center', va='center',
                fontsize=9.0, fontweight='bold', color="#ffffff")

    ax_top.text(31.6, 8.2, "Each Neuron computes:\nReLU( sum(x_i * w_i) + bias )", ha='center', va='center',
                fontsize=7.5, color="#854d0e", fontweight='bold')

    # Draw neuron nodes
    neuron_nodes_y = [7.3, 6.4, 5.5, 4.6, 2.7, 1.8]
    neuron_labels = ["Neuron 0 (y0)", "Neuron 1 (y1)", "Neuron 2 (y2)", "Neuron 3 (y3)", "...", "Neuron 127 (y127)"]
    for ny, nlab in zip(neuron_nodes_y, neuron_labels):
        if nlab == "...":
            ax_top.text(31.6, ny + 0.45, "...\n[122 more neurons]\n...", ha='center', va='center',
                        fontsize=7.5, color="#64748b", fontweight='bold')
        else:
            circle = patches.Circle((33.9, ny), radius=0.35, facecolor="#eab308", edgecolor="#a16207", linewidth=1.5)
            ax_top.add_patch(circle)
            ax_top.text(33.9, ny, "N", ha='center', va='center', fontsize=7.0, color="#ffffff", fontweight='bold')
            ax_top.text(33.2, ny, nlab, ha='right', va='center', fontsize=7.0, color="#0f172a", fontfamily='monospace')

    # Middle Cloud: The 32,000 Synaptic Weight Connections (Bipartite Mesh)
    mesh_box = patches.FancyBboxPatch((9.0, 0.8), 18.0, 9.2, boxstyle="round,pad=0.1",
                                     facecolor="#fafaf9", edgecolor="#cbd5e1", linewidth=1.2)
    ax_top.add_patch(mesh_box)
    ax_top.add_patch(patches.Rectangle((9.0, 8.7), 18.0, 1.3, facecolor="#475569"))
    ax_top.text(18.0, 9.35, "SYNAPTIC WEIGHT MATRIX W: 250 x 128 = 32,000 TRAINED WEIGHTS",
                ha='center', va='center', fontsize=9.5, fontweight='bold', color="#ffffff")

    # Draw lines connecting input nodes to neurons to illustrate full connectivity
    np.random.seed(42)
    for iy in [7.3, 6.4, 5.5, 4.6, 1.8]:
        for ny in [7.3, 6.4, 5.5, 4.6, 1.8]:
            ax_top.plot([9.3, 26.7], [iy, ny], color="#94a3b8", alpha=0.35, linewidth=0.8)

    # Highlight a few prominent connection lines
    ax_top.plot([9.3, 26.7], [7.3, 7.3], color="#2563eb", alpha=0.8, linewidth=2.0)
    ax_top.text(18.0, 7.55, "w[0, 0] connects Input x0 to Neuron 0", ha='center', va='center', fontsize=7.0, color="#1e40af", fontweight='bold')

    ax_top.plot([9.3, 26.7], [7.3, 6.4], color="#e11d48", alpha=0.8, linewidth=1.8)
    ax_top.text(18.0, 6.65, "w[0, 1] connects Input x0 to Neuron 1", ha='center', va='center', fontsize=7.0, color="#be123c", fontweight='bold')

    ax_top.plot([9.3, 26.7], [1.8, 1.8], color="#059669", alpha=0.8, linewidth=2.0)
    ax_top.text(18.0, 2.05, "w[249, 127] connects Input x249 to Neuron 127", ha='center', va='center', fontsize=7.0, color="#047857", fontweight='bold')

    # Summary callout inside mesh box
    ax_top.text(18.0, 4.5, "EVERY SINGLE ONE OF THE 250 INPUTS CONNECTS TO ALL 128 NEURONS!",
                ha='center', va='center', fontsize=9.0, fontweight='bold', color="#0f172a")
    ax_top.text(18.0, 3.8, "250 inputs x 128 neurons = 32,000 independent synaptic weights (Sw3 = 157.35, Q8.8)",
                ha='center', va='center', fontsize=8.0, color="#475569")
    ax_top.text(18.0, 3.2, "+ 128 independent neuron bias constants = 32,128 parameters in Dense1",
                ha='center', va='center', fontsize=8.0, color="#475569", style='italic')

    # =========================================================================
    # BAND 2: THE MATHEMATICAL MATRIX MULTIPLICATION & NEURON FORMULA
    # =========================================================================
    ax_mid.set_ylim(0, 10)

    sec2_hdr = patches.FancyBboxPatch((0.5, 8.8), 35.0, 0.7, boxstyle="round,pad=0.08",
                                     facecolor="#1e293b", edgecolor="#334155")
    ax_mid.add_patch(sec2_hdr)
    ax_mid.text(1.2, 9.15, "PHASE 2: EXACT MATHEMATICS OF DENSE1 (MATRIX MULTIPLICATION & RELU ACTIVATION)",
                ha='left', va='center', fontsize=10.5, fontweight='bold', color="#f8fafc")
    ax_mid.text(34.8, 9.15, "Y = ReLU( (X * W + b) >> 8 )  |  [1 x 250] * [250 x 128] = [1 x 128]",
                ha='right', va='center', fontsize=8.5, color="#38bdf8")

    # Math Card Left: Matrix Dimensions
    m_card = patches.FancyBboxPatch((0.5, 0.5), 17.0, 7.8, boxstyle="round,pad=0.1",
                                   facecolor="#f8fafc", edgecolor="#64748b", linewidth=1.2)
    ax_mid.add_patch(m_card)
    ax_mid.add_patch(patches.Rectangle((0.5, 7.0), 17.0, 1.3, facecolor="#334155"))
    ax_mid.text(9.0, 7.65, "MATRIX MULTIPLICATION DIMENSIONS", ha='center', va='center',
                fontsize=9.0, fontweight='bold', color="#ffffff")

    ax_mid.text(1.2, 6.2, "Matrix Equation:  Y = X * W + b", fontsize=8.5, fontweight='bold', color="#0f172a", fontfamily='monospace')
    ax_mid.text(1.2, 5.2, "• Input Matrix X:  Shape [1 x 250]  (1 image sample, 250 features)", fontsize=7.5, color="#1e40af")
    ax_mid.text(1.2, 4.3, "• Weight Matrix W: Shape [250 x 128] (250 rows of inputs, 128 cols of neurons)", fontsize=7.5, color="#15803d")
    ax_mid.text(1.2, 3.4, "• Bias Vector b:   Shape [1 x 128]  (1 bias offset per neuron)", fontsize=7.5, color="#b45309")
    ax_mid.text(1.2, 2.5, "• Output Matrix Y: Shape [1 x 128]  (128 final activated numbers)", fontsize=7.5, color="#7e22ce", fontweight='bold')
    ax_mid.text(1.2, 1.4, "Notice: Inner dimension (250) cancels out, leaving [1 x 128]!", fontsize=7.5, color="#047857", style='italic')

    # Math Card Right: Single Neuron Formula
    n_card = patches.FancyBboxPatch((18.5, 0.5), 17.0, 7.8, boxstyle="round,pad=0.1",
                                   facecolor="#fdf4ff", edgecolor="#c084fc", linewidth=1.2)
    ax_mid.add_patch(n_card)
    ax_mid.add_patch(patches.Rectangle((18.5, 7.0), 17.0, 1.3, facecolor="#7e22ce"))
    ax_mid.text(27.0, 7.65, "MATHEMATICAL FORMULA FOR NEURON j (j = 0 to 127)", ha='center', va='center',
                fontsize=9.0, fontweight='bold', color="#ffffff")

    ax_mid.text(19.2, 6.0, "1. Multiply-Accumulate (MAC inside Systolic Array):", fontsize=7.5, fontweight='bold', color="#0f172a")
    ax_mid.text(19.5, 5.1, "cout_j = sum_{i=0}^{249} ( x_i * w[i, j] )", fontsize=8.0, color="#7e22ce", fontweight='bold', fontfamily='monospace')
    ax_mid.text(19.5, 4.3, "   -> Adds 250 multiplication terms together into 32-bit sum", fontsize=7.0, color="#475569")

    ax_mid.text(19.2, 3.4, "2. Bias Addition & Fixed-Point Scaling:", fontsize=7.5, fontweight='bold', color="#0f172a")
    ax_mid.text(19.5, 2.7, "val_j = (cout_j + bias_j) >> 8   (shifts right by 8 bits)", fontsize=7.5, color="#1e40af", fontfamily='monospace')

    ax_mid.text(19.2, 1.8, "3. ReLU Non-Linear Activation:", fontsize=7.5, fontweight='bold', color="#0f172a")
    ax_mid.text(19.5, 1.1, "y_j = max(0, val_j)   -> 16-bit final activation for Neuron j", fontsize=7.5, color="#15803d", fontweight='bold', fontfamily='monospace')

    # =========================================================================
    # BAND 3: 4x4 SYSTOLIC ARRAY TILING (32 SEQUENTIAL PASSES)
    # =========================================================================
    ax_bot.set_ylim(0, 11)

    sec3_hdr = patches.FancyBboxPatch((0.5, 9.8), 35.0, 0.7, boxstyle="round,pad=0.08",
                                     facecolor="#1e1b4b", edgecolor="#3730a3")
    ax_bot.add_patch(sec3_hdr)
    ax_bot.text(1.2, 10.15, "PHASE 3: PHYSICAL HARDWARE EXECUTION ON 4x4 SYSTOLIC ARRAY (32 SEQUENTIAL PASSES)",
                ha='left', va='center', fontsize=10.5, fontweight='bold', color="#e0e7ff")
    ax_bot.text(34.8, 10.15, "128 Neurons / 4 Columns = 32 Passes | Each Pass runs for 250 Clock Cycles of MAC Accumulation",
                ha='right', va='center', fontsize=8.5, color="#a5b4fc")

    passes_info = [
        {"pass": "PASS 1 (Cycles 1..250)", "col0": "Neuron 0", "col1": "Neuron 1", "col2": "Neuron 2", "col3": "Neuron 3", "x": 0.5, "c": "#eff6ff", "b": "#2563eb"},
        {"pass": "PASS 2 (Cycles 251..500)", "col0": "Neuron 4", "col1": "Neuron 5", "col2": "Neuron 6", "col3": "Neuron 7", "x": 9.2, "c": "#f0fdf4", "b": "#16a34a"},
        {"pass": "PASS 3 (Cycles 501..750)", "col0": "Neuron 8", "col1": "Neuron 9", "col2": "Neuron 10", "col3": "Neuron 11", "x": 17.9, "c": "#fffbeb", "b": "#d97706"},
        {"pass": "PASS 32 (Final Pass)", "col0": "Neuron 124", "col1": "Neuron 125", "col2": "Neuron 126", "col3": "Neuron 127", "x": 26.6, "c": "#faf5ff", "b": "#9333ea"}
    ]

    for p in passes_info:
        p_card = patches.FancyBboxPatch((p["x"], 1.0), 8.3, 8.2, boxstyle="round,pad=0.1",
                                       facecolor=p["c"], edgecolor=p["b"], linewidth=1.5)
        ax_bot.add_patch(p_card)
        ax_bot.add_patch(patches.Rectangle((p["x"], 7.8), 8.3, 1.4, facecolor=p["b"]))
        ax_bot.text(p["x"] + 4.15, 8.5, p["pass"], ha='center', va='center',
                    fontsize=8.5, fontweight='bold', color="#ffffff")

        ax_bot.text(p["x"] + 0.4, 7.1, "Hardware Column Assignments:", fontsize=7.2, fontweight='bold', color="#0f172a")
        ax_bot.text(p["x"] + 0.4, 6.4, f"• Col 0 (b_in_0): {p['col0']}", fontsize=7.0, color="#1e293b", fontfamily='monospace')
        ax_bot.text(p["x"] + 0.4, 5.7, f"• Col 1 (b_in_1): {p['col1']}", fontsize=7.0, color="#1e293b", fontfamily='monospace')
        ax_bot.text(p["x"] + 0.4, 5.0, f"• Col 2 (b_in_2): {p['col2']}", fontsize=7.0, color="#1e293b", fontfamily='monospace')
        ax_bot.text(p["x"] + 0.4, 4.3, f"• Col 3 (b_in_3): {p['col3']}", fontsize=7.0, color="#1e293b", fontfamily='monospace')

        ax_bot.text(p["x"] + 0.4, 3.2, "Row 0 Input (a_in_0):", fontsize=7.2, fontweight='bold', color="#0f172a")
        ax_bot.text(p["x"] + 0.4, 2.5, "Streams all 250 inputs\nx0, x1, x2, ..., x249", fontsize=6.8, color="#334155")

        ax_bot.text(p["x"] + 0.4, 1.5, f"Produces 4 outputs:\ncout for {p['col0']}..{p['col3']}", fontsize=6.8, color="#15803d", fontweight='bold')

    # Connecting dots between Pass 3 and Pass 32
    ax_bot.text(26.25, 5.0, "...\n...\n...", ha='center', va='center', fontsize=12, fontweight='bold', color="#64748b")

    # Bottom summary
    ax_bot.text(18.0, 0.35, "SUMMARY: The 4x4 array takes 32 sequential passes to compute all 128 neurons. At 100 MHz, Dense1 completes in just ~80 microseconds!",
                ha='center', va='center', fontsize=8.5, fontweight='bold', color="#1e1b4b")

    output_path = os.path.join(OUTPUT_DIR, "dense1_250_to_128_architecture_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Successfully generated Dense1 diagram at: {output_path}")

if __name__ == "__main__":
    generate_dense1_diagram()
