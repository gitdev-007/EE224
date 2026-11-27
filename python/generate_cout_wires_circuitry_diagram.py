# ==============================================================================
# EE 224 Digital Systems: Detailed cout Circuitry and Wire Assignment Visualizer
# High-Resolution Obsidian Dark Mode Diagram
# Explains the exact hardware connection of:
# 1. Inside PE: Accumulator register -> .cout pin
# 2. In Array: .cout(c_wire[r][c])
# 3. Module Ports: assign c_out_rc = c_wire[r][c]
# ==============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_cout_circuitry_diagram():
    fig = plt.figure(figsize=(30, 18), dpi=300)
    fig.patch.set_facecolor('#090d16') # Deep obsidian black

    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor('#090d16')
    ax.set_xlim(0, 30)
    ax.set_ylim(0, 18)
    ax.axis('off')

    # Color Palette
    CYAN = "#38bdf8"       # a signals (horizontal)
    AMBER = "#f59e0b"      # b signals (vertical)
    EMERALD = "#10b981"    # c signals (accumulator)
    EMERALD_DARK = "#047857"
    EMERALD_GLOW = "#34d399"
    WHITE = "#ffffff"
    GRAY_LIGHT = "#e2e8f0"
    GRAY_MID = "#94a3b8"
    GRAY_DARK = "#334155"
    CARD_BG = "#111827"
    PE_BG = "#0f172a"
    WIRE_BUS = "#059669"

    # =========================================================================
    # 1. TOP TITLE BANNER
    # =========================================================================
    banner_bg = patches.FancyBboxPatch((0.8, 16.5), 28.4, 1.25, boxstyle="round,pad=0.08",
                                       facecolor="#0f172a", edgecolor=EMERALD, linewidth=2.0)
    ax.add_patch(banner_bg)
    ax.text(15.0, 17.3, "CIRCUITRY & WIRE ASSIGNMENT OF cout IN THE 4x4 SYSTOLIC ARRAY",
            ha='center', va='center', fontsize=17, fontweight='bold', color=EMERALD)
    ax.text(15.0, 16.8, "Visualizing the 3 Stages: Inside the PE Register -> Internal Wire c_wire[r][c] -> Chip Output Port c_out_rc",
            ha='center', va='center', fontsize=9.5, fontweight='bold', color=GRAY_LIGHT)

    # =========================================================================
    # 2. LEFT PANEL: ZOOMED-IN ANATOMY OF A SINGLE PE (x: 0.8 to 11.2)
    # =========================================================================
    p1 = patches.FancyBboxPatch((0.8, 0.8), 10.4, 15.2, boxstyle="round,pad=0.08",
                                facecolor=CARD_BG, edgecolor=EMERALD, linewidth=1.6)
    ax.add_patch(p1)

    h_p1 = patches.Rectangle((0.8, 15.1), 10.4, 0.9, facecolor=EMERALD_DARK)
    ax.add_patch(h_p1)
    ax.text(6.0, 15.55, "STAGE 1: INSIDE A SINGLE PROCESSING ELEMENT (PE)",
            ha='center', va='center', fontsize=10, fontweight='bold', color=WHITE)

    # Big PE Box
    pe_box = patches.FancyBboxPatch((1.8, 3.5), 8.4, 10.8, boxstyle="round,pad=0.08",
                                    facecolor=PE_BG, edgecolor="#475569", linewidth=2.0)
    ax.add_patch(pe_box)
    ax.text(6.0, 13.8, "Processing Element PE(r,c)", ha='center', va='center',
            fontsize=11, fontweight='bold', color=WHITE)

    # 1. ain -> aout horizontal path
    # ain pin on left
    ax.annotate("", xy=(3.0, 12.0), xytext=(1.0, 12.0),
                arrowprops=dict(facecolor=CYAN, edgecolor=CYAN, width=2.5, headwidth=7))
    ax.text(1.3, 12.4, "ain (16-bit)", ha='center', va='bottom', fontsize=7.5, color=CYAN, fontweight='bold')

    # Flip-flop for aout
    ff_a = patches.Rectangle((3.0, 11.4), 1.2, 1.2, facecolor="#1e293b", edgecolor=CYAN, linewidth=1.5)
    ax.add_patch(ff_a)
    ax.text(3.6, 12.0, "D  Q\nCLK", ha='center', va='center', fontsize=6.0, color=CYAN, fontweight='bold')
    ax.text(3.6, 11.0, "aout <= ain", ha='center', va='top', fontsize=5.8, color=GRAY_LIGHT)

    # aout wire leaving right
    ax.annotate("", xy=(11.0, 12.0), xytext=(4.2, 12.0),
                arrowprops=dict(facecolor=CYAN, edgecolor=CYAN, width=2.5, headwidth=7))
    ax.text(10.5, 12.4, "aout", ha='right', va='bottom', fontsize=7.5, color=CYAN, fontweight='bold')

    # 2. bin -> bout vertical path
    # bin pin on top
    ax.annotate("", xy=(5.0, 12.6), xytext=(5.0, 14.6),
                arrowprops=dict(facecolor=AMBER, edgecolor=AMBER, width=2.5, headwidth=7))
    ax.text(5.0, 14.7, "bin (16-bit)", ha='center', va='bottom', fontsize=7.5, color=AMBER, fontweight='bold')

    # Flip-flop for bout
    ff_b = patches.Rectangle((4.4, 11.4), 1.2, 1.2, facecolor="#1e293b", edgecolor=AMBER, linewidth=1.5)
    ax.add_patch(ff_b)
    ax.text(5.0, 12.0, "D  Q\nCLK", ha='center', va='center', fontsize=6.0, color=AMBER, fontweight='bold')
    ax.text(5.0, 11.0, "bout <= bin", ha='center', va='top', fontsize=5.8, color=GRAY_LIGHT)

    # bout wire leaving bottom
    ax.annotate("", xy=(5.0, 2.5), xytext=(5.0, 11.4),
                arrowprops=dict(facecolor=AMBER, edgecolor=AMBER, width=2.5, headwidth=7))
    ax.text(5.0, 2.2, "bout", ha='center', va='top', fontsize=7.5, color=AMBER, fontweight='bold')

    # 3. MAC Multiplier & Adder
    # Taps from ain and bin into multiplier
    ax.plot([2.5, 2.5, 6.2], [12.0, 9.4, 9.4], color=CYAN, linewidth=1.5, linestyle=":")
    ax.plot([4.8, 4.8, 6.2], [13.2, 8.8, 8.8], color=AMBER, linewidth=1.5, linestyle=":")

    # Multiplier Circle
    mult_circle = patches.Circle((6.8, 9.1), radius=0.7, facecolor="#0369a1", edgecolor=CYAN, linewidth=1.6)
    ax.add_patch(mult_circle)
    ax.text(6.8, 9.1, "X\n16x16", ha='center', va='center', fontsize=7.2, color=WHITE, fontweight='bold')
    ax.text(6.8, 8.1, "ain * bin (32-bit)", ha='center', va='top', fontsize=6.2, color=CYAN)

    # 4. Adder Circle
    ax.annotate("", xy=(6.8, 6.7), xytext=(6.8, 8.4),
                arrowprops=dict(facecolor=WHITE, edgecolor=WHITE, width=2.0, headwidth=6))

    add_circle = patches.Circle((6.8, 6.0), radius=0.7, facecolor="#064e3b", edgecolor=EMERALD, linewidth=1.8)
    ax.add_patch(add_circle)
    ax.text(6.8, 6.0, "+\n32-bit", ha='center', va='center', fontsize=7.5, color=WHITE, fontweight='bold')

    # 5. The ACCUMULATOR REGISTER (The star of the show!)
    ax.annotate("", xy=(6.8, 4.8), xytext=(6.8, 5.3),
                arrowprops=dict(facecolor=EMERALD, edgecolor=EMERALD, width=2.2, headwidth=6))

    accum_reg = patches.FancyBboxPatch((5.4, 3.8), 2.8, 1.0, boxstyle="round,pad=0.04",
                                       facecolor="#022c22", edgecolor=EMERALD_GLOW, linewidth=2.0)
    ax.add_patch(accum_reg)
    ax.text(6.8, 4.4, "32-BIT ACCUMULATOR REGISTER", ha='center', va='center',
            fontsize=6.2, color=EMERALD_GLOW, fontweight='bold')
    ax.text(6.8, 4.0, "reg signed [31:0] cout", ha='center', va='center',
            fontsize=6.0, color=WHITE, fontfamily='monospace')

    # Feedback loop: cout -> adder
    ax.plot([8.2, 8.8, 8.8, 7.5], [4.3, 4.3, 6.0, 6.0], color=EMERALD_GLOW, linewidth=1.8)
    ax.annotate("", xy=(7.5, 6.0), xytext=(7.8, 6.0),
                arrowprops=dict(facecolor=EMERALD_GLOW, edgecolor=EMERALD_GLOW, width=1.5, headwidth=5))
    ax.text(9.0, 5.15, "Feedback:\ncout(t-1)", ha='left', va='center', fontsize=5.8, color=EMERALD_GLOW)

    # 6. .cout PIN EXITING THE PE
    ax.annotate("", xy=(6.8, 1.8), xytext=(6.8, 3.8),
                arrowprops=dict(facecolor=EMERALD, edgecolor=EMERALD, width=3.5, headwidth=8))
    # Pin Tag
    pin_tag = patches.FancyBboxPatch((5.6, 2.0), 2.4, 0.7, boxstyle="round,pad=0.03",
                                     facecolor="#047857", edgecolor=WHITE, linewidth=1.5)
    ax.add_patch(pin_tag)
    ax.text(6.8, 2.35, "output .cout [31:0]", ha='center', va='center',
            fontsize=6.8, color=WHITE, fontweight='bold')

    # Bottom Explanation of Left Panel
    ax.text(6.0, 1.2, "CRITICAL DIFFERENCE:\n"
                      "* ain and bin PASS THROUGH to neighbors (aout, bout).\n"
                      "* cout ACCUMULATES IN-PLACE inside this register,\n"
                      "  then drives its own dedicated .cout output pin!",
            ha='center', va='center', fontsize=6.8, color=GRAY_LIGHT, linespacing=1.3)

    # =========================================================================
    # 3. RIGHT PANEL: 4x4 GRID SHOWING ALL 16 c_wire BUSSES TO CHIP PORTS (x: 11.6 to 29.2)
    # =========================================================================
    p2 = patches.FancyBboxPatch((11.6, 0.8), 17.6, 15.2, boxstyle="round,pad=0.08",
                                facecolor=CARD_BG, edgecolor=EMERALD, linewidth=1.6)
    ax.add_patch(p2)

    h_p2 = patches.Rectangle((11.6, 15.1), 17.6, 0.9, facecolor=EMERALD_DARK)
    ax.add_patch(h_p2)
    ax.text(20.4, 15.55, "STAGE 2 & 3: WIRING .cout TO c_wire[r][c] AND CHIP PORTS c_out_rc",
            ha='center', va='center', fontsize=10, fontweight='bold', color=WHITE)

    # 4x4 PE grid positions
    # Cols: x = [13.4, 16.2, 19.0, 21.8]
    # Rows: y = [13.2, 10.2, 7.2, 4.2]
    grid_cols = [13.5, 16.4, 19.3, 22.2]
    grid_rows = [13.0, 10.1, 7.2, 4.3]
    box_w = 1.9
    box_h = 1.8

    # Right side: Column of 16 Chip Output Ports!
    port_x = 26.5
    port_ys = np.linspace(14.2, 1.6, 16)

    wire_idx = 0
    port_names = [
        "c_out_00", "c_out_01", "c_out_02", "c_out_03",
        "c_out_10", "c_out_11", "c_out_12", "c_out_13",
        "c_out_20", "c_out_21", "c_out_22", "c_out_23",
        "c_out_30", "c_out_31", "c_out_32", "c_out_33"
    ]

    # Draw 16 PEs and route their green c_wire directly to their corresponding port
    for r in range(4):
        for c in range(4):
            px = grid_cols[c] - box_w / 2
            py = grid_rows[r] - box_h / 2

            # PE Box
            pe_mini = patches.FancyBboxPatch((px, py), box_w, box_h, boxstyle="round,pad=0.04",
                                             facecolor=PE_BG, edgecolor="#475569", linewidth=1.2)
            ax.add_patch(pe_mini)
            ax.text(grid_cols[c], grid_rows[r] + 0.55, f"PE [{r}][{c}]",
                    ha='center', va='center', fontsize=6.8, fontweight='bold', color=WHITE)
            ax.text(grid_cols[c], grid_rows[r] + 0.15, "MAC",
                    ha='center', va='center', fontsize=5.5, color=GRAY_MID)

            # cout pin circle on PE
            cout_pin_x = grid_cols[c]
            cout_pin_y = py + 0.35
            c_circ = patches.Circle((cout_pin_x, cout_pin_y), radius=0.18,
                                    facecolor="#059669", edgecolor=WHITE, linewidth=1.0)
            ax.add_patch(c_circ)
            ax.text(cout_pin_x, cout_pin_y, "c", ha='center', va='center', fontsize=5.0, color=WHITE, fontweight='bold')

            # The corresponding port y on the right
            target_port_y = port_ys[wire_idx]
            port_name = port_names[wire_idx]

            # Route c_wire line from PE to port!
            # Use distinct routing path
            corner_x = 24.2 + (wire_idx % 4) * 0.3
            ax.plot([cout_pin_x, corner_x, port_x - 0.7], [cout_pin_y, target_port_y, target_port_y],
                    color=EMERALD, linewidth=1.1, alpha=0.85)
            ax.annotate("", xy=(port_x - 0.65, target_port_y), xytext=(port_x - 0.9, target_port_y),
                        arrowprops=dict(facecolor=EMERALD, edgecolor=EMERALD, width=1.2, headwidth=4))

            # Small label on the wire
            if wire_idx in [0, 3, 4, 7, 8, 11, 12, 15]:
                ax.text(corner_x - 0.1, target_port_y + 0.12, f"c_wire[{r}][{c}]",
                        ha='right', va='bottom', fontsize=4.8, color=EMERALD_GLOW, fontfamily='monospace')

            # Draw the Chip Output Port Box on the right
            p_box = patches.FancyBboxPatch((port_x - 0.6, target_port_y - 0.28), 3.0, 0.56,
                                           boxstyle="round,pad=0.03",
                                           facecolor="#022c22", edgecolor=EMERALD, linewidth=1.2)
            ax.add_patch(p_box)
            ax.text(port_x + 0.9, target_port_y, f"{port_name} [31:0]",
                    ha='center', va='center', fontsize=5.8, color=WHITE, fontweight='bold', fontfamily='monospace')

            wire_idx += 1

    # Vertical Port Group Title
    ax.text(port_x + 0.9, 15.0, "CHIP OUTPUT PINS", ha='center', va='bottom',
            fontsize=7.5, color=EMERALD, fontweight='bold')
    ax.text(port_x + 0.9, 14.6, "(16 Parallel 32-bit Buses)", ha='center', va='bottom',
            fontsize=5.8, color=GRAY_MID)

    # Explanatory Callout Box at bottom of Right Panel
    callout_box = patches.FancyBboxPatch((12.0, 1.0), 12.0, 2.5, boxstyle="round,pad=0.06",
                                         facecolor="#0f172a", edgecolor=EMERALD, linewidth=1.5)
    ax.add_patch(callout_box)
    ax.text(18.0, 3.1, "THE 3 VERILOG CODE LINES THAT MAKE THIS HAPPEN:",
            ha='center', va='center', fontsize=7.2, color=EMERALD_GLOW, fontweight='bold')

    ax.text(12.3, 2.5, "1. Declaration:  wire signed [31:0] c_wire [0:3][0:3];",
            ha='left', va='center', fontsize=6.2, color=CYAN, fontfamily='monospace')
    ax.text(12.3, 2.0, "2. Inside PE:    pe_inst (.cout( c_wire[r][c] ));",
            ha='left', va='center', fontsize=6.2, color=AMBER, fontfamily='monospace')
    ax.text(12.3, 1.5, "3. Chip Output:  assign c_out_00 = c_wire[0][0];  ... assign c_out_33 = c_wire[3][3];",
            ha='left', va='center', fontsize=6.2, color=WHITE, fontfamily='monospace')

    output_path = os.path.join(OUTPUT_DIR, "cout_wires_circuitry_diagram.png")
    plt.savefig(output_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Diagram successfully generated at: {output_path}")

if __name__ == "__main__":
    generate_cout_circuitry_diagram()
