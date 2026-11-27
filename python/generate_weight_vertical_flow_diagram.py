# ============================================================================
# EE 224 Digital Systems - Weight Flow & Vertical Propagation Diagram (V2: Clean Spacing)
# ============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_weight_flow_diagram():
    fig = plt.figure(figsize=(26, 20), dpi=300)
    fig.patch.set_facecolor('#ffffff')

    gs = fig.add_gridspec(3, 1, height_ratios=[1.05, 1.45, 1.35], hspace=0.18)
    ax_top = fig.add_subplot(gs[0])
    ax_mid = fig.add_subplot(gs[1])
    ax_bot = fig.add_subplot(gs[2])

    for ax in [ax_top, ax_mid, ax_bot]:
        ax.set_xlim(0, 36)
        ax.axis('off')

    # =========================================================================
    # ROW 1: CONTROLLER, WEIGHT BUFFERS & COLUMN SKEW DELAYS
    # =========================================================================
    ax_top.set_ylim(0, 11)

    banner = patches.FancyBboxPatch((0.5, 9.4), 35.0, 1.4, boxstyle="round,pad=0.1",
                                    facecolor="#0f172a", edgecolor="none")
    ax_top.add_patch(banner)
    ax_top.text(18.0, 10.3, "HOW CONV1 WEIGHTS FLOW INTO AND DOWN THE 4x4 SYSTOLIC ARRAY",
                ha='center', va='center', fontsize=16, fontweight='bold', color="#38bdf8")
    ax_top.text(18.0, 9.75, "Weight Address Sequencer -> 4 Parallel Filter Buffers -> Column Skew Delays -> Vertical Propagation Down PEs (PE_0c -> PE_1c -> PE_2c -> PE_3c)",
                ha='center', va='center', fontsize=9.5, color="#cbd5e1")

    # Sequencer Box (Left)
    seq_box = patches.FancyBboxPatch((0.5, 0.6), 5.5, 8.2, boxstyle="round,pad=0.1",
                                     facecolor="#fff1f2", edgecolor="#e11d48", linewidth=1.5)
    ax_top.add_patch(seq_box)
    ax_top.add_patch(patches.Rectangle((0.5, 7.6), 5.5, 1.2, facecolor="#be123c"))
    ax_top.text(3.25, 8.2, "WEIGHT ADDRESS\nSEQUENCER", ha='center', va='center',
                fontsize=9.0, fontweight='bold', color="#ffffff")

    ax_top.text(3.25, 7.1, "Mod-9 Counter (k = 0..8):", ha='center', va='center', fontsize=7.5, fontweight='bold', color="#881337")
    tick_lines = [
        "Tick 1:  k = 0 -> Fetch W0",
        "Tick 2:  k = 1 -> Fetch W1",
        "Tick 3:  k = 2 -> Fetch W2",
        "Tick 4:  k = 3 -> Fetch W3",
        "Tick 5:  k = 4 -> Fetch W4",
        "Tick 6:  k = 5 -> Fetch W5",
        "Tick 7:  k = 6 -> Fetch W6",
        "Tick 8:  k = 7 -> Fetch W7",
        "Tick 9:  k = 8 -> Fetch W8"
    ]
    for i, tl in enumerate(tick_lines):
        ax_top.text(1.0, 6.4 - i*0.55, tl, fontsize=7.0, color="#0f172a", fontfamily='monospace')

    ax_top.text(3.25, 1.0, "Broadcasts address k\nto all 4 Filter Buffers!", ha='center', va='center',
                fontsize=7.0, color="#be123c", style='italic')

    # The 4 Filter Buffers (Middle)
    buf_meta = [
        {"name": "FILTER 0 BUFFER (Col 0)", "color": "#1d4ed8", "bg": "#eff6ff", "x": 6.8, "skew": "0 Delay (Direct Wire)"},
        {"name": "FILTER 1 BUFFER (Col 1)", "color": "#15803d", "bg": "#f0fdf4", "x": 13.8, "skew": "1 Clock Delay (1 Reg)"},
        {"name": "FILTER 2 BUFFER (Col 2)", "color": "#b45309", "bg": "#fffbeb", "x": 20.8, "skew": "2 Clock Delays (2 Regs)"},
        {"name": "FILTER 3 BUFFER (Col 3)", "color": "#7e22ce", "bg": "#faf5ff", "x": 27.8, "skew": "3 Clock Delays (3 Regs)"}
    ]

    for b in buf_meta:
        card = patches.FancyBboxPatch((b["x"], 0.6), 6.4, 8.2, boxstyle="round,pad=0.1",
                                     facecolor=b["bg"], edgecolor=b["color"], linewidth=1.5)
        ax_top.add_patch(card)
        ax_top.add_patch(patches.Rectangle((b["x"], 7.6), 6.4, 1.2, facecolor=b["color"]))
        ax_top.text(b["x"] + 3.2, 8.2, b["name"], ha='center', va='center',
                    fontsize=8.5, fontweight='bold', color="#ffffff")

        ax_top.text(b["x"] + 0.4, 7.1, "9 Trained Weights (Q8.8):", fontsize=7.2, fontweight='bold', color="#0f172a")
        ax_top.text(b["x"] + 0.4, 6.4, "W0, W1, W2 (Row 0 of 3x3)", fontsize=6.8, color="#334155")
        ax_top.text(b["x"] + 0.4, 5.8, "W3, W4, W5 (Row 1 of 3x3)", fontsize=6.8, color="#334155")
        ax_top.text(b["x"] + 0.4, 5.2, "W6, W7, W8 (Row 2 of 3x3)", fontsize=6.8, color="#334155")

        ax_top.text(b["x"] + 0.4, 4.3, "Column Skew Circuitry:", fontsize=7.2, fontweight='bold', color="#0f172a")
        ax_top.text(b["x"] + 0.4, 3.6, b["skew"], fontsize=7.0, color=b["color"], fontweight='bold')

        if "0 Delay" in b["skew"]:
            ax_top.plot([b["x"] + 1.0, b["x"] + 5.4], [2.4, 2.4], color=b["color"], linewidth=2.5)
            ax_top.text(b["x"] + 3.2, 2.7, "Direct Wire -> b_in_0", ha='center', va='center', fontsize=6.8, color=b["color"])
        elif "1 Clock" in b["skew"]:
            ax_top.add_patch(patches.Rectangle((b["x"] + 2.0, 1.9), 2.4, 1.0, facecolor="#ffffff", edgecolor=b["color"], linewidth=1.5))
            ax_top.text(b["x"] + 3.2, 2.4, "DFF (Delay 1)", ha='center', va='center', fontsize=6.8, fontweight='bold', color=b["color"])
        elif "2 Clock" in b["skew"]:
            ax_top.add_patch(patches.Rectangle((b["x"] + 0.8, 1.9), 2.0, 1.0, facecolor="#ffffff", edgecolor=b["color"], linewidth=1.5))
            ax_top.text(b["x"] + 1.8, 2.4, "DFF 1", ha='center', va='center', fontsize=6.5, fontweight='bold', color=b["color"])
            ax_top.add_patch(patches.Rectangle((b["x"] + 3.6, 1.9), 2.0, 1.0, facecolor="#ffffff", edgecolor=b["color"], linewidth=1.5))
            ax_top.text(b["x"] + 4.6, 2.4, "DFF 2", ha='center', va='center', fontsize=6.5, fontweight='bold', color=b["color"])
        elif "3 Clock" in b["skew"]:
            ax_top.add_patch(patches.Rectangle((b["x"] + 0.6, 1.9), 1.6, 1.0, facecolor="#ffffff", edgecolor=b["color"], linewidth=1.5))
            ax_top.text(b["x"] + 1.4, 2.4, "DFF1", ha='center', va='center', fontsize=6.0, fontweight='bold', color=b["color"])
            ax_top.add_patch(patches.Rectangle((b["x"] + 2.4, 1.9), 1.6, 1.0, facecolor="#ffffff", edgecolor=b["color"], linewidth=1.5))
            ax_top.text(b["x"] + 3.2, 2.4, "DFF2", ha='center', va='center', fontsize=6.0, fontweight='bold', color=b["color"])
            ax_top.add_patch(patches.Rectangle((b["x"] + 4.2, 1.9), 1.6, 1.0, facecolor="#ffffff", edgecolor=b["color"], linewidth=1.5))
            ax_top.text(b["x"] + 5.0, 2.4, "DFF3", ha='center', va='center', fontsize=6.0, fontweight='bold', color=b["color"])

        ax_top.text(b["x"] + 3.2, 1.1, f"Feeds Port b_in_{buf_meta.index(b)}", ha='center', va='center',
                    fontsize=7.2, fontweight='bold', color=b["color"])

    # =========================================================================
    # ROW 2: THE 4x4 SYSTOLIC ARRAY SHOWING VERTICAL WEIGHT FLOW
    # =========================================================================
    ax_mid.set_ylim(0, 13)

    sec2_hdr = patches.FancyBboxPatch((0.5, 12.0), 35.0, 0.7, boxstyle="round,pad=0.08",
                                     facecolor="#1e293b", edgecolor="#334155")
    ax_mid.add_patch(sec2_hdr)
    ax_mid.text(1.2, 12.35, "PHASE 2: VERTICAL WEIGHT PROPAGATION INSIDE THE 4x4 SYSTOLIC ARRAY MESH",
                ha='left', va='center', fontsize=10.5, fontweight='bold', color="#f8fafc")
    ax_mid.text(34.8, 12.35, "RULE: Weights NEVER move sideways! They ONLY propagate STRAIGHT DOWN each column via bout <= bin",
                ha='right', va='center', fontsize=8.5, color="#38bdf8")

    pe_w = 6.2
    pe_h = 2.0
    col_xs = [6.9, 13.9, 20.9, 27.9]
    # Shifted down slightly to leave plenty of room for top column headers!
    row_ys = [8.4, 5.8, 3.2, 0.6]

    # Draw Column Headers at top of Array
    col_names = [
        "Col 0: Filter 0 Weights\n(b_in_0 enters here)",
        "Col 1: Filter 1 Weights\n(b_in_1 enters here)",
        "Col 2: Filter 2 Weights\n(b_in_2 enters here)",
        "Col 3: Filter 3 Weights\n(b_in_3 enters here)"
    ]
    for c, cx in enumerate(col_xs):
        ax_mid.text(cx + pe_w/2, 11.35, col_names[c], ha='center', va='center',
                    fontsize=8.0, fontweight='bold', color=buf_meta[c]["color"])
        # Arrow entering top of column
        ax_mid.annotate("", xy=(cx + pe_w/2, 10.55), xytext=(cx + pe_w/2, 10.95),
                        arrowprops=dict(facecolor=buf_meta[c]["color"], edgecolor=buf_meta[c]["color"], width=2.5, headwidth=7))

    # Draw Row Labels on Left (Pixels)
    row_labels = [
        "Row 0 (Patch 0)\na_in_0 ->",
        "Row 1 (Patch 1)\na_in_1 ->",
        "Row 2 (Patch 2)\na_in_2 ->",
        "Row 3 (Patch 3)\na_in_3 ->"
    ]
    for r, ry in enumerate(row_ys):
        ax_mid.text(4.2, ry + pe_h/2, row_labels[r], ha='right', va='center',
                    fontsize=7.5, fontweight='bold', color="#0f172a")
        ax_mid.annotate("", xy=(6.6, ry + pe_h/2), xytext=(4.5, ry + pe_h/2),
                        arrowprops=dict(facecolor="#2563eb", edgecolor="#2563eb", width=2.5, headwidth=7))

    for r in range(4):
        for c in range(4):
            cx = col_xs[c]
            ry = row_ys[r]

            pe_card = patches.FancyBboxPatch((cx, ry), pe_w, pe_h, boxstyle="round,pad=0.08",
                                            facecolor="#ffffff", edgecolor="#94a3b8", linewidth=1.2)
            ax_mid.add_patch(pe_card)

            # PE Title
            ax_mid.text(cx + 0.3, ry + 1.6, f"PE({r},{c})", fontsize=7.5, fontweight='bold', color="#0f172a")

            # Content inside PE
            ax_mid.text(cx + pe_w/2, ry + 1.2, f"MAC: cout <= cout + (a * b)", ha='center', va='center',
                        fontsize=6.8, color="#059669", fontfamily='monospace')
            ax_mid.text(cx + pe_w/2, ry + 0.65, f"Down: bout <= bin  (Filter {c})", ha='center', va='center',
                        fontsize=6.8, color=buf_meta[c]["color"], fontweight='bold', fontfamily='monospace')
            ax_mid.text(cx + pe_w/2, ry + 0.2, f"Right: aout <= ain  (Patch {r})", ha='center', va='center',
                        fontsize=6.2, color="#2563eb", fontfamily='monospace')

            # Vertical Weight Flow Arrows (Straight Down!)
            if r < 3:
                ax_mid.annotate("", xy=(cx + pe_w/2, ry - 0.55), xytext=(cx + pe_w/2, ry),
                                arrowprops=dict(facecolor=buf_meta[c]["color"], edgecolor=buf_meta[c]["color"], width=2.5, headwidth=7))
                ax_mid.text(cx + pe_w/2 + 0.9, ry - 0.28, "bout", ha='center', va='center',
                            fontsize=6.0, color=buf_meta[c]["color"], fontweight='bold')

            # Horizontal Pixel Flow Arrows (Straight Right!)
            if c < 3:
                ax_mid.annotate("", xy=(cx + pe_w + 0.65, ry + pe_h/2), xytext=(cx + pe_w, ry + pe_h/2),
                                arrowprops=dict(facecolor="#2563eb", edgecolor="#2563eb", width=2.0, headwidth=6))

    # =========================================================================
    # ROW 3: COMPLETE CYCLE-BY-CYCLE WEIGHT TIMING TABLE
    # =========================================================================
    ax_bot.set_ylim(0, 11)

    sec3_hdr = patches.FancyBboxPatch((0.5, 9.8), 35.0, 0.7, boxstyle="round,pad=0.08",
                                     facecolor="#1e1b4b", edgecolor="#3730a3")
    ax_bot.add_patch(sec3_hdr)
    ax_bot.text(1.2, 10.15, "PHASE 3: COMPLETE CYCLE-BY-CYCLE TIMING TABLE OF WEIGHTS IN ALL 4 ROWS",
                ha='left', va='center', fontsize=10.5, fontweight='bold', color="#e0e7ff")
    ax_bot.text(34.8, 10.15, "Look at Column 0: Notice how W0 flows from PE(0,0) at Tick 1 -> PE(1,0) at Tick 2 -> PE(2,0) at Tick 3 -> PE(3,0) at Tick 4!",
                ha='right', va='center', fontsize=8.5, color="#a5b4fc")

    t_x = 0.5
    t_y = 0.6
    t_w = 35.0
    t_h = 8.8

    tbl_box = patches.FancyBboxPatch((t_x, t_y), t_w, t_h, boxstyle="round,pad=0.08",
                                     facecolor="#f8fafc", edgecolor="#cbd5e1", linewidth=1.2)
    ax_bot.add_patch(tbl_box)

    headers = [
        "Clock Tick",
        "Row 0: PE(0,0)", "Row 1: PE(1,0)", "Row 2: PE(2,0)", "Row 3: PE(3,0)",
        "Row 0: PE(0,1)", "Row 1: PE(1,1)", "Row 2: PE(2,1)", "Row 3: PE(3,1)",
        "Hardware Wavefront Execution Description"
    ]
    col_x_pos = [1.5, 4.5, 7.5, 10.5, 13.5, 16.5, 19.5, 22.5, 25.5, 30.5]

    ax_bot.add_patch(patches.Rectangle((t_x, 8.4), t_w, 0.9, facecolor="#334155"))
    for h, cx in zip(headers, col_x_pos):
        ax_bot.text(cx, 8.85, h, ha='center', va='center', fontsize=7.2, fontweight='bold', color="#ffffff")

    timing_data = [
        ("Tick 1",  "W0 (F0)", "0",       "0",       "0",       "0 (skew)", "0",       "0",       "0",       "Weight W0 of Filter 0 enters PE(0,0). Col 1 waits on skew register."),
        ("Tick 2",  "W1 (F0)", "W0 (F0)", "0",       "0",       "W0 (F1)",  "0",       "0",       "0",       "W0 moves DOWN to PE(1,0). Next weight W1 enters PE(0,0). Col 1 begins!"),
        ("Tick 3",  "W2 (F0)", "W1 (F0)", "W0 (F0)", "0",       "W1 (F1)",  "W0 (F1)", "0",       "0",       "W0 moves DOWN to PE(2,0). W1 reaches PE(1,0). Col 2 begins!"),
        ("Tick 4",  "W3 (F0)", "W2 (F0)", "W1 (F0)", "W0 (F0)", "W2 (F1)",  "W1 (F1)", "W0 (F1)", "0",       "W0 reaches BOTTOM corner PE(3,0)! All 4 rows of Col 0 actively computing!"),
        ("Tick 5",  "W4 (F0)", "W3 (F0)", "W2 (F0)", "W1 (F0)", "W3 (F1)",  "W2 (F1)", "W1 (F1)", "W0 (F1)", "W0 reaches PE(3,1). Massive parallelism across all active PEs."),
        ("Tick 6",  "W5 (F0)", "W4 (F0)", "W3 (F0)", "W2 (F0)", "W4 (F1)",  "W3 (F1)", "W2 (F1)", "W1 (F1)", "Weight stream flowing continuous: 16 multiplications occurring simultaneously."),
        ("Tick 7",  "W6 (F0)", "W5 (F0)", "W4 (F0)", "W3 (F0)", "W5 (F1)",  "W4 (F1)", "W3 (F1)", "W2 (F1)", "W0 reaches corner PE(3,3)! Full 4x4 array is 100% active!"),
        ("Tick 8",  "W7 (F0)", "W6 (F0)", "W5 (F0)", "W4 (F0)", "W6 (F1)",  "W5 (F1)", "W4 (F1)", "W3 (F1)", "Filter weights near completion: W7 entering top, W4 reaching bottom."),
        ("Tick 9",  "W8 (F0)", "W7 (F0)", "W6 (F0)", "W5 (F0)", "W7 (F1)",  "W6 (F1)", "W5 (F1)", "W4 (F1)", "FINAL WEIGHT W8 enters PE(0,0)! Complete 9-weight set in pipeline."),
        ("Tick 10", "Done (C)", "W8 (F0)", "W7 (F0)", "W6 (F0)", "W8 (F1)",  "W7 (F1)", "W6 (F1)", "W5 (F1)", "PE(0,0) ACCUMULATION FINISHED! cout_00 valid and ready for writeback!")
    ]

    for r_idx, row in enumerate(timing_data):
        ry = 7.7 - r_idx * 0.76
        bg_col = "#ffffff" if r_idx % 2 == 0 else "#f1f5f9"
        ax_bot.add_patch(patches.Rectangle((t_x, ry - 0.35), t_w, 0.72, facecolor=bg_col, edgecolor="none"))

        for c_idx, (val, cx) in enumerate(zip(row, col_x_pos)):
            is_bold = "W0" in val or "W8" in val or "Tick" in val or "FINISHED" in val
            f_col = "#1d4ed8" if "F0" in val else ("#15803d" if "F1" in val else ("#0f172a" if "Tick" in val else "#334155"))
            if "FINISHED" in val:
                f_col = "#b91c1c"
            ax_bot.text(cx, ry, val, ha='center', va='center',
                        fontsize=6.8, fontweight='bold' if is_bold else 'normal', color=f_col)

    ax_bot.text(18.0, 0.18, "SUMMARY OF RULE: In Column c, PE(0,c) receives the weight first. On the next clock cycle, that weight drops DOWN to PE(1,c), then to PE(2,c), then to PE(3,c)!",
                ha='center', va='center', fontsize=8.2, fontweight='bold', color="#0f172a")

    output_path = os.path.join(OUTPUT_DIR, "weight_vertical_propagation_timing_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Successfully generated weight flow diagram at: {output_path}")

if __name__ == "__main__":
    generate_weight_flow_diagram()
