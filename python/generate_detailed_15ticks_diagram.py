# ============================================================================
# Generate Ultra-Detailed Architecture Diagram: 4 Patches (9 Regs Each)
# Connected to 4x4 Systolic Array with Complete 15-Tick Mathematical Proof
# ============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def draw_complete_15ticks_proof():
    fig = plt.figure(figsize=(22, 13), dpi=300)
    fig.patch.set_facecolor('#ffffff')

    # Create two subplots: Top for Hardware Wiring Diagram, Bottom for 15-Tick Timing Table
    gs = fig.add_gridspec(2, 1, height_ratios=[1.2, 1.0], hspace=0.25)
    ax_top = fig.add_subplot(gs[0])
    ax_bot = fig.add_subplot(gs[1])

    # ==================== TOP SUBPLOT: HARDWARE WIRING DIAGRAM ====================
    ax_top.set_xlim(0, 36)
    ax_top.set_ylim(0, 16)
    ax_top.axis('off')
    ax_top.set_title("Physical Hardware Wiring: 4 Patches (9 Registers Each) Connected to 4x4 Systolic Array via Skew Delay Units",
                     fontsize=14, fontweight='bold', color="#1e3a8a", pad=12)

    # 1. Draw 4 Patch Buffers (Left side)
    patch_colors = ["#fee2e2", "#ffedd5", "#fef9c3", "#ecfdf5"]
    patch_borders = ["#dc2626", "#ea580c", "#ca8a04", "#059669"]

    for p in range(4):
        y_base = 12.0 - p * 3.2
        # Patch main container
        p_box = patches.FancyBboxPatch((0.5, y_base-0.2), 9.0, 2.4, boxstyle="round,pad=0.15",
                                       facecolor=patch_colors[p], edgecolor=patch_borders[p], linewidth=2.0)
        ax_top.add_patch(p_box)
        ax_top.text(1.2, y_base + 1.8, f"PATCH {p} BUFFER (9 Registers)", fontsize=9.5, fontweight='bold', color=patch_borders[p])
        ax_top.text(1.2, y_base + 1.35, f"Holds 9 pixels: [R0 .. R8] (16-bit)", fontsize=7.5, fontstyle='italic', color="#475569")

        # 9 internal registers inside each patch
        for r in range(9):
            rx = 0.8 + r * 0.95
            ry = y_base + 0.1
            r_rect = patches.Rectangle((rx, ry), 0.85, 0.95, facecolor="#ffffff", edgecolor=patch_borders[p], linewidth=1.2)
            ax_top.add_patch(r_rect)
            ax_top.text(rx + 0.42, ry + 0.55, f"R{r}", ha='center', va='center', fontsize=7.5, fontweight='bold', color=patch_borders[p])
            ax_top.text(rx + 0.42, ry + 0.22, f"P_{p*1+r*28 if r>=3 else r}", ha='center', va='center', fontsize=6.0, color="#64748b")

    # 2. Draw Row Skewing Delay Units (Middle)
    ax_top.text(12.5, 14.8, "ROW SKEW UNIT\n(Staggering Delays)", ha='center', va='center',
                fontsize=9.5, fontweight='bold', color="#b45309")

    skew_delays = [0, 1, 2, 3]
    for p in range(4):
        y_base = 12.0 - p * 3.2 + 0.55
        # Arrow from patch to skew
        ax_top.annotate("", xy=(10.5, y_base), xytext=(9.5, y_base),
                        arrowprops=dict(arrowstyle="->", color=patch_borders[p], lw=2.0))

        # Skew box
        d_box = patches.FancyBboxPatch((10.5, y_base-0.45), 4.0, 0.9, boxstyle="round,pad=0.08",
                                       facecolor="#fffbeb", edgecolor="#d97706", linewidth=1.5)
        ax_top.add_patch(d_box)
        delay_txt = "0 delay (Direct Wire)" if p == 0 else f"{p} DFF Delay (Z^{{-{p}}})"
        ax_top.text(12.5, y_base, f"Row {p}: {delay_txt}", ha='center', va='center',
                    fontsize=8.0, fontweight='bold', color="#92400e")

        # Arrow from skew to systolic array
        ax_top.annotate("", xy=(16.8, y_base), xytext=(14.5, y_base),
                        arrowprops=dict(arrowstyle="->", color=patch_borders[p], lw=2.0))
        ax_top.text(15.65, y_base+0.35, f"a_in_{p}", ha='center', fontsize=8.0, fontweight='bold', color=patch_borders[p])

    # 3. Draw 4x4 Systolic Array (Right side)
    array_bg = patches.FancyBboxPatch((16.8, 0.5), 18.5, 14.2, boxstyle="round,pad=0.2",
                                      facecolor="#f0f9ff", edgecolor="#0284c7", linewidth=2.5)
    ax_top.add_patch(array_bg)
    ax_top.text(26.05, 14.2, "4x4 SYSTOLIC ARRAY FABRIC (16 Multiply-Accumulate PEs)",
                ha='center', va='center', fontsize=11, fontweight='bold', color="#0369a1")

    # Column Skew Units on top of array
    col_skew_delays = ["0 delay", "1 DFF", "2 DFFs", "3 DFFs"]
    for c in range(4):
        cx = 18.5 + c * 3.8
        col_box = patches.Rectangle((cx-1.0, 12.2), 2.0, 1.2, facecolor="#fef3c7", edgecolor="#d97706", linewidth=1.4)
        ax_top.add_patch(col_box)
        ax_top.text(cx, 13.0, f"Filter {c} (Col {c})", ha='center', va='center', fontsize=7.5, fontweight='bold', color="#92400e")
        ax_top.text(cx, 12.5, col_skew_delays[c], ha='center', va='center', fontsize=7.0, color="#b45309")
        # Arrow down into PE(0, c)
        ax_top.annotate("", xy=(cx, 11.2), xytext=(cx, 12.2),
                        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.8))
        ax_top.text(cx+0.4, 11.7, f"b_in_{c}", fontsize=7.5, fontweight='bold', color="#dc2626")

    # 16 PEs inside Array
    arrival_ticks = {
        (0,0): 1, (0,1): 2, (0,2): 3, (0,3): 4,
        (1,0): 2, (1,1): 3, (1,2): 4, (1,3): 5,
        (2,0): 3, (2,1): 4, (2,2): 5, (2,3): 6,
        (3,0): 4, (3,1): 5, (3,2): 6, (3,3): 7
    }

    pe_pos = {}
    for r in range(4):
        for c in range(4):
            px = 18.5 + c * 3.8
            py = 9.8 - r * 2.7
            pe_pos[(r, c)] = (px, py)
            tick = arrival_ticks[(r, c)]

            # Highlight corner PE(3,3) in bright magenta, PE(0,0) in green
            fc = "#dcfce7" if (r, c) == (0, 0) else ("#fae8ff" if (r, c) == (3, 3) else "#ffffff")
            ec = "#16a34a" if (r, c) == (0, 0) else ("#c026d3" if (r, c) == (3, 3) else "#0284c7")

            pe_card = patches.FancyBboxPatch((px-1.3, py-1.0), 2.6, 2.0, boxstyle="round,pad=0.1",
                                             facecolor=fc, edgecolor=ec, linewidth=1.8)
            ax_top.add_patch(pe_card)
            ax_top.text(px, py+0.6, f"PE({r},{c})", ha='center', va='center', fontsize=9.0, fontweight='bold', color="#0f172a")
            ax_top.text(px, py+0.15, "16x16 Mult + Add", ha='center', va='center', fontsize=6.8, color="#475569")
            ax_top.text(px, py-0.3, f"Starts: Tick {tick}", ha='center', va='center', fontsize=7.5, fontweight='bold', color=ec)
            ax_top.text(px, py-0.7, f"Finishes: Tick {tick+8}", ha='center', va='center', fontsize=7.0, fontweight='bold', color="#334155")

    # Connect internal PE arrows
    for r in range(4):
        for c in range(3):
            x1, y1 = pe_pos[(r, c)]
            x2, y2 = pe_pos[(r, c+1)]
            ax_top.annotate("", xy=(x2-1.3, y1), xytext=(x1+1.3, y1),
                            arrowprops=dict(arrowstyle="->", color="#2563eb", lw=1.5))
    for c in range(4):
        for r in range(3):
            x1, y1 = pe_pos[(r, c)]
            x2, y2 = pe_pos[(r+1, c)]
            ax_top.annotate("", xy=(x1, y2+1.0), xytext=(x1, y1-1.0),
                            arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.5))

    # Output callout for corner PE(3,3)
    ax_top.annotate("", xy=(34.0, 1.7), xytext=(31.1, 1.7),
                    arrowprops=dict(arrowstyle="->", color="#c026d3", lw=2.5))
    ax_top.text(34.2, 1.7, "c_out_33 VALID\nAT EXACTLY TICK 15!", va='center', fontsize=8.5, fontweight='bold', color="#c026d3")

    # ==================== BOTTOM SUBPLOT: COMPLETE 15-TICK TIMING TABLE ====================
    ax_bot.set_xlim(0, 36)
    ax_bot.set_ylim(-1.0, 16.5)
    ax_bot.axis('off')
    ax_bot.set_title("Exhaustive Clock-by-Clock Timing Table (Tick 1 to Tick 15 Proof)",
                     fontsize=13, fontweight='bold', color="#1e3a8a", pad=10)

    # Column Headers
    table_headers = [
        "Clock\nTick",
        "Row 0 (Patch 0)\na_in_0 (0 delay)",
        "Row 1 (Patch 1)\na_in_1 (1 delay)",
        "Row 2 (Patch 2)\na_in_2 (2 delay)",
        "Row 3 (Patch 3)\na_in_3 (3 delay)",
        "Top-Left PE(0,0)\nAction",
        "Bottom-Right PE(3,3)\nExact Status & Action",
        "Batch Progress\nState"
    ]
    t_cols = [1.5, 5.2, 9.2, 13.2, 17.2, 21.8, 28.5, 33.8]

    # Draw header bar
    t_header_box = patches.FancyBboxPatch((0.4, 14.8), 35.2, 1.4, boxstyle="square,pad=0.0",
                                          facecolor="#1e3a8a", edgecolor="none")
    ax_bot.add_patch(t_header_box)
    for h, x in zip(table_headers, t_cols):
        ax_bot.text(x, 15.5, h, ha='center', va='center', fontsize=7.8, fontweight='bold', color="#ffffff")

    # Table Data for Ticks 1 to 15
    table_rows = [
        ("Tick 1",  "Patch0[R0]", "Idle (Delay 1)", "Idle (Delay 1)", "Idle (Delay 1)", "Pixel 0 x Weight 0", "WAITING (Travel Delay 1)", "Wave starts at PE(0,0)"),
        ("Tick 2",  "Patch0[R1]", "Patch1[R0]",     "Idle (Delay 2)", "Idle (Delay 2)", "Pixel 1 x Weight 1", "WAITING (Travel Delay 2)", "Wave reaches PE(0,1), PE(1,0)"),
        ("Tick 3",  "Patch0[R2]", "Patch1[R1]",     "Patch2[R0]",     "Idle (Delay 3)", "Pixel 2 x Weight 2", "WAITING (Travel Delay 3)", "Wave reaches diagonal 3"),
        ("Tick 4",  "Patch0[R3]", "Patch1[R2]",     "Patch2[R1]",     "Patch3[R0]",     "Pixel 3 x Weight 3", "WAITING (Travel Delay 4)", "Row 3 delay ends; Patch 3 enters!"),
        ("Tick 5",  "Patch0[R4]", "Patch1[R3]",     "Patch2[R2]",     "Patch3[R1]",     "Pixel 4 x Weight 4", "WAITING (Travel Delay 5)", "Wave reaches diagonal 5"),
        ("Tick 6",  "Patch0[R5]", "Patch1[R4]",     "Patch2[R3]",     "Patch3[R2]",     "Pixel 5 x Weight 5", "WAITING (Travel Delay 6)", "Wave at PE(2,3), PE(3,2) [Next is PE(3,3)]"),
        ("Tick 7",  "Patch0[R6]", "Patch1[R5]",     "Patch2[R4]",     "Patch3[R3]",     "Pixel 6 x Weight 6", "STARTS! Computes Pixel 0 x Weight 0", "6-Cycle Delay Over! PE(3,3) begins!"),
        ("Tick 8",  "Patch0[R7]", "Patch1[R6]",     "Patch2[R5]",     "Patch3[R4]",     "Pixel 7 x Weight 7", "Computes Pixel 1 x Weight 1", "PE(3,3) accumulates term 2"),
        ("Tick 9",  "Patch0[R8]", "Patch1[R7]",     "Patch2[R6]",     "Patch3[R5]",     "Pixel 8 x Weight 8 (PE00 DONE!)", "Computes Pixel 2 x Weight 2", "Patch 0 stream finishes!"),
        ("Tick 10", "Draining",   "Patch1[R8]",     "Patch2[R7]",     "Patch3[R6]",     "PE(0,0) cout valid", "Computes Pixel 3 x Weight 3", "Patch 1 stream finishes!"),
        ("Tick 11", "Draining",   "Draining",       "Patch2[R8]",     "Patch3[R7]",     "Idle",               "Computes Pixel 4 x Weight 4", "Patch 2 stream finishes!"),
        ("Tick 12", "Draining",   "Draining",       "Draining",       "Patch3[R8]",     "Idle",               "Computes Pixel 5 x Weight 5", "Patch 3 stream finishes!"),
        ("Tick 13", "Draining",   "Draining",       "Draining",       "Draining",       "Idle",               "Computes Pixel 6 x Weight 6", "Corner accumulating term 7"),
        ("Tick 14", "Draining",   "Draining",       "Draining",       "Draining",       "Idle",               "Computes Pixel 7 x Weight 7", "Corner accumulating term 8"),
        ("Tick 15", "COMPLETE",   "COMPLETE",       "COMPLETE",       "COMPLETE",       "c_out_00 VALID",     "Computes Pixel 8 x Weight 8 (DONE!)", "ALL 16 ACCUMULATORS 100% VALID!")
    ]

    for idx, (t, r0, r1, r2, r3, pe00, pe33, state) in enumerate(table_rows):
        y = 13.9 - idx * 0.98
        # Highlight Tick 7 and Tick 15
        if idx == 6:
            row_bg, border_c, lw = "#fdf4ff", "#c026d3", 1.5
        elif idx == 14:
            row_bg, border_c, lw = "#f0fdf4", "#16a34a", 2.0
        else:
            row_bg = "#f8fafc" if idx % 2 == 0 else "#ffffff"
            border_c, lw = "#e2e8f0", 0.8

        r_rect = patches.Rectangle((0.4, y-0.4), 35.2, 0.88, facecolor=row_bg, edgecolor=border_c, linewidth=lw)
        ax_bot.add_patch(r_rect)

        font_w = 'bold' if idx in [6, 14] else 'normal'
        tick_c = "#c026d3" if idx == 6 else ("#16a34a" if idx == 14 else "#0f172a")

        ax_bot.text(t_cols[0], y+0.05, t, ha='center', va='center', fontsize=7.5, fontweight='bold', color=tick_c)
        ax_bot.text(t_cols[1], y+0.05, r0, ha='center', va='center', fontsize=7.2, color="#0f172a")
        ax_bot.text(t_cols[2], y+0.05, r1, ha='center', va='center', fontsize=7.2, color="#0f172a")
        ax_bot.text(t_cols[3], y+0.05, r2, ha='center', va='center', fontsize=7.2, color="#0f172a")
        ax_bot.text(t_cols[4], y+0.05, r3, ha='center', va='center', fontsize=7.2, color="#0f172a")
        ax_bot.text(t_cols[5], y+0.05, pe00, ha='center', va='center', fontsize=7.2, color="#1e3a8a")
        ax_bot.text(t_cols[6], y+0.05, pe33, ha='center', va='center', fontsize=7.2, fontweight=font_w, color=tick_c)
        ax_bot.text(t_cols[7], y+0.05, state, ha='center', va='center', fontsize=7.0, fontstyle='italic', color="#334155")

    out_file = os.path.join(OUTPUT_DIR, "complete_15_ticks_detailed_proof_diagram.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Generated Complete 15-Ticks Proof Diagram at: {out_file}")

if __name__ == "__main__":
    draw_complete_15ticks_proof()
