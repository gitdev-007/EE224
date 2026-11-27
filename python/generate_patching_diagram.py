# ============================================================================
# Generate Visual Diagram of 28x28 Grid Patching with Clock Ticks
# ============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def draw_patching_diagram():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 9), dpi=300, gridspec_kw={'width_ratios': [1.1, 1.2]})
    fig.patch.set_facecolor('#ffffff')

    # ==================== LEFT PANEL: 28x28 GRID & THE 4 PATCHES ====================
    ax1.set_xlim(-1, 14)
    ax1.set_ylim(-1, 14)
    ax1.axis('off')
    ax1.set_title("28x28 Image Grid: How 4 Sliding 3x3 Patches are Formed",
                  fontsize=13, fontweight='bold', color="#1e3a8a", pad=15)

    # Draw grid cells for top-left region of the 28x28 image (showing first 8 columns and 6 rows)
    grid_rows, grid_cols = 7, 9
    for r in range(grid_rows):
        for c in range(grid_cols):
            x, y = c * 1.3, 11 - r * 1.5
            pixel_num = r * 28 + c
            rect = patches.Rectangle((x, y), 1.2, 1.2, facecolor="#f8fafc", edgecolor="#cbd5e1", linewidth=1.0)
            ax1.add_patch(rect)
            ax1.text(x + 0.6, y + 0.6, f"P{pixel_num}", ha='center', va='center', fontsize=8, color="#475569")

    # Add row labels on the left
    for r in range(grid_rows):
        y = 11 - r * 1.5 + 0.6
        ax1.text(-0.6, y, f"Row {r}", ha='right', va='center', fontsize=9, fontweight='bold', color="#0f172a")

    # Add column labels on top
    for c in range(grid_cols):
        x = c * 1.3 + 0.6
        ax1.text(x, 12.6, f"Col {c}", ha='center', va='bottom', fontsize=8.5, fontweight='bold', color="#0f172a")

    # Draw Patch 0 box (Red): cols 0,1,2 and rows 0,1,2
    p0_box = patches.Rectangle((0 - 0.08, 11 - 2*1.5 - 0.08), 3*1.3 - 0.04, 3*1.5 - 0.04,
                               linewidth=2.5, edgecolor="#dc2626", facecolor="none", linestyle="-")
    ax1.add_patch(p0_box)
    ax1.text(0.2, 11.2, "Patch 0", color="#dc2626", fontweight='bold', fontsize=8.5)

    # Draw Patch 1 box (Blue): cols 1,2,3 and rows 0,1,2
    p1_box = patches.Rectangle((1.3 - 0.04, 11 - 2*1.5 - 0.04), 3*1.3 - 0.04, 3*1.5 - 0.04,
                               linewidth=2.2, edgecolor="#2563eb", facecolor="none", linestyle="--")
    ax1.add_patch(p1_box)
    ax1.text(1.5, 11.2, "Patch 1", color="#2563eb", fontweight='bold', fontsize=8.5)

    # Draw Patch 2 box (Green): cols 2,3,4 and rows 0,1,2
    p2_box = patches.Rectangle((2*1.3, 11 - 2*1.5), 3*1.3 - 0.04, 3*1.5 - 0.04,
                               linewidth=2.0, edgecolor="#16a34a", facecolor="none", linestyle=":")
    ax1.add_patch(p2_box)
    ax1.text(2.8, 11.2, "Patch 2", color="#16a34a", fontweight='bold', fontsize=8.5)

    # Draw Patch 3 box (Purple): cols 3,4,5 and rows 0,1,2
    p3_box = patches.Rectangle((3*1.3 + 0.04, 11 - 2*1.5 + 0.04), 3*1.3 - 0.04, 3*1.5 - 0.04,
                               linewidth=2.0, edgecolor="#9333ea", facecolor="none", linestyle="-.")
    ax1.add_patch(p3_box)
    ax1.text(4.1, 11.2, "Patch 3", color="#9333ea", fontweight='bold', fontsize=8.5)

    # Note at bottom of panel 1
    ax1.text(5.5, -0.6, "... Continuing across all 28 columns (26 patches per row) ...",
             ha='center', fontsize=9, fontstyle='italic', color="#64748b")

    # ==================== RIGHT PANEL: CLOCK-BY-CLOCK TIMING TABLE ====================
    ax2.set_xlim(0, 16)
    ax2.set_ylim(-1, 14)
    ax2.axis('off')
    ax2.set_title("Clock Tick by Clock Tick: What Pixels are Sent to Array Ports",
                  fontsize=13, fontweight='bold', color="#1e3a8a", pad=15)

    # Table Header
    headers = ["Clock Tick", "Port a_in_0\n(Patch 0)", "Port a_in_1\n(Patch 1)", "Port a_in_2\n(Patch 2)", "Port a_in_3\n(Patch 3)", "Patch Position"]
    col_x = [1.2, 4.0, 6.8, 9.6, 12.4, 15.0]
    
    # Draw header bar
    header_rect = patches.FancyBboxPatch((0.2, 11.5), 15.6, 1.2, boxstyle="square,pad=0.0",
                                         facecolor="#1e3a8a", edgecolor="none")
    ax2.add_patch(header_rect)
    for h, x in zip(headers, col_x):
        ax2.text(x, 12.1, h, ha='center', va='center', fontsize=8.5, fontweight='bold', color="#ffffff")

    # Table Rows for Ticks 1 to 9
    clock_data = [
        ("Tick 1", "P0", "P1", "P2", "P3", "Top-Left of 3x3"),
        ("Tick 2", "P1", "P2", "P3", "P4", "Top-Mid of 3x3"),
        ("Tick 3", "P2", "P3", "P4", "P5", "Top-Right of 3x3"),
        ("Tick 4", "P28", "P29", "P30", "P31", "Mid-Left of 3x3"),
        ("Tick 5", "P29", "P30", "P31", "P32", "Center of 3x3"),
        ("Tick 6", "P30", "P31", "P32", "P33", "Mid-Right of 3x3"),
        ("Tick 7", "P56", "P57", "P58", "P59", "Bot-Left of 3x3"),
        ("Tick 8", "P57", "P58", "P59", "P60", "Bot-Mid of 3x3"),
        ("Tick 9", "P58", "P59", "P60", "P61", "Bot-Right of 3x3"),
    ]

    for idx, (tick, p0, p1, p2, p3, desc) in enumerate(clock_data):
        y = 10.3 - idx * 1.15
        row_bg = "#eff6ff" if idx % 2 == 0 else "#ffffff"
        row_rect = patches.Rectangle((0.2, y - 0.45), 15.6, 1.05, facecolor=row_bg, edgecolor="#e2e8f0", linewidth=0.8)
        ax2.add_patch(row_rect)

        ax2.text(col_x[0], y+0.05, tick, ha='center', va='center', fontsize=8.5, fontweight='bold', color="#0f172a")
        ax2.text(col_x[1], y+0.05, p0, ha='center', va='center', fontsize=9, fontweight='bold', color="#dc2626")
        ax2.text(col_x[2], y+0.05, p1, ha='center', va='center', fontsize=9, fontweight='bold', color="#2563eb")
        ax2.text(col_x[3], y+0.05, p2, ha='center', va='center', fontsize=9, fontweight='bold', color="#16a34a")
        ax2.text(col_x[4], y+0.05, p3, ha='center', va='center', fontsize=9, fontweight='bold', color="#9333ea")
        ax2.text(col_x[5], y+0.05, desc, ha='center', va='center', fontsize=7.5, fontstyle='italic', color="#475569")

    # Bottom summary in Panel 2
    sum_rect = patches.FancyBboxPatch((0.2, -0.6), 15.6, 0.9, boxstyle="round,pad=0.1",
                                      facecolor="#fefce8", edgecolor="#eab308", linewidth=1.5)
    ax2.add_patch(sum_rect)
    ax2.text(8.0, -0.15, "In 9 Clock Ticks: All 4 Patches finish their 9-pixel stream into the 4 rows of the array!",
             ha='center', va='center', fontsize=8.5, fontweight='bold', color="#854d0e")

    plt.tight_layout()
    out_file = os.path.join(OUTPUT_DIR, "patching_28x28_clock_cycle_diagram.png")
    plt.savefig(out_file, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Generated Patching Diagram at: {out_file}")

if __name__ == "__main__":
    draw_patching_diagram()
