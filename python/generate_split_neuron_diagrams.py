# ============================================================================
# EE 224: Split High-Res Zoomed-In Diagrams for Dense1 Network & Single Neuron
# Generates two ultra-sharp, large-font images so the user can easily read
# every single label without needing to zoom in:
# 1. dense1_network_graph_large.png (The 250 -> 32,000 W -> 128 Neurons graph)
# 2. single_neuron_anatomy_large.png (Inside Neuron j: Inputs, Weights, Sigma, Bias, Shift, ReLU, Axon)
# ============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_network_graph_large():
    fig = plt.figure(figsize=(24, 13), dpi=300)
    fig.patch.set_facecolor('#090d16')
    ax = fig.add_subplot(111)
    ax.set_facecolor('#090d16')
    ax.set_xlim(0, 36)
    ax.set_ylim(0, 14)
    ax.axis('off')

    # Top Master Banner
    banner = patches.FancyBboxPatch((0.5, 11.8), 35.0, 1.8, boxstyle="round,pad=0.1",
                                    facecolor="#111827", edgecolor="#38bdf8", linewidth=1.8)
    ax.add_patch(banner)
    ax.text(18.0, 12.95, "THE COMPLETE 128-NEURON DENSE NEURAL NETWORK",
            ha='center', va='center', fontsize=18, fontweight='bold', color="#38bdf8")
    ax.text(18.0, 12.25, "250 Input Nodes (x0..x249) connect to 128 Neurons (N0..N127) through 32,000 Synaptic Weights",
            ha='center', va='center', fontsize=11, color="#e2e8f0")

    # Left: 250 Input Nodes
    in_box = patches.FancyBboxPatch((0.5, 0.8), 8.5, 10.5, boxstyle="round,pad=0.1",
                                   facecolor="#111827", edgecolor="#0ea5e9", linewidth=1.8)
    ax.add_patch(in_box)
    ax.add_patch(patches.Rectangle((0.5, 9.7), 8.5, 1.6, facecolor="#0284c7"))
    ax.text(4.75, 10.5, "INPUT LAYER\n250 Feature Nodes (X)", ha='center', va='center',
            fontsize=11.5, fontweight='bold', color="#ffffff")

    ax.text(4.75, 9.1, "From Conv2 Pool2:\n10 pages x 25 = 250 values", ha='center', va='center',
            fontsize=9.5, color="#38bdf8", fontweight='bold')

    in_y = [8.0, 6.8, 5.6, 4.4, 2.3, 1.2]
    in_lbl = ["x0", "x1", "x2", "x3", "x248", "x249"]
    in_det = ["(Page 0, px 0)", "(Page 0, px 1)", "(Page 0, px 2)", "(Page 0, px 3)", "(Page 9, px 23)", "(Page 9, px 24)"]
    for y, l, d in zip(in_y, in_lbl, in_det):
        circle = patches.Circle((1.8, y), radius=0.45, facecolor="#0284c7", edgecolor="#38bdf8", linewidth=1.8)
        ax.add_patch(circle)
        ax.text(1.8, y, l, ha='center', va='center', fontsize=9.0, color="#ffffff", fontweight='bold')
        ax.text(2.6, y, d, ha='left', va='center', fontsize=8.5, color="#cbd5e1", fontfamily='monospace')
    ax.text(4.75, 3.35, "...\n[244 more inputs]\n...", ha='center', va='center', fontsize=10, color="#64748b", fontweight='bold')

    # Right: 128 Neurons
    out_box = patches.FancyBboxPatch((27.0, 0.8), 8.5, 10.5, boxstyle="round,pad=0.1",
                                    facecolor="#111827", edgecolor="#f59e0b", linewidth=1.8)
    ax.add_patch(out_box)
    ax.add_patch(patches.Rectangle((27.0, 9.7), 8.5, 1.6, facecolor="#b45309"))
    ax.text(31.25, 10.5, "HIDDEN LAYER\n128 Neurons (Y)", ha='center', va='center',
            fontsize=11.5, fontweight='bold', color="#ffffff")

    ax.text(31.25, 9.1, "Each Neuron Computes:\nReLU( sum(x*w) + bias )", ha='center', va='center',
            fontsize=9.5, color="#fbbf24", fontweight='bold')

    out_y = [8.0, 6.8, 5.6, 4.4, 2.3, 1.2]
    out_lbl = ["N0", "N1", "N2", "N3", "N126", "N127"]
    out_det = ["Output y0", "Output y1", "Output y2", "Output y3", "Output y126", "Output y127"]
    for y, l, d in zip(out_y, out_lbl, out_det):
        circle = patches.Circle((34.0, y), radius=0.45, facecolor="#d97706", edgecolor="#f59e0b", linewidth=1.8)
        ax.add_patch(circle)
        ax.text(34.0, y, l, ha='center', va='center', fontsize=9.0, color="#ffffff", fontweight='bold')
        ax.text(33.2, y, d, ha='right', va='center', fontsize=8.5, color="#fbbf24", fontfamily='monospace')
    ax.text(31.25, 3.35, "...\n[122 more neurons]\n...", ha='center', va='center', fontsize=10, color="#64748b", fontweight='bold')

    # Middle: 32,000 Synaptic Mesh
    mesh_box = patches.FancyBboxPatch((9.5, 0.8), 17.0, 10.5, boxstyle="round,pad=0.1",
                                     facecolor="#0f172a", edgecolor="#475569", linewidth=1.5)
    ax.add_patch(mesh_box)
    ax.add_patch(patches.Rectangle((9.5, 9.7), 17.0, 1.6, facecolor="#334155"))
    ax.text(18.0, 10.5, "32,000 SYNAPTIC CONNECTIONS (FULLY CONNECTED)",
            ha='center', va='center', fontsize=11.0, fontweight='bold', color="#ffffff")

    # Draw faint neon connection lines
    for iy in [8.0, 6.8, 5.6, 4.4, 1.2]:
        for oy in [8.0, 6.8, 5.6, 4.4, 1.2]:
            ax.plot([9.8, 26.2], [iy, oy], color="#38bdf8", alpha=0.18, linewidth=0.8)

    # Highlighted major lines
    ax.plot([9.8, 26.2], [8.0, 8.0], color="#38bdf8", alpha=0.9, linewidth=2.6)
    ax.text(18.0, 8.35, "Synapse w[0, 0] (x0 to Neuron 0)", ha='center', va='center', fontsize=9.0, color="#38bdf8", fontweight='bold')

    ax.plot([9.8, 26.2], [8.0, 6.8], color="#f43f5e", alpha=0.9, linewidth=2.4)
    ax.text(18.0, 7.25, "Synapse w[0, 1] (x0 to Neuron 1)", ha='center', va='center', fontsize=9.0, color="#f43f5e", fontweight='bold')

    ax.plot([9.8, 26.2], [6.8, 8.0], color="#4ade80", alpha=0.9, linewidth=2.4)
    ax.text(18.0, 6.15, "Synapse w[1, 0] (x1 to Neuron 0)", ha='center', va='center', fontsize=9.0, color="#4ade80", fontweight='bold')

    ax.plot([9.8, 26.2], [1.2, 1.2], color="#eab308", alpha=0.9, linewidth=2.6)
    ax.text(18.0, 1.55, "Synapse w[249, 127] (x249 to Neuron 127)", ha='center', va='center', fontsize=9.0, color="#fde047", fontweight='bold')

    # Central Explanation
    ax.text(18.0, 4.6, "WHAT IS THE 'NEURAL NETWORK'?", ha='center', va='center', fontsize=11.0, fontweight='bold', color="#ffffff")
    ax.text(18.0, 3.7, "The whole interconnected structure is the Neural Network!\nEvery input node connects to all 128 neurons.", ha='center', va='center', fontsize=9.5, color="#cbd5e1")
    ax.text(18.0, 2.7, "Total Synaptic Weights: 250 x 128 = 32,000 weights (plus 128 biases)", ha='center', va='center', fontsize=9.0, color="#94a3b8", style='italic')

    out_path = os.path.join(OUTPUT_DIR, "dense1_network_graph_large.png")
    plt.savefig(out_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {out_path}")

def generate_single_neuron_anatomy_large():
    fig = plt.figure(figsize=(25, 13), dpi=300)
    fig.patch.set_facecolor('#090d16')
    ax = fig.add_subplot(111)
    ax.set_facecolor('#090d16')
    ax.set_xlim(0, 36)
    ax.set_ylim(0, 14)
    ax.axis('off')

    # Top Master Banner
    banner = patches.FancyBboxPatch((0.5, 11.8), 35.0, 1.8, boxstyle="round,pad=0.1",
                                    facecolor="#111827", edgecolor="#a855f7", linewidth=1.8)
    ax.add_patch(banner)
    ax.text(18.0, 12.95, "INSIDE ONE SINGLE NEURON (THE ANATOMY OF NEURON j)",
            ha='center', va='center', fontsize=18, fontweight='bold', color="#c084fc")
    ax.text(18.0, 12.25, "Every single one of the 128 yellow circles is this complete computation machine!",
            ha='center', va='center', fontsize=11, color="#e2e8f0")

    # Section 1: Inputs (Dendrites)
    ax.text(3.5, 10.9, "1. INCOMING DENDRITES\n(250 Input Features)", ha='center', va='center',
            fontsize=10.5, fontweight='bold', color="#38bdf8")

    in_y = [9.2, 7.6, 6.0, 4.4, 2.2, 0.8]
    in_lbl = ["x0", "x1", "x2", "x3", "x248", "x249"]
    for y, l in zip(in_y, in_lbl):
        ax.add_patch(patches.Circle((1.5, y), radius=0.45, facecolor="#0284c7", edgecolor="#38bdf8", linewidth=1.8))
        ax.text(1.5, y, l, ha='center', va='center', fontsize=9.0, color="#ffffff", fontweight='bold')
    ax.text(1.5, 3.3, "...\n[244 more]\n...", ha='center', va='center', fontsize=9.0, color="#64748b", fontweight='bold')

    # Section 2: Synaptic Multipliers (Weights)
    ax.text(8.0, 10.9, "2. SYNAPSES (WEIGHTS)\n(Multipliers: x * w)", ha='center', va='center',
            fontsize=10.5, fontweight='bold', color="#f59e0b")

    weights = ["w[0, j]", "w[1, j]", "w[2, j]", "w[3, j]", "w[248, j]", "w[249, j]"]
    for y, w in zip(in_y, weights):
        ax.annotate("", xy=(6.0, y), xytext=(2.2, y),
                    arrowprops=dict(facecolor="#38bdf8", edgecolor="#38bdf8", width=2.0, headwidth=6))
        w_box = patches.Rectangle((6.0, y - 0.45), 3.4, 0.9, facecolor="#1e293b", edgecolor="#f59e0b", linewidth=1.5)
        ax.add_patch(w_box)
        ax.text(7.7, y, f"* {w}", ha='center', va='center', fontsize=8.5, color="#fbbf24", fontfamily='monospace', fontweight='bold')
        ax.annotate("", xy=(12.0, y), xytext=(9.7, y),
                    arrowprops=dict(facecolor="#f59e0b", edgecolor="#f59e0b", width=2.0, headwidth=6))

    # Section 3: Cell Body / Soma (Summation Sigma)
    ax.text(15.0, 10.9, "3. CELL BODY (SOMA)\n(32-bit Accumulator Sigma)", ha='center', va='center',
            fontsize=10.5, fontweight='bold', color="#c084fc")

    soma_circle = patches.Circle((15.0, 5.0), radius=2.8, facecolor="#111827", edgecolor="#c084fc", linewidth=3.0)
    ax.add_patch(soma_circle)
    ax.text(15.0, 6.2, "SUMMATION", ha='center', va='center', fontsize=11.0, fontweight='bold', color="#ffffff")
    ax.text(15.0, 5.0, "SIGMA", ha='center', va='center', fontsize=22, fontweight='bold', color="#c084fc")
    ax.text(15.0, 3.8, "sum_{i=0}^{249} (x_i * w_i)", ha='center', va='center', fontsize=8.5, color="#cbd5e1", fontfamily='monospace')
    ax.text(15.0, 2.9, "(Systolic MAC Unit)", ha='center', va='center', fontsize=8.0, color="#94a3b8")

    # Bias Arrow entering Soma from Top
    ax.add_patch(patches.Rectangle((13.2, 8.8), 3.6, 1.1, facecolor="#1e293b", edgecolor="#fbbf24", linewidth=1.8))
    ax.text(15.0, 9.35, "+ Bias b_j", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#fbbf24")
    ax.annotate("", xy=(15.0, 7.9), xytext=(15.0, 8.7),
                    arrowprops=dict(facecolor="#fbbf24", edgecolor="#fbbf24", width=2.5, headwidth=7))
    ax.text(15.0, 8.3, "Threshold Offset", ha='center', va='center', fontsize=7.2, color="#fbbf24")

    # Arrow from Soma to Requantizer / Shifter
    ax.annotate("", xy=(20.0, 5.0), xytext=(17.9, 5.0),
                    arrowprops=dict(facecolor="#c084fc", edgecolor="#c084fc", width=3.0, headwidth=8))
    ax.text(19.0, 5.6, "32-bit\nSum", ha='center', va='center', fontsize=8.0, color="#c084fc", fontweight='bold')

    # Section 4: Arithmetic Right Shifter
    ax.text(22.8, 10.9, "4. BIT-SHIFTER\n(Scales 32b -> 16b)", ha='center', va='center',
            fontsize=10.5, fontweight='bold', color="#38bdf8")

    shift_box = patches.FancyBboxPatch((20.3, 3.2), 5.0, 3.6, boxstyle="round,pad=0.1",
                                       facecolor="#111827", edgecolor="#0ea5e9", linewidth=1.8)
    ax.add_patch(shift_box)
    ax.text(22.8, 5.7, "ARITHMETIC\nRIGHT-SHIFT", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#ffffff")
    ax.text(22.8, 4.4, ">> 8 bits", ha='center', va='center', fontsize=12.0, fontweight='bold', color="#38bdf8", fontfamily='monospace')
    ax.text(22.8, 3.6, "(Divides by 256)", ha='center', va='center', fontsize=8.0, color="#94a3b8")

    # Arrow from Shifter to ReLU
    ax.annotate("", xy=(27.5, 5.0), xytext=(25.4, 5.0),
                    arrowprops=dict(facecolor="#0ea5e9", edgecolor="#0ea5e9", width=3.0, headwidth=8))

    # Section 5: Non-Linear ReLU Activation Gate
    ax.text(30.2, 10.9, "5. ReLU ACTIVATION\n(Non-linear Firing Gate)", ha='center', va='center',
            fontsize=10.5, fontweight='bold', color="#4ade80")

    relu_box = patches.FancyBboxPatch((27.7, 3.2), 5.0, 3.6, boxstyle="round,pad=0.1",
                                      facecolor="#111827", edgecolor="#10b981", linewidth=1.8)
    ax.add_patch(relu_box)
    ax.text(30.2, 5.7, "ReLU GATE\nmax(0, val)", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#ffffff")
    ax.plot([28.7, 30.2, 31.7], [4.1, 4.1, 4.9], color="#4ade80", linewidth=3.0)
    ax.text(30.2, 3.5, "Negative -> 0\nPositive -> Passes", ha='center', va='center', fontsize=7.8, color="#4ade80")

    # Section 6: Axon Output
    ax.annotate("", xy=(34.8, 5.0), xytext=(32.8, 5.0),
                arrowprops=dict(facecolor="#10b981", edgecolor="#10b981", width=3.5, headwidth=9))
    ax.add_patch(patches.Circle((34.8, 5.0), radius=0.6, facecolor="#059669", edgecolor="#4ade80", linewidth=2.0))
    ax.text(34.8, 5.0, "y_j", ha='center', va='center', fontsize=11.0, fontweight='bold', color="#ffffff")

    ax.text(34.8, 3.6, "OUTPUT (AXON)\nFinal Activation\nSent to Dense2!", ha='center', va='center',
            fontsize=8.5, color="#4ade80", fontweight='bold')

    out_path = os.path.join(OUTPUT_DIR, "single_neuron_anatomy_large.png")
    plt.savefig(out_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Generated: {out_path}")

if __name__ == "__main__":
    generate_network_graph_large()
    generate_single_neuron_anatomy_large()
