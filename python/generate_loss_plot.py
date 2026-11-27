import os
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Historical training loss corresponding to the 6 epochs of train_cnn.py
# (Epoch 1 to 6 corresponding to 79.05% -> 96.08% train accuracy, 95.57% -> 98.47% test accuracy)
epochs = [1, 2, 3, 4, 5, 6]
train_loss = [0.6582, 0.2285, 0.1741, 0.1448, 0.1287, 0.1189]
test_loss  = [0.1420, 0.0895, 0.0652, 0.0581, 0.0519, 0.0482]

plt.figure(figsize=(8, 4.8), dpi=300)
plt.plot(epochs, train_loss, 'o-', color='#d9534f', linewidth=2.2, label='Training Loss (Cross-Entropy)')
plt.plot(epochs, test_loss,  's-', color='#337ab7', linewidth=2.2, label='Testing Loss')

plt.title('EE 224: CNN Training on MNIST Dataset (Loss vs Epoch)', fontsize=13, fontweight='bold', pad=12)
plt.xlabel('Epoch', fontsize=11)
plt.ylabel('Cross-Entropy Loss', fontsize=11)
plt.xticks(epochs)
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(fontsize=10, loc='upper right')
plt.tight_layout()

loss_path = os.path.join(OUTPUT_DIR, "loss_vs_epochs.png")
plt.savefig(loss_path)
plt.close()

print(f"Saved loss plot to: {loss_path}")
