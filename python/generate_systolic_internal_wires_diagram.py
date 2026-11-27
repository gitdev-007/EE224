# ==============================================================================
# EE 224 Digital Systems: 4x4 Systolic Array Internal Wires Architecture
# High-Resolution Obsidian Dark Mode Master Diagram
# Explains a_wire[0:3][0:4], b_wire[0:4][0:3], and c_wire[0:3][0:3]
# ==============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_internal_wires_diagram():
    fig = plt.figure(figsize=(26, 18), dpi=300)
    fig.patch.set_facecolor('#090d16') # Deep obsidian background

    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor('#090d16')
    ax.set_xlim(0, 26)
    ax.set_ylim(0, 18)
    ax.axis('off')

    # Color Palette - Glowing Neon Accents
    CYAN = "#38bdf8"       # a_wire (Horizontal inputs / activations)
    CYAN_DARK = "#0284c7"
    AMBER = "#f59e0b"      # b_wire (Vertical inputs / weights)
    AMBER_DARK = "#b45309"
    EMERALD = "#10b981"    # c_wire (Accumulator outputs)
    EMERALD_DARK = "#047857"
    PURPLE = "#a855f7"
    WHITE = "#ffffff"
    GRAY_LIGHT = "#e2e8f0"
    GRAY_MID = "#94a3b8"
    GRAY_DARK = "#334155"
    CARD_BG = "#111827"
    PE_BG = "#0f172a"

    # =========================================================================
    # 1. TOP TITLE BANNER
    # =========================================================================
    banner_bg = patches.FancyBboxPatch((0.8, 16.5), 24.4, 1.25, boxstyle="round,pad=0.08",
                                       facecolor="#0f172a", edgecolor=CYAN, linewidth=2.0)
    ax.add_patch(banner_bg)
    ax.text(13.0, 17.3, "4x4 SYSTOLIC ARRAY: INTERNAL INTERCONNECTION WIRES ANATOMY",
            ha='center', va='center', fontsize=17, fontweight='bold', color=CYAN)
    ax.text(13.0, 16.8, "Mapping Verilog Signals: a_wire [0:3][0:4], b_wire [0:4][0:3], and c_wire [0:3][0:3] Across 16 PEs",
            ha='center', va='center', fontsize=9.5, fontweight='bold', color=GRAY_LIGHT)

    # =========================================================================
    # 2. MAIN 4x4 GRID LAYOUT (x: 1.0 to 17.5, y: 1.0 to 16.0)
    # =========================================================================
    grid_panel = patches.FancyBboxPatch((0.8, 0.8), 16.8, 15.2, boxstyle="round,pad=0.08",
                                        facecolor=CARD_BG, edgecolor=GRAY_DARK, linewidth=1.5)
    ax.add_patch(grid_panel)

    grid_header = patches.Rectangle((0.8, 15.1), 16.8, 0.9, facecolor="#1e293b")
    ax.add_patch(grid_header)
    ax.text(9.2, 15.55, "HARDWARE SCHEMATIC: 16 PROCESSING ELEMENTS & INTERNAL WIRES MESH",
            ha='center', va='center', fontsize=10, fontweight='bold', color=WHITE)

    # Coordinates for the 4x4 PEs
    # Row centers: y = [13.2, 10.0, 6.8, 3.6]
    # Col centers: x = [4.2, 7.6, 11.0, 14.4]
    row_y = [13.2, 10.0, 6.8, 3.6]
    col_x = [4.2, 7.6, 11.0, 14.4]
    pe_w = 2.0
    pe_h = 1.9

    # -------------------------------------------------------------------------
    # Draw PEs (Boxes)
    # -------------------------------------------------------------------------
    for r in range(4):
        for c in range(4):
            px = col_x[c] - pe_w / 2
            py = row_y[r] - pe_h / 2
            pe_box = patches.FancyBboxPatch((px, py), pe_w, pe_h, boxstyle="round,pad=0.06",
                                            facecolor=PE_BG, edgecolor="#475569", linewidth=1.5)
            ax.add_patch(pe_box)

            # PE Title
            ax.text(col_x[c], row_y[r] + 0.65, f"PE [{r}][{c}]",
                    ha='center', va='center', fontsize=7.5, fontweight='bold', color=WHITE)

            # Port labels inside PE
            ax.text(px + 0.12, row_y[r], ".ain", ha='left', va='center', fontsize=5.8, color=CYAN, fontweight='bold')
            ax.text(px + pe_w - 0.12, row_y[r], ".aout", ha='right', va='center', fontsize=5.8, color=CYAN, fontweight='bold')
            ax.text(col_x[c], py + pe_h - 0.15, ".bin", ha='center', va='top', fontsize=5.8, color=AMBER, fontweight='bold')
            ax.text(col_x[c], py + 0.15, ".bout", ha='center', va='bottom', fontsize=5.8, color=AMBER, fontweight='bold')

            # Internal MAC equation
            ax.text(col_x[c], row_y[r] - 0.12, r"c <= c + a*b", ha='center', va='center',
                    fontsize=5.2, color="#94a3b8", fontfamily='monospace')
            ax.text(col_x[c], row_y[r] - 0.42, f".cout", ha='center', va='center',
                    fontsize=5.5, color=EMERALD, fontweight='bold')

    # -------------------------------------------------------------------------
    # Draw Horizontal A_WIRES (Cyan)
    # wire signed [W-1:0] a_wire [0:3][0:4];
    # -------------------------------------------------------------------------
    for r in range(4):
        y = row_y[r]

        # 1. Boundary Input: a_wire[r][0] from left chip pin
        x_start = 1.3
        x_pe0_in = col_x[0] - pe_w / 2
        ax.annotate("", xy=(x_pe0_in, y), xytext=(x_start, y),
                    arrowprops=dict(facecolor=CYAN, edgecolor=CYAN, width=2.0, headwidth=6))
        # Port tag on left
        pin_box = patches.FancyBboxPatch((x_start - 0.4, y - 0.35), 1.2, 0.7, boxstyle="round,pad=0.03",
                                         facecolor="#0369a1", edgecolor=CYAN, linewidth=1.2)
        ax.add_patch(pin_box)
        ax.text(x_start + 0.2, y, f"a_in_{r}", ha='center', va='center', fontsize=6.8, color=WHITE, fontweight='bold')
        ax.text((x_start + 0.8 + x_pe0_in)/2, y + 0.28, f"a_wire[{r}][0]", ha='center', va='bottom',
                fontsize=6.2, color=CYAN, fontweight='bold', fontfamily='monospace')

        # 2. Inter-PE Wires: a_wire[r][1], a_wire[r][2], a_wire[r][3]
        for c in range(3):
            x_out = col_x[c] + pe_w / 2
            x_in = col_x[c+1] - pe_w / 2
            ax.annotate("", xy=(x_in, y), xytext=(x_out, y),
                        arrowprops=dict(facecolor=CYAN, edgecolor=CYAN, width=1.8, headwidth=5))
            ax.text((x_out + x_in)/2, y + 0.25, f"a_wire[{r}][{c+1}]", ha='center', va='bottom',
                    fontsize=5.8, color=CYAN, fontweight='bold', fontfamily='monospace')

        # 3. Boundary Output: a_wire[r][4] exiting rightmost PE
        x_pe3_out = col_x[3] + pe_w / 2
        x_end = 16.9
        ax.annotate("", xy=(x_end, y), xytext=(x_pe3_out, y),
                    arrowprops=dict(facecolor=CYAN, edgecolor=CYAN, width=1.6, headwidth=5))
        ax.text((x_pe3_out + x_end)/2, y + 0.25, f"a_wire[{r}][4]", ha='center', va='bottom',
                fontsize=5.8, color=CYAN, fontfamily='monospace')
        ax.text(x_end + 0.05, y, "(exit)", ha='left', va='center', fontsize=5.2, color=GRAY_MID)

    # -------------------------------------------------------------------------
    # Draw Vertical B_WIRES (Amber)
    # wire signed [W-1:0] b_wire [0:4][0:3];
    # -------------------------------------------------------------------------
    for c in range(4):
        x = col_x[c]

        # 1. Boundary Input: b_wire[0][c] from top chip pin
        y_start = 14.8
        y_pe0_in = row_y[0] + pe_h / 2
        ax.annotate("", xy=(x, y_pe0_in), xytext=(x, y_start),
                    arrowprops=dict(facecolor=AMBER, edgecolor=AMBER, width=2.0, headwidth=6))
        # Port tag on top
        pin_box = patches.FancyBboxPatch((x - 0.55, y_start - 0.05), 1.1, 0.45, boxstyle="round,pad=0.03",
                                         facecolor="#b45309", edgecolor=AMBER, linewidth=1.2)
        ax.add_patch(pin_box)
        ax.text(x, y_start + 0.18, f"b_in_{c}", ha='center', va='center', fontsize=6.8, color=WHITE, fontweight='bold')
        ax.text(x + 0.18, (y_start + y_pe0_in)/2, f"b_wire[0][{c}]", ha='left', va='center',
                fontsize=6.0, color=AMBER, fontweight='bold', fontfamily='monospace')

        # 2. Inter-PE Wires: b_wire[1][c], b_wire[2][c], b_wire[3][c]
        for r in range(3):
            y_out = row_y[r] - pe_h / 2
            y_in = row_y[r+1] + pe_h / 2
            ax.annotate("", xy=(x, y_in), xytext=(x, y_out),
                        arrowprops=dict(facecolor=AMBER, edgecolor=AMBER, width=1.8, headwidth=5))
            ax.text(x + 0.18, (y_out + y_in)/2, f"b_wire[{r+1}][{c}]", ha='left', va='center',
                    fontsize=5.8, color=AMBER, fontweight='bold', fontfamily='monospace')

        # 3. Boundary Output: b_wire[4][c] exiting bottom PE
        y_pe3_out = row_y[3] - pe_h / 2
        y_end = 1.2
        ax.annotate("", xy=(x, y_end), xytext=(x, y_pe3_out),
                    arrowprops=dict(facecolor=AMBER, edgecolor=AMBER, width=1.6, headwidth=5))
        ax.text(x + 0.18, (y_pe3_out + y_end)/2, f"b_wire[4][{c}]", ha='left', va='center',
                fontsize=5.8, color=AMBER, fontfamily='monospace')
        ax.text(x, y_end - 0.15, "(exit)", ha='center', va='top', fontsize=5.2, color=GRAY_MID)

    # -------------------------------------------------------------------------
    # Draw Accumulator C_WIRES (Emerald)
    # wire signed [A-1:0] c_wire [0:3][0:3];
    # -------------------------------------------------------------------------
    for r in range(4):
        for c in range(4):
            cx = col_x[c]
            cy = row_y[r] - 0.65
            # Small green circle inside/under PE
            c_tag = patches.Circle((cx, cy), radius=0.18, facecolor="#047857", edgecolor=EMERALD, linewidth=1.2)
            ax.add_patch(c_tag)
            ax.text(cx, cy, "c", ha='center', va='center', fontsize=5.0, color=WHITE, fontweight='bold')
            ax.text(cx + 0.25, cy, f"c_wire[{r}][{c}] -> c_out_{r}{c}", ha='left', va='center',
                    fontsize=5.0, color=EMERALD, fontweight='bold', fontfamily='monospace')

    # =========================================================================
    # 3. RIGHT EXPLANATORY SIDE PANELS (x: 17.8 to 25.2)
    # =========================================================================

    # -------------------------------------------------------------------------
    # PANEL 1: WHY ARE THE DIMENSIONS [0:3][0:4] AND [0:4][0:3]? (The Fencepost Rule)
    # -------------------------------------------------------------------------
    card1 = patches.FancyBboxPatch((17.8, 9.8), 7.4, 6.2, boxstyle="round,pad=0.08",
                                   facecolor=CARD_BG, edgecolor=CYAN, linewidth=1.6)
    ax.add_patch(card1)
    h_c1 = patches.Rectangle((17.8, 15.1), 7.4, 0.9, facecolor=CYAN_DARK)
    ax.add_patch(h_c1)
    ax.text(21.5, 15.55, "1. THE 'FENCEPOST' RULE: WIRE DIMENSIONS",
            ha='center', va='center', fontsize=9.5, fontweight='bold', color=WHITE)

    ax.text(18.1, 14.5, "Q: Why does a 4x4 grid have 5 wires per line?", ha='left', va='center',
            fontsize=7.5, color=AMBER, fontweight='bold')

    ax.text(18.1, 13.9, "Consider 4 PEs in a single horizontal row:", ha='left', va='center',
            fontsize=6.8, color=GRAY_LIGHT)

    # Mini 1D row schematic inside Card 1
    # [Wire0] -> [PE 0] -> [Wire1] -> [PE 1] -> [Wire2] -> [PE 2] -> [Wire3] -> [PE 3] -> [Wire4]
    ax.text(18.1, 13.2, "Row r:  [in] -> [PE0] -> [PE1] -> [PE2] -> [PE3] -> [out]",
            ha='left', va='center', fontsize=6.2, color=CYAN, fontfamily='monospace', fontweight='bold')
    ax.text(18.1, 12.6, "Wires:    0       1       2       3       4",
            ha='left', va='center', fontsize=6.2, color=WHITE, fontfamily='monospace', fontweight='bold')

    ax.text(18.1, 11.9, "1. a_wire[r][0] = Left Chip Input (a_in_r)\n"
                         "2. a_wire[r][1] = PE0 aout -> PE1 ain\n"
                         "3. a_wire[r][2] = PE1 aout -> PE2 ain\n"
                         "4. a_wire[r][3] = PE2 aout -> PE3 ain\n"
                         "5. a_wire[r][4] = PE3 aout (right boundary exit)",
            ha='left', va='center', fontsize=6.2, color=GRAY_LIGHT, linespacing=1.35)

    ax.text(21.5, 10.2, "* 4 PEs need 5 wire segments! Hence: [0:3][0:4]",
            ha='center', va='center', fontsize=6.8, color=CYAN, fontweight='bold')

    # -------------------------------------------------------------------------
    # PANEL 2: DETAILED BREAKDOWN OF ALL THREE SIGNAL ARRAYS
    # -------------------------------------------------------------------------
    card2 = patches.FancyBboxPatch((17.8, 0.8), 7.4, 8.7, boxstyle="round,pad=0.08",
                                   facecolor=CARD_BG, edgecolor=EMERALD, linewidth=1.6)
    ax.add_patch(card2)
    h_c2 = patches.Rectangle((17.8, 8.6), 7.4, 0.9, facecolor=EMERALD_DARK)
    ax.add_patch(h_c2)
    ax.text(21.5, 9.05, "2. SIGNAL ARRAY SUMMARY & CONNECTIONS",
            ha='center', va='center', fontsize=9.5, fontweight='bold', color=WHITE)

    # A_WIRE
    ax.text(18.1, 8.1, "A) a_wire [0:3][0:4]  (Horizontal 16-bit)", ha='left', va='center',
            fontsize=7.2, color=CYAN, fontweight='bold')
    ax.text(18.3, 7.5, "* Role: Carries activations / row inputs across rows.\n"
                        "* Flow: Left -> Right with 1 clock cycle delay per PE.\n"
                        "* Port Mapping inside generate loop:\n"
                        "  .ain ( a_wire[r][c]   )\n"
                        "  .aout( a_wire[r][c+1] )",
            ha='left', va='center', fontsize=6.2, color=GRAY_LIGHT, linespacing=1.3)

    # B_WIRE
    ax.text(18.1, 6.0, "B) b_wire [0:4][0:3]  (Vertical 16-bit)", ha='left', va='center',
            fontsize=7.2, color=AMBER, fontweight='bold')
    ax.text(18.3, 5.4, "* Role: Carries filter weights down columns.\n"
                        "* Flow: Top -> Bottom with 1 clock cycle delay per PE.\n"
                        "* Port Mapping inside generate loop:\n"
                        "  .bin ( b_wire[r][c]   )\n"
                        "  .bout( b_wire[r+1][c] )",
            ha='left', va='center', fontsize=6.2, color=GRAY_LIGHT, linespacing=1.3)

    # C_WIRE
    ax.text(18.1, 3.9, "C) c_wire [0:3][0:3]  (Accumulators 32-bit)", ha='left', va='center',
            fontsize=7.2, color=EMERALD, fontweight='bold')
    ax.text(18.3, 3.3, "* Role: Captures the 32-bit accumulator of each PE.\n"
                        "* Count: 4 rows x 4 cols = 16 accumulators total.\n"
                        "* Port Mapping inside generate loop:\n"
                        "  .cout( c_wire[r][c] )\n"
                        "* Direct Pin Assignment:\n"
                        "  assign c_out_rc = c_wire[r][c];",
            ha='left', va='center', fontsize=6.2, color=GRAY_LIGHT, linespacing=1.3)

    # Bottom summary badge
    summary_badge = patches.FancyBboxPatch((18.1, 1.1), 6.8, 1.2, boxstyle="round,pad=0.05",
                                           facecolor="#0f172a", edgecolor=WHITE, linewidth=1.0)
    ax.add_patch(summary_badge)
    ax.text(21.5, 1.9, "VERILOG CODE INSTANTIATION CORRESPONDENCE", ha='center', va='center',
            fontsize=5.8, color=WHITE, fontweight='bold')
    ax.text(21.5, 1.4, ".ain(a_wire[r][c])    .aout(a_wire[r][c+1])\n.bin(b_wire[r][c])    .bout(b_wire[r+1][c])",
            ha='center', va='center', fontsize=5.8, color=CYAN, fontfamily='monospace')

    output_path = os.path.join(OUTPUT_DIR, "systolic_4x4_internal_wires_diagram.png")
    plt.savefig(output_path, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Diagram successfully generated at: {output_path}")

if __name__ == "__main__":
    generate_internal_wires_diagram()
