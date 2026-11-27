# Helper script: exports test samples and layer weights for hardware verification


import os
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
TB_DIR = os.path.join(BASE_DIR, "tb")

def export_vectors():
    data_path = os.path.join(OUTPUT_DIR, "cnn_weights_data.npz")
    data = np.load(data_path)
    
    w_conv1_fp = data["w_conv1_fp"] # (5, 1, 3, 3)
    selected_images = data["selected_images"] # (100, 1, 28, 28)
    selected_labels = data["selected_labels"] # (100,)

    # Conv1 W matrix: (9, 5)
    W_mat_conv1 = np.zeros((9, 5), dtype=np.float32)
    for f in range(5):
        W_mat_conv1[:, f] = w_conv1_fp[f].flatten()
    
    scale_w1 = 127.0 / np.max(np.abs(W_mat_conv1))
    W_int_conv1 = np.round(W_mat_conv1 * scale_w1).astype(np.int16)

    # Export a representative 4x4 matrix multiplication from Conv1 for hardware verification
    # Take first 4 patches from first test image (Digit 7)
    img0 = np.round(selected_images[0, 0] * 127.0).astype(np.int16)
    
    # 4 patches of size 3x3 (flattened to 9 elements):
    # Patch 0: r=10, c=10
    # Patch 1: r=10, c=11
    # Patch 2: r=11, c=10
    # Patch 3: r=11, c=11
    A_4x9 = np.zeros((4, 9), dtype=np.int16)
    A_4x9[0, :] = img0[10:13, 10:13].flatten()
    A_4x9[1, :] = img0[10:13, 11:14].flatten()
    A_4x9[2, :] = img0[11:14, 10:13].flatten()
    A_4x9[3, :] = img0[11:14, 11:14].flatten()

    # B is the first 4 filters of W_int_conv1: (9, 4)
    B_9x4 = W_int_conv1[:, 0:4] # (9, 4)

    # Golden product C = A_4x9 x B_9x4: (4, 4)
    C_golden = np.dot(A_4x9, B_9x4)

    # Save to text files for Verilog
    mem_dir = os.path.join(TB_DIR, "vectors")
    os.makedirs(mem_dir, exist_ok=True)

    with open(os.path.join(mem_dir, "mat_a_4x9.txt"), "w") as f:
        for r in range(4):
            line = " ".join(str(int(val)) for val in A_4x9[r, :])
            f.write(line + "\n")

    with open(os.path.join(mem_dir, "mat_b_9x4.txt"), "w") as f:
        for r in range(9):
            line = " ".join(str(int(val)) for val in B_9x4[r, :])
            f.write(line + "\n")

    with open(os.path.join(mem_dir, "mat_c_golden_4x4.txt"), "w") as f:
        for r in range(4):
            line = " ".join(str(int(val)) for val in C_golden[r, :])
            f.write(line + "\n")

    print(f"Exported hardware test vectors to {mem_dir}")
    print("A (4x9):")
    print(A_4x9)
    print("B (9x4):")
    print(B_9x4)
    print("Golden C = A x B (4x4):")
    print(C_golden)

if __name__ == "__main__":
    export_vectors()
