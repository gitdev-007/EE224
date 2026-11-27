# ============================================================================
# EE 224 Digital Systems - Complete CNN Training to Hardware Weight Circuitry
# Diagram Generator (Polished V2: Zero Text Overlap & Crystal-Clear Layout)
# ============================================================================

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

def generate_diagram():
    # 27 x 20 inches for ultra-sharp publication clarity
    fig = plt.figure(figsize=(27, 20), dpi=300)
    fig.patch.set_facecolor('#ffffff')

    # Grid layout: 3 main vertical bands
    # Band 1: Title Banner + Phase 1 (Dataset + Random Init + Forward Pass across 4 Blocks)
    # Band 2: Phase 2 (Loss + Backpropagation Gradients + Weight Update & Convergence)
    # Band 3: Phase 3 (Quantization & Physical Hardware Weight Circuitry feeding bin_0..3)
    gs = fig.add_gridspec(3, 1, height_ratios=[1.15, 1.15, 1.1], hspace=0.18)
    ax_top = fig.add_subplot(gs[0])
    ax_mid = fig.add_subplot(gs[1])
    ax_bot = fig.add_subplot(gs[2])

    for ax in [ax_top, ax_mid, ax_bot]:
        ax.set_xlim(0, 36)
        ax.axis('off')

    # =========================================================================
    # BAND 1: THE 4 BLOCKS FORWARD PASS (FROM 60K MNIST IMAGES)
    # =========================================================================
    ax_top.set_ylim(0, 12.5)

    # Master Banner
    banner = patches.FancyBboxPatch((0.5, 10.7), 35.0, 1.5, boxstyle="round,pad=0.12",
                                    facecolor="#0f172a", edgecolor="none")
    ax_top.add_patch(banner)
    ax_top.text(18.0, 11.65, "COMPLETE CNN TRAINING PIPELINE & HARDWARE WEIGHT MAKING CIRCUITRY",
                ha='center', va='center', fontsize=16, fontweight='bold', color="#38bdf8")
    ax_top.text(18.0, 11.05, "From 60,000 MNIST Images -> Random Weight Initialization -> 4 Forward Blocks -> Backprop Gradient Flow -> Final Frozen Q8.8 Hardware Weights",
                ha='center', va='center', fontsize=9.5, color="#cbd5e1")

    # Section 1 Header
    sec1_hdr = patches.FancyBboxPatch((0.5, 9.8), 35.0, 0.7, boxstyle="round,pad=0.08",
                                     facecolor="#1e293b", edgecolor="#334155")
    ax_top.add_patch(sec1_hdr)
    ax_top.text(1.2, 10.15, "PHASE 1: 60,000 TRAINING IMAGES & FORWARD PASS THROUGH THE 4 UNTRAINED (RANDOM) BLOCKS",
                ha='left', va='center', fontsize=10.5, fontweight='bold', color="#f8fafc")
    ax_top.text(34.8, 10.15, "Initial Weights ~ N(0, 0.05) | Initial Acc: ~10% (Pure Random Guessing)",
                ha='right', va='center', fontsize=8.5, color="#94a3b8")

    # Box 0: MNIST Training Dataset (60,000 Images)
    box_mnist = patches.FancyBboxPatch((0.5, 0.6), 5.2, 8.8, boxstyle="round,pad=0.1",
                                       facecolor="#f8fafc", edgecolor="#64748b", linewidth=1.5)
    ax_top.add_patch(box_mnist)
    ax_top.add_patch(patches.Rectangle((0.5, 8.1), 5.2, 1.3, facecolor="#334155"))
    ax_top.text(3.1, 8.75, "MNIST TRAINING SET\n60,000 Images", ha='center', va='center',
                fontsize=9.5, fontweight='bold', color="#ffffff")

    # Mini drawing of digit '7' inside MNIST box
    grid_bg = patches.Rectangle((1.1, 4.4), 4.0, 3.4, facecolor="#0f172a", edgecolor="#475569")
    ax_top.add_patch(grid_bg)
    ax_top.plot([1.6, 4.6, 3.1], [7.2, 7.2, 4.8], color="#38bdf8", linewidth=4.5, solid_capstyle='round')
    ax_top.text(3.1, 7.5, "Single Sample: 28x28 (784 px)", ha='center', va='center', fontsize=7.2, color="#cbd5e1")
    ax_top.text(3.1, 3.7, "Batch Size = 256\nNormalized to [0.0, 1.0]\nGround Truth: y in {0..9}",
                ha='center', va='center', fontsize=7.5, color="#1e293b", fontweight='medium')
    ax_top.text(3.1, 1.5, "60,000 Training Samples\n10,000 Test Samples",
                ha='center', va='center', fontsize=7.2, color="#475569", style='italic')

    # Arrow from MNIST to Block 1
    ax_top.annotate("", xy=(6.5, 5.0), xytext=(5.7, 5.0),
                    arrowprops=dict(facecolor="#2563eb", edgecolor="#2563eb", width=2.5, headwidth=8))
    ax_top.text(6.1, 5.5, "x (batch)", ha='center', va='center', fontsize=7.5, fontweight='bold', color="#2563eb")

    # The 4 Blocks in Forward Pass
    blocks = [
        {
            "id": "BLOCK 1",
            "x": 6.7, "w": 6.4,
            "title": "BLOCK 1: CONV1 + POOL1",
            "weights": "W1: 5 Filters of 3x3 (45 weights)\nb1: 5 Biases (Random init)",
            "in_shape": "Input: [256, 1, 28, 28]",
            "ops": "1. 3x3 Conv (stride 1, pad 0)\n   -> [256, 5, 26, 26]\n2. ReLU (max(0, x))\n3. 2x2 Max Pooling (stride 2)",
            "out_shape": "Output: [256, 5, 13, 13]",
            "bg": "#eff6ff", "border": "#3b82f6", "hdr": "#1d4ed8"
        },
        {
            "id": "BLOCK 2",
            "x": 13.9, "w": 6.4,
            "title": "BLOCK 2: CONV2 + POOL2",
            "weights": "W2: 10 Filters 3x3x5 (450 w)\nb2: 10 Biases (Random init)",
            "in_shape": "Input: [256, 5, 13, 13]",
            "ops": "1. 3x3 Conv (stride 1, pad 0)\n   -> [256, 10, 11, 11]\n2. ReLU (max(0, x))\n3. 2x2 Max Pooling (stride 2)",
            "out_shape": "Output: [256, 10, 5, 5]\nFlatten -> [256, 250]",
            "bg": "#f0fdf4", "border": "#22c55e", "hdr": "#15803d"
        },
        {
            "id": "BLOCK 3",
            "x": 21.1, "w": 6.4,
            "title": "BLOCK 3: DENSE1 (FC)",
            "weights": "W3: Matrix [250 x 128] (32,000 w)\nb3: 128 Biases (Random init)",
            "in_shape": "Input: [256, 250] (Flattened)",
            "ops": "1. Fully Connected Dot Product\n   x * W3 + b3 -> [256, 128]\n2. Dropout (p=0.45, train only)\n3. ReLU Activation",
            "out_shape": "Output: [256, 128]",
            "bg": "#fffbeb", "border": "#f59e0b", "hdr": "#b45309"
        },
        {
            "id": "BLOCK 4",
            "x": 28.3, "w": 6.7,
            "title": "BLOCK 4: DENSE2 (OUTPUT)",
            "weights": "W4: Matrix [128 x 10] (1,280 w)\nb4: 10 Biases (Random init)",
            "in_shape": "Input: [256, 128]",
            "ops": "1. Fully Connected Dot Product\n   x * W4 + b4 -> [256, 10]\n2. Raw Logits for Digits 0..9\n(No ReLU on final logits)",
            "out_shape": "Output: [256, 10] (Logits z)\nz = [z0, z1, ..., z9]",
            "bg": "#faf5ff", "border": "#a855f7", "hdr": "#7e22ce"
        }
    ]

    for b in blocks:
        card = patches.FancyBboxPatch((b["x"], 0.6), b["w"], 8.8, boxstyle="round,pad=0.1",
                                     facecolor=b["bg"], edgecolor=b["border"], linewidth=1.5)
        ax_top.add_patch(card)
        ax_top.add_patch(patches.Rectangle((b["x"], 8.1), b["w"], 1.3, facecolor=b["hdr"]))
        ax_top.text(b["x"] + b["w"]/2, 8.75, b["title"], ha='center', va='center',
                    fontsize=9.5, fontweight='bold', color="#ffffff")

        # Perfectly spaced content rows
        ax_top.text(b["x"] + 0.3, 7.7, "Initial Weights & Biases:", fontsize=7.2, fontweight='bold', color="#0f172a")
        ax_top.text(b["x"] + 0.3, 7.1, b["weights"], fontsize=6.8, color="#334155")

        ax_top.text(b["x"] + 0.3, 6.1, "Input Shape:", fontsize=7.2, fontweight='bold', color="#0f172a")
        ax_top.text(b["x"] + 0.3, 5.65, b["in_shape"], fontsize=6.8, color="#1e40af", fontweight='bold')

        ax_top.text(b["x"] + 0.3, 4.95, "Internal Operations:", fontsize=7.2, fontweight='bold', color="#0f172a")
        ax_top.text(b["x"] + 0.3, 3.85, b["ops"], fontsize=6.8, color="#334155")

        ax_top.text(b["x"] + 0.3, 2.3, "Output Shape:", fontsize=7.2, fontweight='bold', color="#0f172a")
        ax_top.text(b["x"] + 0.3, 1.5, b["out_shape"], fontsize=6.8, color="#047857", fontweight='bold')

        # Forward arrows between blocks
        if b["x"] < 28.0:
            next_x = b["x"] + b["w"]
            ax_top.annotate("", xy=(next_x + 0.7, 5.0), xytext=(next_x + 0.05, 5.0),
                            arrowprops=dict(facecolor="#2563eb", edgecolor="#2563eb", width=2.5, headwidth=7))
            ax_top.text(next_x + 0.4, 5.5, "act", ha='center', va='center', fontsize=6.5, color="#2563eb", fontweight='bold')

    ax_top.text(18.0, 0.15, "Total Initial Trainable Parameters = 45 + 5 + 450 + 10 + 32,000 + 128 + 1,280 + 10 = 33,928 parameters",
                ha='center', va='center', fontsize=8.5, fontweight='bold', color="#0f172a")

    # =========================================================================
    # BAND 2: LOSS FUNCTION, BACKPROPAGATION GRADIENTS & WEIGHT UPDATES
    # =========================================================================
    ax_mid.set_ylim(0, 12.0)

    sec2_hdr = patches.FancyBboxPatch((0.5, 10.9), 35.0, 0.7, boxstyle="round,pad=0.08",
                                     facecolor="#7f1d1d", edgecolor="#991b1b")
    ax_mid.add_patch(sec2_hdr)
    ax_mid.text(1.2, 11.25, "PHASE 2: LOSS COMPUTATION, BACKPROPAGATION (CHAIN RULE), & WEIGHT UPDATES",
                ha='left', va='center', fontsize=10.5, fontweight='bold', color="#fef2f2")
    ax_mid.text(34.8, 11.25, "Cross-Entropy Loss -> Backward Gradients dL/dW -> Adam Optimizer Update -> Convergence (>97%)",
                ha='right', va='center', fontsize=8.5, color="#fca5a5")

    # Box 1: Loss Function Box (Right Side)
    box_loss = patches.FancyBboxPatch((28.3, 3.8), 6.7, 6.8, boxstyle="round,pad=0.1",
                                      facecolor="#fff1f2", edgecolor="#e11d48", linewidth=1.5)
    ax_mid.add_patch(box_loss)
    ax_mid.add_patch(patches.Rectangle((28.3, 9.4), 6.7, 1.2, facecolor="#be123c"))
    ax_mid.text(31.65, 10.0, "CROSS-ENTROPY LOSS", ha='center', va='center',
                fontsize=9.5, fontweight='bold', color="#ffffff")

    ax_mid.text(28.6, 8.9, "Logits z -> Softmax p:", fontsize=7.2, fontweight='bold', color="#881337")
    ax_mid.text(28.6, 8.35, "p_i = exp(z_i) / sum(exp(z))", fontsize=7.0, color="#0f172a", fontfamily='monospace')
    ax_mid.text(28.6, 7.4, "Loss Function L(p, y):", fontsize=7.2, fontweight='bold', color="#881337")
    ax_mid.text(28.6, 6.8, "L = - sum( y_k * log(p_k) )", fontsize=7.2, color="#be123c", fontweight='bold', fontfamily='monospace')
    ax_mid.text(28.6, 5.85, "Derivative at Output:", fontsize=7.2, fontweight='bold', color="#0f172a")
    ax_mid.text(28.6, 5.25, "dL / dz_k = (p_k - y_k)", fontsize=7.5, color="#be123c", fontweight='bold', fontfamily='monospace')
    ax_mid.text(28.6, 4.35, "Error gradient starts here\nand flows backwards!", fontsize=6.8, color="#64748b", style='italic')

    # The 4 Backprop Gradient Blocks (Flowing Right to Left!)
    bp_blocks = [
        {
            "id": "BACKPROP BLOCK 4",
            "x": 21.1, "w": 6.4,
            "title": "GRADIENTS: BLOCK 4 (Dense2)",
            "grad_w": "dL/dW4 = act3^T * (p - y)\ndL/db4 = sum(p - y)",
            "grad_x": "dL/d(act3) = (p - y) * W4^T",
            "update": "W4_new = W4 - eta * dL/dW4",
            "bg": "#fef2f2", "border": "#f43f5e", "hdr": "#be123c"
        },
        {
            "id": "BACKPROP BLOCK 3",
            "x": 13.9, "w": 6.4,
            "title": "GRADIENTS: BLOCK 3 (Dense1)",
            "grad_w": "dL/dW3 = flat^T * (dL/dz3)\ndL/db3 = sum(dL/dz3)",
            "grad_x": "dL/d(flat) = (dL/dz3) * W3^T\nUnflatten -> [256, 10, 5, 5]",
            "update": "W3_new = W3 - eta * dL/dW3",
            "bg": "#fef2f2", "border": "#f43f5e", "hdr": "#be123c"
        },
        {
            "id": "BACKPROP BLOCK 2",
            "x": 6.7, "w": 6.4,
            "title": "GRADIENTS: BLOCK 2 (Conv2)",
            "grad_w": "dL/dW2 = Conv(act1, dL/dz2)\n(450 weight gradients)",
            "grad_x": "dL/d(Pool2) -> Unpool gradient\ndL/d(act1) = FullConv(dL/dz, W2)",
            "update": "W2_new = W2 - eta * dL/dW2",
            "bg": "#fef2f2", "border": "#f43f5e", "hdr": "#be123c"
        },
        {
            "id": "BACKPROP BLOCK 1",
            "x": 0.5, "w": 5.8,
            "title": "GRADIENTS: BLOCK 1 (Conv1)",
            "grad_w": "dL/dW1 = Conv(pixels, dL/dz1)\n(45 weight gradients)",
            "grad_x": "dL/d(Pool1) -> Unpool gradient\nGradient reaches input pixels",
            "update": "W1_new = W1 - eta * dL/dW1",
            "bg": "#fef2f2", "border": "#f43f5e", "hdr": "#be123c"
        }
    ]

    for b in bp_blocks:
        card = patches.FancyBboxPatch((b["x"], 3.8), b["w"], 6.8, boxstyle="round,pad=0.1",
                                     facecolor=b["bg"], edgecolor=b["border"], linewidth=1.5)
        ax_mid.add_patch(card)
        ax_mid.add_patch(patches.Rectangle((b["x"], 9.4), b["w"], 1.2, facecolor=b["hdr"]))
        ax_mid.text(b["x"] + b["w"]/2, 10.0, b["title"], ha='center', va='center',
                    fontsize=8.5, fontweight='bold', color="#ffffff")

        ax_mid.text(b["x"] + 0.3, 8.8, "Weight Gradients (Chain Rule):", fontsize=7.2, fontweight='bold', color="#881337")
        ax_mid.text(b["x"] + 0.3, 7.9, b["grad_w"], fontsize=6.8, color="#0f172a", fontfamily='monospace')

        ax_mid.text(b["x"] + 0.3, 6.8, "Gradient Passed to Prior Block:", fontsize=7.2, fontweight='bold', color="#881337")
        ax_mid.text(b["x"] + 0.3, 5.9, b["grad_x"], fontsize=6.8, color="#0f172a", fontfamily='monospace')

        ax_mid.text(b["x"] + 0.3, 4.8, "Weight Update (Adam Optimizer):", fontsize=7.2, fontweight='bold', color="#15803d")
        ax_mid.text(b["x"] + 0.3, 4.25, b["update"], fontsize=6.8, color="#15803d", fontweight='bold', fontfamily='monospace')

    # Red Backward Flow Arrows
    # From Loss to Block 4
    ax_mid.annotate("", xy=(27.6, 7.2), xytext=(28.3, 7.2),
                    arrowprops=dict(facecolor="#e11d48", edgecolor="#e11d48", width=2.5, headwidth=7))
    ax_mid.text(27.95, 7.6, "dL/dz", ha='center', va='center', fontsize=6.5, color="#be123c", fontweight='bold')

    # Between backprop blocks
    for x_arr in [21.1, 13.9, 6.7]:
        ax_mid.annotate("", xy=(x_arr - 0.7, 7.2), xytext=(x_arr - 0.05, 7.2),
                        arrowprops=dict(facecolor="#e11d48", edgecolor="#e11d48", width=2.5, headwidth=7))
        ax_mid.text(x_arr - 0.38, 7.6, "dL/dx", ha='center', va='center', fontsize=6.5, color="#be123c", fontweight='bold')

    # Convergence Banner across bottom of Band 2
    conv_box = patches.FancyBboxPatch((0.5, 0.4), 35.0, 2.9, boxstyle="round,pad=0.1",
                                     facecolor="#ecfdf5", edgecolor="#10b981", linewidth=1.5)
    ax_mid.add_patch(conv_box)
    ax_mid.add_patch(patches.Rectangle((0.5, 2.5), 35.0, 0.8, facecolor="#059669"))
    ax_mid.text(18.0, 2.9, "TRAINING CONVERGENCE RESULT: WEIGHTS BECOME FIXED & FROZEN (33,775 PARAMETERS)",
                ha='center', va='center', fontsize=9.5, fontweight='bold', color="#ffffff")

    ax_mid.text(1.2, 1.8, "• Epoch 1: Loss = 0.582, Train Acc = 82.4%, Test Acc = 88.6% (Comfortably passed >80% threshold)", fontsize=7.5, color="#065f46")
    ax_mid.text(1.2, 1.25, "• Epoch 6: Loss = 0.084, Train Acc = 97.4%, Test Acc = 97.2% (Trained Weights Fully Converged)", fontsize=7.5, color="#065f46", fontweight='bold')
    ax_mid.text(1.2, 0.7, "• Action: Backpropagation engine is discarded. Weights & Biases are FROZEN permanently into fixed numeric constants.", fontsize=7.5, color="#047857", style='italic')

    ax_mid.text(18.5, 1.8, "FROZEN BLOCK 1: Conv1 [9x5] = 45 weights (Scale Sw1=152.8) -> Q8.8 Integers [-128..127]", fontsize=7.2, color="#1e3a8a", fontweight='bold')
    ax_mid.text(18.5, 1.25, "FROZEN BLOCK 2: Conv2 [45x10] = 450 weights (Scale Sw2=163.8) -> Q8.8 Integers [-128..127]", fontsize=7.2, color="#15803d", fontweight='bold')
    ax_mid.text(18.5, 0.7, "FROZEN BLOCK 3 & 4: Dense1 [250x128] = 32,000 | Dense2 [128x10] = 1,280 Q8.8 Integers", fontsize=7.2, color="#b45309", fontweight='bold')

    # =========================================================================
    # BAND 3: PHYSICAL HARDWARE WEIGHT CIRCUITRY (SRAM -> SKEW -> bin_0..3)
    # =========================================================================
    ax_bot.set_ylim(0, 11.5)

    sec3_hdr = patches.FancyBboxPatch((0.5, 10.3), 35.0, 0.7, boxstyle="round,pad=0.08",
                                     facecolor="#1e1b4b", edgecolor="#3730a3")
    ax_bot.add_patch(sec3_hdr)
    ax_bot.text(1.2, 10.65, "PHASE 3: PHYSICAL HARDWARE WEIGHT CIRCUITRY (FEEDING THE 4 SYSTOLIC ARRAY COLUMNS)",
                ha='left', va='center', fontsize=10.5, fontweight='bold', color="#e0e7ff")
    ax_bot.text(34.8, 10.65, "Frozen Weights in On-Chip SRAM ROM -> Weight Address Generator -> Skew Buffers -> bin_0..3",
                ha='right', va='center', fontsize=8.5, color="#a5b4fc")

    # Hardware Block 1: On-Chip Weight ROM/SRAM (Left)
    rom_box = patches.FancyBboxPatch((0.5, 0.8), 7.0, 9.1, boxstyle="round,pad=0.1",
                                    facecolor="#f8fafc", edgecolor="#4338ca", linewidth=1.5)
    ax_bot.add_patch(rom_box)
    ax_bot.add_patch(patches.Rectangle((0.5, 8.6), 7.0, 1.3, facecolor="#3730a3"))
    ax_bot.text(4.0, 9.25, "ON-CHIP WEIGHT MEMORY\n(Dual-Port SRAM / ROM)", ha='center', va='center',
                fontsize=9.0, fontweight='bold', color="#ffffff")

    rom_subblocks = [
        {"name": "ROM Block 1: Conv1 Weights", "desc": "45 weights [9 x 5] + 5 biases", "y": 7.3, "c": "#dbeafe"},
        {"name": "ROM Block 2: Conv2 Weights", "desc": "450 weights [45 x 10] + 10 biases", "y": 5.4, "c": "#dcfce7"},
        {"name": "ROM Block 3: Dense1 Weights", "desc": "32,000 weights [250 x 128] + 128 b", "y": 3.5, "c": "#fef3c7"},
        {"name": "ROM Block 4: Dense2 Weights", "desc": "1,280 weights [128 x 10] + 10 b", "y": 1.6, "c": "#f3e8ff"}
    ]
    for rsb in rom_subblocks:
        ax_bot.add_patch(patches.Rectangle((0.8, rsb["y"] - 0.5), 6.4, 1.4, facecolor=rsb["c"], edgecolor="#94a3b8"))
        ax_bot.text(4.0, rsb["y"] + 0.45, rsb["name"], ha='center', va='center', fontsize=7.2, fontweight='bold', color="#0f172a")
        ax_bot.text(4.0, rsb["y"] - 0.1, rsb["desc"], ha='center', va='center', fontsize=6.8, color="#475569")

    # Arrow from ROM to Weight AGU & Unroller
    ax_bot.annotate("", xy=(8.7, 5.35), xytext=(7.6, 5.35),
                    arrowprops=dict(facecolor="#4338ca", edgecolor="#4338ca", width=2.5, headwidth=7))
    ax_bot.text(8.15, 5.9, "16-bit\nRead Bus", ha='center', va='center', fontsize=6.5, color="#4338ca", fontweight='bold')

    # Hardware Block 2: Weight Address Generator & Matrix Tiler (Middle-Left)
    agu_box = patches.FancyBboxPatch((8.8, 0.8), 6.8, 9.1, boxstyle="round,pad=0.1",
                                     facecolor="#eff6ff", edgecolor="#2563eb", linewidth=1.5)
    ax_bot.add_patch(agu_box)
    ax_bot.add_patch(patches.Rectangle((8.8, 8.6), 6.8, 1.3, facecolor="#1d4ed8"))
    ax_bot.text(12.2, 9.25, "WEIGHT AGU & TILER\n(im2col Matrix B Streamer)", ha='center', va='center',
                fontsize=9.0, fontweight='bold', color="#ffffff")

    ax_bot.text(9.1, 8.0, "Conv1 Tiling Operation:", fontsize=7.2, fontweight='bold', color="#1e40af")
    ax_bot.text(9.1, 6.7, "• Unrolls 5 filters into [9 x 5]\n• Splits into 4-column tiles:\n  Tile 1: Cols 0..3 (Filters 0..3)\n  Tile 2: Col 4 (Filter 4) + zeros", fontsize=6.8, color="#1e293b")

    ax_bot.text(9.1, 5.5, "Serial Counter (k = 0..8):", fontsize=7.2, fontweight='bold', color="#1e40af")
    ax_bot.text(9.1, 4.4, "• At each tick, fetches 4 weights\n  corresponding to row k of Tile:\n  W0(k), W1(k), W2(k), W3(k)", fontsize=6.8, color="#1e293b")

    ax_bot.text(9.1, 3.2, "Raw Unskewed Outputs:", fontsize=7.2, fontweight='bold', color="#15803d")
    ax_bot.text(9.1, 1.4, "w_raw_0 (Filter 0 weight)\nw_raw_1 (Filter 1 weight)\nw_raw_2 (Filter 2 weight)\nw_raw_3 (Filter 3 weight)", fontsize=6.8, color="#15803d", fontfamily='monospace')

    # 4 Parallel Wires from AGU to Skew Buffers
    wire_ys = [7.5, 5.6, 3.7, 1.8]
    for i, wy in enumerate(wire_ys):
        ax_bot.annotate("", xy=(16.5, wy), xytext=(15.7, wy),
                        arrowprops=dict(facecolor="#1d4ed8", edgecolor="#1d4ed8", width=1.8, headwidth=6))
        ax_bot.text(16.1, wy + 0.3, f"w_raw_{i}", ha='center', va='center', fontsize=6.2, color="#1d4ed8", fontfamily='monospace')

    # Hardware Block 3: The 4 Column Skew Buffers (Middle-Right)
    skew_box = patches.FancyBboxPatch((16.6, 0.8), 7.8, 9.1, boxstyle="round,pad=0.1",
                                      facecolor="#fefce8", edgecolor="#ca8a04", linewidth=1.5)
    ax_bot.add_patch(skew_box)
    ax_bot.add_patch(patches.Rectangle((16.6, 8.6), 7.8, 1.3, facecolor="#a16207"))
    ax_bot.text(20.5, 9.25, "COLUMN SKEWING REGISTERS\n(Creates Diagonal Wavefront)", ha='center', va='center',
                fontsize=9.0, fontweight='bold', color="#ffffff")

    # Col 0: Direct wire (0 delay)
    ax_bot.text(17.0, 8.0, "Col 0 (Filter 0): 0 Delay (Direct Wire)", fontsize=7.0, fontweight='bold', color="#854d0e")
    ax_bot.add_patch(patches.Rectangle((17.0, 7.3), 7.0, 0.45, facecolor="#fef08a", edgecolor="#ca8a04"))
    ax_bot.text(20.5, 7.52, "Direct wire -> bin_0 (Starts Tick 1)", ha='center', va='center', fontsize=6.8, color="#854d0e")

    # Col 1: 1 Flip-Flop (1 tick delay)
    ax_bot.text(17.0, 6.4, "Col 1 (Filter 1): 1 Clock Delay", fontsize=7.0, fontweight='bold', color="#854d0e")
    ax_bot.add_patch(patches.Rectangle((17.0, 5.3), 3.2, 0.65, facecolor="#fef08a", edgecolor="#ca8a04"))
    ax_bot.text(18.6, 5.62, "Reg FF_1 (Delay 1)", ha='center', va='center', fontsize=6.8, color="#854d0e", fontweight='bold')
    ax_bot.annotate("", xy=(24.1, 5.62), xytext=(20.3, 5.62),
                    arrowprops=dict(facecolor="#ca8a04", edgecolor="#ca8a04", width=1.5, headwidth=5))
    ax_bot.text(22.2, 5.9, "-> bin_1 (Tick 2)", ha='center', va='center', fontsize=6.5, color="#854d0e")

    # Col 2: 2 Flip-Flops (2 tick delay)
    ax_bot.text(17.0, 4.4, "Col 2 (Filter 2): 2 Clock Delays", fontsize=7.0, fontweight='bold', color="#854d0e")
    ax_bot.add_patch(patches.Rectangle((17.0, 3.4), 2.2, 0.65, facecolor="#fef08a", edgecolor="#ca8a04"))
    ax_bot.text(18.1, 3.72, "FF_2a", ha='center', va='center', fontsize=6.8, color="#854d0e", fontweight='bold')
    ax_bot.add_patch(patches.Rectangle((19.6, 3.4), 2.2, 0.65, facecolor="#fef08a", edgecolor="#ca8a04"))
    ax_bot.text(20.7, 3.72, "FF_2b", ha='center', va='center', fontsize=6.8, color="#854d0e", fontweight='bold')
    ax_bot.annotate("", xy=(24.1, 3.72), xytext=(21.9, 3.72),
                    arrowprops=dict(facecolor="#ca8a04", edgecolor="#ca8a04", width=1.5, headwidth=5))
    ax_bot.text(23.0, 4.0, "-> bin_2 (Tick 3)", ha='center', va='center', fontsize=6.5, color="#854d0e")

    # Col 3: 3 Flip-Flops (3 tick delay)
    ax_bot.text(17.0, 2.4, "Col 3 (Filter 3): 3 Clock Delays", fontsize=7.0, fontweight='bold', color="#854d0e")
    ax_bot.add_patch(patches.Rectangle((17.0, 1.5), 1.4, 0.65, facecolor="#fef08a", edgecolor="#ca8a04"))
    ax_bot.text(17.7, 1.82, "FF_3a", ha='center', va='center', fontsize=6.5, color="#854d0e")
    ax_bot.add_patch(patches.Rectangle((18.7, 1.5), 1.4, 0.65, facecolor="#fef08a", edgecolor="#ca8a04"))
    ax_bot.text(19.4, 1.82, "FF_3b", ha='center', va='center', fontsize=6.5, color="#854d0e")
    ax_bot.add_patch(patches.Rectangle((20.4, 1.5), 1.4, 0.65, facecolor="#fef08a", edgecolor="#ca8a04"))
    ax_bot.text(21.1, 1.82, "FF_3c", ha='center', va='center', fontsize=6.5, color="#854d0e")
    ax_bot.annotate("", xy=(24.1, 1.82), xytext=(21.9, 1.82),
                    arrowprops=dict(facecolor="#ca8a04", edgecolor="#ca8a04", width=1.5, headwidth=5))
    ax_bot.text(23.0, 2.1, "-> bin_3 (Tick 4)", ha='center', va='center', fontsize=6.5, color="#854d0e")

    # 4 Output Arrows from Skew Box to Systolic Array
    ax_bot.annotate("", xy=(25.6, 7.52), xytext=(24.5, 7.52),
                    arrowprops=dict(facecolor="#059669", edgecolor="#059669", width=2.0, headwidth=6))
    ax_bot.annotate("", xy=(25.6, 5.62), xytext=(24.5, 5.62),
                    arrowprops=dict(facecolor="#059669", edgecolor="#059669", width=2.0, headwidth=6))
    ax_bot.annotate("", xy=(25.6, 3.72), xytext=(24.5, 3.72),
                    arrowprops=dict(facecolor="#059669", edgecolor="#059669", width=2.0, headwidth=6))
    ax_bot.annotate("", xy=(25.6, 1.82), xytext=(24.5, 1.82),
                    arrowprops=dict(facecolor="#059669", edgecolor="#059669", width=2.0, headwidth=6))

    # Hardware Block 4: The 4x4 Systolic Array (Right)
    arr_box = patches.FancyBboxPatch((25.7, 0.8), 9.3, 9.1, boxstyle="round,pad=0.1",
                                     facecolor="#ecfdf5", edgecolor="#059669", linewidth=1.5)
    ax_bot.add_patch(arr_box)
    ax_bot.add_patch(patches.Rectangle((25.7, 8.6), 9.3, 1.3, facecolor="#047857"))
    ax_bot.text(30.35, 9.25, "4x4 SYSTOLIC ARRAY CHIP (DUT)\nTop Column Inputs b_in_0, b_in_1, b_in_2, b_in_3", ha='center', va='center',
                fontsize=9.0, fontweight='bold', color="#ffffff")

    # Draw 4 Column Inputs entering top of array
    pe_cols = [
        {"name": "Col 0 (b_in_0)", "x": 26.3, "pe": "PE(0,0)\nPE(1,0)\nPE(2,0)\nPE(3,0)"},
        {"name": "Col 1 (b_in_1)", "x": 28.5, "pe": "PE(0,1)\nPE(1,1)\nPE(2,1)\nPE(3,1)"},
        {"name": "Col 2 (b_in_2)", "x": 30.7, "pe": "PE(0,2)\nPE(1,2)\nPE(2,2)\nPE(3,2)"},
        {"name": "Col 3 (b_in_3)", "x": 32.9, "pe": "PE(0,3)\nPE(1,3)\nPE(2,3)\nPE(3,3)"}
    ]
    for pc in pe_cols:
        ax_bot.add_patch(patches.Rectangle((pc["x"], 1.4), 1.9, 6.8, facecolor="#d1fae5", edgecolor="#10b981"))
        ax_bot.text(pc["x"] + 0.95, 7.6, pc["name"], ha='center', va='center', fontsize=7.2, fontweight='bold', color="#065f46")
        ax_bot.text(pc["x"] + 0.95, 4.8, pc["pe"], ha='center', va='center', fontsize=6.8, color="#047857")
        ax_bot.text(pc["x"] + 0.95, 2.2, "Weights\nPropagate\nDOWN v", ha='center', va='center', fontsize=6.2, color="#065f46", style='italic')

    # Footer Note
    ax_bot.text(18.0, 0.25, "CRITICAL HARDWARE PRINCIPLE: Backpropagation ONLY happens during offline PC training. The FPGA chip runs PURE INFERENCE using these frozen weights!",
                ha='center', va='center', fontsize=8.5, fontweight='bold', color="#1e1b4b")

    output_path = os.path.join(OUTPUT_DIR, "cnn_training_backprop_to_hardware_weights.png")
    plt.savefig(output_path, bbox_inches='tight', dpi=300)
    plt.close()
    print(f"Successfully generated diagram at: {output_path}")

if __name__ == "__main__":
    generate_diagram()
