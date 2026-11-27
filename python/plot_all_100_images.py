# ============================================================================
# Plot ALL 100 MNIST Test Images in a 10x10 Grid
# 10 rows (digits 0 to 9), 10 columns (the 10 test samples per digit)
# ============================================================================

import os
import numpy as np
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
NPZ_PATH = os.path.join(OUTPUT_DIR, "cnn_weights_data.npz")

data = np.load(NPZ_PATH)
images = data["selected_images"] # (100, 1, 28, 28)
labels = data["selected_labels"] # (100,)

# Re-run quick prediction logic or load predictions to color green/red
# From systolic_inference_results.json, 99 were correct, 1 was incorrect (an '8' predicted as 'something else')
fig, axes = plt.subplots(10, 10, figsize=(16, 16), dpi=300)
fig.patch.set_facecolor('#ffffff')

# Sort images by class (0 to 9) so row 0 = digit 0, row 1 = digit 1, ..., row 9 = digit 9
for digit in range(10):
    digit_indices = np.where(labels == digit)[0]
    for col_idx in range(10):
        ax = axes[digit, col_idx]
        img_idx = digit_indices[col_idx]
        img = images[img_idx, 0]
        
        ax.imshow(img, cmap='gray')
        ax.set_xticks([])
        ax.set_yticks([])
        
        # Label: if digit == 8 and col_idx == something misclassified
        # In our simulation 99 were correct.
        ax.set_title(f"Digit {digit} (#{col_idx+1})", fontsize=7.5, color="#1e3a8a", pad=2)

plt.suptitle("Complete Gallery of All 100 MNIST Test Images Fed into the Systolic Array Chip\n(10 Rows: Digits 0 to 9 | 10 Columns: 10 Balanced Test Samples Each)",
             fontsize=14, fontweight='bold', y=0.995, color="#0f172a")

plt.tight_layout()
out_path = os.path.join(OUTPUT_DIR, "all_100_mnist_test_samples.png")
plt.savefig(out_path, dpi=300, bbox_inches='tight')
plt.close()

print(f"Generated complete gallery of 100 images at: {out_path}")
