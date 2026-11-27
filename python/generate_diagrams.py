# ============================================================================
# EE 224 Digital Systems - Course Project (Sem 1, 2026-2027)
# Helper: Generate High-Resolution Architecture Diagrams for the Report
# ============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

def draw_pe_schematic():
    """
    Draws the internal block diagram of the Processing Element (PE).
    Shows ain, bin, multiplier, adder, accumulator register, and pass-through registers.
    """
    fig, ax = plt.subplots(figsize=(8, 5.5), dpi=300)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis('off')

    # Main PE Outer Box
    pe_box = patches.FancyBboxPatch((1.8, 1.0), 6.4, 5.0, boxstyle="round,pad=0.2",
                                    facecolor="#f8f9fa", edgecolor="#2b2d42", linewidth=2.5)
    ax.add_patch(pe_box)
    ax.text(5.0, 5.6, "Processing Element (PE)", ha='center', va='center',
            fontsize=13, fontweight='bold', color="#2b2d42")

    # Multiplier Block
    mult_box = patches.Rectangle((3.2, 3.4), 1.2, 1.2, facecolor="#e2eafc", edgecolor="#3a86ff", linewidth=2)
    ax.add_patch(mult_box)
    ax.text(3.8, 4.0, "x", ha='center', va='center', fontsize=18, fontweight='bold', color="#3a86ff")

    # Adder Block
    add_box = patches.Rectangle((5.0, 3.4), 1.2, 1.2, facecolor="#e2eafc", edgecolor="#3a86ff", linewidth=2)
    ax.add_patch(add_box)
    ax.text(5.6, 4.0, "+", ha='center', va='center', fontsize=20, fontweight='bold', color="#3a86ff")

    # Registers: REG aout, REG bout, REG cout
    reg_aout = patches.Rectangle((6.8, 4.5), 1.0, 0.7, facecolor="#ffe5d9", edgecolor="#d00000", linewidth=1.5)
    ax.add_patch(reg_aout)
    ax.text(7.3, 4.85, "REG", ha='center', va='center', fontsize=9, fontweight='bold', color="#d00000")

    reg_bout = patches.Rectangle((3.3, 1.5), 1.0, 0.7, facecolor="#ffe5d9", edgecolor="#d00000", linewidth=1.5)
    ax.add_patch(reg_bout)
    ax.text(3.8, 1.85, "REG", ha='center', va='center', fontsize=9, fontweight='bold', color="#d00000")

    reg_cout = patches.Rectangle((6.8, 3.65), 1.0, 0.7, facecolor="#ffe5d9", edgecolor="#d00000", linewidth=1.5)
    ax.add_patch(reg_cout)
    ax.text(7.3, 4.0, "REG", ha='center', va='center', fontsize=9, fontweight='bold', color="#d00000")

    # Inputs: ain, bin, clk, reset
    # ain arrow
    ax.annotate("", xy=(3.2, 4.85), xytext=(0.5, 4.85),
                arrowprops=dict(arrowstyle="->", color="#1d3557", lw=2))
    ax.text(0.6, 5.15, "ain[W-1:0]", fontsize=10, fontweight='bold', color="#1d3557")

    # ain split to mult
    ax.annotate("", xy=(3.2, 4.2), xytext=(2.5, 4.85),
                arrowprops=dict(arrowstyle="->", color="#1d3557", lw=1.5))
    ax.annotate("", xy=(6.8, 4.85), xytext=(2.5, 4.85),
                arrowprops=dict(arrowstyle="->", color="#1d3557", lw=1.5))

    # bin arrow
    ax.annotate("", xy=(3.8, 4.6), xytext=(3.8, 6.7),
                arrowprops=dict(arrowstyle="->", color="#1d3557", lw=2))
    ax.text(4.0, 6.4, "bin[W-1:0]", fontsize=10, fontweight='bold', color="#1d3557")

    # bin split to reg_bout
    ax.annotate("", xy=(3.8, 2.2), xytext=(3.8, 3.4),
                arrowprops=dict(arrowstyle="->", color="#1d3557", lw=1.5))

    # Mult to Adder
    ax.annotate("", xy=(5.0, 4.0), xytext=(4.4, 4.0),
                arrowprops=dict(arrowstyle="->", color="#3a86ff", lw=2))
    ax.text(4.7, 4.2, "ain*bin", fontsize=7.5, color="#3a86ff", ha='center')

    # Adder to reg_cout
    ax.annotate("", xy=(6.8, 4.0), xytext=(6.2, 4.0),
                arrowprops=dict(arrowstyle="->", color="#3a86ff", lw=2))

    # reg_cout feedback to adder
    ax.annotate("", xy=(5.6, 3.4), xytext=(7.3, 3.65),
                arrowprops=dict(arrowstyle="->", color="#e63946", lw=1.5,
                                connectionstyle="arc,angleA=-90,angleB=-90,rad=15"))
    ax.text(6.4, 2.7, "cout(t-1) feedback", fontsize=8, color="#e63946", ha='center')

    # Outputs
    # aout
    ax.annotate("", xy=(9.5, 4.85), xytext=(7.8, 4.85),
                arrowprops=dict(arrowstyle="->", color="#1d3557", lw=2))
    ax.text(8.2, 5.15, "aout[W-1:0]", fontsize=10, fontweight='bold', color="#1d3557")

    # bout
    ax.annotate("", xy=(3.8, 0.3), xytext=(3.8, 1.5),
                arrowprops=dict(arrowstyle="->", color="#1d3557", lw=2))
    ax.text(4.0, 0.6, "bout[W-1:0]", fontsize=10, fontweight='bold', color="#1d3557")

    # cout
    ax.annotate("", xy=(9.5, 4.0), xytext=(7.8, 4.0),
                arrowprops=dict(arrowstyle="->", color="#1d3557", lw=2))
    ax.text(8.2, 3.6, "cout[A-1:0]", fontsize=10, fontweight='bold', color="#1d3557")

    # clk & reset
    ax.annotate("", xy=(2.3, 5.4), xytext=(2.3, 6.7),
                arrowprops=dict(arrowstyle="->", color="#6c757d", lw=1.5))
    ax.text(2.4, 6.4, "clk, reset", fontsize=9, color="#6c757d")

    plt.tight_layout()
    out_file = os.path.join(OUTPUT_DIR, "pe_architecture.png")
    plt.savefig(out_file)
    plt.close()
    print(f"Saved: {out_file}")

