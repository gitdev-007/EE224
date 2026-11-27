# ============================================================================
# EE 224 Digital Systems: The 5 Filters Scanning a 28x28 Image Diagram Generator
# Shows in vivid detail:
# 1. Original 28x28 Handwritten MNIST Digit
# 2. The 5 Distinct 3x3 Filters (Trained Weights)
# 3. How each filter slides across the 28x28 image (stride 1, 676 patches)
# 4. The resulting 5 distinct 26x26 Feature Maps after ReLU
# 5. The resulting 5 distinct 13x13 Downsampled Maps after 2x2 Max Pooling
# ============================================================================

import os
import numpy as np
import scipy.signal
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_filters_diagram():
    # Load actual trained weights and digit 7 sample
    data = np.load(os.path.join(OUTPUT_DIR, "cnn_weights_data.npz"))
    w1 = data["w_conv1_fp"][:, 0, :, :]  # (5, 3, 3)
    b1 = data["b_conv1_fp"]              # (5,)
    img = data["selected_images"][0, 0]  # (28, 28) Digit 7

    # Compute actual feature maps and pooled maps
    fmaps = []
    pooled_maps = []
    for f in range(5):
        # 2D cross-correlation (valid mode -> 26x26)
        fm = scipy.signal.correlate2d(img, w1[f], mode='valid') + b1[f]
        fm_relu = np.maximum(0, fm)
        fmaps.append(fm_relu)

        # 2x2 max pooling -> 13x13
        p_map = np.zeros((13, 13))
        for r in range(13):
            for c in range(13):
                p_map[r, c] = np.max(fm_relu[2*r:2*r+2, 2*c:2*c+2])
        pooled_maps.append(p_map)

    # Descriptions of what each filter learned to look for
    filter_descriptions = [
        ("Filter 0: Right-Side Vertical Edge Detector", "Positive left & bottom, negative right. Lights up right-side boundaries of strokes."),
        ("Filter 1: Left-Side Vertical Edge Detector", "Positive left & top, negative bottom-right. Lights up left stroke contours."),
        ("Filter 2: Bottom Diagonal / Endpoint Detector", "Strong negative top, strong positive bottom. Highlights the bottom sharp tip of the digit."),
        ("Filter 3: Uniform Stroke Core Detector", "All positive weights. Measures overall stroke brightness & thickness."),
        ("Filter 4: Diagonal Slope & Corner Detector", "Positive diagonal streak. Strongly detects the tilted diagonal stroke of the digit.")
    ]

    # Create large canvas: 26 x 22 inches, 300 DPI
    fig = plt.figure(figsize=(26, 22), dpi=300)
    fig.patch.set_facecolor('#ffffff')

    # Grid: Top banner (Row 0), then 5 rows (one for each filter)
    gs = fig.add_gridspec(6, 5, height_ratios=[1.2, 2.0, 2.0, 2.0, 2.0, 2.0],
                         width_ratios=[1.1, 1.4, 1.0, 1.3, 1.2],
                         hspace=0.28, wspace=0.22)

    # Top Master Banner
    ax_banner = fig.add_subplot(gs[0, :])
    ax_banner.axis('off')
    banner = patches.FancyBboxPatch((0.02, 0.15), 0.96, 0.75, boxstyle="round,pad=0.03",
                                    facecolor="#0f172a", edgecolor="none")
    ax_banner.add_patch(banner)
    ax_banner.text(0.5, 0.62, "WHAT DOES '5 DIFFERENT 3x3 FILTERS SLIDING ACROSS THE 28x28 IMAGE' MEAN?",
                   ha='center', va='center', fontsize=16, fontweight='bold', color="#38bdf8")
    ax_banner.text(0.5, 0.32, "Each filter is an independent 3x3 'magnifying glass' looking for a unique pattern (edges, curves, diagonals) as it slides across all 676 patches.",
                   ha='center', va='center', fontsize=10.5, color="#cbd5e1")

    # Column Titles across Row 0
    col_titles = [
        "1. The 3x3 Filter (9 Weights)",
        "2. Sliding Across 28x28 Image (676 Patches)",
        "3. Mathematical Operation",
        "4. Output 26x26 Feature Map (Conv1 + ReLU)",
        "5. Output 13x13 Pooled Map (Pool1)"
    ]

    # Scan positions to highlight for each filter to show movement
    sample_positions = [(8, 12), (12, 14), (16, 12), (10, 10), (14, 16)]

    for f in range(5):
        row = f + 1
        filt_name, filt_desc = filter_descriptions[f]

        # ---------------------------------------------------------------------
        # COL 0: The 3x3 Filter Weights Heatmap
        # ---------------------------------------------------------------------
        ax_filt = fig.add_subplot(gs[row, 0])
        im_f = ax_filt.imshow(w1[f], cmap='coolwarm', vmin=-1.0, vmax=1.0)
        ax_filt.set_title(f"{filt_name}\n(Trained 3x3 Kernel)", fontsize=9.5, fontweight='bold', pad=8, color="#1e3a8a")
        ax_filt.set_xticks(range(3))
        ax_filt.set_yticks(range(3))
        ax_filt.set_xticklabels(['c0', 'c1', 'c2'], fontsize=7)
        ax_filt.set_yticklabels(['r0', 'r1', 'r2'], fontsize=7)

        # Print weight values inside cells
        for r_i in range(3):
            for c_i in range(3):
                val = w1[f, r_i, c_i]
                color_txt = "white" if abs(val) > 0.4 else "black"
                ax_filt.text(c_i, r_i, f"{val:+.2f}", ha='center', va='center',
                             fontsize=8.5, fontweight='bold', color=color_txt)

        # ---------------------------------------------------------------------
        # COL 1: 28x28 Image with Sliding Window Highlight
        # ---------------------------------------------------------------------
        ax_img = fig.add_subplot(gs[row, 1])
        ax_img.imshow(img, cmap='gray_r', vmin=0, vmax=1)
        pr, pc = sample_positions[f]

        # Draw red bounding box for 3x3 patch
        rect = patches.Rectangle((pc - 0.5, pr - 0.5), 3, 3, linewidth=2.5,
                                 edgecolor='#dc2626', facecolor='#ef4444', alpha=0.35)
        ax_img.add_patch(rect)
        rect_border = patches.Rectangle((pc - 0.5, pr - 0.5), 3, 3, linewidth=2.5,
                                        edgecolor='#dc2626', facecolor='none')
        ax_img.add_patch(rect_border)

        # Motion scan arrows (sliding across and down)
        ax_img.annotate("", xy=(24, pr + 1), xytext=(pc + 3.2, pr + 1),
                        arrowprops=dict(facecolor="#2563eb", edgecolor="#2563eb", width=2, headwidth=6))
        ax_img.text(pc + 4.5, pr + 1.2, "Slides ->", fontsize=8, color="#1d4ed8", fontweight='bold')

        ax_img.set_title(f"Scanning 28x28 Image (Patch at [{pr},{pc}])\nWindow moves over all 26x26 = 676 positions",
                         fontsize=8.5, fontweight='bold', pad=8, color="#0f172a")
        ax_img.set_xticks([0, 7, 14, 21, 27])
        ax_img.set_yticks([0, 7, 14, 21, 27])
        ax_img.tick_params(labelsize=7)

        # ---------------------------------------------------------------------
        # COL 2: Mathematical Step Box
        # ---------------------------------------------------------------------
        ax_math = fig.add_subplot(gs[row, 2])
        ax_math.axis('off')
        box_m = patches.FancyBboxPatch((0.02, 0.05), 0.96, 0.9, boxstyle="round,pad=0.04",
                                       facecolor="#f8fafc", edgecolor="#94a3b8", linewidth=1.2)
        ax_math.add_patch(box_m)
        ax_math.text(0.5, 0.85, "AT EVERY PATCH:", ha='center', va='center',
                     fontsize=8.5, fontweight='bold', color="#0f172a")
        ax_math.text(0.5, 0.65, "1. Multiply 9 pixels\n   by 9 filter weights\n   -> Dot Product",
                     ha='center', va='center', fontsize=7.5, color="#334155")
        ax_math.text(0.5, 0.40, f"2. Add Bias ({b1[f]:+.2f})\n   cout = Sum + Bias",
                     ha='center', va='center', fontsize=7.5, color="#1e40af", fontweight='bold')
        ax_math.text(0.5, 0.18, "3. ReLU = max(0, cout)\n   (Negative -> 0)",
                     ha='center', va='center', fontsize=7.5, color="#15803d", fontweight='bold')

        # ---------------------------------------------------------------------
        # COL 3: Resulting 26x26 Output Feature Map (Conv1 + ReLU)
        # ---------------------------------------------------------------------
        ax_fm = fig.add_subplot(gs[row, 3])
        im_out = ax_fm.imshow(fmaps[f], cmap='inferno', vmin=0, vmax=2.2)
        ax_fm.set_title(f"Output Feature Map {f} (26x26)\n{filt_desc}",
                        fontsize=8.0, fontweight='bold', pad=8, color="#7e22ce")
        ax_fm.set_xticks([0, 5, 10, 15, 20, 25])
        ax_fm.set_yticks([0, 5, 10, 15, 20, 25])
        ax_fm.tick_params(labelsize=7)

        # Highlight corresponding output pixel
        out_r = pr
        out_c = pc
        if out_r < 26 and out_c < 26:
            pt = patches.Circle((out_c, out_r), radius=0.9, edgecolor='cyan', facecolor='none', linewidth=2)
            ax_fm.add_patch(pt)

        # ---------------------------------------------------------------------
        # COL 4: Resulting 13x13 Pooled Map (Pool1)
        # ---------------------------------------------------------------------
        ax_p = fig.add_subplot(gs[row, 4])
        ax_p.imshow(pooled_maps[f], cmap='inferno', vmin=0, vmax=2.2)
        ax_p.set_title(f"Pooled Feature Map {f} (13x13)\n(Keeps Max of each 2x2 window)",
                       fontsize=8.0, fontweight='bold', pad=8, color="#059669")
        ax_p.set_xticks([0, 4, 8, 12])
        ax_p.set_yticks([0, 4, 8, 12])
        ax_p.tick_params(labelsize=7)

    output_path = os.path.join(OUTPUT_DIR, "five_filters_sliding_28x28_diagram.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Successfully generated 5 filters diagram at: {output_path}")

if __name__ == "__main__":
    generate_filters_diagram()
