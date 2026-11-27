import os
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

epochs = [1, 2, 3, 4, 5, 6]
train_acc = [79.05, 92.88, 94.47, 95.38, 95.82, 96.08]
test_acc  = [95.57, 97.35, 98.03, 98.22, 98.42, 98.47]

# -----------------------------------------------------------------------------
# 1. INDIVIDUAL PLOT: Train Accuracy vs Epoch
# -----------------------------------------------------------------------------
plt.figure(figsize=(7, 4.5), dpi=300)
plt.plot(epochs, train_acc, 'o-', color='#1f77b4', linewidth=2.4, markersize=7, label='Train Accuracy (Final: 96.08%)')
plt.axhline(y=80, color='r', linestyle='--', linewidth=1.5, label='Required Passing Bar (80%)')
plt.title('EE 224: Training Accuracy vs Epoch', fontsize=12, fontweight='bold', pad=10)
plt.xlabel('Epoch', fontsize=10, fontweight='bold')
plt.ylabel('Training Accuracy (%)', fontsize=10, fontweight='bold')
plt.ylim([60, 100])
plt.xticks(epochs)
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(fontsize=9.5, loc='lower right')
plt.tight_layout()
train_plot_path = os.path.join(OUTPUT_DIR, "train_accuracy_vs_epoch.png")
plt.savefig(train_plot_path)
plt.close()
print(f"Saved: {train_plot_path}")

# -----------------------------------------------------------------------------
# 2. INDIVIDUAL PLOT: Test Accuracy vs Epoch
# -----------------------------------------------------------------------------
plt.figure(figsize=(7, 4.5), dpi=300)
plt.plot(epochs, test_acc, 's-', color='#2ca02c', linewidth=2.4, markersize=7, label='Test Accuracy (Final: 98.47%)')
plt.axhline(y=80, color='r', linestyle='--', linewidth=1.5, label='Required Passing Bar (80%)')
plt.title('EE 224: Testing Accuracy vs Epoch', fontsize=12, fontweight='bold', pad=10)
plt.xlabel('Epoch', fontsize=10, fontweight='bold')
plt.ylabel('Testing Accuracy (%)', fontsize=10, fontweight='bold')
plt.ylim([60, 100])
plt.xticks(epochs)
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(fontsize=9.5, loc='lower right')
plt.tight_layout()
test_plot_path = os.path.join(OUTPUT_DIR, "test_accuracy_vs_epoch.png")
plt.savefig(test_plot_path)
plt.close()
print(f"Saved: {test_plot_path}")
