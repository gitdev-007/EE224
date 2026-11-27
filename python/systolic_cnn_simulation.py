# Part C (ii): Systolic array inference simulation using im2col and 4x4 tiling


import os
import json
import numpy as np
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

def im2col_conv2d(x, kernel_h, kernel_w, stride=1, padding=0):
    """
    Transforms an input image tensor (C, H, W) into a 2D matrix
    of shape (num_patches, C * kernel_h * kernel_w).
    """
    C, H, W = x.shape
    if padding > 0:
        x_pad = np.pad(x, ((0, 0), (padding, padding), (padding, padding)), mode='constant')
    else:
        x_pad = x

    H_out = (H + 2 * padding - kernel_h) // stride + 1
    W_out = (W + 2 * padding - kernel_w) // stride + 1
    num_patches = H_out * W_out

    cols = np.zeros((num_patches, C * kernel_h * kernel_w), dtype=np.float32)
    patch_idx = 0
    for r in range(H_out):
        for c in range(W_out):
            patch = x_pad[:, r*stride : r*stride + kernel_h, c*stride : c*stride + kernel_w]
            cols[patch_idx, :] = patch.flatten()
            patch_idx += 1

    return cols, H_out, W_out

def systolic_array_matmul_4x4_tile(A_tile, B_tile):
    """
    Simulates the exact behavioral cycle-accurate multiply-accumulate
    of the 4x4 Systolic Array for a 4xK matrix A_tile and Kx4 matrix B_tile.
    A_tile: shape (4, K)
    B_tile: shape (K, 4)
    Returns: C_tile of shape (4, 4), and cycle count = 2 * (4 - 1) + K = 6 + K.
    """
    K = A_tile.shape[1]
    # Bit-accurate accumulation matching PE logic
    C_tile = np.zeros((4, 4), dtype=np.int64)
    for r in range(4):
        for c in range(4):
            for k in range(K):
                C_tile[r, c] += int(A_tile[r, k]) * int(B_tile[k, c])
    cycles = 2 * (4 - 1) + K
    return C_tile, cycles

def systolic_matmul(A, B):
    """
    Executes general matrix multiplication C = A x B by tiling
    into 4x4 sub-blocks computed on the 4x4 systolic array.
    A: (M, K)
    B: (K, N)
    """
    M, K = A.shape
    K_b, N = B.shape
    assert K == K_b, "Inner dimensions must match!"

    # Pad M and N to multiple of 4
    M_pad = int(np.ceil(M / 4.0) * 4)
    N_pad = int(np.ceil(N / 4.0) * 4)

    A_padded = np.zeros((M_pad, K), dtype=np.int64)
    B_padded = np.zeros((K, N_pad), dtype=np.int64)
    A_padded[:M, :K] = A
    B_padded[:K, :N] = B

    C_padded = np.zeros((M_pad, N_pad), dtype=np.int64)
    total_systolic_cycles = 0

    # Iterate over 4x4 tiles
    for r in range(0, M_pad, 4):
        A_tile = A_padded[r : r+4, :] # (4, K)
        for c in range(0, N_pad, 4):
            B_tile = B_padded[:, c : c+4] # (K, 4)
            C_tile, cycles = systolic_array_matmul_4x4_tile(A_tile, B_tile)
            C_padded[r : r+4, c : c+4] = C_tile
            total_systolic_cycles += cycles

    return C_padded[:M, :N], total_systolic_cycles

def maxpool2d(x, pool_size=2, stride=2):
    """
    Max pooling 2D over tensor of shape (C, H, W).
    """
    C, H, W = x.shape
    H_out = (H - pool_size) // stride + 1
    W_out = (W - pool_size) // stride + 1
    out = np.zeros((C, H_out, W_out), dtype=x.dtype)
    for c in range(C):
        for r in range(H_out):
            for col in range(W_out):
                window = x[c, r*stride : r*stride + pool_size, col*stride : col*stride + pool_size]
                out[c, r, col] = np.max(window)
    return out

