# ============================================================================
# EE 224 Digital Systems: The 128-Neuron Dense Neural Network & Single Neuron Anatomy
# (Dark Background Edition: High-Contrast Obsidian & Glowing Neon Accents)
# Shows:
# 1. Complete Neural Network Graph: 250 Inputs -> 32,000 Synapses -> 128 Neurons
# 2. Detailed Anatomical Zoom-In of a Single Neuron (Dendrites, Weights, Sum, Bias, ReLU, Axon)
# 3. Comprehensive Labels & Definitions for every single component
# ============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_diagram():
    fig = plt.figure(figsize=(26, 20), dpi=300)
    fig.patch.set_facecolor('#090d16')

    # Two main horizontal panels:
    # Panel 1 (Top, height ratio 1.15): The Full 128-Neuron Network Graph
    # Panel 2 (Bottom, height ratio 1.15): High-Detail Zoom-In Anatomy of Single Neuron j
    gs = fig.add_gridspec(2, 1, height_ratios=[1.15, 1.15], hspace=0.18)
    ax_net = fig.add_subplot(gs[0])
    ax_neu = fig.add_subplot(gs[1])

    for ax in [ax_net, ax_neu]:
        ax.set_facecolor('#090d16')
        ax.set_xlim(0, 36)
        ax.axis('off')

    # =========================================================================
    # PANEL 1: THE FULL 128-NEURON DENSE NEURAL NETWORK GRAPH
    # =========================================================================
    ax_net.set_ylim(0, 12)

    # Header Banner
    banner1 = patches.FancyBboxPatch((0.5, 10.3), 35.0, 1.4, boxstyle="round,pad=0.1",
                                     facecolor="#111827", edgecolor="#38bdf8", linewidth=1.5)
    ax_net.add_patch(banner1)
    ax_net.text(18.0, 11.2, "PART 1: THE COMPLETE 128-NEURON FULLY CONNECTED NEURAL NETWORK",
                ha='center', va='center', fontsize=15, fontweight='bold', color="#38bdf8")
    ax_net.text(18.0, 10.6, "250 Input Nodes (x0..x249) fully mesh into 128 Neurons (N0..N127) through 32,000 Synaptic Weights (W) and 128 Biases (b)",
                ha='center', va='center', fontsize=9.0, color="#cbd5e1")

    # Left: Input Layer (250 Nodes)
    in_box = patches.FancyBboxPatch((0.5, 0.5), 7.5, 9.3, boxstyle="round,pad=0.1",
                                   facecolor="#111827", edgecolor="#0ea5e9", linewidth=1.5)
    ax_net.add_patch(in_box)
    ax_net.add_patch(patches.Rectangle((0.5, 8.6), 7.5, 1.2, facecolor="#0284c7"))
    ax_net.text(4.25, 9.2, "INPUT LAYER\n250 Feature Nodes (X)", ha='center', va='center',
                fontsize=8.5, fontweight='bold', color="#ffffff")

    ax_net.text(4.25, 8.1, "Features from Conv2 Pool2:\n10 pages x 25 = 250 values", ha='center', va='center',
                fontsize=7.2, color="#38bdf8", fontweight='bold')

    in_y = [7.2, 6.2, 5.2, 4.2, 2.3, 1.3]
    in_lbl = ["x0", "x1", "x2", "x3", "x248", "x249"]
    in_det = ["(Page 0, pixel 0)", "(Page 0, pixel 1)", "(Page 0, pixel 2)", "(Page 0, pixel 3)", "(Page 9, pixel 23)", "(Page 9, pixel 24)"]
    for y, l, d in zip(in_y, in_lbl, in_det):
        circle = patches.Circle((1.5, y), radius=0.38, facecolor="#0284c7", edgecolor="#38bdf8", linewidth=1.5)
        ax_net.add_patch(circle)
        ax_net.text(1.5, y, l, ha='center', va='center', fontsize=7.0, color="#ffffff", fontweight='bold')
        ax_net.text(2.1, y, d, ha='left', va='center', fontsize=6.5, color="#94a3b8", fontfamily='monospace')
    ax_net.text(4.25, 3.25, "...\n[244 more input nodes]\n...", ha='center', va='center', fontsize=7.5, color="#64748b", fontweight='bold')

    # Right: Hidden Layer (128 Neurons)
    out_box = patches.FancyBboxPatch((28.0, 0.5), 7.5, 9.3, boxstyle="round,pad=0.1",
                                    facecolor="#111827", edgecolor="#f59e0b", linewidth=1.5)
    ax_net.add_patch(out_box)
    ax_net.add_patch(patches.Rectangle((28.0, 8.6), 7.5, 1.2, facecolor="#b45309"))
    ax_net.text(31.75, 9.2, "HIDDEN LAYER\n128 Neurons (Y)", ha='center', va='center',
                fontsize=8.5, fontweight='bold', color="#ffffff")

    ax_net.text(31.75, 8.1, "Each Neuron evaluates:\nReLU( sum(x_i * w_i) + bias )", ha='center', va='center',
                fontsize=7.2, color="#fbbf24", fontweight='bold')

    out_y = [7.2, 6.2, 5.2, 4.2, 2.3, 1.3]
    out_lbl = ["N0", "N1", "N2", "N3", "N126", "N127"]
    out_det = ["Output y0", "Output y1", "Output y2", "Output y3", "Output y126", "Output y127"]
    for y, l, d in zip(out_y, out_lbl, out_det):
        circle = patches.Circle((34.2, y), radius=0.38, facecolor="#d97706", edgecolor="#f59e0b", linewidth=1.5)
        ax_net.add_patch(circle)
        ax_net.text(34.2, y, l, ha='center', va='center', fontsize=7.0, color="#ffffff", fontweight='bold')
        ax_net.text(33.6, y, d, ha='right', va='center', fontsize=6.5, color="#fbbf24", fontfamily='monospace')
    ax_net.text(31.75, 3.25, "...\n[122 more neurons]\n...", ha='center', va='center', fontsize=7.5, color="#64748b", fontweight='bold')

    # Center: Synaptic Weight Bipartite Mesh
    mesh_box = patches.FancyBboxPatch((8.5, 0.5), 19.0, 9.3, boxstyle="round,pad=0.1",
                                     facecolor="#0f172a", edgecolor="#475569", linewidth=1.2)
    ax_net.add_patch(mesh_box)
    ax_net.add_patch(patches.Rectangle((8.5, 8.6), 19.0, 1.2, facecolor="#334155"))
    ax_net.text(18.0, 9.2, "32,000 SYNAPTIC CONNECTIONS (FULLY CONNECTED BIPARTITE MESH)",
                ha='center', va='center', fontsize=9.0, fontweight='bold', color="#ffffff")

    # Draw faint neon connection lines
    for iy in [7.2, 6.2, 5.2, 4.2, 1.3]:
        for oy in [7.2, 6.2, 5.2, 4.2, 1.3]:
            ax_net.plot([8.8, 27.7], [iy, oy], color="#38bdf8", alpha=0.15, linewidth=0.6)

    # Highlight a few distinct connection lines
    ax_net.plot([8.8, 27.7], [7.2, 7.2], color="#38bdf8", alpha=0.9, linewidth=2.2)
    ax_net.text(18.0, 7.45, "Synapse w[0, 0] (Weight connecting x0 to Neuron 0)", ha='center', va='center',
                fontsize=7.2, color="#38bdf8", fontweight='bold')

    ax_net.plot([8.8, 27.7], [7.2, 6.2], color="#f43f5e", alpha=0.9, linewidth=2.0)
    ax_net.text(18.0, 6.55, "Synapse w[0, 1] (Weight connecting x0 to Neuron 1)", ha='center', va='center',
                fontsize=7.2, color="#f43f5e", fontweight='bold')

    ax_net.plot([8.8, 27.7], [6.2, 7.2], color="#4ade80", alpha=0.9, linewidth=2.0)
    ax_net.text(18.0, 5.65, "Synapse w[1, 0] (Weight connecting x1 to Neuron 0)", ha='center', va='center',
                fontsize=7.2, color="#4ade80", fontweight='bold')

    ax_net.plot([8.8, 27.7], [1.3, 1.3], color="#eab308", alpha=0.9, linewidth=2.2)
    ax_net.text(18.0, 1.55, "Synapse w[249, 127] (Weight connecting x249 to Neuron 127)", ha='center', va='center',
                fontsize=7.2, color="#fde047", fontweight='bold')

    # Explanatory text in center
    ax_net.text(18.0, 4.2, "WHY IS IT CALLED 'FULLY CONNECTED'?", ha='center', va='center', fontsize=8.5, fontweight='bold', color="#ffffff")
    ax_net.text(18.0, 3.4, "Because NOT A SINGLE INPUT IS IGNORED by any neuron!\nEvery single neuron looks at all 250 inputs simultaneously.",
                ha='center', va='center', fontsize=7.5, color="#cbd5e1")
    ax_net.text(18.0, 2.4, "Total connections: 250 inputs x 128 neurons = 32,000 weights (plus 128 biases) = 32,128 parameters",
                ha='center', va='center', fontsize=7.2, color="#94a3b8", style='italic')

    # =========================================================================
    # PANEL 2: HIGH-DETAIL ANATOMICAL ZOOM-IN OF A SINGLE NEURON (NEURON j)
    # =========================================================================
    ax_neu.set_ylim(0, 12)

    banner2 = patches.FancyBboxPatch((0.5, 10.3), 35.0, 1.4, boxstyle="round,pad=0.1",
                                     facecolor="#111827", edgecolor="#a855f7", linewidth=1.5)
    ax_neu.add_patch(banner2)
    ax_neu.text(18.0, 11.2, "PART 2: INSIDE ONE SINGLE NEURON (THE ANATOMY OF NEURON j)",
                ha='center', va='center', fontsize=15, fontweight='bold', color="#c084fc")
    ax_neu.text(18.0, 10.6, "How 250 Inputs are weighted, summed with Bias, scaled, and non-linearly fired through ReLU to produce Output y_j",
                ha='center', va='center', fontsize=9.0, color="#cbd5e1")

    # Section A: 250 Inputs (Dendrites) on Left
    ax_neu.text(3.5, 9.4, "1. INCOMING DENDRITES\n(250 Input Signals)", ha='center', va='center',
                fontsize=8.5, fontweight='bold', color="#38bdf8")

    neu_in_y = [8.2, 6.8, 5.4, 4.0, 2.0, 0.8]
    neu_in_lbl = ["x0", "x1", "x2", "x3", "x248", "x249"]
    for y, l in zip(neu_in_y, neu_in_lbl):
        ax_neu.add_patch(patches.Circle((1.5, y), radius=0.35, facecolor="#0284c7", edgecolor="#38bdf8", linewidth=1.5))
        ax_neu.text(1.5, y, l, ha='center', va='center', fontsize=7.0, color="#ffffff", fontweight='bold')
    ax_neu.text(1.5, 3.0, "...\n[244 more]\n...", ha='center', va='center', fontsize=7.0, color="#64748b", fontweight='bold')

    # Section B: Synaptic Weights (Multipliers)
    ax_neu.text(7.5, 9.4, "2. SYNAPSES (WEIGHTS)\n(Strength Multipliers)", ha='center', va='center',
                fontsize=8.5, fontweight='bold', color="#f59e0b")

    weights_j = ["w[0, j]", "w[1, j]", "w[2, j]", "w[3, j]", "w[248, j]", "w[249, j]"]
    for y, w in zip(neu_in_y, weights_j):
        ax_neu.annotate("", xy=(6.2, y), xytext=(2.0, y),
                        arrowprops=dict(facecolor="#38bdf8", edgecolor="#38bdf8", width=1.5, headwidth=5))
        w_box = patches.Rectangle((6.2, y - 0.35), 2.8, 0.7, facecolor="#1e293b", edgecolor="#f59e0b", linewidth=1.2)
        ax_neu.add_patch(w_box)
        ax_neu.text(7.6, y, f"* {w}", ha='center', va='center', fontsize=6.8, color="#fbbf24", fontfamily='monospace', fontweight='bold')
        ax_neu.annotate("", xy=(12.0, y), xytext=(9.1, y),
                        arrowprops=dict(facecolor="#f59e0b", edgecolor="#f59e0b", width=1.5, headwidth=5))

    # Section C: Soma (Summation / MAC Center)
    ax_neu.text(14.5, 9.4, "3. CELL BODY (SOMA)\n(Accumulator: sum(x*w))", ha='center', va='center',
                fontsize=8.5, fontweight='bold', color="#c084fc")

    soma_circle = patches.Circle((14.5, 4.6), radius=2.5, facecolor="#111827", edgecolor="#c084fc", linewidth=2.5)
    ax_neu.add_patch(soma_circle)
    ax_neu.text(14.5, 5.6, "SUMMATION", ha='center', va='center', fontsize=9.0, fontweight='bold', color="#ffffff")
    ax_neu.text(14.5, 4.6, "SIGMA", ha='center', va='center', fontsize=18, fontweight='bold', color="#c084fc")
    ax_neu.text(14.5, 3.6, "sum_{i=0}^{249} (x_i * w_i)", ha='center', va='center', fontsize=7.2, color="#cbd5e1", fontfamily='monospace')
    ax_neu.text(14.5, 2.7, "(32-bit Accumulator)", ha='center', va='center', fontsize=6.5, color="#94a3b8")

    # Bias Arrow entering Soma from Top
    ax_neu.add_patch(patches.Rectangle((13.0, 7.8), 3.0, 0.9, facecolor="#1e293b", edgecolor="#fbbf24", linewidth=1.5))
    ax_neu.text(14.5, 8.25, "+ Bias b_j", ha='center', va='center', fontsize=7.5, fontweight='bold', color="#fbbf24")
    ax_neu.annotate("", xy=(14.5, 7.1), xytext=(14.5, 7.8),
                    arrowprops=dict(facecolor="#fbbf24", edgecolor="#fbbf24", width=2.0, headwidth=6))
    ax_neu.text(14.5, 7.45, "Intrinsic\nThreshold", ha='center', va='center', fontsize=6.0, color="#fbbf24")

    # Arrow from Soma to Requantizer / Shifter
    ax_neu.annotate("", xy=(19.0, 4.6), xytext=(17.0, 4.6),
                    arrowprops=dict(facecolor="#c084fc", edgecolor="#c084fc", width=2.5, headwidth=7))
    ax_neu.text(18.0, 5.1, "32-bit\nSum", ha='center', va='center', fontsize=6.5, color="#c084fc", fontweight='bold')

    # Section D: Scaling / Fixed-Point Shifter
    ax_neu.text(21.5, 9.4, "4. BIT-SHIFTER\n(32-bit -> 16-bit)", ha='center', va='center',
                fontsize=8.5, fontweight='bold', color="#38bdf8")

    shift_box = patches.FancyBboxPatch((19.2, 3.1), 4.6, 3.0, boxstyle="round,pad=0.1",
                                       facecolor="#111827", edgecolor="#0ea5e9", linewidth=1.5)
    ax_neu.add_patch(shift_box)
    ax_neu.text(21.5, 5.2, "ARITHMETIC\nRIGHT-SHIFT", ha='center', va='center', fontsize=8.0, fontweight='bold', color="#ffffff")
    ax_neu.text(21.5, 4.1, ">> 8 bits", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#38bdf8", fontfamily='monospace')
    ax_neu.text(21.5, 3.3, "(Scales Q16.16 -> Q8.8)", ha='center', va='center', fontsize=6.5, color="#94a3b8")

    # Arrow from Shifter to ReLU
    ax_neu.annotate("", xy=(26.0, 4.6), xytext=(24.0, 4.6),
                    arrowprops=dict(facecolor="#0ea5e9", edgecolor="#0ea5e9", width=2.5, headwidth=7))

    # Section E: Non-Linear ReLU Activation Unit
    ax_neu.text(28.5, 9.4, "5. ACTIVATION (ReLU)\n(Non-linear Firing Gate)", ha='center', va='center',
                fontsize=8.5, fontweight='bold', color="#4ade80")

    relu_box = patches.FancyBboxPatch((26.2, 3.1), 4.6, 3.0, boxstyle="round,pad=0.1",
                                      facecolor="#111827", edgecolor="#10b981", linewidth=1.5)
    ax_neu.add_patch(relu_box)
    ax_neu.text(28.5, 5.2, "ReLU GATE\nmax(0, val)", ha='center', va='center', fontsize=8.0, fontweight='bold', color="#ffffff")
    # Draw mini ReLU ramp
    ax_neu.plot([27.2, 28.5, 29.8], [3.8, 3.8, 4.5], color="#4ade80", linewidth=2.5)
    ax_neu.text(28.5, 3.4, "If val < 0 -> 0\nIf val >= 0 -> val", ha='center', va='center', fontsize=6.5, color="#4ade80")

    # Section F: Axon (Output y_j)
    ax_neu.text(33.5, 9.4, "6. AXON (OUTPUT)\n(Final Activation y_j)", ha='center', va='center',
                fontsize=8.5, fontweight='bold', color="#4ade80")

    ax_neu.annotate("", xy=(34.5, 4.6), xytext=(31.0, 4.6),
                    arrowprops=dict(facecolor="#10b981", edgecolor="#10b981", width=3.0, headwidth=8))
    ax_neu.add_patch(patches.Circle((34.5, 4.6), radius=0.45, facecolor="#059669", edgecolor="#4ade80", linewidth=1.8))
    ax_neu.text(34.5, 4.6, "y_j", ha='center', va='center', fontsize=8.0, fontweight='bold', color="#ffffff")

    ax_neu.text(33.5, 3.5, "16-bit Q8.8 value\nSent to Dense2\n(or next layer)", ha='center', va='center',
                fontsize=7.0, color="#4ade80", fontweight='bold')

    output_path = os.path.join(OUTPUT_DIR, "dense1_neuron_and_network_dark_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Successfully generated Dense1 Neuron & Network diagram at: {output_path}")

if __name__ == "__main__":
    generate_diagram()