def draw_systolic_grid():
    """
    Draws the 4x4 Systolic Array grid structure with skewed inputs.
    """
    fig, ax = plt.subplots(figsize=(8.5, 8.5), dpi=300)
    ax.set_xlim(-1, 9)
    ax.set_ylim(-1, 9)
    ax.axis('off')

    # Draw 4x4 PEs
    pe_coords = {}
    for r in range(4):
        for c in range(4):
            x = 2.0 + c * 1.5
            y = 6.0 - r * 1.5
            pe_coords[(r, c)] = (x, y)
            box = patches.FancyBboxPatch((x-0.45, y-0.45), 0.9, 0.9, boxstyle="round,pad=0.1",
                                         facecolor="#f0f4f8", edgecolor="#1d3557", linewidth=1.8)
            ax.add_patch(box)
            ax.text(x, y+0.1, f"PE", ha='center', va='center', fontsize=9, fontweight='bold', color="#1d3557")
            ax.text(x, y-0.2, f"({r},{c})", ha='center', va='center', fontsize=7.5, color="#457b9d")

    # Draw horizontal connections (aout -> ain)
    for r in range(4):
        # Input from left
        x0, y0 = pe_coords[(r, 0)]
        ax.annotate("", xy=(x0-0.45, y0), xytext=(0.5, y0),
                    arrowprops=dict(arrowstyle="->", color="#3a86ff", lw=1.5))
        ax.text(0.3, y0, f"a_in_{r}", ha='right', va='center', fontsize=9, fontweight='bold', color="#3a86ff")

        for c in range(3):
            x_curr, y_curr = pe_coords[(r, c)]
            x_next, y_next = pe_coords[(r, c+1)]
            ax.annotate("", xy=(x_next-0.45, y_next), xytext=(x_curr+0.45, y_curr),
                        arrowprops=dict(arrowstyle="->", color="#3a86ff", lw=1.2))

        # Output to right
        x_last, y_last = pe_coords[(r, 3)]
        ax.annotate("", xy=(x_last+0.8, y_last), xytext=(x_last+0.45, y_last),
                    arrowprops=dict(arrowstyle="->", color="#3a86ff", lw=1.2))

    # Draw vertical connections (bout -> bin)
    for c in range(4):
        # Input from top
        x0, y0 = pe_coords[(0, c)]
        ax.annotate("", xy=(x0, y0+0.45), xytext=(x0, 8.0),
                    arrowprops=dict(arrowstyle="->", color="#e63946", lw=1.5))
        ax.text(x0, 8.2, f"b_in_{c}", ha='center', va='bottom', fontsize=9, fontweight='bold', color="#e63946")

        for r in range(3):
            x_curr, y_curr = pe_coords[(r, c)]
            x_next, y_next = pe_coords[(r+1, c)]
            ax.annotate("", xy=(x_next, y_next+0.45), xytext=(x_curr, y_curr-0.45),
                        arrowprops=dict(arrowstyle="->", color="#e63946", lw=1.2))

        # Output to bottom
        x_last, y_last = pe_coords[(3, c)]
        ax.annotate("", xy=(x_last, y_last-0.8), xytext=(x_last, y_last-0.45),
                    arrowprops=dict(arrowstyle="->", color="#e63946", lw=1.2))

    plt.suptitle('4x4 2D Systolic Array Architecture (Mesh Topology)', fontsize=13, fontweight='bold', y=0.95)
    plt.tight_layout()
    out_file = os.path.join(OUTPUT_DIR, "systolic_array_4x4_grid.png")
    plt.savefig(out_file)
    plt.close()
    print(f"Saved: {out_file}")

if __name__ == "__main__":
    draw_pe_schematic()
    draw_systolic_grid()
