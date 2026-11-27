# ============================================================================
# EE 224 Digital Systems - Complete Hardware bin (Weight) Circuitry
# & 4 Weight Blocks from CNN Training Diagram Generator (V2: Clean Column Alignment)
# ============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_bin_circuitry_diagram():
    # 28 x 18.5 inches for ultra-sharp publication clarity
    fig = plt.figure(figsize=(28, 18.5), dpi=300)
    fig.patch.set_facecolor('#ffffff')

    # Grid layout: 3 main vertical sections
    # Row 1 (Height ratio 1.05): Top banner + The 4 Trained Weight Blocks
    # Row 2 (Height ratio 1.65): Physical Hardware bin Circuitry (Aligned 4-Column Datapaths)
    # Row 3 (Height ratio 1.00): Cycle-by-Cycle Timing Table & Diagonal Wavefront Synchrony
    gs = fig.add_gridspec(3, 1, height_ratios=[1.05, 1.65, 1.0], hspace=0.18)
    ax_top = fig.add_subplot(gs[0])
    ax_mid = fig.add_subplot(gs[1])
    ax_bot = fig.add_subplot(gs[2])

    # =========================================================================
    # ROW 1: THE 4 WEIGHT BLOCKS PRODUCED DURING TRAINING & QUANTIZATION
    # =========================================================================
    ax_top.set_xlim(0, 36)
    ax_top.set_ylim(0, 11)
    ax_top.axis('off')

    # Main Header
    banner = patches.FancyBboxPatch((0.5, 9.3), 35.0, 1.5, boxstyle="round,pad=0.12",
                                    facecolor="#1e3a8a", edgecolor="none")
    ax_top.add_patch(banner)
    ax_top.text(18.0, 10.25, "CNN TRAINING TO HARDWARE: THE 4 WEIGHT BLOCKS & 'WEIGHTS MAKING' PIPELINE",
                ha='center', va='center', fontsize=16, fontweight='bold', color="#ffffff")
    ax_top.text(18.0, 9.65, "Trained PyTorch FP32 Tensors -> Symmetric Fixed-Point Quantization (Q8.8) -> im2col Weight Matrix Transformation -> 4-Column Systolic Tiling",
                ha='center', va='center', fontsize=9.5, color="#cbd5e1")

    # 4 Weight Blocks Boxes
    blocks_meta = [
        {
            "name": "BLOCK 1: Conv1 Weight Tensor",
            "pytorch": "Tensor: [5, 1, 3, 3] (Float32)",
            "params": "45 weights + 5 biases (5 filters)",
            "scale": "Scale Sw1 = 152.83 (Q8.8)",
            "unrolled": "Matrix B_conv1: [9 x 5]",
            "tile": "Tile 1: [9 x 4] (Filters 0..3) -> HW DUT\nTile 2: [9 x 1] (Filter 4 + 3 zero cols)",
            "color_bg": "#eff6ff", "color_border": "#2563eb", "color_hdr": "#1d4ed8",
            "badge": "TARGET HARDWARE BENCHMARK (tb_cnn_inference.v)",
            "badge_color": "#1e40af"
        },
        {
            "name": "BLOCK 2: Conv2 Weight Tensor",
            "pytorch": "Tensor: [10, 5, 3, 3] (Float32)",
            "params": "450 weights + 10 biases (10 filters)",
            "scale": "Scale Sw2 = 163.76 (Q8.8)",
            "unrolled": "Matrix B_conv2: [45 x 10]",
            "tile": "Tile 1: [45 x 4] (Filters 0..3)\nTile 2: [45 x 4] (Filters 4..7)\nTile 3: [45 x 2] (Filters 8..9 + 2 zeros)",
            "color_bg": "#f0fdf4", "color_border": "#16a34a", "color_hdr": "#15803d",
            "badge": "3 SEQUENTIAL 4-COLUMN TILES",
            "badge_color": "#15803d"
        },
        {
            "name": "BLOCK 3: Dense1 Weight Matrix",
            "pytorch": "Matrix: [128, 250] (Float32)",
            "params": "32,000 weights + 128 biases",
            "scale": "Scale Sw3 = 157.35 (Q8.8)",
            "unrolled": "Matrix B_dense1: [250 x 128]",
            "tile": "32 Sequential Tiles of [250 x 4]\nProcessed sequentially on 4x4 Array",
            "color_bg": "#fffbeb", "color_border": "#d97706", "color_hdr": "#b45309",
            "badge": "32 SEQUENTIAL 4-COLUMN TILES",
            "badge_color": "#b45309"
        },
        {
            "name": "BLOCK 4: Dense2 Weight Matrix",
            "pytorch": "Matrix: [10, 128] (Float32)",
            "params": "1,280 weights + 10 biases",
            "scale": "Scale Sw4 = 206.88 (Q8.8)",
            "unrolled": "Matrix B_dense2: [128 x 10]",
            "tile": "Tile 1: [128 x 4] (Outputs 0..3)\nTile 2: [128 x 4] (Outputs 4..7)\nTile 3: [128 x 2] (Outputs 8..9 + 2 zeros)",
            "color_bg": "#faf5ff", "color_border": "#9333ea", "color_hdr": "#7e22ce",
            "badge": "FINAL CLASSIFIER LAYER (10 DIGITS)",
            "badge_color": "#7e22ce"
        }
    ]

    for idx, b in enumerate(blocks_meta):
        bx = 0.5 + idx * 8.85
        by = 0.7
        bw = 8.45
        bh = 8.2

        box = patches.FancyBboxPatch((bx, by), bw, bh, boxstyle="round,pad=0.15",
                                     facecolor=b["color_bg"], edgecolor=b["color_border"], linewidth=2.0)
        ax_top.add_patch(box)

        # Header tag
        hdr = patches.Rectangle((bx, by + bh - 1.2), bw, 1.2, facecolor=b["color_hdr"], edgecolor="none")
        ax_top.add_patch(hdr)
        ax_top.text(bx + bw/2.0, by + bh - 0.6, b["name"], ha='center', va='center',
                    fontsize=10.5, fontweight='bold', color="#ffffff")

        # Inner text specs
        lines = [
            ("PyTorch Source:", b["pytorch"]),
            ("Trained Parameters:", b["params"]),
            ("Quantization Factor:", b["scale"]),
            ("im2col Formatted Matrix:", b["unrolled"]),
            ("Systolic 4-Col Tiling:", b["tile"])
        ]
        curr_y = by + bh - 1.6
        for lbl, val in lines:
            ax_top.text(bx + 0.35, curr_y, lbl, fontsize=8.2, fontweight='bold', color="#1e293b")
            curr_y -= 0.38
            if "\n" in val:
                for subval in val.split("\n"):
                    ax_top.text(bx + 0.5, curr_y, subval, fontsize=7.2, color="#334155")
                    curr_y -= 0.34
            else:
                ax_top.text(bx + 0.5, curr_y, val, fontsize=7.2, color="#334155")
                curr_y -= 0.42

        # Visual indicator badge at bottom
        badge = patches.Rectangle((bx + 0.5, by + 0.3), bw - 1.0, 0.7,
                                  facecolor="#ffffff", edgecolor=b["color_border"], linewidth=1.2)
        ax_top.add_patch(badge)
        ax_top.text(bx + bw/2.0, by + 0.65, b["badge"], ha='center', va='center',
                    fontsize=6.8, fontweight='bold', color=b["badge_color"])

    # =========================================================================
    # ROW 2: PHYSICAL HARDWARE bin CIRCUITRY SCHEMATIC (COLUMN-ALIGNED)
    # =========================================================================
    ax_mid.set_xlim(0, 36)
    ax_mid.set_ylim(0, 17)
    ax_mid.axis('off')

    # Sub-title
    ax_mid.text(18.0, 16.5, "DETAILED HARDWARE 'bin' CIRCUITRY: 4 WEIGHT BUFFERS, SEQUENCER & COLUMN SKEW DELAYS",
                ha='center', va='center', fontsize=13.5, fontweight='bold', color="#1e3a8a")
    ax_mid.text(18.0, 16.0, "Physical Layout: 4 Parallel Weight Engines Perfectly Aligned to Columns 0, 1, 2, 3 of the 4x4 Systolic Array",
                ha='center', va='center', fontsize=8.8, color="#475569")

    # 1. Address Sequencer & FSM on the Far Left
    fsm_box = patches.FancyBboxPatch((0.5, 6.0), 4.5, 9.4, boxstyle="round,pad=0.15",
                                     facecolor="#fef2f2", edgecolor="#dc2626", linewidth=2.0)
    ax_mid.add_patch(fsm_box)
    ax_mid.text(2.75, 14.8, "WEIGHT ADDRESS\nSEQUENCER", ha='center', va='center',
                fontsize=9.5, fontweight='bold', color="#991b1b")
    ax_mid.text(2.75, 13.9, "Mod-9 Counter (k=0..8)\nSynchronous with clk", ha='center', va='center',
                fontsize=7.8, color="#b91c1c")

    counter_steps = [
        ("Tick 1", "k = 0 -> Read W0"),
        ("Tick 2", "k = 1 -> Read W1"),
        ("Tick 3", "k = 2 -> Read W2"),
        ("Tick 4", "k = 3 -> Read W3"),
        ("Tick 5", "k = 4 -> Read W4"),
        ("Tick 6", "k = 5 -> Read W5"),
        ("Tick 7", "k = 6 -> Read W6"),
        ("Tick 8", "k = 7 -> Read W7"),
        ("Tick 9", "k = 8 -> Read W8")
    ]
    for i, (tk, desc) in enumerate(counter_steps):
        sy = 13.2 - i * 0.72
        c_badge = patches.Rectangle((0.8, sy - 0.28), 3.9, 0.56, facecolor="#fee2e2", edgecolor="#ef4444", linewidth=0.8)
        ax_mid.add_patch(c_badge)
        ax_mid.text(1.1, sy, tk, va='center', fontsize=6.8, fontweight='bold', color="#991b1b")
        ax_mid.text(2.4, sy, desc, va='center', fontsize=6.5, color="#7f1d1d")

    # Broadcast Address Bus: Red horizontal bus stretching across to all 4 filter buffers
    ax_mid.annotate("", xy=(34.5, 15.1), xytext=(5.0, 15.1),
                    arrowprops=dict(arrowstyle="->", color="#dc2626", lw=2.5))
    ax_mid.text(5.5, 15.4, "addr[3:0] (Mod-9 Address Broadcast Bus to All 4 Columns)",
                fontsize=8.0, fontweight='bold', color="#dc2626")

    # 4 Parallel Column Engines (Columns 0, 1, 2, 3)
    # Positions: cx = 8.5, 15.5, 22.5, 29.5
    col_x_centers = [8.5, 15.5, 22.5, 29.5]

    column_engines = [
        {
            "col": 0,
            "filter_name": "FILTER 0 WEIGHT BUFFER (Col 0)",
            "vals": [30, 5, -118, 65, 70, -56, 68, 70, 119],
            "dff_count": 0,
            "delay_lbl": "0 Delay (Direct Wire)",
            "port_name": "b_in_0",
            "active_ticks": "Ticks 1..9",
            "color_bg": "#eff6ff", "color_border": "#2563eb", "color_txt": "#1e40af", "color_accent": "#3b82f6"
        },
        {
            "col": 1,
            "filter_name": "FILTER 1 WEIGHT BUFFER (Col 1)",
            "vals": [44, 54, -5, 81, 36, -60, 64, -7, -91],
            "dff_count": 1,
            "delay_lbl": "1 DFF Register (Z^-1)",
            "port_name": "b_in_1",
            "active_ticks": "Ticks 2..10",
            "color_bg": "#f0fdf4", "color_border": "#16a34a", "color_txt": "#15803d", "color_accent": "#22c55e"
        },
        {
            "col": 2,
            "filter_name": "FILTER 2 WEIGHT BUFFER (Col 2)",
            "vals": [-76, -65, -117, -119, -63, -11, 29, 56, 127],
            "dff_count": 2,
            "delay_lbl": "2 DFF Registers (Z^-2)",
            "port_name": "b_in_2",
            "active_ticks": "Ticks 3..11",
            "color_bg": "#fffbeb", "color_border": "#d97706", "color_txt": "#b45309", "color_accent": "#f59e0b"
        },
        {
            "col": 3,
            "filter_name": "FILTER 3 WEIGHT BUFFER (Col 3)",
            "vals": [2, 72, 33, 2, 71, 58, 37, 26, 22],
            "dff_count": 3,
            "delay_lbl": "3 DFF Registers (Z^-3)",
            "port_name": "b_in_3",
            "active_ticks": "Ticks 4..12",
            "color_bg": "#faf5ff", "color_border": "#9333ea", "color_txt": "#7e22ce", "color_accent": "#a855f7"
        }
    ]

    for c in column_engines:
        cx = col_x_centers[c["col"]]

        # Tap connection from horizontal address bus down to this buffer
        ax_mid.annotate("", xy=(cx, 14.5), xytext=(cx, 15.1),
                        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.8))

        # A. Filter Weight Buffer Box (Holds 9 Registers)
        buf_w = 6.2
        buf_h = 6.0
        buf_y = 8.5
        buf_box = patches.FancyBboxPatch((cx - buf_w/2.0, buf_y), buf_w, buf_h, boxstyle="round,pad=0.12",
                                         facecolor=c["color_bg"], edgecolor=c["color_border"], linewidth=1.8)
        ax_mid.add_patch(buf_box)

        # Buffer Title Header
        ax_mid.text(cx, buf_y + buf_h - 0.35, c["filter_name"], ha='center', va='center',
                    fontsize=8.2, fontweight='bold', color=c["color_txt"])

        # Draw 9 Register Rows inside buffer
        for r in range(9):
            ry = buf_y + buf_h - 0.85 - r * 0.52
            r_rect = patches.Rectangle((cx - buf_w/2.0 + 0.3, ry - 0.2), buf_w - 0.6, 0.42,
                                       facecolor="#ffffff", edgecolor=c["color_border"], linewidth=0.8)
            ax_mid.add_patch(r_rect)
            ax_mid.text(cx - buf_w/2.0 + 0.5, ry, f"Reg W{r}:", va='center', fontsize=6.8, fontweight='bold', color="#475569")
            ax_mid.text(cx + 0.2, ry, f"{c['vals'][r]:+4d}", va='center', fontsize=7.2, fontweight='bold', color=c["color_txt"])
            ax_mid.text(cx + 1.8, ry, f"(0x{c['vals'][r] & 0xffff:04X})", va='center', fontsize=6.5, color="#64748b", family='monospace')

        # B. Read Multiplexer (MUX 9:1) at bottom of Buffer
        mux_box = patches.Rectangle((cx - 2.0, buf_y - 0.65), 4.0, 0.55,
                                    facecolor="#f1f5f9", edgecolor=c["color_border"], linewidth=1.2)
        ax_mid.add_patch(mux_box)
        ax_mid.text(cx, buf_y - 0.38, f"MUX 9:1 [sel=addr]", ha='center', va='center',
                    fontsize=7.0, fontweight='bold', color="#334155")

        # Arrow down from buffer to MUX
        ax_mid.annotate("", xy=(cx, buf_y - 0.1), xytext=(cx, buf_y),
                        arrowprops=dict(arrowstyle="->", color=c["color_border"], lw=1.5))

        # Raw weight signal text
        ax_mid.text(cx + 1.3, buf_y - 0.9, f"b_raw_{c['col']}", fontsize=7.0, fontweight='bold', color=c["color_txt"])

        # C. Column Skew Delay Units (DFF Shift Stages)
        skew_box_y = 4.7
        skew_box_h = 2.6
        skew_box = patches.FancyBboxPatch((cx - 2.7, skew_box_y), 5.4, skew_box_h, boxstyle="round,pad=0.1",
                                          facecolor="#f8fafc", edgecolor="#94a3b8", linewidth=1.2)
        ax_mid.add_patch(skew_box)
        ax_mid.text(cx, skew_box_y + skew_box_h - 0.3, f"Column {c['col']} Skew: {c['delay_lbl']}",
                    ha='center', va='center', fontsize=7.2, fontweight='bold', color=c["color_txt"])

        # Arrow from MUX into Skew Unit
        ax_mid.annotate("", xy=(cx, skew_box_y + skew_box_h), xytext=(cx, buf_y - 0.65),
                        arrowprops=dict(arrowstyle="->", color=c["color_border"], lw=1.8))

        if c["dff_count"] == 0:
            # Direct wire through
            ax_mid.annotate("", xy=(cx, skew_box_y), xytext=(cx, skew_box_y + skew_box_h - 0.5),
                            arrowprops=dict(arrowstyle="->", color=c["color_border"], lw=2.2))
            ax_mid.text(cx, skew_box_y + 1.0, "Direct Wire Connection\n(Zero Clock Delay)",
                        ha='center', va='center', fontsize=7.0, fontweight='bold', color=c["color_border"])
        else:
            # Draw DFF stages side-by-side or stacked
            for d in range(c["dff_count"]):
                dx = cx - (c["dff_count"] - 1) * 0.9 + d * 1.8
                dy = skew_box_y + 0.9
                d_rect = patches.Rectangle((dx - 0.7, dy - 0.45), 1.4, 0.9,
                                           facecolor="#ffe4e6", edgecolor="#e11d48", linewidth=1.2)
                ax_mid.add_patch(d_rect)
                ax_mid.text(dx, dy + 0.12, "DFF", ha='center', va='center', fontsize=7.5, fontweight='bold', color="#9f1239")
                ax_mid.text(dx, dy - 0.22, f"Reg {d+1}", ha='center', va='center', fontsize=6.0, color="#be123c")

                # Arrow connecting stages
                if d == 0:
                    ax_mid.annotate("", xy=(dx, dy + 0.45), xytext=(cx, skew_box_y + skew_box_h - 0.5),
                                    arrowprops=dict(arrowstyle="->", color=c["color_border"], lw=1.2))
                else:
                    prev_dx = cx - (c["dff_count"] - 1) * 0.9 + (d - 1) * 1.8
                    ax_mid.annotate("", xy=(dx - 0.7, dy), xytext=(prev_dx + 0.7, dy),
                                    arrowprops=dict(arrowstyle="->", color="#e11d48", lw=1.5))

            # Arrow out of last DFF down to port
            last_dx = cx - (c["dff_count"] - 1) * 0.9 + (c["dff_count"] - 1) * 1.8
            ax_mid.annotate("", xy=(cx, skew_box_y), xytext=(last_dx, skew_box_y - 0.45),
                            arrowprops=dict(arrowstyle="->", color=c["color_border"], lw=1.8))

        # D. Port b_in label (Array Input Port)
        port_badge = patches.FancyBboxPatch((cx - 1.2, 3.8), 2.4, 0.65, boxstyle="round,pad=0.08",
                                            facecolor="#ffffff", edgecolor=c["color_border"], linewidth=1.5)
        ax_mid.add_patch(port_badge)
        ax_mid.text(cx, 4.12, f"Port: {c['port_name']}", ha='center', va='center',
                    fontsize=8.0, fontweight='bold', color=c["color_border"])

        # Arrow into PE(0, col)
        ax_mid.annotate("", xy=(cx, 3.2), xytext=(cx, 3.8),
                        arrowprops=dict(arrowstyle="->", color=c["color_border"], lw=2.0))

        # E. Top Row PE Card: PE(0, c)
        pe_y = 0.5
        pe_h = 2.7
        pe_w = 4.8
        pe_box = patches.FancyBboxPatch((cx - pe_w/2.0, pe_y), pe_w, pe_h, boxstyle="round,pad=0.12",
                                        facecolor="#ffffff", edgecolor=c["color_border"], linewidth=2.0)
        ax_mid.add_patch(pe_box)
        ax_mid.text(cx, pe_y + pe_h - 0.4, f"SYSTOLIC PE(0, {c['col']})", ha='center', va='center',
                    fontsize=8.5, fontweight='bold', color="#0f172a")
        ax_mid.text(cx, pe_y + pe_h - 0.9, f"Active Streaming: {c['active_ticks']}", ha='center', va='center',
                    fontsize=7.2, fontweight='bold', color=c["color_txt"])
        ax_mid.text(cx, pe_y + 0.95, "Internal Vertical Register:\nbout(t) <= bin(t - 1)", ha='center', va='center',
                    fontsize=6.8, fontstyle='italic', color="#475569")

        # Downward arrow to next PE row
        ax_mid.annotate("", xy=(cx, 0.05), xytext=(cx, pe_y),
                        arrowprops=dict(arrowstyle="->", color=c["color_border"], lw=2.0))
        ax_mid.text(cx, 0.28, f"bout to PE(1, {c['col']})", ha='center', va='center',
                    fontsize=6.5, fontweight='bold', color=c["color_txt"],
                    bbox=dict(boxstyle="square,pad=0.1", facecolor="#ffffff", edgecolor="none"))

    # =========================================================================
    # ROW 3: CLOCK TICK BY CLOCK TICK TIMING TABLE FOR bin PORTS
    # =========================================================================
    ax_bot.set_xlim(0, 36)
    ax_bot.set_ylim(0, 9.5)
    ax_bot.axis('off')

    ax_bot.text(18.0, 8.85, "CYCLE-BY-CYCLE TIMING & SYSTOLIC WAVEFRONT SYNCHRONIZATION (Ticks 1 to 12)",
                ha='center', va='center', fontsize=13.0, fontweight='bold', color="#1e3a8a")
    ax_bot.text(18.0, 8.35, "Shows Exact 16-bit Quantized Weight Driven on b_in_0..b_in_3 at Each Clock Tick (Matches 'tb_cnn_inference.v' Lines 95-98)",
                ha='center', va='center', fontsize=8.2, color="#475569")

    # Table layout
    headers = [
        "Clock Tick",
        "Port b_in_0 (Col 0)\nFilter 0 [Delay = 0]",
        "Port b_in_1 (Col 1)\nFilter 1 [Delay = 1]",
        "Port b_in_2 (Col 2)\nFilter 2 [Delay = 2]",
        "Port b_in_3 (Col 3)\nFilter 3 [Delay = 3]",
        "Systolic Wavefront Execution State & Accumulation Status"
    ]
    col_x = [2.2, 7.4, 13.2, 19.0, 24.8, 31.0]

    # Header Bar
    h_bar = patches.FancyBboxPatch((0.5, 6.9), 35.0, 1.05, boxstyle="square,pad=0.0",
                                   facecolor="#1e3a8a", edgecolor="none")
    ax_bot.add_patch(h_bar)
    for h, x in zip(headers, col_x):
        ax_bot.text(x, 7.42, h, ha='center', va='center', fontsize=7.8, fontweight='bold', color="#ffffff")

    # 12 Ticks Data
    tick_rows = [
        ("Tick 1",  "W0 (+30)",  "0 (skew)",   "0 (skew)",   "0 (skew)",   "PE(0,0) begins multiplying W0 * P0; other 3 columns wait on skew DFFs"),
        ("Tick 2",  "W1 (+5)",   "W0 (+44)",   "0 (skew)",   "0 (skew)",   "PE(0,1) begins Col 1; PE(1,0) receives W0 via bout vertical register"),
        ("Tick 3",  "W2 (-118)", "W1 (+54)",   "W0 (-76)",   "0 (skew)",   "PE(0,2) begins Col 2; Diagonal wavefront expands across 3 PEs simultaneously"),
        ("Tick 4",  "W3 (+65)",  "W2 (-5)",    "W1 (-65)",   "W0 (+2)",    "PE(0,3) begins Col 3; ALL 4 COLUMNS NOW ACTIVELY COMPUTING IN PARALLEL!"),
        ("Tick 5",  "W4 (+70)",  "W3 (+81)",   "W2 (-117)",  "W1 (+72)",   "Full systolic mesh (all 16 PEs) actively performing 16 MAC operations/cycle"),
        ("Tick 6",  "W5 (-56)",  "W4 (+36)",   "W3 (-119)",  "W2 (+33)",   "Massive throughput: 16 multiplications and 16 additions per 100 MHz clock tick"),
        ("Tick 7",  "W6 (+68)",  "W5 (-60)",   "W4 (-63)",   "W3 (+2)",    "Spatial 3x3 convolution reaching row 3 (elements 6,7,8) across all filters"),
        ("Tick 8",  "W7 (+70)",  "W6 (+64)",   "W5 (-11)",   "W4 (+71)",   "Col 0 computes penultimate weight W7; internal accumulators reach near full sum"),
        ("Tick 9",  "W8 (+119)", "W7 (-7)",    "W6 (+29)",   "W5 (+58)",   "LAST WEIGHT FOR COL 0! PE(0,0) finishes accumulating all 9 kernel terms!"),
        ("Tick 10", "0 (flush)", "W8 (-91)",   "W7 (+56)",   "W6 (+37)",   "PE(0,0) OUTPUT VALID! Col 1 completes last weight W8; PE(0,1) finishes 9th term"),
        ("Tick 11", "0 (flush)", "0 (flush)",  "W8 (+127)",  "W7 (+26)",   "PE(0,1) OUTPUT VALID! Col 2 completes last weight W8; PE(0,2) finishes 9th term"),
        ("Tick 12", "0 (flush)", "0 (flush)",  "0 (flush)",   "W8 (+22)",   "PE(0,2) OUTPUT VALID! Col 3 completes last weight W8; Corner PE(3,3) valid at Tick 15")
    ]

    for t_idx, row in enumerate(tick_rows):
        ry = 6.45 - t_idx * 0.49
        bg_col = "#f8fafc" if t_idx % 2 == 0 else "#ffffff"
        r_rect = patches.Rectangle((0.5, ry - 0.22), 35.0, 0.45, facecolor=bg_col, edgecolor="#e2e8f0", linewidth=0.5)
        ax_bot.add_patch(r_rect)

        # Highlight tick 4 (all active) and tick 10 (first valid)
        if t_idx == 3:
            r_rect.set_facecolor("#eff6ff")
        elif t_idx >= 9:
            r_rect.set_facecolor("#f0fdf4")

        ax_bot.text(col_x[0], ry, row[0], ha='center', va='center', fontsize=7.2, fontweight='bold', color="#1e3a8a")
        ax_bot.text(col_x[1], ry, row[1], ha='center', va='center', fontsize=7.0,
                    fontweight='bold' if "W" in row[1] else 'normal',
                    color="#2563eb" if "W" in row[1] else "#94a3b8")
        ax_bot.text(col_x[2], ry, row[2], ha='center', va='center', fontsize=7.0,
                    fontweight='bold' if "W" in row[2] else 'normal',
                    color="#16a34a" if "W" in row[2] else "#94a3b8")
        ax_bot.text(col_x[3], ry, row[3], ha='center', va='center', fontsize=7.0,
                    fontweight='bold' if "W" in row[3] else 'normal',
                    color="#d97706" if "W" in row[3] else "#94a3b8")
        ax_bot.text(col_x[4], ry, row[4], ha='center', va='center', fontsize=7.0,
                    fontweight='bold' if "W" in row[4] else 'normal',
                    color="#9333ea" if "W" in row[4] else "#94a3b8")
        ax_bot.text(col_x[5], ry, row[5], ha='center', va='center', fontsize=6.8,
                    color="#0f172a" if t_idx >= 9 else "#475569")

    # Save to high-res PNG
    out_file = os.path.join(OUTPUT_DIR, "bin_circuitry_and_weights_diagram.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"[SUCCESS] Complete bin Circuitry and Weights Making Diagram saved to: {out_file}")

if __name__ == "__main__":
    generate_bin_circuitry_diagram()
