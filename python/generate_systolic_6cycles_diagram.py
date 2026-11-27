# ============================================================================
# Generate Visual Diagram of the 6-Cycle Travel Delay in 4x4 Systolic Array
# Shows the diagonal wavefront propagation from Cycle 1 to Cycle 15
# ============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def draw_wavefront_diagram():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 9), dpi=300, gridspec_kw={'width_ratios': [1.1, 1.3]})
    fig.patch.set_facecolor('#ffffff')

    # ==================== LEFT PANEL: 4x4 GRID WAVE PROPAGATION ====================
    ax1.set_xlim(-1.5, 9.5)
    ax1.set_ylim(-1.5, 9.5)
    ax1.axis('off')
    ax1.set_title("The 6-Cycle Travel Delay: How the Wave Moves Diagonally",
                  fontsize=13, fontweight='bold', color="#1e3a8a", pad=15)

    # Wavefront arrival cycles for each PE(r,c): Arrival Cycle = 1 + r + c
    arrival_cycles = {
        (0,0): 1,
        (0,1): 2, (1,0): 2,
        (0,2): 3, (1,1): 3, (2,0): 3,
        (0,3): 4, (1,2): 4, (2,1): 4, (3,0): 4,
        (1,3): 5, (2,2): 5, (3,1): 5,
        (2,3): 6, (3,2): 6,
        (3,3): 7
    }

    # Colors for each wave
    wave_colors = {
        1: "#fee2e2", 2: "#ffedd5", 3: "#fef9c3",
        4: "#ecfdf5", 5: "#e0f2fe", 6: "#ede9fe", 7: "#fae8ff"
    }
    edge_colors = {
        1: "#dc2626", 2: "#ea580c", 3: "#ca8a04",
        4: "#059669", 5: "#0284c7", 6: "#7c3aed", 7: "#c026d3"
    }

    # Draw 4x4 PEs
    pe_centers = {}
    for r in range(4):
        for c in range(4):
            x = 1.0 + c * 2.1
            y = 7.0 - r * 2.1
            pe_centers[(r, c)] = (x, y)
            arr_cyc = arrival_cycles[(r, c)]

            rect = patches.FancyBboxPatch((x-0.85, y-0.75), 1.7, 1.5, boxstyle="round,pad=0.1",
                                          facecolor=wave_colors[arr_cyc], edgecolor=edge_colors[arr_cyc], linewidth=2.0)
            ax1.add_patch(rect)
            ax1.text(x, y+0.25, f"PE({r},{c})", ha='center', va='center', fontsize=9.5, fontweight='bold', color="#0f172a")
            ax1.text(x, y-0.2, f"Starts at:", ha='center', va='center', fontsize=7.5, color="#475569")
            ax1.text(x, y-0.45, f"Cycle {arr_cyc}", ha='center', va='center', fontsize=8.5, fontweight='bold', color=edge_colors[arr_cyc])

    # Connect horizontal arrows
    for r in range(4):
        for c in range(3):
            x1, y1 = pe_centers[(r, c)]
            x2, y2 = pe_centers[(r, c+1)]
            ax1.annotate("", xy=(x2-0.85, y2), xytext=(x1+0.85, y1),
                         arrowprops=dict(arrowstyle="->", color="#3b82f6", lw=1.5))

    # Connect vertical arrows
    for c in range(4):
        for r in range(3):
            x1, y1 = pe_centers[(r, c)]
            x2, y2 = pe_centers[(r+1, c)]
            ax1.annotate("", xy=(x2, y2+0.75), xytext=(x1, y1-0.75),
                         arrowprops=dict(arrowstyle="->", color="#ef4444", lw=1.5))

    # Highlight PE(0,0) and PE(3,3)
    ax1.text(1.0, 8.8, "STARTS FIRST:\nCycle 1 (0 delay)", ha='center', fontsize=8.5, fontweight='bold', color="#dc2626")
    ax1.text(7.3, -0.6, "STARTS LAST:\nCycle 7 (6-Cycle Travel Delay!)", ha='center', fontsize=8.5, fontweight='bold', color="#c026d3")

    # ==================== RIGHT PANEL: TIMING TIMELINE (CYCLES 1 TO 15) ====================
    ax2.set_xlim(0, 16)
    ax2.set_ylim(-1.5, 9.5)
    ax2.axis('off')
    ax2.set_title("Complete Clock-by-Clock Timing Timeline (Cycle 1 to Cycle 15)",
                  fontsize=13, fontweight='bold', color="#1e3a8a", pad=15)

    timeline_data = [
        ("Cycle 1", "PE(0,0) starts", "Starts computing Pixel 1 x Weight 1", "#fee2e2", "#dc2626"),
        ("Cycle 2", "Diagonal Wave 2", "PE(0,1) and PE(1,0) start", "#ffedd5", "#ea580c"),
        ("Cycle 3", "Diagonal Wave 3", "PE(0,2), PE(1,1), PE(2,0) start", "#fef9c3", "#ca8a04"),
        ("Cycle 4", "Diagonal Wave 4", "PE(0,3), PE(1,2), PE(2,1), PE(3,0) start", "#ecfdf5", "#059669"),
        ("Cycle 5", "Diagonal Wave 5", "PE(1,3), PE(2,2), PE(3,1) start", "#e0f2fe", "#0284c7"),
        ("Cycle 6", "Diagonal Wave 6", "PE(2,3), PE(3,2) start", "#ede9fe", "#7c3aed"),
        ("Cycle 7", "PE(3,3) FINALLY STARTS!", "First pixel reaches corner! (6-cycle delay over)", "#fae8ff", "#c026d3"),
        ("Cycles 8-14", "PE(3,3) Accumulating...", "Accumulates Pixels 2, 3, 4, 5, 6, 7, 8 with Weights", "#f8fafc", "#475569"),
        ("Cycle 15", "ALL 16 PEs COMPLETE!", "PE(3,3) accumulates 9th pixel. ALL 16 RESULTS READY!", "#dcfce7", "#16a34a"),
    ]

    for idx, (cyc, title, desc, bg, text_c) in enumerate(timeline_data):
        y = 8.2 - idx * 1.05
        box = patches.FancyBboxPatch((0.2, y-0.38), 15.6, 0.9, boxstyle="round,pad=0.08",
                                     facecolor=bg, edgecolor=text_c, linewidth=1.2)
        ax2.add_patch(box)
        ax2.text(1.8, y+0.05, cyc, ha='center', va='center', fontsize=9, fontweight='bold', color=text_c)
        ax2.text(5.5, y+0.05, title, ha='left', va='center', fontsize=8.5, fontweight='bold', color="#0f172a")
        ax2.text(15.4, y+0.05, desc, ha='right', va='center', fontsize=7.8, color="#334155")

    # Bottom summary box
    summary_box = patches.FancyBboxPatch((0.2, -1.2), 15.6, 1.1, boxstyle="round,pad=0.1",
                                         facecolor="#fefce8", edgecolor="#eab308", linewidth=1.8)
    ax2.add_patch(summary_box)
    ax2.text(8.0, -0.65, "Formula Proof: Total Time = 6 cycles (Wave Travel Delay) + 9 cycles (Pixel Stream) = EXACTLY 15 CYCLES!",
             ha='center', va='center', fontsize=9, fontweight='bold', color="#854d0e")

    plt.tight_layout()
    out_file = os.path.join(OUTPUT_DIR, "systolic_wave_latency_diagram.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Generated Wave Latency Diagram at: {out_file}")

if __name__ == "__main__":
    draw_wavefront_diagram()