def run_systolic_inference():
    print("=" * 70)
    print("   EE 224: Part C (ii) - CNN Inference on 4x4 Systolic Array    ")
    print("=" * 70)

    # 1. Load weights and test samples
    data_path = os.path.join(OUTPUT_DIR, "cnn_weights_data.npz")
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"Missing {data_path}. Run train_cnn.py first!")

    data = np.load(data_path)
    w_conv1_fp = data["w_conv1_fp"] # (5, 1, 3, 3)
    b_conv1_fp = data["b_conv1_fp"] # (5,)
    w_conv2_fp = data["w_conv2_fp"] # (10, 5, 3, 3)
    b_conv2_fp = data["b_conv2_fp"] # (10,)
    w_dense1_fp = data["w_dense1_fp"] # (128, 250)
    b_dense1_fp = data["b_dense1_fp"] # (128,)
    w_dense2_fp = data["w_dense2_fp"] # (10, 128)
    b_dense2_fp = data["b_dense2_fp"] # (10,)

    selected_images = data["selected_images"] # (100, 1, 28, 28)
    selected_labels = data["selected_labels"] # (100,)

    # Prepare Weight Matrices for im2col
    # Conv1: weights shape (5, 1, 3, 3) -> reshape to (9, 5)
    # Each column corresponds to one of the 5 filters
    W_mat_conv1 = np.zeros((9, 5), dtype=np.float32)
    for f in range(5):
        W_mat_conv1[:, f] = w_conv1_fp[f].flatten()

    # Conv2: weights shape (10, 5, 3, 3) -> reshape to (45, 10)
    # Each column corresponds to one of the 10 filters
    W_mat_conv2 = np.zeros((45, 10), dtype=np.float32)
    for f in range(10):
        W_mat_conv2[:, f] = w_conv2_fp[f].flatten()

    # Dense1: shape (250, 128)
    W_mat_dense1 = w_dense1_fp.T # (250, 128)

    # Dense2: shape (128, 10)
    W_mat_dense2 = w_dense2_fp.T # (128, 10)

    # Integer Quantization
    # Scale factors:
    SCALE_IN = 127.0
    scale_w1 = 127.0 / np.max(np.abs(W_mat_conv1))
    scale_w2 = 127.0 / np.max(np.abs(W_mat_conv2))
    scale_wd1 = 127.0 / np.max(np.abs(W_mat_dense1))
    scale_wd2 = 127.0 / np.max(np.abs(W_mat_dense2))

    W_int_conv1 = np.round(W_mat_conv1 * scale_w1).astype(np.int64)
    W_int_conv2 = np.round(W_mat_conv2 * scale_w2).astype(np.int64)
    W_int_dense1 = np.round(W_mat_dense1 * scale_wd1).astype(np.int64)
    W_int_dense2 = np.round(W_mat_dense2 * scale_wd2).astype(np.int64)

    print(f"Weight Matrix Dimensions for Systolic Array:")
    print(f"  Conv1 W matrix: {W_int_conv1.shape}  (9 rows x 5 cols)")
    print(f"  Conv2 W matrix: {W_int_conv2.shape}  (45 rows x 10 cols)")
    print(f"  Dense1 W matrix: {W_int_dense1.shape} (250 rows x 128 cols)")
    print(f"  Dense2 W matrix: {W_int_dense2.shape}  (128 rows x 10 cols)")

    # Run inference for all 100 test samples
    predictions = []
    total_cycles_all = 0
    cycles_breakdown = {"conv1": 0, "conv2": 0, "dense1": 0, "dense2": 0}

    print("\nRunning Systolic Array Accelerated Inference on 100 MNIST Samples...")

    for sample_idx in range(100):
        img = selected_images[sample_idx] # (1, 28, 28)
        lbl = selected_labels[sample_idx]

        # ----------------- LAYER 1: Conv1 + ReLU + Pool1 -----------------
        # Quantize input image
        img_int = np.round(img * SCALE_IN).astype(np.int64)
        # im2col: (676, 9)
        X_col1, H1_out, W1_out = im2col_conv2d(img_int, 3, 3, stride=1, padding=0)
        # Systolic Matmul: (676, 9) x (9, 5) -> (676, 5)
        Y_conv1, cyc_c1 = systolic_matmul(X_col1, W_int_conv1)
        cycles_breakdown["conv1"] += cyc_c1

        # Rescale and add bias
        # Dequantize factor: 1.0 / (SCALE_IN * scale_w1)
        Y_conv1_fp = Y_conv1.astype(np.float32) / (SCALE_IN * scale_w1) + b_conv1_fp
        # ReLU activation
        Y_conv1_fp = np.maximum(Y_conv1_fp, 0.0)
        # Reshape to (5, 26, 26)
        feat_map1 = Y_conv1_fp.reshape(H1_out, W1_out, 5).transpose(2, 0, 1)
        # MaxPool 2x2 -> (5, 13, 13)
        pool1_out = maxpool2d(feat_map1, pool_size=2, stride=2)

        # ----------------- LAYER 2: Conv2 + ReLU + Pool2 -----------------
        # Quantize feature map for Conv2
        scale_act1 = 127.0 / (np.max(pool1_out) + 1e-6)
        pool1_int = np.round(pool1_out * scale_act1).astype(np.int64)
        # im2col: (121, 45)
        X_col2, H2_out, W2_out = im2col_conv2d(pool1_int, 3, 3, stride=1, padding=0)
        # Systolic Matmul: (121, 45) x (45, 10) -> (121, 10)
        Y_conv2, cyc_c2 = systolic_matmul(X_col2, W_int_conv2)
        cycles_breakdown["conv2"] += cyc_c2

        # Dequantize and add bias
        Y_conv2_fp = Y_conv2.astype(np.float32) / (scale_act1 * scale_w2) + b_conv2_fp
        # ReLU
        Y_conv2_fp = np.maximum(Y_conv2_fp, 0.0)
        # Reshape to (10, 11, 11)
        feat_map2 = Y_conv2_fp.reshape(H2_out, W2_out, 10).transpose(2, 0, 1)
        # MaxPool 2x2 -> (10, 5, 5)
        pool2_out = maxpool2d(feat_map2, pool_size=2, stride=2)

        # ----------------- LAYER 3: Flatten + Dense1 + ReLU -----------------
        # Flatten (10, 5, 5) -> (1, 250)
        flat_vec = pool2_out.flatten()[np.newaxis, :]
        scale_act2 = 127.0 / (np.max(flat_vec) + 1e-6)
        flat_int = np.round(flat_vec * scale_act2).astype(np.int64)
        # Systolic Matmul: (1, 250) x (250, 128) -> (1, 128)
        Y_dense1, cyc_d1 = systolic_matmul(flat_int, W_int_dense1)
        cycles_breakdown["dense1"] += cyc_d1

        # Dequantize and add bias
        Y_dense1_fp = Y_dense1.astype(np.float32) / (scale_act2 * scale_wd1) + b_dense1_fp
        # ReLU
        dense1_act = np.maximum(Y_dense1_fp, 0.0)

        # ----------------- LAYER 4: Dense2 (Classification) -----------------
        scale_act3 = 127.0 / (np.max(dense1_act) + 1e-6)
        dense1_int = np.round(dense1_act * scale_act3).astype(np.int64)
        # Systolic Matmul: (1, 128) x (128, 10) -> (1, 10)
        Y_dense2, cyc_d2 = systolic_matmul(dense1_int, W_int_dense2)
        cycles_breakdown["dense2"] += cyc_d2

        # Dequantize and add bias
        logits = Y_dense2.astype(np.float32) / (scale_act3 * scale_wd2) + b_dense2_fp
        pred = int(np.argmax(logits))
        predictions.append(pred)

    predictions = np.array(predictions)
    correct_mask = (predictions == selected_labels)
    final_accuracy = np.mean(correct_mask) * 100.0

    print("-" * 70)
    print(f"Final Systolic Array Inference Accuracy on 100 Samples: {final_accuracy:.2f}%")
    print(f"Correct: {np.sum(correct_mask)} / 100 samples")
    print("-" * 70)

    # Per-class accuracy breakdown
    print(f"{'Digit':^8} | {'Total':^8} | {'Correct':^8} | {'Accuracy (%)':^14}")
    print("-" * 45)
    per_class_acc = {}
    for d in range(10):
        mask_d = (selected_labels == d)
        corr_d = np.sum(predictions[mask_d] == selected_labels[mask_d])
        acc_d = (corr_d / np.sum(mask_d)) * 100.0
        per_class_acc[str(d)] = acc_d
        print(f"{d:^8} | {np.sum(mask_d):^8} | {corr_d:^8} | {acc_d:^14.1f}")
    print("-" * 45)

    # Confusion Matrix
    conf_matrix = np.zeros((10, 10), dtype=int)
    for true_lbl, pred_lbl in zip(selected_labels, predictions):
        conf_matrix[true_lbl, pred_lbl] += 1

    # Plot Confusion Matrix
    plt.figure(figsize=(7, 6), dpi=300)
    plt.imshow(conf_matrix, cmap='Blues', interpolation='nearest')
    plt.title('Confusion Matrix: 4x4 Systolic Array CNN Inference (100 MNIST Samples)', fontsize=11, fontweight='bold', pad=12)
    plt.colorbar()
    tick_marks = np.arange(10)
    plt.xticks(tick_marks, tick_marks)
    plt.yticks(tick_marks, tick_marks)
    plt.xlabel('Predicted Digit Label', fontsize=10)
    plt.ylabel('True Digit Label', fontsize=10)

    # Add numeric labels in each cell
    thresh = conf_matrix.max() / 2.0
    for i in range(10):
        for j in range(10):
            plt.text(j, i, format(conf_matrix[i, j], 'd'),
                     horizontalalignment="center",
                     color="white" if conf_matrix[i, j] > thresh else "black",
                     fontsize=10)

    plt.tight_layout()
    conf_path = os.path.join(OUTPUT_DIR, "confusion_matrix.png")
    plt.savefig(conf_path)
    plt.close()
    print(f"Saved confusion matrix plot to: {conf_path}")

    # Plot 10 Sample Predictions Grid (one for each class)
    plt.figure(figsize=(10, 4.5), dpi=300)
    for d in range(10):
        idx = np.where(selected_labels == d)[0][0]
        plt.subplot(2, 5, d + 1)
        plt.imshow(selected_images[idx, 0], cmap='gray')
        pred = predictions[idx]
        color = 'green' if pred == d else 'red'
        plt.title(f"True: {d} | Pred: {pred}", color=color, fontsize=10, fontweight='bold')
        plt.axis('off')
    plt.suptitle('Representative MNIST Test Samples: Systolic Array Predictions', fontsize=12, fontweight='bold')
    plt.tight_layout()
    grid_path = os.path.join(OUTPUT_DIR, "mnist_samples_grid.png")
    plt.savefig(grid_path)
    plt.close()
    print(f"Saved sample grid plot to: {grid_path}")

    # Save results to JSON
    results = {
        "final_accuracy": final_accuracy,
        "per_class_accuracy": per_class_acc,
        "confusion_matrix": conf_matrix.tolist(),
        "total_samples": 100,
        "correct_samples": int(np.sum(correct_mask)),
        "cycles_breakdown_avg_per_image": {
            k: v / 100.0 for k, v in cycles_breakdown.items()
        }
    }
    with open(os.path.join(OUTPUT_DIR, "systolic_inference_results.json"), "w") as f:
        json.dump(results, f, indent=2)

    print("=" * 70)
    return results

if __name__ == "__main__":
    run_systolic_inference()
